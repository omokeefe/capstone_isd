package AircraftStates {
    doc /* The aircraft's state machine (D-035, 2026-10-28; four concepts separated and the
     * stay path added 2026-12-10, D-053). Its states are defined by what the aircraft is
     * flying, because that is what an aircraft can observe: it does not know it is in
     * conflict; ATC's conflict probe does (JO 7110.65BB 13-1-1). "In conflict" is ATC's view
     * of an encounter between two aircraft and lives in the ResolveConflict activity and the
     * "Case C Conflict Resolve" sequence, not here.
     *
     * Four concepts, kept apart (D-053). They agree on a flight nobody amends; a conflict
     * resolution pulls them apart:
     *  1. Original flight plan (FlightOperations::FlightPlan): the route and level filed
     *     before departure. ATC amendments do not change it. In the experiment, AC2's FL380.
     *  2. Current ATC clearance (AirspaceManagement::Clearance; the events AmendedClearance
     *     and ResumeClearance below): the last clearance ATC issued. Issuing one does not
     *     by itself change what the aircraft flies.
     *  3. Accepted operational intent (OperationalIntent, below): what the crew has read
     *     back, accepted and set in the FMS and autoflight. A clearance becomes intent only
     *     when the crew accepts it; an "unable" (HLR-CRW-02) leaves the intent, and this
     *     machine's state, unchanged. Intent can also change with no new clearance: the
     *     crew keeps an amended level for the rest of the flight (AmendmentKept, D-041).
     *  4. Actual aircraft trajectory (AircraftSystems::AircraftState over time, reported by
     *     ADS-B and radar on atcSurveillance; FlightOperations::Trajectory for the 4D path):
     *     what the aircraft does. It lags the intent during a level change and is the only
     *     one of the four that ATC observes directly.
     *
     * What a state is: how the accepted operational intent (3) stands against the original
     * flight plan (1). A transition fires when the crew accepts a clearance (2), when the
     * crew keeps an amendment, or when the actual trajectory (4) reaches the plan
     * (PlannedTrajectoryRejoined).
     *
     * Owner of the states: the aircraft (AircraftSystems::Aircraft exhibits this machine),
     * the controlled object whose cleared path the FMS and autoflight hold (HLR-ACF-02).
     * Agent of the transitions: the flight deck crew, who reads back, accepts, enters and
     * flies each clearance, says "unable" (HLR-CRW-02) or requests another (HLR-CRW-03).
     * Separation is ATC's responsibility under IFR (JO 7110.65BB 2-1-1). Each machine runs
     * per aircraft; two aircraft in one encounter each run their own, and an aircraft
     * slowed in trail passes through onAmendedClearance without being in conflict.
     *
     * Two ways out of an amendment once separation is confirmed. Cleared back: a resume
     * clearance, then returningToPlannedTrajectory, then onPlannedTrajectory (cases A and
     * B, whose descent is to a worse level; any aircraft with stay_at_new_level: never).
     * Kept: the aircraft stays on the amended clearance, which becomes its intent for the
     * rest of the flight (keepingAmendedClearance; cases C and D, whose climb is to a
     * better level, D-041, D-048).
     *
     * Where the experiment's cost accrues: in onAmendedClearance and
     * returningToPlannedTrajectory, over the change and the 15-minute hold (D-041).
     * NasAnalysis::ConflictResolutionScoring scores fuel and time there against staying
     * onPlannedTrajectory. In keepingAmendedClearance the difference from the original plan
     * after the hold is reported, not counted (D-041 item 4).
     *
     * Start and end on the ground (owner, 2026-10-28), tied to the Depart and Arrive
     * activities in nas_activity_diagram-nominal_ops.sysml. Fleet states such as "out of
     * service" belong to an aircraft-lifecycle machine, not this one. */

    private import NationalAirspaceSystem::AirspaceManagement::Clearance;
    private import NationalAirspaceSystem::FlightOperations::FlightPlan;

    // ---- The accepted operational intent (concept 3; D-053).
    item def OperationalIntent {
        doc /* What the crew has accepted and set in the FMS and autoflight: the original
         * flight plan as amended by every clearance the crew has accepted, and by any
         * amendment the crew has kept. Not the clearance (ATC's side) and not the trajectory
         * (what the aircraft does). The FMS's active flight plan carries it [SME]. */
        ref part originalPlan : FlightPlan;                  // concept 1, unchanged by amendments
        ref item acceptedClearances : Clearance[*] ordered;  // concept 2, the ones the crew accepted
    }

    // ---- Events. Clearances come from ATC by voice or datalink (atcToCrew). "accept" on a
    // clearance means the crew has read it back and accepted it; an "unable" is not an
    // event of this machine. The others are the aircraft's own milestones.
    item def AmendedClearance :> Clearance {
        doc /* A clearance that takes the aircraft off its original flight plan: a level
         * change, vector or speed change, including a conflict-resolution instruction. */
    }
    item def ResumeClearance :> Clearance {
        doc /* A clearance to return to the original flight plan: "resume own navigation",
         * "climb back to FL380", "resume normal speed". */
    }
    attribute def Airborne { doc /* Wheels off at departure. */ }
    attribute def PlannedTrajectoryRejoined { doc /* The actual trajectory is back on the filed route, level and speed. */ }
    attribute def AmendmentKept {
        doc /* Separation is confirmed and no clearance back is issued: the crew keeps the
         * amended clearance as its intent for the rest of the flight, because the aircraft
         * burns less fuel per nautical mile there (D-041: "a crew cleared to a more
         * efficient level asks to stay"). It changes the intent, not the clearance; the
         * experiment counts no instruction for it (D-048: cases C and D, 1+0 calls). */
    }
    attribute def OnBlocks { doc /* Arrived at the gate (block-in). */ }

    state def AircraftClearanceStates {
        entry; then onGroundBeforeDeparture;

        state onGroundBeforeDeparture {
            doc /* From flight planning to takeoff: the PlanFlight, PrepareForDeparture and Depart
             * activities. */
        }
        state onPlannedTrajectory {
            doc /* The accepted intent is the original flight plan: the filed route, level and
             * speed (as cleared at departure). The crew monitors traffic and aircraft state
             * (the FlyEnroute activity). */
        }
        state onAmendedClearance {
            doc /* The crew has accepted a clearance that departs from the original plan, and
             * ATC has not yet settled whether the aircraft returns or keeps it. Cost accrues
             * here. */
        }
        state returningToPlannedTrajectory {
            doc /* The crew has accepted a clearance back to the original plan; the actual
             * trajectory is not yet on it (climbing or descending back, rejoining the
             * route, accelerating). Cost still accrues. */
        }
        state keepingAmendedClearance {
            doc /* The amended clearance is the accepted intent for the rest of the flight;
             * the original flight plan is unchanged and no clearance back is expected
             * (D-041, D-048). Cost after the hold is reported, not counted. */
        }
        state onGroundAfterArrival {
            doc /* From landing to block-in: the end of the Arrive activity. */
        }

        transition departs
            first onGroundBeforeDeparture
            accept Airborne
            then onPlannedTrajectory;
        transition amended
            first onPlannedTrajectory
            accept AmendedClearance
            then onAmendedClearance;
        // Separation confirmed, two ways out (D-053).
        transition resumes
            first onAmendedClearance
            accept ResumeClearance
            then returningToPlannedTrajectory;
        transition keeps
            first onAmendedClearance
            accept AmendmentKept
            then keepingAmendedClearance;
        transition rejoins
            first returningToPlannedTrajectory
            accept PlannedTrajectoryRejoined
            then onPlannedTrajectory;
        transition amendedAgain
            first returningToPlannedTrajectory
            accept AmendedClearance
            then onAmendedClearance;
        // A kept amendment can still be amended or ended later (a new conflict, a step
        // climb or descent, an arrival restriction).
        transition amendedAfterKeeping
            first keepingAmendedClearance
            accept AmendedClearance
            then onAmendedClearance;
        transition resumesAfterKeeping
            first keepingAmendedClearance
            accept ResumeClearance
            then returningToPlannedTrajectory;
        transition arrivesOnPlan
            first onPlannedTrajectory
            accept OnBlocks
            then onGroundAfterArrival;
        // Arrival vectors are common, so an aircraft can land while still on an amended
        // clearance.
        transition arrivesOnAmended
            first onAmendedClearance
            accept OnBlocks
            then onGroundAfterArrival;
        transition arrivesOnKeptAmendment
            first keepingAmendedClearance
            accept OnBlocks
            then onGroundAfterArrival;
    }
}
