"""Write the full scenario definition for the report appendix (2026-12-12).

Every number that sets up the experiment, by category, with its evidence grade and basis.
Values are read from the scenario file (``scenario_base.yaml``) or computed from it with
the same performance model the scoring uses, so the table cannot drift from what was run.
The grade and basis of each row are written here, from
``knowledge/models/experiment-scenario-numbers.md``; if a value's basis changes, change the
row here and in that note.

Grades (the report's four; the note's grades map onto them):
  Sourced     a published source or rule held in evidence/ ([A], [B])
  SME         the owner's industry judgment ([SME])
  Assumption  an engineering choice made to set up the scenario ([C], not computed)
  Derived     computed from other rows or from the performance model ([C], computed)

Run from the repo root (tools/run_experiment.py runs it after the scoring):
    .venv/Scripts/python.exe projects/nas-sos-capstone/simulation/scenario_definition_table.py
        [--variation similar-weights] [--scenario path]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
from pathlib import Path

import yaml

import experiment_scoring as es

GRADES = ("Sourced", "SME", "Assumption", "Derived")


def rows(sc: es.Scenario, perf: es.PerformanceModel, raw: dict) -> list[tuple[str, str, str, str, str]]:
    """(category, parameter, value, grade, basis). Basis may hold LaTeX (\\cite). ``raw`` is the
    scenario file as read, for the experiment's own snake_case settings ``Scenario`` does not load."""
    g, c = sc.geometry, sc.costs
    ac = {a.flightNumber: a for a in sc.flights}
    ac1, ac2 = ac["AC1"], ac["AC2"]
    nom = sc.nominalMassKg
    spread = raw["type"]["mass_spread_fraction"]
    mmo = raw["type"]["mmo"]
    heading = {f["flight"]["flightNumber"]: int(f["heading_deg"]) for f in raw["flights"]}
    lvl, up = g["crossing_level_ft"], g["crossing_level_ft"] + 2000
    route = lambda a: f"{a.flight.departureAirport}--{a.flight.arrivalAirport}"  # noqa: E731
    tas = es.tas_kt(ac1.cruise.machNumber, ac1.cruise.altitudeFt)
    roc = lambda m, ft: perf.available_climb_rate(m, ac1.cruise.machNumber, ft)  # noqa: E731
    fl = lambda ft: f"FL{int(ft / 100)}"  # noqa: E731
    min_roc = g["min_climb_rate_ft_min"]
    ci_conv = 0.756  # kg/min per Boeing CI unit: 100 lb/h
    out: list[tuple[str, str, str, str, str]] = []

    def add(cat: str, par: str, val: str, grade: str, basis: str) -> None:
        assert grade in GRADES, grade
        out.append((cat, par, val, grade, basis))

    # ---- aircraft
    A = "Aircraft"
    add(A, "Type, all four aircraft", f"{sc.aircraftType} (737 MAX 9)", "Assumption",
        "One type for simplicity (D-015); OpenAP model \\cite{sun2020openap}, which borrows the MAX 8 drag polar")
    add(A, "Nominal mass (case B's one weight per type)", f"{nom:,.0f} kg", "Assumption",
        "Mid-cruise: empty weight 45,000 kg, payload about 16,000 kg, fuel about 6,000 kg; one weight per type as in \\cite{coppenbarger1999climbPrediction}")
    add(A, "Mass spread", f"$\\pm${spread * 100:g}\\% of nominal", "Sourced",
        "Middle of the narrow-body take-off weight standard deviations, 4.5 to 7.1\\% \\cite{coppenbarger1999climbPrediction}")
    add(A, "Masses, AC1 / AC2", f"{ac1.cruise.massKg:,.0f} / {ac2.cruise.massKg:,.0f} kg", "Derived",
        "Nominal $\\times$ (1 $\\pm$ spread): heavy and light")
    add(A, "Masses, AC3 / AC4", f"{ac['AC3'].cruise.massKg:,.0f} / {ac['AC4'].cruise.massKg:,.0f} kg", "Assumption", "Nominal mass")
    add(A, "Cruise Mach, all four", f"{ac1.cruise.machNumber:.2f} (MMO {0.82:.2f})", "Assumption",
        "Owner direction 2026-10-10; MMO from OpenAP's type data")
    add(A, "True airspeed at FL380, Mach 0.80", f"{tas:.0f} kt", "Derived", "ISA, still air")
    add(A, "Cruise levels", f"AC1, AC2 {fl(ac1.cruise.altitudeFt)}; AC3, AC4 {fl(ac['AC3'].cruise.altitudeFt)}", "SME",
        "Westbound even levels, above FL350 so the climb rule binds cases A and B (D-013, D-014)")
    add(A, "Routes and headings at the crossing",
        f"AC1 {route(ac1)} {heading['AC1']}$^\\circ$; AC2 {route(ac2)} {heading['AC2']}$^\\circ$; "
        f"AC3, AC4 {route(ac['AC3'])} on AC1's track",
        "Derived", "Great-circle tracks through the crossing point")
    add(A, "Distance to go at the crossing",
        ", ".join(f"{a.flightNumber} {a.distanceToGoNm:,.0f}" for a in sc.flights) + " NM", "Derived",
        "Great-circle distance from the crossing point; AC3 and AC4 placed on AC1's track")

    # ---- geometry
    G = "Geometry"
    add(G, "Sector and crossing point", "ZFW high altitude; 32.2 N, 97.2 W, about 42 NM southwest of DFW", "Derived",
        "Intersection of the two great-circle tracks")
    add(G, "Crossing angle", f"{heading['AC2'] - heading['AC1']}$^\\circ$", "Derived", "Difference of the two headings")
    add(G, "Relative position, crossing pair", f"Both at {fl(g['crossing_level_ft'])}, each about {tas * g['time_to_crossing_min'] / 60:.0f} NM "
        f"({g['time_to_crossing_min']} min) from the crossing", "Derived", "True airspeed $\\times$ time to crossing")
    add(G, "In-trail spacing", f"AC3 about 2 NM behind AC1's position on the same track, at {fl(g['blocked_levels_ft'][0])}; AC4 in trail behind AC3",
        "SME", "Owner 2026-11-10 (D-047): too close for AC1 to descend through AC3's level")
    add(G, "Levels occupied under the crossing", ", ".join(fl(x) for x in g["blocked_levels_ft"]), "Derived", "AC3 and AC4's level")

    # ---- timing
    T = "Timing"
    add(T, "Time to crossing at the decision", f"{g['time_to_crossing_min']} min", "Assumption",
        "Within the 8 to 20 min look-ahead of the controller interview studies")
    add(T, "Maneuver hold at the new level or path", f"{g['maneuver_hold_min']} min", "SME",
        "Owner 2026-10-29: about 10 min is the bare minimum to clear AC3 and AC4; margin for radio delays")
    add(T, "Climb and descent rates", f"Climb at the rate thrust allows, capped at {es.CLIMB_RATE_FPM:,.0f} ft/min; descent {abs(perf.descent_rate_fpm):,.0f} ft/min",
        "Derived", "Climb: OpenAP thrust and drag (D-024); descent: OpenAP WRAP typical constant-Mach descent rate")
    add(T, "Vector (turn behind)", f"{g['vector_extra_nm']:g} NM of extra track", "Derived",
        "5 NM / cos 21.5$^\\circ$ $\\approx$ 5.4 NM delay along track at the 43$^\\circ$ crossing, plus margin")
    add(T, "Slow-down for O9 (AC3, AC4)", f"{g['slow_mach']:.2f} Mach for {g['slow_min']} min", "SME",
        "Owner 2026-10-29: opens 3+ NM ahead of AC3")
    add(T, "Speed lever (O7)", f"$\\pm${g['speed_change_mach']:.2f} Mach; cannot separate the pair", "Assumption",
        "Built to fail, so the speed lever is shown and closed (D-014)")

    # ---- airline objectives
    O = "Airline objectives"
    add(O, "Cost index",
        "; ".join(f"{a.flightNumber} CI {a.costIndex / ci_conv:.0f} = {a.costIndex:.2f} kg/min" for a in sc.flights), "SME",
        "Boeing cost index, 1 CI = 100 lb/h = 0.756 kg/min (owner); fuel-equivalent form of \\cite{mori2022massCruise}")
    add(O, "Cost index case B assumes", f"CI {c['nominal_cost_index'] / ci_conv:.0f} = {c['nominal_cost_index']:.2f} kg/min", "Assumption",
        "Middle of the scenario's range (D-037)")
    add(O, "Schedule on entry", "; ".join(f"{a.flightNumber} {a.scheduleDeltaMin:+g} min" for a in sc.flights), "Assumption",
        "Positive is late; owner confirmed 2026-10-29")
    add(O, "Connections", "; ".join(f"{a.flightNumber} {'yes' if a.hasConnections else 'no'}" for a in sc.flights), "Assumption", "AC1 carries the connection pressure")
    add(O, "Connection threshold", f"{c['connection_threshold_min']} min late", "SME", "Arrival slots 10 to 15 min apart")
    add(O, "Delay margin AC1's airline would share",
        f"{c['connection_threshold_min'] - ac1.scheduleDeltaMin:g} min", "Derived", "Threshold less schedule on entry")

    # ---- performance constraints
    P = "Performance constraints"
    add(P, "Minimum residual climb at a level", f"{min_roc:g} ft/min", "SME",
        "Airline practice for turbulence margin; 100 ft/min defines the service ceiling \\cite{faa2015ac61107b}")
    add(P, f"Residual climb at {fl(lvl)} / {fl(up)}",
        f"AC1 {roc(ac1.cruise.massKg, lvl):.0f} / {roc(ac1.cruise.massKg, up):.0f}; AC2 {roc(ac2.cruise.massKg, lvl):.0f} / {roc(ac2.cruise.massKg, up):.0f}; "
        f"nominal {roc(nom, lvl):.0f} / {roc(nom, up):.0f} ft/min", "Derived",
        "OpenAP thrust less drag at Mach 0.80, ISA: AC1 cannot hold FL400, AC2 can")
    add(P, "Permitted altitude changes", ", ".join(f"{d:+,} ft" for d in g["altitude_steps_ft"]), "Sourced", "\\cite{engility2014tasarAlaska}, p. 8")
    add(P, "Climb rule (cases A and B)", f"No climb offered above {fl(g['climb_rule_ft'])} without the weight", "Sourced",
        "\\cite{engility2014tasarAlaska}, p. 8")
    add(P, "Levels an aircraft may not pass through",
        "; ".join(f"{k}: {', '.join(fl(x) for x in v)}" for k, v in g.get("no_transit_levels_ft", {}).items()), "SME", "Owner 2026-11-10 (D-047)")
    add(P, "Return to the planned level", f"Re-climb available: {'yes' if g['reclimb_available'] else 'no'}; stay at the new level: {str(g.get('stay_at_new_level', 'never')).replace('_', ' ')}",
        "Assumption", "A moved aircraft stays where it burns less fuel per NM, otherwise is cleared back (D-041, D-048)")

    # ---- economics
    E = "Economic assumptions"
    add(E, "Fuel price", f"{c['fuel_price_usd_per_kg']:.2f} USD/kg (about {c['fuel_price_usd_per_kg'] * 3.04:.2f} USD/gal)", "SME",
        "Owner: Jet-A seen at 4.80 to 8.47 USD/gal with airport markups")
    add(E, "Emissions conversion", f"{c['co2_per_kg_fuel']:.2f} kg CO$_2$ per kg fuel", "Sourced", "\\cite{icao2024icecMethodology}, p. 6")
    add(E, "Carbon price", f"{c['carbon_price_usd_per_t']:.0f} USD/t CO$_2$", "Assumption", "CORSIA-style credit; trade-press range 10 to 22 USD/t, unsourced")
    add(E, "Missed-connection cost", "Not set; prohibitive in case D's estimate" if c["missed_connection_cost_usd"] is None else f"{c['missed_connection_cost_usd']:,.0f} USD",
        "Assumption", "No source held; outcomes report yes or no")

    # ---- information availability
    I = "Information availability"
    add(I, "Case A (rule)", "ADS-B Out state and flight plans; no weight, cost index or connections", "Assumption",
        f"Today's information; one descent, {sc.geometry['case_a_moves_first']} first \\cite{{rantanen2012conflictManeuvers}}")
    add(I, "Case B (nominal model)", f"As A, plus the type's nominal mass ({nom:,.0f} kg) and a typical cost index", "Assumption", "No airline share (D-019)")
    add(I, "Case C (shared data)", "As A, plus each flight's gross weight and cost index from its airline", "Assumption", "The airline's share (D-019)")
    add(I, "Case D (shared data and connections)", "As C, plus each flight's delay margin before connections are lost", "Assumption", "The airline keeps its schedule, states one number")
    return out


def write(sc: es.Scenario, table: list[tuple[str, str, str, str, str]]) -> list[Path]:
    es.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    p_csv = es.TABLE_DIR / f"scenario_definition_{sc.name}.csv"
    with p_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["category", "parameter", "value", "grade", "basis"])
        w.writerows(table)
    lines = [
        "% Generated by simulation/scenario_definition_table.py; do not edit. Scenario: " + sc.name + "; run " + dt.date.today().isoformat(),
        "\\begingroup\\small\\setlength{\\tabcolsep}{4pt}",
        "\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{3.6cm}>{\\raggedright\\arraybackslash}p{4.6cm}l>{\\raggedright\\arraybackslash}p{5.0cm}@{}}",
        "\\caption{Full scenario definition (" + sc.name.replace("_", "\\_") + " scenario). Values are read from \\texttt{scenario\\_base.yaml} or computed from it "
        "by the scoring's performance model. Grade: \\emph{Sourced}, a published source or rule; \\emph{SME}, the author's industry judgment; "
        "\\emph{Assumption}, an engineering choice that sets up the scenario; \\emph{Derived}, computed from other values.}"
        "\\label{tab:scenario-definition}\\\\",
        "\\toprule",
        "Parameter & Value & Grade & Basis \\\\",
        "\\midrule",
        "\\endfirsthead",
        "\\multicolumn{4}{@{}l}{\\textit{Table \\thetable{} continued}}\\\\",
        "\\toprule",
        "Parameter & Value & Grade & Basis \\\\",
        "\\midrule",
        "\\endhead",
        "\\bottomrule",
        "\\endlastfoot",
    ]
    cat = None
    for c, par, val, grade, basis in table:
        if c != cat:
            if cat is not None:
                lines.append("\\addlinespace")
            lines.append(f"\\multicolumn{{4}}{{@{{}}l}}{{\\textit{{{c}}}}} \\\\*")
            cat = c
        lines.append(f"{par} & {val} & {grade} & {basis} \\\\")
    lines += ["\\end{longtable}", "\\endgroup"]
    p_tex = es.TABLE_DIR / f"scenario_definition_{sc.name}.tex"
    p_tex.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return [p_csv, p_tex]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--variation", choices=["similar-weights"], default=None)
    ap.add_argument("--scenario", type=Path, default=es.HERE / "scenario_base.yaml")
    args = ap.parse_args(argv)
    raw = yaml.safe_load(args.scenario.read_text(encoding="utf-8"))
    sc = es.Scenario.load(args.scenario, args.variation)
    for p in write(sc, rows(sc, es.PerformanceModel(sc.aircraftType), raw)):
        print("wrote", p.relative_to(es.PROJECT.parent.parent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
