# NAS System-of-Systems Capstone — To-Do List (plan of record)

**Restructured 2026-10-10 under D-016** (`decisions/decisions-log.md`). This file is still the single source of truth for task state. What changed: the 16 fixed-order sections of the August plan are replaced by four parallel tracks and nine weekly turns built around the graded course dates; diagrams and experiment tables carry a **state** (0 to 4) instead of a single checkbox; sections tailored out of the plan are kept at the bottom under "Future work" (collapsible blocks hold the moved checklists verbatim). The August section numbers (§1 to §16) are kept in parentheses so older journal entries and `\plantodo` notes still resolve. Every tailoring row is the owner's to change (D-016).

**Artifact states** (D-016): 0 not started · 1 drafted (renders or reads clean) · 2 hand-reviewed (transcription in `handwritten/`, directions applied) · 3 evidence-graded (every link or number has a source, an `[SME]` mark or a stated assumption) · 4 in the report (owner-written body text refers to it).

**Graded dates** (`prework/course-info-canvas.md`, all 11:59 pm ET): Interim Report #2 **Sun 2026-10-25**; peer presentation slot Nov 17 to 19, upload by **Fri 2026-11-20**; Project Review #3 **Sun 2026-11-22**; Final Report #4 and synopsis **Sun 2026-12-13** (optional draft to the adviser about Dec 6). Owner budget: 10 to 20 hours a week, about 12 per turn.

## Turns (each ends on a Sunday)

| Turn | Dates | Model (Track A) | Experiment (Track B) | Report and course (Track C) | Exit test |
|---|---|---|---|---|---|
| 1 | Oct 10 to 18 | ✅ D-016 to D-019 logged. ✅ `architectureState` on requirements, five tagged `improved`. ✅ Swimlane test and Syside Python licence test. ✅ Owner hand-reviewed the requirements; 27 + 53 cut to 12 + 28 (D-020), then to 13 + 23 in a second review 2026-10-11 (D-021). ✅ Owner reads section 7 of `requirements-and-traceability.md` (third hand review 2026-10-20, D-031). | ✅ Central claim and scenario numbers proposed (D-016; `experiment-scenario-numbers.md`). ✅ OpenAP installed; smoke and envelope scripts run; first scoring run. ☐ Owner confirms the Decide items and re-runs. | ✅ Housekeeping. ✅ `\irtwo` call-outs in place. ✅ Owner drafts Assumptions and Methodology (5 h). | Four decisions logged ✅; OpenAP returns B39M numbers ✅; both figures render ✅; stakeholder requirements reviewed ✅ (third review 2026-10-20). |
| 2 | Oct 19 to 25 | ☐ Interface defs for the FMS → AOC and ATC → crew exchanges (AOC → ATC done, D-019). ☐ Caption re-wording. | ☐ Both hand checks (`experiment-definition.md` §9). ☐ Preliminary number and baseline row in Section 4. | ✅ **Interim Report #2** to the adviser; Progress Update #2. ✅ Ask which Review #3 option (owner, 2026-11-05). | Report sent. |
| 3 | Oct 26 to Nov 1 | ✅ Test `SequenceView`; draft the conflict-resolution sequence (2026-10-28, D-035). ✅ `atc` umbrella decided (2026-11-05, D-038: one box). | ✅ `experiment_scoring.py` passes its tests at `nominalMass` and the first variation (2026-10-29). | ☐ Apply adviser comments. | Tests pass; sequence renders. |
| 4 | Nov 2 to 8 | ☐ Hand-review the sequence diagram. ☐ Owner names a verification case and measure for the nine thread system requirements and reviews the 28 next-tier requirements Claude drafted 2026-10-11 (D-022) *(first review done 2026-10-20, D-031; second 2026-11-05, D-040: edits settled, SLR-CLR-13 split into three HLRs, 31 HLRs; verification statements drafted for the five improved HLRs, for the owner to review)*. ☐ Verification cases filled with measured values. | ✅ Run A to D at `actualMass` on the confirmed scenario; fill tables (early, 2026-10-29, D-037). ✅ **Fallback decision** (D-017; closed 2026-11-05, D-038). | ☐ Tables into Section 4. | Tables have confirmed numbers. |
| 5 | Nov 9 to 15 | ☐ Grade the airspace IBD and the thread links. ☐ `tools/check_model.py` passes. | ☐ Similar-weights variation written up. | ☐ Presentation from the diagrams and tables (course template). | Slides complete. |
| 6 | Nov 16 to 22 | Corrections only. | ☐ What the result shows and does not. | ☐ **Presentation** and **Review #3**. | Both submitted. |
| 7 | Nov 23 to 29 | ☐ Final diagram review. **Model freeze Nov 29.** | Closed. | ☐ Results and Discussion in full; architecture evaluation; SE-approach table. | No body diagram below state 3. |
| 8 | Nov 30 to Dec 6 | ☐ Final renders. | Closed. | ☐ Recommendations, Impact, Conclusions, Executive Summary, GenAI citation. ☐ Draft to the adviser. | Whole draft sent. |
| 9 | Dec 7 to 13 | None. | None. | ☐ Adviser comments, synopsis, **Final Report #4**. | Submitted. |

"If time" items (not in any exit test): a second run at a low cost index (CI 0 or 6, D-038); the Pareto-front yes/no column; the two-type variation (B777 and 737, D-014); the at-or-below-FL350 variation; typing connections beyond the three on the thread.

## Track A — Model (§10, §13)

**One traced thread carries the project:** airline cost objective → SN-AIR-05 → SLR-INF-02 and the goal SLR-CLR-13 (D-020) → `AirlinePerformanceShare` interface (D-019) → conflict-resolution sequence → verification cases (`nas_verification.sysml`) → outcome table. Everything off the thread is appendix or future work.

| Artifact | File or view | State now | Target by Oct 25 | Nov 22 | Dec 13 |
|---|---|---|---|---|---|
| Context diagram | `cameo_models/nas_context_diagram.sysml`, view `systemContext` | 2 (D-009 to D-012; the reason behind each link not yet written) | 4 | 4 | 4 |
| Definitions tree | `cameo_models/nas_sysml_package_definitions.sysml` | 2 | 2 | 3 | 4 |
| Aircraft IBD, default view | `nas_ibd_aircraft.sysml`, view `aircraftIbd` | 2 (links not graded) | 3 | 4 | 4 |
| Aircraft IBD, detail view | same file, view `aircraftIbdDetail` | 2 | 2 | 2 | appendix only |
| Airspace management IBD | `nas_ibd_airspace_management.sysml` | 1 (`atc` one box, D-038; its decision support and two connections drawn 2026-11-05, D-040; in the appendix since D-039) | 1 | 3 | 4 |
| NAS BDD (composition only) | `nas_block_diagrams.sysml`, view `nasBdd` | 2 (2026-10-19, D-029; not hand-reviewed) | 2 | 3 | 4 |
| Flight operations, airport operations and flight crew IBDs | `nas_block_diagrams.sysml`, views `flightOperationsIbd`, `airportOperationsIbd`, `flightCrewIbd` | 1 (Claude draft 2026-10-19 with evidence tags; owner review open) | 1 | 2 | 3 |
| Nominal operations activity diagram | `nas_activity_diagram-nominal_ops.sysml`, views `nominalOpsActivity` + one per phase | 2 (all phases decomposed from the owner's notes 2026-10-18, [SME], no sources cited yet; swimlanes answered in `sysml-diagram-rendering.md` §9, not built) | 1 | 2 | 4 |
| Sequence diagram, case C conflict resolution | new file | 1 (2026-12-10, D-053: ends with AC2 keeping FL400, the cleared-back ending kept in the doc. Updated 2026-11-05 to the fifth run, G1 and G2 closed, D-039/D-040; owner hand review open. First draft 2026-10-28, `nas_sequence_case_c.sysml`, view `caseCConflictResolve`; renders; gaps G1 to G4 in `open-questions.md`; named "Case C Conflict Resolve", zooms in on the included use case, names the crew; D-035) | 1 | 3 | 4 |
| Use case "Operate Scheduled Flight" including "Resolve En-Route Conflict" | `nas_use_cases.sysml`; picture `report/figures/use-case-operate-scheduled-flight.drawio` (.png exported) | 1 (2026-10-28; Syside has no use case view, so the picture is a hand-drawn draw.io figure kept in step with the file) | — | 2 | 4 |
| Aircraft state machine, keyed to the clearance flown | new file | `nas_state_aircraft.sysml`, view `aircraftClearanceStates` | 1 (2026-10-28; renders; 2026-12-10, D-053: original plan, current clearance, accepted intent and actual trajectory separated, `keepingAmendedClearance` added; owner review open) | — | 2 | 4 |
| Model map: content by requirements, use cases, behavior, structure, parametrics, tests | owner's mapping table 2026-10-28; drawn over the current packages | 1 (table) | — | 2 | 3 |
| Typed interfaces on the thread | `AirlinePerformanceShare` (D-019) done; FMS → AOC and ATC → crew | 1 of 3 | 3 of 3 | 3 | 4 |
| Analysis package | `nas_analysis.sysml` (D-017); view `analysisParametrics` (2026-10-28, D-035; definitions only, no bindings) | 1 | 1 | 3 | 4 |
| Verification cases | `nas_verification.sysml` (D-018) | 1 (no measured values yet; verification statements for the five improved HLRs drafted 2026-11-05, D-040, owner to review) | 1 | 3 | 4 |
| Requirements model | `requirements_*.sysml` | 2 (stakeholder and system sets hand-reviewed three times, HLRs twice; 2026-10-20, D-031; 2026-11-05, D-040: 31 HLRs) | 2 (stakeholder set reviewed) | 3 (thread set reviewed, next tier written) | 4 |
| Trace thread | the chain above, read end to end in one appendix table | 1 | 1 | 3 | 4 |

Kept items from the August §10 list, with their state above:

- [x] Create package/model organization. *(2026-09-19; D-002 domains, `Common` package.)*
- [x] Create stakeholder model. *(stakeholder requirements by group, 2026-10-10 draft.)*
- [x] Create system BDDs. *(2026-09-19; reconciled to D-007 on 2026-09-22, D-008.)*
- [ ] Create NAS context diagram. *(state 2; box closes at state 4.)*
- [ ] Create operational IBDs. *(aircraft state 2, airspace state 1; flight operations, airport operations and flight crew state 1 as of 2026-10-19, D-029. Every modeled domain now has an IBD; box closes when all are reviewed.)*
- [ ] Information-object and item-flow model → the three typed interfaces on the thread (D-019). *(1 of 3.)*
- [ ] Create nominal-flight activity diagram. *(2026-12-10, D-053: `ResolveConflict` gains the crew's "unable" branch and the cleared-back or kept choice. State 2: every phase decomposed 2026-10-18, one view per phase; open: swimlanes = lanes-as-boxes general view plus an allocation matrix, §9 of the rendering note. 2026-10-19: `atcResolveConflict` decomposed as `ResolveConflict`, view `resolveConflictActivity` in Section 3.4, AI draft for the owner's review (D-030).)*
- [ ] Justification pass over every IBD: each kept part tied to an interface the experiment uses (owner's rule, 2026-10-19 print); aircraft trim and the ADS-B path first. *(open-questions.md, "What justifies each kept element?")*
- [ ] Create the conflict-resolution sequence diagram. *(state 1: draft 2026-10-28, `nas_sequence_case_c.sysml`; owner review open; box closes at state 2.)*
- [x] Test whether Syside renders a use case, a state machine and a sequence before drawing them (D-035). *(Use case tested 2026-10-28: compartment boxes only. State machine 2026-10-28: renders as a state diagram with `expose ...::**`. Sequence 2026-10-28: renders; needs explicit message order. All in `sysml-diagram-rendering.md` §9.)*
- [x] Create the "Operate Scheduled Flight" use case, including "Resolve En-Route Conflict" (D-035). *(2026-10-28: `nas_use_cases.sysml`, draw.io picture; owner review open.)*
- [x] Create the aircraft state machine keyed to the clearance flown, from on the ground before departure to on the ground after arrival (D-035). *(2026-10-28: `nas_state_aircraft.sysml`, view `aircraftClearanceStates`, exhibited by `Aircraft`; owner review open.)*
- [ ] Map the model's content to the six content areas and list the gaps (D-035; owner's table of 2026-10-28).
- [ ] Create requirements model. *(AI draft 2026-10-10 of 27 + 53, cut to 13 + 23 by the owner's hand reviews of 2026-10-10 and 2026-10-11 (D-020, D-021); open points in the `#TODO` block in `knowledge/models/requirements-and-traceability.md`; "The NAS shall" stays the subject at the SoS tier, owner 2026-10-10. Third review 2026-10-20 (D-031): struck requirements restored as out of study, cut made at the HLR tier; 30 + 42 + 29 HLRs; review workbook `cameo_models/print/requirements-review.xlsx`.)*
- [ ] Trace the one thread end to end: objective row → stakeholder requirement → system requirement → interface → sequence step → verification case → outcome-table cell. *(Replaces the five separate trace lines of the August plan.)* *(Drafted 2026-11-10, D-045: Appendix A.4 `tab:thread-trace`, generated, with a verdict per case; the interface and sequence step are walked in prose in Section 3.6, since the model has no requirement-to-message link. Owner to review the verdict rules.)*
- [ ] `tools/check_model.py`: every `improved` requirement has a `verify`; every thread requirement has a `satisfy`; every thread interface has two typed ports (turn 5, Syside Python API; licence confirmed 2026-10-10).
- [ ] Make the three things the project adds to prior work visible in the model: one decision scored at four stakeholder levels, the decision mapped to its authority and its information owner, and the scoring model's fidelity swapped under a fixed architecture. *(Owner's note on the 2026-10-13 print of the report, page 5: "This needs to be clear in my models." Not started.)*
- [ ] Model freeze 2026-11-29; corrections only after.

## Track B — Experiment (§11, §12, §13)

Design files: `knowledge/models/experiment-definition.md`, `experiment-options-and-scoring.md`, `experiment-scenario-numbers.md`; code: `simulation/experiment_scoring.py`, `scenario_base.yaml`, `b739_envelope.py`, `openap_smoke.py`; runner: `tools/run_experiment.py`.

- [x] Select a tractable representative scenario. *(Crossing conflict, four aircraft, one sector; D-013 to D-015.)*
- [x] Define participating systems and stakeholders, decision variables (the nine options), constraints (separation, blocked levels, climb rule, thrust limit). *(`experiment-options-and-scoring.md` §2.)*
- [x] Define stakeholder objective functions, one statement per level, no weighted sum. *(§4; D-013 item 2.)*
- [x] Define the baseline (case A) and the experiment matrix (cases A to D × base scenario and the similar-weights variation).
- [x] Choose the truth model. *(OpenAP, D-017, 2026-10-10.)*
- [x] Develop the minimum viable simulation. *(`experiment_scoring.py`, first run 2026-10-10; 14 tests pass.)*
- [x] Central claim: the owner's sentence. *(Proposed wording in D-016 / the 2026-10-10 plan; log it when confirmed.)*
- [x] Confirm every Decide item in `experiment-scenario-numbers.md` (city pairs, masses, cost indexes, schedule deltas, hold length, vector miles, tie-breaker, prices). *(2026-10-29, D-037.)*
- [x] Do the two checks before trusting any number (`experiment-definition.md` §9): effect size by hand; the information check by hand on three or four context-diagram decisions. *(2026-11-08, owner: effect size done, by the runs and the O4 hand check of 2026-11-07; OpenAP's accuracy goes to the "sufficiently accurate" discussion, D-038. The information check is done for the studied decision by the traced chain: the objectives, requirements and interfaces from the literature show that the information the decision needs does not reach ATC.)*
- [ ] *If time:* the information check on a second decision, fuel load first (owner, 2026-11-08): who decides it, which performance model each party uses (the airline's planning model or the FMS), and what follows when they disagree. Bears on the FMS → AOC interface def (Turn 2). *(Owner [SME], 2026-11-08, D-042: airline planning software uses historical data, not ship-specific models; FMS downlinks cost per character and airlines don't tend to use them for this; how the final weight and balance gets back to the AOC is not known.)*
- [x] Establish the baseline scenario as confirmed and re-run cases A to D at `actualMass`. *(Fifth run 2026-10-29: A O10, B O8, C and D O4; `experiment-options-and-scoring.md` §8. Sixth run 2026-11-10, D-047: O8 closed, B O10.)*
- [x] Run the similar-weights variation (the not-rigged check). *(Re-run on the confirmed numbers 2026-10-29: B O8, C and D O3; since 2026-11-10 (D-047) B O10, same numbers. Write-up is turn 5.)*
- [x] Optional "stay at a better level" rule, judged over the hold (D-041, 2026-11-07). *(`--stay-if-better`; Table 9 level check; C and D calls 1+1 to 1+0, fuel unchanged; benefit after the hold reported, about 39 kg for this scenario's AC2.)*
- [ ] Owner rewrites the two D-041 AI drafts in the report (the simplification on fuel flow and altitude in Section 5; the "staying at the new level" paragraph after Table 8) and decides whether Table 8 uses `never` or `if_better`.
- [ ] Quantify externalities: who pays, read across the rows (largest cost to any one aircraft; AC3 and airline X carry O9's second instruction).
- [ ] Compare the local and system-level readings of the table (the sub-system against system discussion).
- [ ] Write what the result shows and does not show, including the limits in `experiment-definition.md` §10 and the OpenAP polar limitation.
- [x] Fallback decision by 2026-11-08: keep OpenAP or switch to a `mori2022massCruise` lookup (D-017). *(2026-11-05, D-038: OpenAP kept as an example of a scoring model; no further analysis of OpenAP.)*
- [ ] Owner writes a discussion of what makes a scoring system "sufficiently accurate" for the decision (D-038; the assumption is already named in Section 2's paragraph on the controllers' information).
- [ ] *If time:* a second run with every cost index at the low end of the typical range (CI 0 or 6; owner [SME]: airlines typically use 6 to 30) and a discussion of the relative changes (D-038). The owner's handwritten notes on the CI formulation and relative cost feed this.
- [ ] Fill the verification cases' measured values from `cameo_models/results/experiment_results.sysml`.

## Track C — Report and course (§1 report fixes, §16)

Interim Report #2 checklist: `report/README.md`. Red `\irtwo` notes in the compiled PDF mark every required part.

- [ ] **Interim Report #2 (Oct 25):** Introduction updated; Assumptions and Methodology; Results and Discussion (preliminary); References; GenAI disclosure; review meeting; Word copy to the adviser; Progress Update #2 in Canvas; ask which Review #3 option.
- [ ] **Peer presentation** (upload by Nov 20; slot Thu Nov 19, 10 AM, registered by the owner; deck `report/presentations/503 Project Presentation - O'Keefe (210055806) - NAS SoI.pptx`).
- [ ] **Project Review #3** (Nov 22): option per the adviser. *(Option question resolved by the owner, 2026-11-05.)*
- [ ] **Final Report #4 and synopsis** (Dec 13): adviser first, then Canvas.
- [ ] Report fixes carried from §1: the literature-review annotation-coverage claim (check the real count in `evidence/source-register.md`); spot-check citations sourced to skimmed-only references (`castro2013aoccMasThesis`, `great2020d21tboConcept`, `great2021d22operationalArch`, `hu2024disruptionOptReview`); replace or caveat the 1998-dollar `clarke1998irregular` figures.
- [ ] Section 2 Assumptions and Methodology (section numbers as printed in the report since D-026): working assumptions (including the security assumption, D-019, and the experiment's limits); systems-engineering-approach table and tailoring paragraph (D-016), with the process names checked against ISO/IEC/IEEE 15288 (2026-11-10, D-046: the owner's list of the fourteen technical processes, with clause numbers, in Table 3); the proposed interface (owner reviewed 2026-10-13; where it goes is open). Second hand review applied 2026-10-13 (D-027): the owner expands the opening paragraph; the decomposition paragraph (§6) and the MBSE-methodology call-out are dropped ("WNI", "Done").
- [ ] Section 3 Experiment (new, D-026): scenario and why one; cases and options; scoring; aircraft model and its simplifications (worked example and the decider's equation removed 2026-10-13, D-027). Owner to read the OpenAP paper and Bartel and Young, or cite a source that has been read.
- [ ] Section 1 Introduction: the two claims (also in the Executive Summary); research-gap paragraph (what this project adds beyond Coppenbarger, ADS-C EPP, TASAR); current state (its own subsection, owner reviewed 2026-10-13); stakeholder selection, system identification and stakeholder objectives (reorganized 2026-10-13, D-027; five passages drafted by Claude, owner to rewrite); scope (throughput/capacity answered 2026-10-13; the reason for the four stakeholders and for security, resilience and compliance is still Claude's); deliverables table (proposed by Claude, owner to confirm); timing subsection shows the turns, and the one empty status in the old-plan table is filled.
- [ ] Owner writes the crew-versus-aircraft distinction for the behavior views: the state machine belongs to the aircraft (keyed to the clearance it flies), the crew causes the transitions, separation is ATC's (D-035). Section and wording are the owner's.
- [ ] Section 4 Results and Discussion: operational concept (owner reviewed 2026-10-13) and trace back to the model (drafted by Claude 2026-10-11, owner to rewrite; now the close of Experiment Results); architecture, detailed and abstracted (the three improved requirements as the measured gap); the one worked conflict (§9); the experiment results and discussion; emissions and who pays.
- [ ] Section 5 Impact; Section 6 Conclusions and Recommendations (limitations from `lessons-learned.md` and the Future work section below); Executive Summary last.
- [ ] Throughline pass so the report carries the deck's chain and D-042's central claim: stakeholders → objectives → systems → requirements → system models → use case and activities → gap found in the model → alternative means from the decomposition → chosen solution → verification at every level read back to the objectives. Breaks and open decisions: `journal/2026-11-08.md` 16:16. *(2026-11-10, D-045: Section 3.6 drafted (steps 7 and 8), Table 3 as the ten steps, claim 1 reworded, step-10 placeholders, small defects fixed. Left: owner rewrites the drafts; the order of Section 3; slide 5 note pasted into the deck.)*
- [ ] Appendices: full options table and four-level scoring; the thread trace table; the full stakeholder assessment and the objectives-to-requirements trace (A.2) and the full requirements decomposition (A.3), generated by `tools/export_report_tables.py` (2026-10-22, D-034); diagrams not in the body; source register; GenAI disclosure. *(No RACCI table: dropped 2026-10-22, D-034.)* *(2026-12-12: Appendix A.6 drafted: generated full scenario definition with evidence grades (`simulation/scenario_definition_table.py`), generated maneuver scoring matrix with P/S/I/N/cost/selected cells and instruction counts (`experiment_scoring.py`, `scoring_matrix_base_actualMass`), and reproduction steps. Left: owner reviews the grade assigned to each scenario value and the AI-drafted prose, writes the matrix interpretation `plantodo`; per-viewpoint cost statements and abstractions table still open; source register.)*
- [ ] GenAI-use citation and disclosure (course policy; owner drafts; check with the adviser).
- [ ] Course minimum requirements check: current-state metric = case A (D-018); improvement claim = cases C and D by simulation; value to the sponsor stated in operational terms with a caveated dollar figure (`report/sections/07_impact_financial_benefits.tex` scope flag).
- [ ] Owner re-words the five view captions in `cameo_models/nas_package_my_views.sysml` and the appendix lead-in; restates or strikes the eight candidate entries in `lessons-learned.md`.

## Track D — Evidence on demand (§2 to §4 replaced)

A source is read when a diagram link, an experiment number or a requirement needs it, and registered when it is used (`workflows/process-references.md`, `annotate-source.md`). The August literature milestone's metric, "10 to 20 papers categorized," is met: 84 ledger rows.

- [x] Register the three PDFs held since 2026-10-05 (two Sheth papers, SESAR Solutions Catalogue 2019). *(2026-10-10.)*
- [x] Register OpenAP, the INCOSE Guide to Writing Requirements and ISO/IEC/IEEE 15288 as web-only entries. *(2026-10-10; confirm the GtWR document number before citing.)*
- [ ] Kept from §4: the en-route ARTCC control and sector-to-sector handoff transitions (responsible actor, decision authority, required information, communications mechanism, trigger, resulting aircraft action) from JO 7110.65BB, for the sequence diagram and SN-CRW-08 (SLR-CLR-07 was struck in the 2026-10-10 hand review, D-020).
- [ ] Kept from §4: a citable crew ↔ FMS source (ARINC 702A, an FCOM, or FAA AC 120-71B), or state the owner's `[SME]` experience in the write-up.
- [ ] Fill the source register's four unchecked columns (lifecycle phase, architectural evidence, optimization evidence, SysML artifact) for sources cited on the thread only.
- [ ] Sources still needed for the experiment: a dated jet fuel price; a dated CORSIA credit price; a social cost of carbon with its year and discount rate; a passenger-choice study on emissions labels; the altitude dependence of non-CO2 effects; the Sheth response count (Section VI).
- [ ] Read OpenAP's validation section (`sun2020openap`) and note its stated accuracy before the final report.

## Verification checklist (§15 reduced; run in turn 7)

- [ ] Every diagram in the report body is at state 3 or above.
- [ ] Every thread requirement has a `measureOfPerformance` or an explicit "qualitative" mark; every `improved` requirement has a `verify` and a measured value.
- [ ] The thread reads end to end in one appendix table. *(Drafted 2026-11-10: Appendix A.4, D-045.)*
- [ ] Limitations in Section 7 are drawn from `lessons-learned.md`, the Future work section below, and the experiment's own limits.
- [x] `tools/run_experiment.py --fidelity actualMass` reproduces the report's tables and figures from one command. *(2026-12-12: runs clean with `--no-render --no-compile`; pinned environment `simulation/requirements.txt`; procedure and date-insensitive `git diff` check in `workflows/reproduce-experiment.md`, skill `reproduce-experiment`, Appendix A.6.3. Done 2026-12-12: fresh clone of `291ccb4`, new venv from `requirements.txt` (Python 3.14.2), 47 tests pass, A and B choose O10, C and D O4; `git diff -I <date>` empty and the clone's working tree clean.)*
- [ ] Owner writes a "Traceability and configuration control" section in the project plan (D-036). Outline: (1) the trace chain: stakeholder requirement → system requirement → HLR → verification case → experiment case → code (`simulation/nas_types.py`) → result; (2) source-of-truth rules: the `.sysml` text wins (D-006), the Python mirrors it and never adds to it (D-025), figures and the requirements workbook are generated from the model; (3) how each link is enforced and when: conformance test after any model change and as step one of every analysis-based verification procedure, `render_sysml_diagrams.py` for figures, `export_requirements_xlsx.py` for the requirements review; (4) limits: the conformance check matches names only, not units or meaning. *(Report side drafted 2026-12-10 as `idraft`: Section 3 "Linking the Model to the Analysis" with Table `tab:model-analysis-chain`, a methodology assumption, and a Section 8 limitation. Owner to restate.)*
- [ ] Fill `modelCommit` and `toolConformsToModel` on the verification usages for the final run, or have the pipeline write them into `results/experiment_results.sysml` (D-036).

## Done and closed

- [x] §1 Establish Research Framework: research questions, SOI definition (D-007), source register, milestone timeline, Interim Report #1 (submitted 2026-09-17; all content reviewed and finalized by the owner). The four report fixes it left open are in Track C.
- [x] §8 Objective / Cost / Value Ontology (`knowledge/models/stakeholder-objective-ontology.md`). The three proposed rows (airline data protection, passenger safety, Governance) are not added: the owner judged them not relevant in the 2026-10-10 hand review (D-020). Remaining: name the outcome-table columns as measures of effectiveness.

## Future work (tailored out under D-016; named in the report's limitations and future work)

Each block below holds what the August plan asked for, moved here verbatim so nothing is lost. None of it is scheduled.

<details>
<summary>§2 Literature Review — Airline Planning and Operations (six per-paper checklists, about 90 boxes)</summary>

Papers: Eltoukhy, Chan and Chung (airline schedule planning review); Deng and Santos (airline scheduling optimization review); Integrated Airline Scheduling; Airline Timetable Development and Fleet Assignment Incorporating Passenger Choice; Airline Crew Scheduling: Models, Algorithms, and Data Sets; aircraft maintenance routing literature. For each: read and annotate, identifying actors/stakeholders, systems/organizations, objectives, costs/penalties, decisions, decision authority, activities/processes, resources, information inputs and outputs, constraints, interfaces/handoffs, timescales of decisions, upstream dependencies, downstream consequences, optimization variables, objective functions / measures of effectiveness, evidence of conflicts between local and system-level objectives, and a map of findings to candidate SysML elements. Paper-specific items: sequential versus integrated optimization and the coupling among schedule, fleet, routing and crew decisions (Deng and Santos); which planning functions are traditionally decomposed and the consequences (Integrated Airline Scheduling); the passenger-choice model and the conflict between airline and passenger optimality (timetable paper); crew pairing versus rostering, regulatory and contractual constraints, interfaces with flight scheduling and aircraft routing (crew paper); maintenance requirements, aircraft states and the impact of routing on future flights (maintenance routing). The sources stay registered in `evidence/source-register.md`.

</details>

<details>
<summary>§3 Literature Review — Day-of-Operations and Turnaround (five sources, about 70 boxes)</summary>

Sources: Schultz, A Review of Aircraft Turnaround Operations and Simulations (actors, systems, physical resources, activities and their precedence and concurrency, objectives, costs, constraints, information exchanges, milestones, decision authority, turnaround performance metrics, dependencies with inbound and outbound flights, map to activity diagrams and IBDs); Managing Turnaround Performance through Collaborative Decision Making (participating stakeholders, individual, shared and conflicting objectives, information shared and its ownership, decision authority, collaboration mechanisms, KPIs/MOEs, consequences of information delay or error, map to RACCI and the information model); EUROCONTROL A-CDM Specification (actors, systems, operational milestones, information objects with producer and consumers, decision authority, target/estimated/actual times, milestone dependencies, network ATM, airport and airline interfaces, map of milestones to SysML events/states/activities and exchanges to IBD item flows); EUROCONTROL A-CDM Implementation Manual (implementation versus specification, responsibilities, interfaces, assumptions, measures of success, ConOps examples); weight and balance / load control literature (actors, responsible authority, systems, passenger/baggage/cargo, fuel and configuration inputs, weight and CG constraints, loadsheet outputs and recipients, last-minute-change process, implications for aircraft performance and the FMS, map to architecture). `schultz2017turnaround` and `eurocontrolACDMSpec` remain cited for airport links on the context diagram.

</details>

<details>
<summary>§4 Literature Review — OCC, Dispatch and Flight Execution (the parts not kept in Track D)</summary>

Airline operations control / disruption management (Clarke and later): OCC actors, responsibilities, authority, aircraft/crew/passenger/flight decisions, objectives, costs, information required, optimization timescale, interaction with dispatch and with ATC/ATM, local versus network-level conflicts. Flight dispatcher research: responsibilities, pilot/dispatcher shared responsibilities, planning, weather, aircraft-performance inputs, route constraints, fuel decisions, outputs, flight-monitoring responsibilities, interactions with ATC and the AOC, map to RACCI. Nominal ATC flight execution, the transitions not on the thread: clearance delivery, pushback/ramp coordination, ground control, taxi clearance, local/tower control, takeoff clearance, departure control, arrival control, approach clearance, landing clearance, ground control, ramp/gate transition (JO 7110.65BB paragraph pointers are in `knowledge/models/interaction-catalog-flight-execution.md` §3). Traffic-flow source leads from 2026-09-27 (`inbox/2026-09-27-tfm-research-leads.md`): CTOP concept and user material; FAA SMART; US gate-assignment authority for the AOC ↔ Airport link.

</details>

<details>
<summary>§5 Construct the Nominal-Flight ConOps (gate-to-gate checklist)</summary>

Strategic / commercial planning: customer demand, market identification, network design, frequency planning, timetable and connection design. Resource planning: fleet assignment, aircraft routing, maintenance planning, crew pairing, crew rostering. Day-of-operations: tail assignment, crew confirmation, weather/NOTAM assessment, dispatch flight planning, route selection, fuel planning, ATC flight-plan submission, flight release. Turnaround: gate assignment, deplaning, baggage/cargo unloading, maintenance, cleaning, catering, fueling, loading, boarding, weight and balance, final loadsheet, aircraft ready. Flight execution: pushback, engine start, taxi-out, takeoff, departure, climb, cruise, descent, arrival, approach, landing, taxi-in, gate arrival, shutdown. Postflight / continuation: passenger transfer, crew continuation, aircraft continuation, maintenance-state update, next turnaround. What is kept: the activity diagram at phase level with `FlyEnroute` decomposed one level, and the experiment scenario as the one worked scenario. Drafts not reviewed: `knowledge/models/conops-nominal-domestic_flight.md`, `conops-hub-to-hub-trajectory-cost.md`, `conops-scenarios.md`.

</details>

<details>
<summary>§6 Explore Alternative System Decompositions</summary>

Develop organization/authority-based, lifecycle/process-based, physical-system, information-flow, decision-authority and intent-to-trajectory decompositions; compare them (what question each answers well, what stakeholder concerns it exposes, what interactions it obscures, where boundaries are unambiguous or gray, where authority crosses a physical boundary, where information crosses an organizational boundary, where lifecycle ownership changes, which best supports optimization impact analysis); document the rationale for retaining multiple viewpoints rather than one decomposition. What is kept: one paragraph in Section 3 on why D-002/D-007 was kept, naming the alternatives.

</details>

<details>
<summary>§7 Stakeholder and Responsibility Analysis (beyond the six thread decisions)</summary>

For each stakeholder: needs, goals, responsibilities, authorities, resources, constraints, information needs, measures of value (answered in part by the 27 stakeholder requirements). RACCI matrix around all operational decisions; responsibility transitions; authority transitions; ambiguous or shared authority; where decision authority differs from computational responsibility; where execution responsibility differs from decision authority. What is kept: no RACCI matrix (dropped from the report and the plan, owner 2026-10-22, D-034); decision authority on the thread is shown by the allocation of the requirements and the performers on the activity diagrams.

</details>

<details>
<summary>§9 Analyze Myopic Optimization (the eight conflicts not worked)</summary>

Define "local optimum" in the SoS context and candidate SoS measures of value. Candidate conflicts: airline fuel burn vs passenger delay; minimum flight time vs fuel/emissions; airline schedule integrity vs ATC workload; airport throughput vs aircraft taxi fuel; military mission effectiveness vs civil-airspace capacity; individual optimal trajectory vs network congestion; CO2 optimization vs non-CO2 climate impacts; airline slot/priority ranking vs ATCSCC system efficiency (GDP slot substitution, JO 7210.3EE ¶18-10-12, and diversion recovery priorities, ¶18-4-5, explored as a disruption scenario). For each: decision maker, decision variable, local objective, local constraints, affected stakeholders, externalized costs, SoS consequence, information needed to recognize the consequence. What is kept: the one conflict the experiment measures, individual-aircraft fuel efficiency vs sector capacity and workload.

</details>

<details>
<summary>§11 and §12 items dropped by D-013 and D-016</summary>

The multi-objective formulation J = w₁J₁ + w₂J₂ + ... + wₙJₙ; normalization for objectives with different units; stakeholder weighting schemes; single-stakeholder and balanced/SoS optimizations as separate runs; objective-weight sweeps; Pareto fronts across the experiment matrix; sensitivity analysis; tipping points where the preferred solution changes. The optional Pareto-front yes/no column (no weights needed) is an "if time" item.

</details>

<details>
<summary>§13 and §14 items not carried</summary>

Trace decision variables to system properties/actions, optimization objectives to stakeholder goals and constraints to requirements as separate trace lines (folded into the one thread). The twelve-step live demonstration (select a result, show the initial state, the initiating stakeholder, the required information through the architecture, the local result, the consequences to others, change weights, re-optimize, show changed behaviour, compare MOEs, show the tradeoff, trace to the trajectory) becomes the presentation and Section 4; re-weighting and re-optimizing are dropped.

</details>

<details>
<summary>§15 items beyond the reduced checklist</summary>

Verify the architecture against the full nominal-flight ConOps and additional off-nominal scenarios; verify stakeholder coverage and interface coverage across the whole model; verify objective-function traceability for every objective row; document limitations of the selected decomposition and opportunities for expansion in full.

</details>
