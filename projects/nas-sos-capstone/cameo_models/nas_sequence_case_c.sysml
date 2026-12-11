package CaseCConflictResolve {
    doc /* DRAFT (Claude, 2026-10-28; updated 2026-11-05 to the fifth run, D-037; AC2 keeps
     * FL400 since 2026-12-10, D-053; owner to review). The "Case C Conflict Resolve" sequence (D-035): the exchanges that carry out
     * the included use case ResolveEnRouteConflict (nas_use_cases.sysml) in the experiment's
     * case C, where ATC decision support scores the options with the aircraft performance
     * the airline shares (D-019, D-038), and the steps of the ResolveConflict activity.
     *
     * Scenario: the fifth run on the confirmed numbers (D-037;
     * knowledge/models/experiment-options-and-scoring.md section 8). Case C (and D) chooses
     * O4: AC2, the light aircraft of the crossing pair, climbs 2,000 ft (FL380 to FL400).
     * Once separation is confirmed AC2 stays at FL400: it burns less fuel per nautical mile
     * there, so no clearance back is issued (D-041, D-048; scenario_base.yaml
     * stay_at_new_level: if_better). One instruction, no follow-up: the 1 in
     * results/experiment_results.sysml (caseCInstructions). No other aircraft is moved, so
     * the in-trail aircraft (AC3, AC4) have no lifeline. Numbers are not shown.
     *
     * Start and end in the aircraft's state machine (nas_state_aircraft.sysml): AC2 starts
     * onPlannedTrajectory. The FMS entry of the climb clearance moves it to
     * onAmendedClearance. The closing surveillance message ("separation confirmed") ends the
     * exchange with no clearance back: the AmendmentKept event, which moves AC2 to
     * keepingAmendedClearance. Its original flight plan stays FL380; its current clearance
     * and accepted intent are FL400 (the four concepts, D-053).
     *
     * Either ending can occur. An aircraft moved to a level that is worse for it, or any
     * aircraft with stay_at_new_level: never, is cleared back once separation is confirmed.
     * That ending adds four messages after 'separation confirmed', on the same connections:
     * 'resume clearance' (ResumeClearance, atc to the crew, atcToCrew), 'resume read-back'
     * (crew to atc, atcToCrew), 'resume entry' (crew to the aircraft, crewFms; to
     * returningToPlannedTrajectory) and 'plan rejoined' (aircraft to atc, atcSurveillance;
     * PlannedTrajectoryRejoined, back to onPlannedTrajectory). It costs a second instruction
     * (1+1). Cases A and B end that way: their O10 descent is to a worse level. Case C
     * would too under stay_at_new_level: never (the setting before D-048). This diagram
     * draws case C's ending only: Syside draws no alternative fragments.
     *
     * Other cases. A message whose name carries a case tag differs by case: the
     * performance share exists only in C and D (case B decides with one nominal performance
     * per type, case A with the rule); options are scored in B, C and D (case A applies the
     * rule). The aircraft moved also differs: cases A and B descend AC2 4,000 ft (O10); no
     * case may take AC1 through FL360, where AC3 is 2 NM behind it (D-047). The shape of the
     * exchange (clearance, read-back, entry, notice) is the same in every case; the
     * lifeline and the level change, and so does the ending (kept in C and D, cleared back
     * in A and B, above). If the crew answers "unable" in the read-back, ATC chooses again
     * (ResolveConflict, crewResponse); the experiment's chosen options are all flyable, so
     * no case draws it.
     *
     * Abstraction: the lifeline atc is ATC's sector team (JO 7110.65BB 2-10 makes the team
     * responsible), drawn since 2026-11-24 as atc.sectorTeam on the airspace IBD (D-052). Its
     * decision support has a lifeline of its own, so atc here is ATC without it.
     *
     * Rule (lessons-learned 2026-10-28): every lifeline is a part from the context diagram
     * or an IBD, and every message rides an existing connection or interface. Each message
     * names its connection in a comment; GAP marks one with none.
     *
     * GAPS this draft shows (for the model map and open-questions.md):
     *  G1  Closed 2026-11-05 (D-040): the alert and the scored options ride
     *      advisoriesToController (atc.decisionSupport.advisoriesOut to
     *      atc.sectorTeam.controllerPosition since D-052, nas_ibd_airspace_management.sysml).
     *  G2  Closed 2026-11-05 (D-040): the share arrives at atc.performanceShareIn
     *      (nas_context_diagram.sysml, airlinePerformanceShare) and rides
     *      shareToDecisionSupport on to atc.decisionSupport, which uses it.
     *  G3  Withdrawn 2026-10-28 (owner): the controller is a stated abstraction, above.
     *      Closed 2026-11-24 (D-052): the sector team is now a part, atc.sectorTeam.
     *  G4  Three item defs are new in this file (ClearanceReadback, FmsEntry,
     *      TrajectoryChangeNotice): the exchanges existed only as activity steps. The fourth,
     *      ConflictAlert, moved to the definitions with the advisory port (D-040).
     *  Not gaps: atcToCrew carries clearances and read-backs; aocToCrew the crew's notice to
     *  the dispatcher (HLR-CRW-04); crewFms (nas_ibd_aircraft.sysml) the FMS entry;
     *  atcSurveillance the aircraft's state (ADS-B, radar). */

    private import NationalAirspaceSystem::*;
    private import AircraftStates::AmendedClearance;

    // ---- Exchanges that had no item def (G4). Draft.
    item def ClearanceReadback {
        doc /* The crew's read-back of a clearance, or "unable" (JO 7110.65BB 2-4-3; HLR-CRW-02). */
    }
    item def FmsEntry {
        doc /* The new level, speed or route set by the crew on the MCP or in the FMS. */
    }
    item def TrajectoryChangeNotice {
        doc /* The crew tells the dispatcher the trajectory has changed (HLR-CRW-04). */
    }

    occurrence def CaseCConflictResolveSequence {
        doc /* Who supplies the data (aoc), who decides (atc with its decision support), who
         * flies (AC2's crew and AC2). A name with a case tag differs by case. */

        part aoc : FlightOperations::AirlineOperationsCenter;
        part atcDecisionSupport : AirspaceManagement::AtcDecisionSupport;   // atc.decisionSupport on the airspace IBD
        part atc : AirspaceManagement::AirTrafficControlSystem;
        part ac2Crew : FlightCrew::FlightDeckCrew;
        part ac2 : AircraftSystems::Aircraft;

        // Monitoring: AC2 onPlannedTrajectory.
        message 'performance share (C, D)' of FlightOperations::AirlinePerformanceShare
            from aoc to atcDecisionSupport;                                                          // airlinePerformanceShare (IMPROVED, D-019), then shareToDecisionSupport
        message surveillance of AircraftSystems::AircraftState from ac2 to atc;                     // atcSurveillance

        // Detection and decision (ResolveConflict: assess, generate options, score).
        message 'conflict alert' of AirspaceManagement::ConflictAlert from atcDecisionSupport to atc; // advisoriesToController
        message 'scored options (B, C, D; A applies the rule)' of NasAnalysis::ResolutionOption
            from atcDecisionSupport to atc;                                                          // advisoriesToController

        // Resolution: AC2 climbs 2,000 ft (O4).
        message 'climb clearance (C, D: +2,000 ft)' of AmendedClearance from atc to ac2Crew;         // atcToCrew
        message 'climb read-back' of ClearanceReadback from ac2Crew to atc;                         // atcToCrew
        message 'climb entry' of FmsEntry from ac2Crew to ac2;                                      // crewFms -> onAmendedClearance
        message 'change notice' of TrajectoryChangeNotice from ac2Crew to aoc;                      // aocToCrew

        // Separation confirmed; AC2 keeps FL400 (D-041, D-048), so no clearance back is issued:
        // AmendmentKept -> keepingAmendedClearance. The cleared-back ending is in the doc above.
        message 'separation confirmed' of AircraftSystems::AircraftState from ac2 to atc;           // atcSurveillance

        // Order. Without it Syside draws the messages (and so the lifelines) in its own order.
        first 'performance share (C, D)' then surveillance;
        first surveillance then 'conflict alert';
        first 'conflict alert' then 'scored options (B, C, D; A applies the rule)';
        first 'scored options (B, C, D; A applies the rule)' then 'climb clearance (C, D: +2,000 ft)';
        first 'climb clearance (C, D: +2,000 ft)' then 'climb read-back';
        first 'climb read-back' then 'climb entry';
        first 'climb entry' then 'change notice';
        first 'change notice' then 'separation confirmed';
    }
}
