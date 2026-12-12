"""Score the conflict-resolution experiment (D-013 to D-017).

Implements ``NasAnalysis::ConflictResolutionScoring`` in
``cameo_models/nas_analysis.sysml``. The flights, options, enumerations and performance
functions used here are the model's own definitions, mirrored in ``nas_types.py`` and
checked against the ``.sysml`` text by ``test_model_conformance.py`` (D-025). One scenario
file (``scenario_base.yaml``) describes four aircraft in one sector, nine resolution
options and the rules. This module:

1. scores every option for every aircraft against flying on undisturbed, with the
   TRUTH MODEL at the fidelity selected (``--fidelity``);
2. lets each CASE choose an option with only the information that case has
   (A: rule; B: nominal mass; C: actual mass and cost index; D: C plus connection
   priority);
3. writes the two tables of ``knowledge/models/experiment-options-and-scoring.md``
   section 3 as CSV and LaTeX, and a small SysML v2 results file.

Fidelity (``NasAnalysis::FidelityLevel``):
  conceptual   feasibility and instruction counts only; no fuel numbers
  nominalMass  OpenAP fuel flow at the type's nominal mass for every aircraft
  actualMass   OpenAP fuel flow at each aircraft's actual mass (the default truth)

The decider's case and the truth model's fidelity are independent settings.

Scoring of one maneuver (steady cruise, ISA, still air):
  altitude change   climb or descent increment (OpenAP enroute fuel flow with a
                    vertical speed; a descent at OpenAP's typical constant-Mach descent
                    rate for the type (WRAP, about 1,100 ft/min), a climb at the rate
                    maximum thrust allows at the mid-altitude, capped at 1,500 ft/min,
                    D-024) 
                    + cruise at the new level for the hold period
                    - cruise at the old level for the same period; then a re-climb
                    (second instruction) if the scenario allows it, else cruise at
                    the new level for the rest of the flight
                    With ``stay_at_new_level: if_better`` (D-041) an aircraft whose new
                    level burns less fuel per nautical mile stays there: no second
                    instruction, same hold-window cost; one whose new level is worse
                    returns, and a climb's descent back is then costed too. Either way
                    the fuel and time after the hold are reported, not counted.
  vector            extra track miles at cruise fuel flow and cruise speed
  speed             infeasible for separation by construction (D-014 item 2)
  slow (AC3, AC4, O9) a Mach reduction held for a few minutes: time lost, fuel saved
Feasibility of an altitude: the level must not be occupied under the crossing
(``blocked_levels_ft``); a climb must be within the aircraft's thrust limit at the
mass the DECIDER believes (cases A and B: climb only at or below the climb rule
level, because they do not know the mass; cases C and D: at the actual mass, OpenAP
thrust must leave ``min_climb_rate_ft_min`` of climb at the new level, 150 ft/min in
the base scenario [SME], against the 100 ft/min that defines the service ceiling in
faa2015ac61107b para. 1-4r). The truth model checks the same limit afterwards; an option
a case chose that the aircraft cannot fly is reported as "unable".

Run from the repo root:
    .venv/Scripts/python.exe projects/nas-sos-capstone/simulation/experiment_scoring.py
        [--fidelity actualMass] [--variation similar-weights] [--scenario path]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import math
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from nas_types import (
    ExperimentPerformanceShare,
    CruiseCondition,
    FidelityLevel,
    Flight,
    Maneuver,
    ManeuverKind,
    MeansOfAchievement,
    ResolutionOption,
    ScenarioFlight,
)

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
TABLE_DIR = PROJECT / "report" / "figures" / "tables"
RESULTS_SYSML = PROJECT / "cameo_models" / "results" / "experiment_results.sysml"
KT = 0.514444 # m/s per kt
FIDELITIES = tuple(FidelityLevel)
CASES = ("A", "B", "C", "D")
# The means of achievement each case is (D-022), paired as in cameo_models/nas_verification.sysml.
CASE_MEANS = {
    "A": MeansOfAchievement.ruleOfThumb,
    "B": MeansOfAchievement.lowFidelityModel,
    "C": MeansOfAchievement.highFidelityModel,
    "D": MeansOfAchievement.highFidelityModelWithConnections,
}
CASE_LABEL = {
    "A": "rule, today's information",
    "B": "automation, nominal model",
    "C": "automation, shared weight and cost index",
    "D": "case C plus connection information",
}
CLIMB_RATE_FPM = 1500.0  # cap; a climb is flown at the rate maximum thrust allows when that is less (D-024)
M_S_TO_FPM = 196.850394
# Effort to devise = how much checking the controller does before issuing (D-049): 1 a rule applied from
# memory; 2 a routine review of a proposal from a model the controller trusts (shared weight and cost index);
# 3 a re-check, by mental estimate, of a proposal from a model the controller knows is generic.
EFFORT = {"A": 1, "B": 3, "C": 2, "D": 2}
GIVEN_SHARE = {"A": False, "B": False, "C": True, "D": True}  # cases A and B are not given the airline's share (D-019)
RISK = {"altitude": "low", "vector": "medium", "speed": "high", "slow": "medium"}


# --------------------------------------------------------------------------- atmosphere
def isa_temp_k(alt_ft: float) -> float:
    return 288.15 - 0.0019812 * alt_ft if alt_ft < 36_089 else 216.65


def tas_kt(mach: float, alt_ft: float) -> float:
    return mach * math.sqrt(1.4 * 287.05 * isa_temp_k(alt_ft)) / KT


# --------------------------------------------------------------------------- performance
class PerformanceModel:
    """``NasAnalysis::PerformanceModel`` for one type, over OpenAP.

    One method per calc def of the model, with the calc def's parameter names (units in
    the names): ``cruise_fuel_flow`` is CruiseFuelFlow, ``available_climb_rate`` is
    AvailableClimbRate, ``can_hold_level`` is CanHoldLevel.
    """

    def __init__(self, aircraftType: str) -> None:
        from openap import WRAP, Drag, FuelFlow, Thrust

        self.aircraftType = aircraftType
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.fuel = FuelFlow(aircraftType, use_synonym=True)
            self.thrust = Thrust(aircraftType, use_synonym=True)
            self.drag = Drag(aircraftType, use_synonym=True)
            # typical constant-Mach descent rate from flight data (B737 data for B39M via synonym);
            # replaced the fixed 1,500 ft/min on 2026-10-29
            self.descent_rate_fpm = float(WRAP(aircraftType, use_synonym=True).descent_vs_conmach()["default"]) * M_S_TO_FPM

    def cruise_fuel_flow(self, massKg: float, machNumber: float, altitudeFt: float, verticalSpeedFtPerMin: float = 0.0) -> float:
        """Fuel flow in kg/s."""
        return float(self.fuel.enroute(massKg, tas_kt(machNumber, altitudeFt), altitudeFt, vs=verticalSpeedFtPerMin))

    def available_climb_rate(self, massKg: float, machNumber: float, altitudeFt: float) -> float:
        """Rate of climb left in level flight, ft/min: excess thrust x speed / weight."""
        tas = tas_kt(machNumber, altitudeFt)
        excess = float(self.thrust.cruise(tas, altitudeFt)) - float(self.drag.clean(massKg, tas, altitudeFt))
        return excess * tas * 0.514444 / (massKg * 9.80665) / 0.3048 * 60

    def can_hold_level(self, massKg: float, machNumber: float, altitudeFt: float, minClimbRateFtPerMin: float = 0.0) -> bool:
        return self.available_climb_rate(massKg, machNumber, altitudeFt) >= minClimbRateFtPerMin

    def climb_rate_fpm(self, mass: float, mach: float, alt_from_ft: float, alt_to_ft: float) -> float:
        """Rate a climb between two levels is flown at: AvailableClimbRate at the mid-altitude, capped (D-024)."""
        return min(CLIMB_RATE_FPM, self.available_climb_rate(mass, mach, (alt_from_ft + alt_to_ft) / 2))


# --------------------------------------------------------------------------- scenario
def airline_share(ac: ScenarioFlight, connection_threshold_min: float) -> ExperimentPerformanceShare:
    """What the airline would send about one flight (``ScenarioFlight.performanceShare``).

    The airline keeps its schedule and connection data and states one number: the minutes
    of further delay the flight can take before connections are lost.
    """
    margin = connection_threshold_min - ac.scheduleDeltaMin if ac.hasConnections else None
    return ExperimentPerformanceShare(grossWeightKg=ac.cruise.massKg, costIndex=ac.costIndex, delayMarginMin=margin)


@dataclass
class Scenario:
    """The scenario file. ``aircraftType`` and ``nominalMassKg`` are ``NasAnalysis::PerformanceModel``'s."""

    name: str
    aircraftType: str
    nominalMassKg: float
    geometry: dict[str, Any]
    costs: dict[str, Any]
    flights: list[ScenarioFlight]
    options: list[ResolutionOption]

    @classmethod
    def load(cls, path: Path, variation: str | None = None) -> "Scenario":
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        flights = [
            ScenarioFlight(Flight(**f["flight"]), CruiseCondition(**f["cruise"]), f["distanceToGoNm"], f["costIndex"], f["scheduleDeltaMin"], f["hasConnections"])
            for f in data["flights"]
        ]
        opts = [
            ResolutionOption(o["optionId"], o["instructionsNow"], [Maneuver(m["flightNumber"], ManeuverKind(m["kind"]), m.get("deltaFt")) for m in o["maneuvers"]])
            for o in data["options"]
        ]
        sc = cls(data["name"], data["type"]["aircraftType"], float(data["type"]["nominalMassKg"]), data["geometry"], data["costs"], flights, opts)
        if variation == "similar-weights":
            # The check that the comparison is not rigged (experiment-definition.md section 8):
            # both crossing aircraft at the nominal mass with the same cost index.
            sc.name = "similar-weights"
            for a in sc.flights[:2]:
                a.cruise.massKg = sc.nominalMassKg
                a.costIndex = sc.costs["nominal_cost_index"]
        elif variation:
            raise SystemExit(f"unknown variation {variation!r}")
        for a in sc.flights:
            a.performanceShare = airline_share(a, sc.costs["connection_threshold_min"])
        return sc

    def by_flight_number(self, flight_number: str) -> ScenarioFlight:
        return next(a for a in self.flights if a.flightNumber == flight_number)


# --------------------------------------------------------------------------- scoring
@dataclass
class AircraftCost:
    """One aircraft's cost for one option, relative to flying on undisturbed."""

    delta_fuel_kg: float = 0.0
    delta_time_min: float = 0.0
    instructions: int = 0
    follow_ups: int = 0
    unable: bool = False  # the truth model says the aircraft cannot fly the maneuver
    note: str = ""
    # Level check (D-041), altitude maneuvers only. Reported, never added to the cost above.
    fuel_per_nm_old: float = 0.0  # kg/NM at the planned level
    fuel_per_nm_new: float = 0.0  # kg/NM at the new level
    new_level_better: bool | None = None  # None: not an altitude maneuver, or not scored
    stays: bool = False  # stayed at the new level under stay_at_new_level: if_better
    beyond_hold_min: float = 0.0  # rest of the flight after the hold, if it stayed
    beyond_hold_fuel_kg: float = 0.0  # fuel difference over that time if it stayed (negative: saved)
    beyond_hold_time_min: float = 0.0  # time difference over that time if it stayed

    @property
    def fuel_equivalent_kg(self) -> float:
        return self.delta_fuel_kg  # cost index term added by the caller, which knows CI


@dataclass
class OptionScore:
    option: ResolutionOption
    feasible: bool
    why: str
    per_aircraft: dict[str, AircraftCost] = field(default_factory=dict)
    risk: str = ""

    def total_instructions(self) -> int:
        return sum(c.instructions for c in self.per_aircraft.values())

    def total_follow_ups(self) -> int:
        return sum(c.follow_ups for c in self.per_aircraft.values())


def maneuver_cost(perf: PerformanceModel | None, sc: Scenario, ac: ScenarioFlight, mass: float, man: Maneuver) -> AircraftCost:
    """Cost of one maneuver for one aircraft, evaluated at ``mass``.

    ``perf`` is None at conceptual fidelity: only counts are returned.

    Must update if scenario changes provide for speed to resolve conflicts.

    #TODO: Review cost when perf==None. Only instructions & only one?? 
    #TODO: What about the maneuver_hold_min for the reclimb? We're not ensuring the full "hold" is maintained across all cases...there should be a rest_h.
    """
    g = sc.geometry
    cost = AircraftCost(instructions=1)
    kind = man.kind
    if kind == "speed":
        cost.unable = not g["speed_lever_separates"]
        cost.note = "built to fail: cannot separate the pair within +/-%.2f Mach" % g["speed_change_mach"]
        cost.follow_ups = 1
        return cost
    if perf is None:
        cost.follow_ups = 1 if kind in ("altitude", "vector") else 0
        if kind == "altitude" and man.deltaFt < 0 and not g["reclimb_available"]:
            cost.follow_ups = 0
        return cost

    hold_h = g["maneuver_hold_min"] / 60.0
    tas = tas_kt(ac.cruise.machNumber, ac.cruise.altitudeFt)
    ff_old = perf.cruise_fuel_flow(mass, ac.cruise.machNumber, ac.cruise.altitudeFt)

    if kind == "altitude":
        new_alt = ac.cruise.altitudeFt + man.deltaFt
        if not perf.can_hold_level(mass, ac.cruise.machNumber, new_alt, g.get("min_climb_rate_ft_min", 0.0)):
            cost.unable = True
            cost.note = f"cannot hold FL{int(new_alt/100)} at {mass:.0f} kg"
            return cost
        rate = perf.climb_rate_fpm(mass, ac.cruise.machNumber, ac.cruise.altitudeFt, new_alt) if man.deltaFt > 0 else perf.descent_rate_fpm
        t_change_h = abs(man.deltaFt / rate) / 60.0
        ff_change = perf.cruise_fuel_flow(mass, ac.cruise.machNumber, (ac.cruise.altitudeFt + new_alt) / 2, verticalSpeedFtPerMin=rate)
        ff_new = perf.cruise_fuel_flow(mass, ac.cruise.machNumber, new_alt)
        tas_new = tas_kt(ac.cruise.machNumber, new_alt)
        # the change itself, then the hold at the new level
        delta_fuel = (ff_change - ff_old) * t_change_h * 3600 + (ff_new - ff_old) * hold_h * 3600
        delta_time_h = hold_h * (tas / tas_new - 1.0)  # same ground distance at a different TAS
        # D-041: is the new level better for this aircraft, per nautical mile, at this mass? Computed
        # from the model, so a level above the aircraft's best one comes out worse.
        cost.fuel_per_nm_old = ff_old * 3600 / tas
        cost.fuel_per_nm_new = ff_new * 3600 / tas_new
        cost.new_level_better = cost.fuel_per_nm_new < cost.fuel_per_nm_old
        stay_rule = g.get("stay_at_new_level", "never")
        rest_after_hold_h = max(0.0, ac.distanceToGoNm / tas - hold_h)
        if man.deltaFt < 0 and not g["reclimb_available"]:
            # stays at the lower level for the rest of the flight (counted, so nothing is "beyond")
            delta_fuel += (ff_new - ff_old) * rest_after_hold_h * 3600
            delta_time_h += rest_after_hold_h * (tas / tas_new - 1.0)
            cost.follow_ups = 0
            cost.note = "stays at the lower level"
        else:
            if cost.new_level_better:
                # what staying would add after the hold: reported, not counted (D-041)
                cost.beyond_hold_min = rest_after_hold_h * 60
                cost.beyond_hold_fuel_kg = (ff_new - ff_old) * rest_after_hold_h * 3600
                cost.beyond_hold_time_min = rest_after_hold_h * (tas / tas_new - 1.0) * 60
            if stay_rule == "if_better" and cost.new_level_better:
                cost.stays = True
                cost.follow_ups = 0  # no instruction to return
                cost.note = f"stays at FL{int(new_alt/100)}: less fuel per NM there (D-041)"
            elif man.deltaFt < 0:
                # second instruction: climb back after the hold
                rate_back = perf.climb_rate_fpm(mass, ac.cruise.machNumber, new_alt, ac.cruise.altitudeFt)
                t_back_h = abs(man.deltaFt / rate_back) / 60.0
                ff_back = perf.cruise_fuel_flow(mass, ac.cruise.machNumber, (ac.cruise.altitudeFt + new_alt) / 2, verticalSpeedFtPerMin=rate_back)
                delta_fuel += (ff_back - ff_old) * t_back_h * 3600
                cost.follow_ups = 1
            else:
                cost.follow_ups = 1  # cleared back to the planned level: one more call
                if stay_rule == "if_better":
                    # D-041: the descent back is costed, as a descent's climb back is
                    # (descent_rate_fpm is negative: OpenAP's WRAP gives descent rates below zero)
                    t_back_h = abs(man.deltaFt / perf.descent_rate_fpm) / 60.0
                    ff_back = perf.cruise_fuel_flow(mass, ac.cruise.machNumber, (ac.cruise.altitudeFt + new_alt) / 2, verticalSpeedFtPerMin=perf.descent_rate_fpm)
                    delta_fuel += (ff_back - ff_old) * t_back_h * 3600
        cost.delta_fuel_kg = delta_fuel
        cost.delta_time_min = delta_time_h * 60
        return cost

    if kind == "vector":
        extra_h = g["vector_extra_nm"] / tas
        cost.delta_fuel_kg = ff_old * extra_h * 3600
        cost.delta_time_min = extra_h * 60
        cost.follow_ups = 1  # resume own navigation
        return cost

    if kind == "slow":
        new_mach = ac.cruise.machNumber - g["slow_mach"]
        t_h = g["slow_min"] / 60.0
        ff_slow = perf.cruise_fuel_flow(mass, new_mach, ac.cruise.altitudeFt)
        dist = tas * t_h  # NM covered at the slower speed during the hold
        t_slow_h = dist / tas_kt(new_mach, ac.cruise.altitudeFt)
        cost.delta_fuel_kg = ff_slow * t_slow_h * 3600 - ff_old * t_h * 3600
        cost.delta_time_min = (t_slow_h - t_h) * 60
        cost.follow_ups = 1  # resume normal speed
        return cost

    raise ValueError(f"unknown maneuver kind {kind!r}")


# Why an option is closed (appendix scoring matrix, 2026-12-12). Every exclusion falls in one class:
PHYSICAL = "physical"        # the aircraft cannot fly it, or it cannot separate the pair
SCENARIO = "scenario"        # flyable, but closed by the traffic or rules of this scenario
INFORMATION = "information"  # the decider cannot confirm it with the information it has


def scenario_constraint(sc: Scenario, opt: ResolutionOption) -> str | None:
    """The scenario constraint that closes an option to every case, or None.

    Occupied levels under the crossing and levels an aircraft may not pass through (D-047): limits
    set by the traffic, not by what the decider knows or what the aircraft can fly."""
    g = sc.geometry
    for man in opt.maneuvers:
        if man.kind != "altitude":
            continue
        ac = sc.by_flight_number(man.flightNumber)
        new_alt = ac.cruise.altitudeFt + man.deltaFt
        if new_alt in g["blocked_levels_ft"] and not any(m.kind == ManeuverKind.slow for m in opt.maneuvers):
            return f"FL{int(new_alt/100)} occupied under the crossing"
        lo, hi = sorted((ac.cruise.altitudeFt, new_alt))
        for lvl in g.get("no_transit_levels_ft", {}).get(ac.flightNumber, []):
            if lo < lvl < hi:  # every case: a safety limit, not a matter of what the decider knows (D-047)
                return f"{ac.flightNumber} cannot pass through FL{int(lvl/100)} (traffic in trail)"
    return None


def decider_exclusion(sc: Scenario, opt: ResolutionOption, case: str, perf: PerformanceModel | None) -> tuple[str, str] | None:
    """Why this case cannot offer this option, given what it knows: (class, reason), or None if it can.

    The class is SCENARIO, INFORMATION or PHYSICAL (cases C and D see a climb the aircraft
    cannot hold, because they hold its weight). Must update if scenario changes provide for
    speed to resolve conflicts."""
    g = sc.geometry
    why = scenario_constraint(sc, opt)
    if why:
        return SCENARIO, why
    for man in opt.maneuvers:
        ac = sc.by_flight_number(man.flightNumber)
        if man.kind == "altitude" and man.deltaFt > 0:
            new_alt = ac.cruise.altitudeFt + man.deltaFt
            if case in ("A", "B"):  # not given the share: no weight
                if ac.cruise.altitudeFt > g["climb_rule_ft"]:
                    return INFORMATION, f"climb not offered above FL{int(g['climb_rule_ft']/100)} without the weight"
            elif perf is not None and not perf.can_hold_level(ac.performanceShare.grossWeightKg, ac.cruise.machNumber, new_alt, g.get("min_climb_rate_ft_min", 0.0)):
                return PHYSICAL, f"{ac.flightNumber} cannot hold FL{int(new_alt/100)} at its weight"
        if man.kind == "speed" and case == "A":
            return INFORMATION, "usable speed range unknown"
    return None


def option_feasible_for_decider(sc: Scenario, opt: ResolutionOption, case: str, perf: PerformanceModel | None) -> tuple[bool, str]:
    """Can this case offer this option, given what it knows? (``decider_exclusion`` without the class.)"""
    excl = decider_exclusion(sc, opt, case, perf)
    return (False, excl[1]) if excl else (True, "")


def score_option(sc: Scenario, opt: ResolutionOption, perf: PerformanceModel | None, mass_of: dict[str, float]) -> OptionScore:
    """Truth-model score of an option: every aircraft, at the masses given.
    
    #TODO: Should cost for man None be set prohibitively high?"""
    g = sc.geometry
    feasible, why = True, ""
    for man in opt.maneuvers:
        ac = sc.by_flight_number(man.flightNumber)
        if man.kind == "altitude":
            new_alt = ac.cruise.altitudeFt + man.deltaFt
            if new_alt in g["blocked_levels_ft"] and not any(m.kind == ManeuverKind.slow for m in opt.maneuvers):
                feasible, why = False, f"FL{int(new_alt/100)} occupied under the crossing"
        if man.kind == "speed" and not g["speed_lever_separates"]:
            feasible, why = False, "speed change cannot separate the pair"
    score = OptionScore(opt, feasible, why)
    kinds = {m.kind for m in opt.maneuvers}
    score.risk = "high" if "speed" in kinds else ("medium" if kinds & {"vector", "slow"} else "low")
    for ac in sc.flights:
        man = opt.maneuver_for(ac.flightNumber)
        if man is not None:
            c = maneuver_cost(perf, sc, ac, mass_of[ac.flightNumber], man)
            if c.unable:
                score.feasible, score.why = False, f"{ac.flightNumber} unable: {c.note}"
        else:
            c = AircraftCost()
        score.per_aircraft[ac.flightNumber] = c
    return score


def airline_cost_usd(sc: Scenario, score: OptionScore, with_connections: bool) -> dict[str, dict[str, float | bool]]:
    """Per-airline cost: fuel + CI x time (in fuel-equivalent kg, then USD), connection flag, CO2 priced.
    
    #TODO: Review "missed" definition. delta < min isn't the same as delta > max, right? Treat differently?
    #TODO: Why is co2 costs divide by 1000?"""
    costs = sc.costs
    out: dict[str, dict[str, float | bool]] = {}
    for ac in sc.flights:
        c = score.per_aircraft[ac.flightNumber]
        fe = c.delta_fuel_kg + ac.costIndex * c.delta_time_min
        co2 = costs["co2_per_kg_fuel"] * c.delta_fuel_kg
        missed = bool(ac.hasConnections and (ac.scheduleDeltaMin + c.delta_time_min) > costs["connection_threshold_min"] and ac.scheduleDeltaMin <= costs["connection_threshold_min"])
        row = out.setdefault(ac.airline, {"fuel_equivalent_kg": 0.0, "usd": 0.0, "co2_kg": 0.0, "missed_connection": False})
        row["fuel_equivalent_kg"] += fe
        row["usd"] += fe * costs["fuel_price_usd_per_kg"] + co2 / 1000 * costs["carbon_price_usd_per_t"]
        row["co2_kg"] += co2
        row["missed_connection"] = bool(row["missed_connection"] or (missed and with_connections))
    return out


# --------------------------------------------------------------------------- the cases
def decide(sc: Scenario, case: str, perf: PerformanceModel | None, scores_by_mass: dict[str, dict[str, OptionScore]]) -> tuple[str | None, str]:
    """Which option this case picks, using only what it knows. Returns (option id, reason).
    
    #TODO: I don't yet understand the len(opt.maneuvers) part.
    #TODO: Why is perf==None being handled only as instructions"""
    if case == "A":
        walk = case_a_walk(sc, perf)
        return walk[-1][0], walk[-1][1]

    key = known_mass(case)
    best, best_cost, reason = None, math.inf, ""
    for oid in offered_options(sc, case, perf, scores_by_mass):
        est = case_estimate(sc, case, perf, scores_by_mass[key][oid])
        if est < best_cost - 1e-9:
            best, best_cost, reason = oid, est, f"lowest estimated cost {est:.1f} ({'calls' if perf is None else 'kg fuel-equivalent'})"
    return best, reason


def case_a_walk(sc: Scenario, perf: PerformanceModel | None) -> list[tuple[str | None, str]]:
    """The options case A's rule looks at, in the order it looks, as (option id, outcome).

    The last entry is the choice: (option id, reason), or (None, "no descent available"). Every
    earlier entry is an option the rule considered and rejected, with the reason. Options never
    listed were not considered by the rule, whether or not they were flyable (appendix scoring
    matrix). One descent clearance (rantanen2012conflictManeuvers). Tie-breaker: move the
    crossing aircraft with no in-trail traffic on its track first (owner 2026-10-29)."""
    walk: list[tuple[str | None, str]] = []
    pair = sorted(sc.flights[:2], key=lambda a: a.flightNumber != sc.geometry["case_a_moves_first"])
    for ac in pair:
        for single in (True, False):  # single descents first; a descent blocked under the crossing: the combined option (descend + open a gap)
            for opt in sc.options:
                man = opt.maneuver_for(ac.flightNumber)
                if man and man.kind == "altitude" and man.deltaFt < 0 and (len(opt.maneuvers) == 1) == single:
                    ok, why = option_feasible_for_decider(sc, opt, "A", perf)
                    if ok:
                        reason = (f"rule: one descent; {ac.flightNumber} moved (no in-trail traffic on its track)" if single
                                  else f"rule: one descent, gap opened; {ac.flightNumber} moved")
                        return walk + [(opt.optionId, reason)]
                    walk.append((opt.optionId, why))
    return walk + [(None, "no descent available")]


def known_mass(case: str) -> str:
    """Which scoring a case's own estimate reads: the type's nominal mass (A, B) or the shared mass (C, D)."""
    return "actual" if GIVEN_SHARE[case] else "nominal"


def offered_options(sc: Scenario, case: str, perf: PerformanceModel | None, scores_by_mass: dict[str, dict[str, OptionScore]]) -> list[str]:
    """The options this case treats as viable, in the scenario's order: those its own information
    confirms (HLR-ATC-10, D-043), less any its own scoring finds infeasible. Split out of decide()
    on 2026-11-10 so the verification verdicts read the same set; decide()'s choices are unchanged."""
    key = known_mass(case)
    out = []
    for opt in sc.options:
        ok, _ = option_feasible_for_decider(sc, opt, case, perf)
        if ok and scores_by_mass[key][opt.optionId].feasible:
            out.append(opt.optionId)
    return out


def case_estimate(sc: Scenario, case: str, perf: PerformanceModel | None, sc_opt: OptionScore) -> float:
    """A decider's own estimate of an option's impact (cases B to D; HLR-ATC-11, D-042): fuel plus
    cost index times time, summed over the aircraft, scored at the mass the case knows. Split out of
    decide() on 2026-11-10, unchanged."""
    if perf is None:
        return sc_opt.total_instructions() + sc_opt.total_follow_ups()  # conceptual: fewest calls
    # the decider's estimate: sum over the aircraft it moves of fuel + CI x time
    est = 0.0
    for ac in sc.flights:
        c = sc_opt.per_aircraft[ac.flightNumber]
        share = ac.performanceShare if GIVEN_SHARE[case] else None  # A and B are not given the share
        ci = share.costIndex if share else sc.costs["nominal_cost_index"]  # B knows no cost index: a typical one
        est += c.delta_fuel_kg + ci * c.delta_time_min
        if case == "D" and share is not None and share.delayMarginMin is not None:
            over = c.delta_time_min > share.delayMarginMin >= 0
            est += 1e6 if over else 0.0  # K unsourced: treated as prohibitive
    return est


# --------------------------------------------------------------------------- outputs
def run(sc: Scenario, fidelity: str) -> dict[str, Any]:
    fidelity = FidelityLevel(fidelity)
    perf = None if fidelity == FidelityLevel.conceptual else PerformanceModel(sc.aircraftType)
    actual = {a.flightNumber: a.cruise.massKg for a in sc.flights}
    nominal = {a.flightNumber: sc.nominalMassKg for a in sc.flights}
    truth_mass = nominal if fidelity == FidelityLevel.nominalMass else actual  #TODO: How is "truth_mass" used. Is it a misnomer for nominal, or is this wrong?
    scores = {
        "actual": {o.optionId: score_option(sc, o, perf, actual) for o in sc.options},
        "nominal": {o.optionId: score_option(sc, o, perf, nominal) for o in sc.options},
    }
    truth = {o.optionId: score_option(sc, o, perf, truth_mass) for o in sc.options}
    cases = {}
    for case in CASES:
        chosen, reason = decide(sc, case, perf, scores)
        cases[case] = {"option": chosen, "reason": reason, "truth": truth[chosen] if chosen else None}
    return {"fidelity": fidelity, "scenario": sc, "truth": truth, "cases": cases, "scores": scores, "perf": perf}


def write_tables(res: dict[str, Any]) -> list[Path]:
    sc: Scenario = res["scenario"]
    truth: dict[str, OptionScore] = res["truth"]
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    tag = f"{sc.name}_{res['fidelity']}"
    written = []
    conceptual = res["fidelity"] == "conceptual"

    # Table 1: every option at four levels
    p1 = TABLE_DIR / f"options_{tag}.csv"
    with p1.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        head = ["option", "feasible", "why"] + [f"{a.flightNumber} fuel kg" for a in sc.flights] + [f"{a.flightNumber} time min" for a in sc.flights]
        head += [f"airline {x} USD" for x in sorted({a.airline for a in sc.flights})] + ["instructions", "follow-ups", "risk", "system fuel kg", "system CO2 kg", "largest fuel-equiv kg (ac)"]
        w.writerow(head)
        for oid, s in truth.items():
            air = airline_cost_usd(sc, s, with_connections=True)
            fe = {a.flightNumber: s.per_aircraft[a.flightNumber].delta_fuel_kg + a.costIndex * s.per_aircraft[a.flightNumber].delta_time_min for a in sc.flights}
            worst = max(fe, key=fe.get)
            row = [oid, "yes" if s.feasible else "no", s.why]
            row += ["" if conceptual else f"{s.per_aircraft[a.flightNumber].delta_fuel_kg:.1f}" for a in sc.flights]
            row += ["" if conceptual else f"{s.per_aircraft[a.flightNumber].delta_time_min:.2f}" for a in sc.flights]
            row += ["" if conceptual else f"{air[x]['usd']:.0f}" for x in sorted(air)]
            row += [s.total_instructions(), s.total_follow_ups(), s.risk]
            row += ["" if conceptual else f"{sum(c.delta_fuel_kg for c in s.per_aircraft.values()):.1f}", "" if conceptual else f"{sc.costs['co2_per_kg_fuel']*sum(c.delta_fuel_kg for c in s.per_aircraft.values()):.1f}", "" if conceptual else f"{fe[worst]:.1f} ({worst})"]
            w.writerow(row)
    written.append(p1)

    # Table 2: one row per case, as a difference from case A
    p2 = TABLE_DIR / f"cases_{tag}.csv"
    ref = res["cases"]["A"]["truth"]
    with p2.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case", "label", "option", "reason", "largest cost to any one aircraft (fuel-equiv kg, vs A)", "airline totals USD (vs A)", "sector: clearances / effort / risk", "system fuel kg (vs A)", "system CO2 kg (vs A)", "missed connection"])
        for case in CASES:
            c = res["cases"][case]
            s: OptionScore | None = c["truth"]
            if s is None:
                w.writerow([case, CASE_LABEL[case], "none", c["reason"], "", "", "", "", "", ""])
                continue
            air = airline_cost_usd(sc, s, with_connections=True)
            air_ref = airline_cost_usd(sc, ref, with_connections=True) if ref else {}
            fe = {a.flightNumber: s.per_aircraft[a.flightNumber].delta_fuel_kg + a.costIndex * s.per_aircraft[a.flightNumber].delta_time_min for a in sc.flights}
            fe_ref = {a.flightNumber: ref.per_aircraft[a.flightNumber].delta_fuel_kg + a.costIndex * ref.per_aircraft[a.flightNumber].delta_time_min for a in sc.flights} if ref else {}
            worst = max(fe, key=fe.get)
            sys_fuel = sum(x.delta_fuel_kg for x in s.per_aircraft.values())
            sys_fuel_ref = sum(x.delta_fuel_kg for x in ref.per_aircraft.values()) if ref else 0.0
            w.writerow([
                case, CASE_LABEL[case], c["option"], c["reason"],
                "" if conceptual else f"{fe[worst]:.1f} ({worst}); vs A {fe[worst]-max(fe_ref.values()):+.1f}",
                "" if conceptual else "; ".join(f"{x}: {air[x]['usd']:.0f} ({air[x]['usd']-air_ref.get(x, {}).get('usd', 0):+.0f})" for x in sorted(air)),
                f"{s.total_instructions()}+{s.total_follow_ups()} / {EFFORT[case]} / {s.risk}",
                "" if conceptual else f"{sys_fuel:.1f} ({sys_fuel-sys_fuel_ref:+.1f})",
                "" if conceptual else f"{sc.costs['co2_per_kg_fuel']*sys_fuel:.1f}",
                "yes" if any(v["missed_connection"] for v in air.values()) else "no",
            ])
    written.append(p2)

    # LaTeX copy of table 2 (the one the report embeds)
    p3 = TABLE_DIR / f"cases_{tag}.tex"
    lines = [
        "% Generated by simulation/experiment_scoring.py; do not edit. Fidelity: " + res["fidelity"],
        "% Scenario: " + sc.name + "; run " + dt.date.today().isoformat(),
        # Ragged-right columns: justified p{} columns stretched the header's word spacing
        # and hyphenated "ef-fort" (owner, 2026-11-07, capturing the table for the slides).
        r"\begin{tabular}{@{}ll>{\raggedright\arraybackslash}p{3.0cm}>{\raggedright\arraybackslash}p{3.2cm}>{\raggedright\arraybackslash}p{2.6cm}>{\raggedright\arraybackslash}p{2.4cm}@{}}",
        r"\toprule",
        r"Case & Option & Largest cost to any one aircraft (kg fuel-equiv.) & Airline totals (USD) & Sector (calls / effort / risk) & System fuel, CO$_2$ (kg) \\",
        r"\midrule",
    ]
    for case in CASES:
        c = res["cases"][case]
        s = c["truth"]
        if s is None:
            lines.append(f"{case} & none & \\multicolumn{{4}}{{l}}{{{c['reason']}}} \\\\")
            continue
        air = airline_cost_usd(sc, s, with_connections=True)
        fe = {a.flightNumber: s.per_aircraft[a.flightNumber].delta_fuel_kg + a.costIndex * s.per_aircraft[a.flightNumber].delta_time_min for a in sc.flights}
        worst = max(fe, key=fe.get)
        sys_fuel = sum(x.delta_fuel_kg for x in s.per_aircraft.values())
        cell_worst = "--" if conceptual else f"{fe[worst]:.0f} ({worst})"
        cell_air = "--" if conceptual else ", ".join(f"{x} {air[x]['usd']:.0f}" for x in sorted(air))
        cell_sys = "--" if conceptual else f"{sys_fuel:.0f}, {sc.costs['co2_per_kg_fuel']*sys_fuel:.0f}"
        lines.append(f"{case} & {c['option']} & {cell_worst} & {cell_air} & {s.total_instructions()}+{s.total_follow_ups()} / {EFFORT[case]} / {s.risk} & {cell_sys} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    p3.write_text("\n".join(lines) + "\n", encoding="utf-8")
    written.append(p3)
    if not conceptual:
        written += write_level_check(res, tag)
    return written


def level_check_rows(res: dict[str, Any]) -> list[dict[str, Any]]:
    """One row per altitude maneuver in the option each case chose (D-041)."""
    sc: Scenario = res["scenario"]
    rows = []
    for case in CASES:
        s: OptionScore | None = res["cases"][case]["truth"]
        if s is None:
            continue
        alt_mans = [m for m in s.option.maneuvers if m.kind == ManeuverKind.altitude]
        if not alt_mans:
            rows.append({"case": case, "option": s.option.optionId, "flight": "", "change": "no level change"})
            continue
        n_returning_better = sum(1 for m in alt_mans if s.per_aircraft[m.flightNumber].new_level_better and not s.per_aircraft[m.flightNumber].stays and s.per_aircraft[m.flightNumber].follow_ups)
        for m in alt_mans:
            ac = sc.by_flight_number(m.flightNumber)
            c = s.per_aircraft[m.flightNumber]
            rows.append({
                "case": case, "option": s.option.optionId, "flight": m.flightNumber,
                "change": f"{m.flightNumber} FL{int(ac.cruise.altitudeFt/100)} to FL{int((ac.cruise.altitudeFt + m.deltaFt)/100)}",
                "per_nm_old": c.fuel_per_nm_old, "per_nm_new": c.fuel_per_nm_new, "better": c.new_level_better, "stays": c.stays,
                "calls_if_stays": f"{s.total_instructions()}+{s.total_follow_ups() - n_returning_better}" if c.new_level_better else "",
                "beyond_min": c.beyond_hold_min, "beyond_fuel_kg": c.beyond_hold_fuel_kg, "beyond_time_min": c.beyond_hold_time_min,
            })
    return rows


def write_level_check(res: dict[str, Any], tag: str) -> list[Path]:
    """Is each moved aircraft better off at its new level, and what would staying add after the hold (D-041)."""
    sc: Scenario = res["scenario"]
    rows = level_check_rows(res)
    p_csv = TABLE_DIR / f"level_check_{tag}.csv"
    with p_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case", "option", "level change", "fuel per NM planned kg", "fuel per NM new kg", "new level better", "stays (this run)", "calls if it stays", "minutes after the hold", "fuel after the hold if it stays kg", "time after the hold if it stays min"])
        for r in rows:
            if not r["flight"]:
                w.writerow([r["case"], r["option"], r["change"]] + [""] * 8)
                continue
            w.writerow([r["case"], r["option"], r["change"], f"{r['per_nm_old']:.3f}", f"{r['per_nm_new']:.3f}", "yes" if r["better"] else "no", "yes" if r["stays"] else "no",
                        r["calls_if_stays"], f"{r['beyond_min']:.1f}" if r["better"] else "", f"{r['beyond_fuel_kg']:.1f}" if r["better"] else "", f"{r['beyond_time_min']:.2f}" if r["better"] else ""])

    def signed(x: float, fmt: str) -> str:
        return ("$-$" if x < 0 else "+") + format(abs(x), fmt)

    p_tex = TABLE_DIR / f"level_check_{tag}.tex"
    lines = [
        "% Generated by simulation/experiment_scoring.py; do not edit. Fidelity: " + res["fidelity"] + "; D-041",
        "% Scenario: " + sc.name + "; stay_at_new_level: " + str(sc.geometry.get("stay_at_new_level", "never")) + "; run " + dt.date.today().isoformat(),
        r"\begin{tabular}{@{}ll>{\raggedright\arraybackslash}p{3.2cm}>{\raggedright\arraybackslash}p{2.2cm}>{\raggedright\arraybackslash}p{1.5cm}>{\raggedright\arraybackslash}p{1.4cm}>{\raggedright\arraybackslash}p{3.0cm}@{}}",
        r"\toprule",
        r"Case & Option & Level change & Fuel per NM, planned / new (kg) & New level better? & Calls if it stays & After the hold, if it stays (this scenario's distance to go) \\",
        r"\midrule",
    ]
    for r in rows:
        if not r["flight"]:
            lines.append(f"{r['case']} & {r['option']} & {r['change']} & -- & -- & -- & -- \\\\")
            continue
        after = f"{signed(r['beyond_fuel_kg'], '.0f')} kg, {signed(r['beyond_time_min'], '.1f')} min over {r['beyond_min']:.0f} min" if r["better"] else "returns"
        change = r["change"].replace(" to ", r"$\to$")
        lines.append(f"{r['case']} & {r['option']} & {change} & {r['per_nm_old']:.2f} / {r['per_nm_new']:.2f} & {'yes' if r['better'] else 'no'} & {r['calls_if_stays'] or '--'} & {after} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    p_tex.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return [p_csv, p_tex]


# --------------------------------------------------------------------------- scoring matrix (appendix)
# Every option against the reference and the four cases, each cell classed (2026-12-12): closed by
# physics, by the scenario, or by missing information; not considered by case A's rule; feasible
# and not selected (with the case's own estimate); selected. Codes as printed in the report.
CLASS_CODE = {PHYSICAL: "P", SCENARIO: "S", INFORMATION: "I"}


def describe_option(sc: Scenario, opt: ResolutionOption) -> str:
    """Plain words for an option's maneuvers, e.g. 'AC2 climbs 2,000 ft'."""
    g = sc.geometry
    parts = []
    for m in opt.maneuvers:
        if m.kind == "altitude":
            parts.append(f"{m.flightNumber} {'climbs' if m.deltaFt > 0 else 'descends'} {abs(m.deltaFt):,} ft")
        elif m.kind == "vector":
            other = next(a.flightNumber for a in sc.flights[:2] if a.flightNumber != m.flightNumber)
            parts.append(f"{m.flightNumber} turns behind {other} (+{g['vector_extra_nm']:g} NM)")
        elif m.kind == "speed":
            parts.append(f"{m.flightNumber} changes speed ({g['speed_change_mach']:+.2f} Mach)".replace("+", "$\\pm$"))
        elif m.kind == "slow":
            parts.append(f"{m.flightNumber} slows {g['slow_mach']:.2f} Mach")
    return "; ".join(parts)


def scoring_matrix_rows(res: dict[str, Any]) -> list[dict[str, Any]]:
    """One row per option: the reference status (truth model plus scenario constraints) and, per case,
    (status, reason, own estimate or None). Status is one of P, S, I (closed), N (not considered by
    case A's rule), F (feasible, not selected), SEL (selected)."""
    sc: Scenario = res["scenario"]
    perf, scores, truth, cases = res["perf"], res["scores"], res["truth"], res["cases"]
    walk = case_a_walk(sc, perf)
    considered = {oid: why for oid, why in walk[:-1]}
    rows = []
    for opt in sc.options:
        oid = opt.optionId
        why = scenario_constraint(sc, opt)
        if why:
            ref = ("S", why, None)
        elif not truth[oid].feasible:
            ref = ("P", truth[oid].why, None)
        else:
            ref = ("F", "", _truth_impact(sc, truth[oid]))
        calls = "--" if ref[0] == "P" else f"{truth[oid].total_instructions()}+{truth[oid].total_follow_ups()}"
        row: dict[str, Any] = {"option": oid, "maneuver": describe_option(sc, opt), "calls": calls, "reference": ref}
        for k in CASES:
            chosen = cases[k]["option"]
            excl = decider_exclusion(sc, opt, k, perf)
            own = scores[known_mass(k)][oid]
            if k == "A":
                if oid == chosen:
                    cell = ("SEL", cases[k]["reason"], None)
                elif oid in considered:
                    cls = excl[0] if excl else PHYSICAL
                    cell = (CLASS_CODE[cls], "considered by the rule, rejected: " + considered[oid], None)
                elif excl:
                    cell = ("N", f"not considered by the rule; also closed ({CLASS_CODE[excl[0]]}): {excl[1]}", None)
                else:
                    cell = ("N", "not considered by the rule (not a single descent of the aircraft it moves)", None)
            elif excl:
                cell = (CLASS_CODE[excl[0]], excl[1], None)
            elif not own.feasible:
                cell = ("P", f"own model ({known_mass(k)} mass): {own.why}", None)
            else:
                est = case_estimate(sc, k, perf, own)
                note = ""
                if k == "D" and est >= 1e6:
                    est -= 1e6
                    note = "past a connection's delay margin"
                if not truth[oid].feasible:
                    note = (note + "; " if note else "") + "truth model: " + truth[oid].why
                cell = ("SEL" if oid == chosen else "F", note, est)
            row[k] = cell
        rows.append(row)
    return rows


def write_scoring_matrix(res: dict[str, Any], tag: str) -> list[Path]:
    """scoring_matrix_<tag>.csv and .tex: every option, the reference and each case (appendix)."""
    sc: Scenario = res["scenario"]
    rows = scoring_matrix_rows(res)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    p_csv = TABLE_DIR / f"scoring_matrix_{tag}.csv"
    with p_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        head = ["option", "maneuver", "calls now+later", "reference status", "reference reason", "truth cost kg fuel-equiv"]
        for k in CASES:
            head += [f"case {k} status", f"case {k} reason", f"case {k} own estimate kg fuel-equiv"]
        w.writerow(head)
        for r in rows:
            st, why, cost = r["reference"]
            line = [r["option"], r["maneuver"].replace("$\\pm$", "+/-"), r["calls"], st, why, "" if cost is None else f"{cost:.1f}"]
            for k in CASES:
                st, why, cost = r[k]
                line += [st, why, "" if cost is None else f"{cost:.1f}"]
            w.writerow(line)

    def tex(s: str) -> str:
        return s.replace("+/-", "$\\pm$").replace("_", "\\_").replace("%", "\\%")

    def cell(st: str, why: str, cost: float | None, ref: tuple[str, str, float | None] | None = None) -> str:
        if st in ("F", "SEL"):
            body = "--" if cost is None else f"{cost:.1f}"
            if st == "SEL":
                body = f"\\textbf{{{body}}} \\textbf{{(selected)}}" if cost is not None else "\\textbf{selected}"
            return body + (f"; {tex(why)}" if why and cost is not None else "")
        if st == "N":
            if "; also closed (" not in why:
                return "N"
            also = why.split("; also closed (", 1)[1]  # e.g. "I): climb not offered ..."
            return "N; also " + cell(also[0], also[4:], None, ref)
        # a closed cell: the code alone where the reference already gives the same class and reason
        if ref is not None and ref[0] == st and ref[1] and (ref[1] in why or why in ref[1]):
            return st
        return f"{st}: {tex(why)}"

    lines = [
        "% Generated by simulation/experiment_scoring.py; do not edit. Fidelity: " + res["fidelity"],
        "% Scenario: " + sc.name + "; stay_at_new_level: " + str(sc.geometry.get("stay_at_new_level", "never")) + "; run " + dt.date.today().isoformat(),
        r"\begin{tabular}{@{}l>{\raggedright\arraybackslash}p{2.8cm}l>{\raggedright\arraybackslash}p{3.4cm}>{\raggedright\arraybackslash}p{3.2cm}>{\raggedright\arraybackslash}p{3.0cm}>{\raggedright\arraybackslash}p{3.0cm}>{\raggedright\arraybackslash}p{3.0cm}@{}}",
        r"\toprule",
        r"Option & Maneuver & Calls & Reference (truth model) & Case A & Case B & Case C & Case D \\",
        r"\midrule",
    ]
    for r in rows:
        st, why, cost = r["reference"]
        ref_cell = f"Feasible; {cost:.1f}" if st == "F" else f"{st}: {tex(why)}"
        cells = [cell(*r[k], ref=r["reference"]) for k in CASES]
        lines.append(f"{r['option']} & {r['maneuver']} & {r['calls']} & {ref_cell} & " + " & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    p_tex = TABLE_DIR / f"scoring_matrix_{tag}.tex"
    p_tex.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return [p_csv, p_tex]


def write_results_sysml(res: dict[str, Any]) -> Path:
    """A small SysML v2 file holding the measured values, so the model carries the numbers."""
    sc: Scenario = res["scenario"]
    RESULTS_SYSML.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "package ExperimentResults {",
        "    doc /* GENERATED by projects/nas-sos-capstone/simulation/experiment_scoring.py on",
        f"     * {dt.date.today().isoformat()}; scenario {sc.name}; truth-model fidelity {res['fidelity']}.",
        "     * Do not edit. One attribute usage per case: the option chosen and the measured",
        "     * values the verification cases in nas_verification.sysml read (D-017, D-018). */",
        "    private import ScalarValues::*;",
        "",
    ]
    for case in CASES:
        c = res["cases"][case]
        s = c["truth"]
        sys_fuel = sum(x.delta_fuel_kg for x in s.per_aircraft.values()) if s else 0.0
        lines += [
            f"    attribute case{case}Option : String = \"{c['option'] or 'none'}\";",
            f"    attribute case{case}SystemDeltaFuelKg : Real = {sys_fuel:.1f};",
            f"    attribute case{case}Instructions : Integer = {s.total_instructions() + s.total_follow_ups() if s else 0};",
        ]
    lines.append("}")
    RESULTS_SYSML.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return RESULTS_SYSML


# --------------------------------------------------------------------------- verification verdicts
# One verdict per verification def of cameo_models/nas_verification.sysml and per case, read from
# this run. Each rule applies the "met if" of the def's objective doc. Rules drafted by Claude on
# 2026-11-10 from the docs as they stood after D-044; owner to review. Every def is judged for all
# four cases, also those whose usage names one case: the others are "read alongside" (D-044).
# Verdicts: met; not met; reported (the def sets no pass or fail); not exercised (the condition the
# def tests for did not arise in this run); not run (needs a run this script does not make);
# not applicable (the def compares other cases).
VERDICT_DEFS = (
    "VerifyPerformanceToDecidingParty", "VerifyCostOfTimeToDecidingParty", "VerifyConnectionPriorityToDecidingParty",
    "VerifyClearanceWithinCapability", "VerifyLowestImpactResolution", "VerifyInstructionsWithinWorkload",
    "VerifyPerformanceShareProvided", "VerifyPerformanceShareUsed", "VerifyFlyableClearanceByMeans",
    "VerifyLowestImpactByMeans", "VerifyWorkloadByMeans", "VerifyViableOptionsByMeans", "VerifyOptionImpactByMeans",
    "VerifyAircraftStateShared",
)


def _is_climb(opt: ResolutionOption) -> bool:
    return any(m.kind == ManeuverKind.altitude and (m.deltaFt or 0) > 0 for m in opt.maneuvers)


def _truth_impact(sc: Scenario, s: OptionScore) -> float:
    """The truth model's impact of an option: fuel plus each aircraft's own cost index times time, summed (kg)."""
    return sum(s.per_aircraft[a.flightNumber].delta_fuel_kg + a.costIndex * s.per_aircraft[a.flightNumber].delta_time_min
               for a in sc.flights)


def _past_margin(sc: Scenario, s: OptionScore) -> list[str]:
    """Flights with connections that an option delays past their delay margin (the test case D applies)."""
    out = []
    for a in sc.flights:
        margin = a.performanceShare.delayMarginMin if a.performanceShare is not None else None
        if margin is not None and s.per_aircraft[a.flightNumber].delta_time_min > margin >= 0:
            out.append(a.flightNumber)
    return out


def verification_verdicts(res: dict[str, Any]) -> list[dict[str, str]]:
    """Rows of (verification def, case, verdict, measured) for a run at nominalMass or actualMass."""
    sc: Scenario = res["scenario"]
    perf, scores, truth, cases = res["perf"], res["scores"], res["truth"], res["cases"]
    if perf is None:
        raise ValueError("verdicts need fuel numbers; not available at conceptual fidelity")
    opts = {o.optionId: o for o in sc.options}
    offered = {k: offered_options(sc, k, perf, scores) for k in CASES}
    est = {k: {o: case_estimate(sc, k, perf, scores[known_mass(k)][o]) for o in offered[k]} for k in CASES if k != "A"}
    chosen = {k: cases[k]["option"] for k in CASES}
    flyable_climbs = [o for o in offered["C"] if _is_climb(opts[o]) and truth[o].feasible]  # at the actual mass
    c_past = _past_margin(sc, truth[chosen["C"]]) if chosen["C"] else []
    rows: list[dict[str, str]] = []

    def add(vdef: str, case: str, verdict: str, measured: str) -> None:
        rows.append({"verification def": vdef, "case": case, "verdict": verdict, "measured": measured})

    for k in CASES:
        ch = chosen[k]
        s = truth[ch] if ch else None
        truth_txt = f"truth {_truth_impact(sc, s):.1f}" if s else "no option"

        # SLR-INF-02, the aircraft's state and performance: every climb the aircraft can hold is offered.
        if not flyable_climbs:
            add("VerifyPerformanceToDecidingParty", k, "not exercised", "no climb is flyable in this scenario")
        else:
            got = [o for o in flyable_climbs if o in offered[k]]
            add("VerifyPerformanceToDecidingParty", k, "met" if len(got) == len(flyable_climbs) else "not met",
                f"flyable climbs offered: {', '.join(got) or 'none'} of {', '.join(flyable_climbs)}")
        # SLR-INF-02, the cost of time: needs a run at another cost index (if time, D-038).
        add("VerifyCostOfTimeToDecidingParty", k, "not run", "needs the cost-index variation")
        # SLR-INF-02, connection priorities: case D against case C, only where C's choice breaks a margin.
        if not c_past:
            add("VerifyConnectionPriorityToDecidingParty", k, "not exercised", "case C's choice keeps every connection")
        elif k != "D":
            add("VerifyConnectionPriorityToDecidingParty", k, "not applicable", "case D against case C")
        else:
            d_past = _past_margin(sc, s) if s else c_past
            add("VerifyConnectionPriorityToDecidingParty", k, "met" if not d_past else "not met",
                f"C breaks {', '.join(c_past)}; D breaks {', '.join(d_past) or 'none'}")
        # SLR-CLR-10 and HLR-ATC-04: the clearance chosen passes the truth model's thrust check.
        for vdef in ("VerifyClearanceWithinCapability", "VerifyFlyableClearanceByMeans"):
            add(vdef, k, "met" if s and s.feasible else "not met", f"{ch}: {'flyable' if s and s.feasible else (s.why if s else 'none chosen')}")
        # SLR-CLR-15 and HLR-ATC-06: instructions counted, no ceiling.
        for vdef in ("VerifyInstructionsWithinWorkload", "VerifyWorkloadByMeans"):
            add(vdef, k, "reported", f"{s.total_instructions()}+{s.total_follow_ups()} calls" if s else "no option")
        # SLR-CLR-13 and HLR-ATC-05 (D-044): lowest by the case's own estimate; the truth model is reported.
        if k == "A":
            low, why = bool(ch), f"rule chose {ch}; {truth_txt}"
        elif ch in est[k]:
            lo = min(est[k].values())
            ties = [o for o, v in est[k].items() if o != ch and abs(v - est[k][ch]) < 1e-6]
            low = est[k][ch] <= lo + 1e-9
            why = f"{ch} own estimate {est[k][ch]:.1f}" + (f", tied with {', '.join(ties)}" if ties else "") + f"; {truth_txt}"
        else:
            low, why = False, "no option chosen"
        for vdef in ("VerifyLowestImpactResolution", "VerifyLowestImpactByMeans"):
            add(vdef, k, "met" if low else "not met", why)
        # HLR-ATC-10 (D-043): every option treated as viable is one the case's own information confirms.
        # True by construction here (the offered set is the confirmed set); the count is what is reported.
        add("VerifyViableOptionsByMeans", k, "met", f"{len(offered[k])} options: {', '.join(offered[k])}")
        # HLR-ATC-11 (D-042): options compared by an estimate of any fidelity.
        how = {"A": "rule of thumb", "B": "decision support, nominal mass, typical cost index",
               "C": "decision support, shared mass and cost index", "D": "as C, plus delay margin"}[k]
        add("VerifyOptionImpactByMeans", k, "met", how)
        # HLR-OPS-05: the airline's share reaches the deciding party for every aircraft.
        n = sum(1 for a in sc.flights if a.performanceShare is not None) if GIVEN_SHARE[k] else 0
        add("VerifyPerformanceShareProvided", k, "met" if n == len(sc.flights) else "not met",
            f"share for {n} of {len(sc.flights)} aircraft")
        # HLR-ATC-08 (D-046): the decision support uses the best information it receives. A and B
        # receive what ATC receives today; C and D must use the share where B uses nominal values.
        if k == "A":
            add("VerifyPerformanceShareUsed", k, "met", "surveillance and flight plans (no share); the rule decides")
        elif not GIVEN_SHARE[k]:
            add("VerifyPerformanceShareUsed", k, "met", "nominal mass and typical cost index (no share)")
        else:
            changed = [o for o in est[k] if o not in est["B"] or abs(est[k][o] - est["B"][o]) > 1e-6]
            new = [o for o in offered[k] if o not in offered["B"]]
            add("VerifyPerformanceShareUsed", k, "met" if changed else "not met",
                f"estimates differ from B on {len(changed)} options" + (f"; adds {', '.join(new)}" if new else "")
                + f"; chose {ch} (B {chosen['B']})")
        # HLR-ACF-05 (D-054), by inspection: ADS-B Out carries the aircraft's state to ATC in
        # every case; cases C and D add the airline's share of its performance.
        add("VerifyAircraftStateShared", k, "met",
            "ADS-B Out plus the airline's share" if GIVEN_SHARE[k] else "ADS-B Out: position, altitude, speed")
    return rows


def write_verdicts(res: dict[str, Any], tag: str) -> Path:
    """verdicts_<tag>.csv, read by tools/export_report_tables.py for the thread trace table."""
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    p = TABLE_DIR / f"verdicts_{tag}.csv"
    with p.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["verification def", "case", "verdict", "measured"])
        w.writeheader()
        w.writerows(verification_verdicts(res))
    return p


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--fidelity", choices=FIDELITIES, default="actualMass")
    ap.add_argument("--variation", choices=["similar-weights"], default=None)
    ap.add_argument("--scenario", type=Path, default=HERE / "scenario_base.yaml")
    ap.add_argument("--no-sysml", action="store_true", help="do not write the results .sysml file")
    ap.add_argument("--stay-if-better", action="store_true",
                    help="D-041: an aircraft moved to a level with less fuel per NM stays there (no second instruction); "
                         "tables are tagged '-stay' and the results .sysml file is not written")
    args = ap.parse_args(argv)

    sc = Scenario.load(args.scenario, args.variation)
    if args.stay_if_better:
        sc.geometry = {**sc.geometry, "stay_at_new_level": "if_better"}
        sc.name += "-stay"
        if not args.no_sysml:
            print("--stay-if-better: results .sysml not written (it holds the baseline run)")
        args.no_sysml = True
    res = run(sc, args.fidelity)
    for case in CASES:
        c = res["cases"][case]
        s = c["truth"]
        extra = ""
        if s is not None and args.fidelity != "conceptual":
            sys_fuel = sum(x.delta_fuel_kg for x in s.per_aircraft.values())
            extra = f"; system fuel {sys_fuel:+.1f} kg; calls {s.total_instructions()}+{s.total_follow_ups()}"
        print(f"case {case}: {c['option']} ({c['reason']}){extra}")
    for p in write_tables(res):
        print("wrote", p.relative_to(PROJECT.parent.parent))
    if args.fidelity != "conceptual":
        print("wrote", write_verdicts(res, f"{sc.name}_{res['fidelity']}").relative_to(PROJECT.parent.parent))
        for p in write_scoring_matrix(res, f"{sc.name}_{res['fidelity']}"):
            print("wrote", p.relative_to(PROJECT.parent.parent))
    if not args.no_sysml:
        print("wrote", write_results_sysml(res).relative_to(PROJECT.parent.parent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
