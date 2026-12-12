# Source Register

This file tracks references at two different depths — keep them straight:

1. **Processing Ledger** (below) — a flat, complete inventory of every file physically in
   `evidence/sources/`. Each entry gets a bibliography entry, a short summary, and a 0-5
   relevance rating. This is a *fast triage pass*, run with
   [workflows/process-references.md](../workflows/process-references.md)
   (skill: `/process-references`) whenever new files land in `evidence/sources/`.
2. **Annotation status tables** (further down, organized by
   `projects/nas-sos-capstone/to-do-list.md` section) — the *deep* field-by-field
   extraction (actors, decisions, constraints, etc.) described in
   [workflows/annotate-source.md](../workflows/annotate-source.md). A source
   can be fully processed (rated, summarized, in the bib) while still `not started` on
   annotation — annotation happens later, when its to-do section is actively worked.

## Processing Ledger

**Last full sweep:** 2026-12-07 (three new files found and processed). Before that: 2026-12-01 (two new files); 2026-11-05 (two new files); files between 2026-10-04 and 2026-10-11 were added and processed on their own
**Files in `evidence/sources/` at last sweep:** 95 ledger rows, all processed (2026-12-07; 96 files on disk, see the 2026-12-07 flags). 92 of 92 at the 2026-12-01 sweep. 90 of 90 at the 2026-11-05 sweep. Earlier: 73 of 73 at the 2026-10-04 sweep; 75, 81 and 88 after the 2026-10-09, 2026-10-10 and 2026-10-11 additions (the 2026-10-11 figure was first written as 87; the 2026-11-05 recount found 88)

**PDF highlight extraction (2026-10-09):** ran the extractor on the one file added today, `engility2014tasarAlaska`. 38 highlights (PDF pp. 3–12), no typed comments, no ink. Merged into its summary's `## Highlighted passages` section. The other PDFs were not re-run.

**PDF highlight extraction (2026-10-04):** ran the extractor on the two files added today. Both carry digital markup and both were merged into their summaries' `## Highlighted passages` section: `faa2025aim` (about 100 highlights and one underline, PDF pp. 57–393) and `faa2025jo711010ee` (5, all Appendix A headings). No ink annotations in either. The extractor's raw text repeats line fragments on wrapped highlights, so the AIM passages were re-read from the page before merging. The other PDFs were not re-run.

**PDF highlight extraction (2026-09-14):** ran `tools/extract_pdf_annotations.py` (skill
`extract-pdf-annotations`) against all 51 PDFs in `evidence/sources/`. **15 of 51 PDFs had
digital highlights/underlines/comments** in their annotation layer; all 15 were merged
into a `## Highlighted passages` section in that source's summary note (36 PDFs had no
digital markup at all). Several of the 15 also carry handwritten/ink annotations, which
were counted but not extracted (not requested; see `workflows/extract-pdf-annotations.md`
for how to opt in later). Sources with highlights merged: `liu2025mbseAtmSmt`,
`luDesignOntologyMBSE2020`, `sinharoy2024ontologyUAM`, `chami2018d3MbseAdoption`,
`mcdermott2020ai4seSe4ai`, `clarke1998irregular`, `maiden2004rescueDman`,
`kontodimou2026turnaroundBuffer`, `hu2024disruptionOptReview`, `bartolomei2012esmdm`,
`castro2013aoccMasThesis`, `santana2023arpReview`, `sadik2025holonicUAM`,
`dispatcherWorkload2025`, `delaurentis2005sosTransportation`.

**PDF highlight extraction, follow-up (2026-09-21):** re-ran the extractor over all 60 PDFs in
`evidence/sources/`. 19 PDFs now carry digital markup; the 15 above were already merged, and the
other **3 — all added after the 2026-09-14 run — were merged into their summaries' `## Highlighted
passages` section**: `berry2011aocActors` (30 highlights), `munro2018managingVariability` (20),
`seamster2011collabSystems` (29; mostly table captions/whole tables — the table content itself is
in its `annotations/` extraction). The new file `faa2025servicesHierarchy` has no markup. The
15 previously merged sources were checked passage by passage against the fresh extraction (first
40 normalized characters of each highlight/comment): nothing is missing, so no highlights have
been added to them since 2026-09-14.

Rating scale (be honest — a register where everything is a 4 or 5 is not useful):

| Rating | Meaning |
|---|---|
| 5 | Core — directly informs the trajectory-intent chain, a named to-do section, or a central stakeholder/objective; authoritative source; will likely be cited in the final paper. |
| 4 | Strong supporting — clearly relevant, solid rigor, probably cited but not central. |
| 3 | Useful background — relevant domain knowledge or methodology, but tangential to the core storyline; informs framing more than direct evidence. |
| 2 | Marginal — loosely related; may not survive to the final bibliography. |
| 1 | Weak — barely relevant, redundant with a stronger source already in the register, or low rigor. |
| 0 | Not relevant — recommend removal from `evidence/sources/`. |

| File | Bib key | Rating | Summary | Last processed |
|---|---|---|---|---|
| 2026_SciTech_Lupp_et_al_REACT_Database.pdf | `lupp2026reactMbseMdo` | 3 | [lupp2026reactMbseMdo.md](literature-notes/summaries/lupp2026reactMbseMdo.md) | 2026-08-29 |
| A review of aircraft turnaround operations and simulations.pdf | `schultz2017turnaround` | 5 | [schultz2017turnaround.md](literature-notes/summaries/schultz2017turnaround.md) | 2026-08-29 |
| Airline Disruption Management A Literature Review.pdf | `hassanDisruptionReview` | 5 | [hassanDisruptionReview.md](literature-notes/summaries/hassanDisruptionReview.md) | 2026-08-29 |
| Airline Schedule Planning A Review and Future Directions.pdf | `eltoukhy2017airline` | 5 | [eltoukhy2017airline.md](literature-notes/summaries/eltoukhy2017airline.md) | 2026-08-29 |
| Airline Schedule Planning Integrated Models and Algorithms for Schedule Design and Fleet Assignment.pdf | `lohatepanont2004airline` | 4 | [lohatepanont2004airline.md](literature-notes/summaries/lohatepanont2004airline.md) | 2026-08-29 |
| Airline_scheduling_optimizatio.pdf | `xu2024airlineSchedOpt` (renamed from `deng2023airline` — see flag in summary) | 4 | [xu2024airlineSchedOpt.md](literature-notes/summaries/xu2024airlineSchedOpt.md) | 2026-08-29 |
| Design Ontology Supporting Model-based Systems-engineering formalisms.pdf | `luDesignOntologyMBSE2020` | 2 | [luDesignOntologyMBSE2020.md](literature-notes/summaries/luDesignOntologyMBSE2020.md) | 2026-08-29 |
| FAA_data_standards_initiative_systems_engineering_base_for_air_traffic_modernization.pdf | `mitreFAADataStandards` | 4 | [mitreFAADataStandards.md](literature-notes/summaries/mitreFAADataStandards.md) | 2026-08-29 |
| FROM ONTOLOGY TO SYSTEM ARCHITECTURE - AN MBSE APPROACH TOWARD THE REALIZATION OF URBAN AIR MOBILITY.pdf | `sinharoy2024ontologyUAM` | 4 | [sinharoy2024ontologyUAM.md](literature-notes/summaries/sinharoy2024ontologyUAM.md) | 2026-08-29 |
| Irregular airline operations a review of the state-of-the-practice in airline operations control centers.pdf | `clarke1998irregular` | 5 | [clarke1998irregular.md](literature-notes/summaries/clarke1998irregular.md) | 2026-08-29 |
| Model-Based Systems Engineering Approach for a Systematic Design of Aircraft Engine Inlet.pdf | `jagtap2025mbseEngineInlet` | 2 | [jagtap2025mbseEngineInlet.md](literature-notes/summaries/jagtap2025mbseEngineInlet.md) | 2026-08-29 |
| NAS-Infrastructure-Roadmaps-v20.pdf | `faaNasInfrastructureRoadmaps2025` | 5 | [faaNasInfrastructureRoadmaps2025.md](literature-notes/summaries/faaNasInfrastructureRoadmaps2025.md) | 2026-08-29 |
| NASA’s Use of MBSE and SysML Modeling to Architect the Future of Human Exploration.pdf | `hill2024nasaMbseHumanExploration` | 3 | [hill2024nasaMbseHumanExploration.md](literature-notes/summaries/hill2024nasaMbseHumanExploration.md) | 2026-08-29 |
| Systems Engineering - 2011 - Bartolomei - Engineering Systems Multiple‐Domain Matrix  An organizing framework for modeling.pdf | `bartolomei2012esmdm` | 4 | [bartolomei2012esmdm.md](literature-notes/summaries/bartolomei2012esmdm.md) | 2026-08-29 |
| Workload Balancing for Flight Dispatchers.pdf | `dispatcherWorkload2025` | 5 | [dispatcherWorkload2025.md](literature-notes/summaries/dispatcherWorkload2025.md) | 2026-08-29 |
| an-approach-for-system-analysis-with-model-based-systems-engineering-and-graph-data-engineering.pdf | `schummer2022mbseGraphAnalysis` | 2 | [schummer2022mbseGraphAnalysis.md](literature-notes/summaries/schummer2022mbseGraphAnalysis.md) | 2026-08-29 |
| de Neufville_Engineering Systems.pdf | `bartolomei2012esmdm` (duplicate/earlier draft — see flag) | 1 | [de-neufville-conference-draft-of-bartolomei2012esmdm.md](literature-notes/summaries/de-neufville-conference-draft-of-bartolomei2012esmdm.md) | 2026-08-29 |
| delaurentis-2005-understanding-transportation-as-a-system-of-systems-design-problem.pdf | `delaurentis2005sosTransportation` (year corrected — see flag) | 0 | [0 - delaurentis2005sosTransportation.md](literature-notes/summaries/0%20-%20delaurentis2005sosTransportation.md) | 2026-09-19 (re-rated 5 → 0 by user) |
| eurocontrol-specification-for-acdm.pdf | `eurocontrolACDMSpec` | 5 | [eurocontrolACDMSpec.md](literature-notes/summaries/eurocontrolACDMSpec.md) | 2026-08-29 |
| A Predictive Services Architecture for Efficient Airspace Operations.pdf | `romanideoliveira2026predictiveservices` | 4 | [4 - romanideoliveira2026predictiveservices.md](literature-notes/summaries/4%20-%20romanideoliveira2026predictiveservices.md) | 2026-09-04 |
| AI- and Ontology-Based Enhancements to FMEA for Advanced Systems Engineering - Current Developments and Future Directions.pdf | `younus2026fmeaOntology` | 3 | [3 - younus2026fmeaOntology.md](literature-notes/summaries/3%20-%20younus2026fmeaOntology.md) | 2026-09-04 |
| Harnessing Digital Twin Technology for Enhanced Aircraft Turnaround Efficiency.pdf | `lu2025digitalTwinTurnaround` | 2 | [2 - lu2025digitalTwinTurnaround.md](literature-notes/summaries/2%20-%20lu2025digitalTwinTurnaround.md) | 2026-09-04 |
| Knowledge-Based Aerospace Engineering A Systematic Literature Review.pdf | `wittenborg2025kbeAerospace` | 2 | [2 - wittenborg2025kbeAerospace.md](literature-notes/summaries/2%20-%20wittenborg2025kbeAerospace.md) | 2026-09-04 |
| Personal knowledge management the foundation of organisational knowledge management.pdf | `jain2011pkm` | 1 | [1 - jain2011pkm.md](literature-notes/summaries/1%20-%20jain2011pkm.md) | 2026-09-04 |
| Review of Optimization Problems, Models and Methods for Airline Disruption Management from 2010 to 2024,.pdf | `hu2024disruptionOptReview` | 3 | [3 - hu2024disruptionOptReview.md](literature-notes/summaries/3%20-%20hu2024disruptionOptReview.md) | 2026-09-04 |
| System-of-systems safety for low-altitude aviation transportation.pdf | `yao2026loAltitudeSoSSafety` | 4 | [4 - yao2026loAltitudeSoSSafety.md](literature-notes/summaries/4%20-%20yao2026loAltitudeSoSSafety.md) | 2026-09-04 |
| The Aircraft Recovery Problem A Systematic Literature Review.pdf | `santana2023arpReview` | 4 | [4 - santana2023arpReview.md](literature-notes/summaries/4%20-%20santana2023arpReview.md) | 2026-09-04 |
| Urban Air Mobility as a System of Systems An LLM-Enhanced Holonic Approach.pdf | `sadik2025holonicUAM` | 3 | [3 - sadik2025holonicUAM.md](literature-notes/summaries/3%20-%20sadik2025holonicUAM.md) | 2026-09-04 |
| Proactive Aircraft Turnaround Buffer Optimization Integrating Machine Learning and Scenario Analysis.pdf | `kontodimou2026turnaroundBuffer` | 3 | [3 - kontodimou2026turnaroundBuffer.md](literature-notes/summaries/3%20-%20kontodimou2026turnaroundBuffer.md) | 2026-09-04 |
| 51.Model-BasedSystemsEngineeringSupportingArchitectureModelingofAirTrafficManagementSystemandModelVerifyingBasedonSMT.pdf | `liu2025mbseAtmSmt` | 4 | [4 - liu2025mbseAtmSmt.md](literature-notes/summaries/4%20-%20liu2025mbseAtmSmt.md) | 2026-09-05 |
| mudumba-et-al-2022-model-based-systems-engineering-approach-for-simulating-uml-5-uam-operations.pdf | `mudumba2022mbseUml5uam` | 3 | [3 - mudumba2022mbseUml5uam.md](literature-notes/summaries/3%20-%20mudumba2022mbseUml5uam.md) | 2026-09-05 |
| PritiJainpaperaspublishedliasa_v77_n1_a2.pdf | `jain2011pkm` (duplicate PDF — see flag) | 1 | [1 - jain2011pkm.md](literature-notes/summaries/1%20-%20jain2011pkm.md) | 2026-09-05 |
| Article Modeling and Analysis of Unmanned Aerial Vehicle System Leveraging Systems Modeling Language (SysML).pdf | `hossain2022uavSysml` | 2 | [2 - hossain2022uavSysml.md](literature-notes/summaries/2%20-%20hossain2022uavSysml.md) | 2026-09-13 |
| Conceptual Modeling of Cyber-Physical Gaps in Air Traffic Control.pdf | `mordecai2018cyberPhysicalGapAtc` | 4 | [4 - mordecai2018cyberPhysicalGapAtc.md](literature-notes/summaries/4%20-%20mordecai2018cyberPhysicalGapAtc.md) | 2026-09-13 |
| Creating Executable Agent-Based Models Using SysML.pdf | `maheshwari2015sysmlAbmAtc` | 3 | [3 - maheshwari2015sysmlAbmAtc.md](literature-notes/summaries/3%20-%20maheshwari2015sysmlAbmAtc.md) | 2026-09-13 |
| FIXM_US_Extension_v4.4.0_Logical_Model_Diagrams.pdf | `faaFixmUsExtension2024` | 4 | [4 - faaFixmUsExtension2024.md](literature-notes/summaries/4%20-%20faaFixmUsExtension2024.md) | 2026-09-13 |
| Flight Control System Modeling with SysML to Support Validation, Qualification and Certification.pdf | `mhenni2016fcsSysml` | 2 | [2 - mhenni2016fcsSysml.md](literature-notes/summaries/2%20-%20mhenni2016fcsSysml.md) | 2026-09-13 |
| Formal modeling of a complex adaptive air traffic control system.pdf | `jarrar2018formalAtcEventB` | 3 | [3 - jarrar2018formalAtcEventB.md](literature-notes/summaries/3%20-%20jarrar2018formalAtcEventB.md) | 2026-09-13 |
| GREAT_D2.1_Concept_VF - Good Content.pdf | `great2020d21tboConcept` | 5 | [5 - great2020d21tboConcept.md](literature-notes/summaries/5%20-%20great2020d21tboConcept.md) | 2026-09-13 |
| GREAT_D2.2_Modelling_operational_system_architecture_VF - Good Content.pdf | `great2021d22operationalArch` | 5 | [5 - great2021d22operationalArch.md](literature-notes/summaries/5%20-%20great2021d22operationalArch.md) | 2026-09-13 |
| GreAT_D5.1-ATM-avionic-system-architecture-development_VF.pdf | `great2021d51avionicsArch` | 4 | [4 - great2021d51avionicsArch.md](literature-notes/summaries/4%20-%20great2021d51avionicsArch.md) | 2026-09-13 |
| INCOSE International Symp - 2018 - Chami - Towards Solving MBSE Adoption Challenges  The D3 MBSE Adoption Toolbox.pdf | `chami2018d3MbseAdoption` | 2 | [2 - chami2018d3MbseAdoption.md](literature-notes/summaries/2%20-%20chami2018d3MbseAdoption.md) | 2026-09-13 |
| INCOSEInternationalSymp-2022-Lu-SemanticModelbasedSystemsEngineeringbasedonKARMAAResearchandPractice.pdf | `lu2022karmaRoadmap` | 3 | [3 - lu2022karmaRoadmap.md](literature-notes/summaries/3%20-%20lu2022karmaRoadmap.md) | 2026-09-13 |
| INSIGHT - 2020 - McDermott - AI4SE and SE4AI  A Research Roadmap.pdf | `mcdermott2020ai4seSe4ai` | 2 | [2 - mcdermott2020ai4seSe4ai.md](literature-notes/summaries/2%20-%20mcdermott2020ai4seSe4ai.md) | 2026-09-13 |
| Model-Driven Requirements Engineering - Synchronising Models in an Air Traffic Management Case Study.pdf | `maiden2004rescueDman` | 4 | [4 - maiden2004rescueDman.md](literature-notes/summaries/4%20-%20maiden2004rescueDman.md) | 2026-09-13 |
| Modelling Traffic Scenarios for Realistic Air Traffic Control Environment Testing.pdf | `axholt2004atcScenarios` | 2 | [2 - axholt2004atcScenarios.md](literature-notes/summaries/2%20-%20axholt2004atcScenarios.md) | 2026-09-13 |
| SESAR Master Plan 2025.pdf | `sesarju2025masterPlan` | 5 | [5 - sesarju2025masterPlan.md](literature-notes/summaries/5%20-%20sesarju2025masterPlan.md) | 2026-09-13 |
| SESAR_eATM_ATM_Capabilities.xlsx | `sesarju2025eatmCapabilities` | 3 | [3 - sesarju2025eatmCapabilities.md](literature-notes/summaries/3%20-%20sesarju2025eatmCapabilities.md) | 2026-09-13 |
| Towards a Comparative Analysis of Meta-Metamodels (Kern, Hummel, Kuhne).pdf | `kern2011metametamodels` | 2 | [2 - kern2011metametamodels.md](literature-notes/summaries/2%20-%20kern2011metametamodels.md) | 2026-09-13 |
| Understanding the Implications for Airports of Distributed Air Transportation Using a System-of-Systems Approach.pdf | `delaurentis2008airportsSos` | 4 | [4 - delaurentis2008airportsSos.md](literature-notes/summaries/4%20-%20delaurentis2008airportsSos.md) | 2026-09-13 |
| Tese_Doutoramento_AntonioCastro_18Julho2013.pdf | `castro2013aoccMasThesis` | 5 | [5 - castro2013aoccMasThesis.md](literature-notes/summaries/5%20-%20castro2013aoccMasThesis.md) | 2026-09-13 |
| Evaluation of a Multi-Agent System approach to airline disruption management.pdf | `bouarfa2018masDisruption` | 4 | [4 - bouarfa2018masDisruption.md](literature-notes/summaries/4%20-%20bouarfa2018masDisruption.md) | 2026-09-13 |
| Eric C. Honour - Systems Engineering Return on Investment (University of South Australia).pdf | `honour2010seRoi` (the 2010 INCOSE paper, not the 2013 thesis `honour2013seRoi` — see 2026-09-20 flags) | 3 | [3 - honour2010seRoi.md](literature-notes/summaries/3%20-%20honour2010seRoi.md) | 2026-09-20 |
| INCOSE International Symp - 2014 - Honour - 10 4 1 Sizing Systems Engineering Activities to Optimize Return on Investment.pdf | `honour2011sizingSE` (year corrected from filename's 2014 — see 2026-09-20 flags) | 2 | [2 - honour2011sizingSE.md](literature-notes/summaries/2%20-%20honour2011sizingSE.md) | 2026-09-20 |
| berry-pace-2011-examining-the-actors-and-functions-of-an-airline-operations-center.pdf | `berry2011aocActors` | 4 | [4 - berry2011aocActors.md](literature-notes/summaries/4%20-%20berry2011aocActors.md) | 2026-09-20 |
| Managing Variability - A Cognitive Ethnography of the Work of Airline Dispatchers.pdf | `munro2018managingVariability` | 4 | [4 - munro2018managingVariability.md](literature-notes/summaries/4%20-%20munro2018managingVariability.md) | 2026-09-20 |
| icao-doc-9854-global-atm-ops-concept.pdf | `icao2005doc9854` | 5 | [5 - icao2005doc9854.md](literature-notes/summaries/5%20-%20icao2005doc9854.md) | 2026-09-20 |
| Airport surface operations - A holistic framework for operations modeling and risk management.pdf | `wilke2014airportSurface` | 4 | [4 - wilke2014airportSurface.md](literature-notes/summaries/4%20-%20wilke2014airportSurface.md) | 2026-09-20 |
| Collaborative Systems Assessment - Flightdeck, Air Traffic Control, Flight Operations Center and Automation.pdf | `seamster2011collabSystems` (draft report — see 2026-09-20 flags) | 5 | [5 - seamster2011collabSystems.md](literature-notes/summaries/5%20-%20seamster2011collabSystems.md) | 2026-09-20 |
| 7110.65BB_Basic_dtd_2-20-25.pdf | `faa2025jo711065bb` | 5 | [5 - faa2025jo711065bb.md](literature-notes/summaries/5%20-%20faa2025jo711065bb.md) | 2026-09-20 |
| faa-services-hierarchy.pdf | `faa2025servicesHierarchy` (year from PDF creation date; version/date not on the slide — see 2026-09-21 flags) | 4 | [4 - faa2025servicesHierarchy.md](literature-notes/summaries/4%20-%20faa2025servicesHierarchy.md) | 2026-09-21 |
| FAA Order 7210.3EE_Bsc_w_Chg_1_2_and_3_dtd_7-9-26.pdf | `faa2025jo72103ee` (Basic + CHG 1–3, current to 2026-07-09) | 5 | [5 - faa2025jo72103ee.md](literature-notes/summaries/5%20-%20faa2025jo72103ee.md) | 2026-09-27 |
| FAA Order 5190.6C Airport Compliance Manual Chapter 9.pdf | `faa2026order51906cCh9` (Ch. 9 only) | 3 | [3 - faa2026order51906cCh9.md](literature-notes/summaries/3%20-%20faa2026order51906cCh9.md) | 2026-09-28 |
| AIM_Basic_w_Chg_1_and_2_and_3_dtd_7-9-26_FINAL.pdf | `faa2025aim` (Basic + CHG 1–3, current to 2026-07-09) | 5 | [5 - faa2025aim.md](literature-notes/summaries/5%20-%20faa2025aim.md) | 2026-10-04 |
| 7110.10EE_Bsc_dtd_2-20-25.pdf | `faa2025jo711010ee` (Basic only) | 3 | [3 - faa2025jo711010ee.md](literature-notes/summaries/3%20-%20faa2025jo711010ee.md) | 2026-10-04 |
| FAA Order 5190.6C Airport Compliance Manual Chapter 12.pdf | `faa2026order51906cCh12` (Ch. 12 only) | 2 | [2 - faa2026order51906cCh12.md](literature-notes/summaries/2%20-%20faa2026order51906cCh12.md) | 2026-10-04 |
| NASA NTRS 20140004896_weight_estimation_from_climb_performance (Schultz, Thipphavong, Erzberger).pdf | `schultz2012adaptiveClimb` (venue from another paper's citation) | 4 | [4 - schultz2012adaptiveClimb.md](literature-notes/summaries/4%20-%20schultz2012adaptiveClimb.md) | 2026-10-04 |
| Aircraft Mass Estimation Using Cruise Flight Profile.pdf | `mori2022massCruise` | 4 | [4 - mori2022massCruise.md](literature-notes/summaries/4%20-%20mori2022massCruise.md) | 2026-10-04 |
| Performance Analysis of a Conflict Probe Utilizing Only State Vector Information.pdf | `bilimoria2004stateVectorProbe` (not a URET/EDST measurement) | 3 | [3 - bilimoria2004stateVectorProbe.md](literature-notes/summaries/3%20-%20bilimoria2004stateVectorProbe.md) | 2026-10-04 |
| Conflict Resolution Maneuvers in Air Traffic Control  Investigation of Operational Data.pdf | `rantanen2012conflictManeuvers` | 5 | [5 - rantanen2012conflictManeuvers.md](literature-notes/summaries/5%20-%20rantanen2012conflictManeuvers.md) | 2026-10-04 |
| Identification_of_air_traffic_controller_conflict_.pdf | `kirwan2001coraStrategies` (interim results) | 4 | [4 - kirwan2001coraStrategies.md](literature-notes/summaries/4%20-%20kirwan2001coraStrategies.md) | 2026-10-04 |
| fothergill-neal-2013-conflict-resolution-heuristics-for-en-route-air-traffic-management.pdf | `fothergill2013resolutionHeuristics` | 3 | [3 - fothergill2013resolutionHeuristics.md](literature-notes/summaries/3%20-%20fothergill2013resolutionHeuristics.md) | 2026-10-04 |
| coppenbarger-2012-en-route-climb-trajectory-prediction-enhancement-using-airline-flight-planning-information.pdf | `coppenbarger1999climbPrediction` (1999 paper; file name says 2012) | 4 | [4 - coppenbarger1999climbPrediction.md](literature-notes/summaries/4%20-%20coppenbarger1999climbPrediction.md) | 2026-10-04 |
| tasar_ntrs_20140012787.pdf | `engility2014tasarAlaska` (corporate author; NASA technical monitor David Wing) | 4 | [4 - engility2014tasarAlaska.md](literature-notes/summaries/4%20-%20engility2014tasarAlaska.md) | 2026-10-09 |
| ICEC_Methodology_Passengers_v13.pdf | `icao2024icecMethodology` (Version 13.1, Aug 2024) | 3 | [3 - icao2024icecMethodology.md](literature-notes/summaries/3%20-%20icao2024icecMethodology.md) | 2026-10-09 |
| FAA-H-8083-16B_Chapter_3.pdf | `faa2017iphCh3` (Chapter 3 only) | 4 | [4 - faa2017iphCh3.md](literature-notes/summaries/4%20-%20faa2017iphCh3.md) | 2026-10-10 |
| airbus-fobn-aircraft-energy-management-approach.pdf | `airbus2005energyMgmtApproach` (Airbus, not 737 data) | 3 | [3 - airbus2005energyMgmtApproach.md](literature-notes/summaries/3%20-%20airbus2005energyMgmtApproach.md) | 2026-10-10 |
| b737orguk-rulesofthumb.html | `brady2026b737RulesOfThumb` (unofficial web page snapshot; author not on the page) | 2 | [2 - brady2026b737RulesOfThumb.md](literature-notes/summaries/2%20-%20brady2026b737RulesOfThumb.md) | 2026-10-10 |
| aircraft-commerce-137-737max-8-9-fuel-burn.pdf | `britchford2021max89FuelBurn` (trade magazine) | 4 | [4 - britchford2021max89FuelBurn.md](literature-notes/summaries/4%20-%20britchford2021max89FuelBurn.md) | 2026-10-10 |
| icao-engine-emissions-databank-v32.xlsx | `icao2026engineEmissionsDatabank` (issue 32, Mar 2026) | 3 | [3 - icao2026engineEmissionsDatabank.md](literature-notes/summaries/3%20-%20icao2026engineEmissionsDatabank.md) | 2026-10-10 |
| boeing-aero-2007q2-cost-index-explained.pdf | `roberson2007costIndex` | 4 | [4 - roberson2007costIndex.md](literature-notes/summaries/4%20-%20roberson2007costIndex.md) | 2026-10-10 |
| sheth-et-al-2012-simulations-of-credits-concept-with-user-input-for-collaborative-air-traffic-management.pdf | `sheth2010creditsConcept` (AIAA 2010-8079; file name's 2012 is a download label) | 4 | [4 - sheth2010creditsConcept.md](literature-notes/summaries/4%20-%20sheth2010creditsConcept.md) | 2026-10-10 |
| Analysis of Factors for Incorporating User Preferences in Air Traffic Management - A system Perspective (Sheth).pdf | `sheth2010userPreferencesIcas` | 3 | [3 - sheth2010userPreferencesIcas.md](literature-notes/summaries/3%20-%20sheth2010userPreferencesIcas.md) | 2026-10-10 |
| SESAR_Solutions_Catalogue_2019_web.pdf | `sesarju2019solutionsCatalogue` (3rd edition) | 2 | [2 - sesarju2019solutionsCatalogue.md](literature-notes/summaries/2%20-%20sesarju2019solutionsCatalogue.md) | 2026-10-10 |
| AC_61-107B_CHG_1_FAA.pdf | `faa2015ac61107b` (advisory circular; service-ceiling definition, D-023) | 3 | [3 - faa2015ac61107b.md](literature-notes/summaries/3%20-%20faa2015ac61107b.md) | 2026-10-11 |
| Pilon_2019_SIDs_UDPP_Reducing_Impact_of_Delays.pdf | `pilon2019udppMargins` (conference paper; an airline states a delay margin per flight and keeps its costs private, D-025) | 4 | [4 - pilon2019udppMargins.md](literature-notes/summaries/4%20-%20pilon2019udppMargins.md) | 2026-10-11 |
| Impact of Slot Substitution on CTOP Performance.pdf | `kulkarni2019ctopSlotSubstitution` (NASA technical memorandum; an airline states a relative cost per trajectory option to the FAA, and can gain by overstating it) | 3 | [3 - kulkarni2019ctopSlotSubstitution.md](literature-notes/summaries/3%20-%20kulkarni2019ctopSlotSubstitution.md) | 2026-10-11 |
| sun2020openap_aerospace-07-00104.pdf | `sun2020openap` (journal paper for the experiment's scoring model, D-017; was a web-only entry until the file was added 2026-10-11) | 4 | [4 - sun2020openap.md](literature-notes/summaries/4%20-%20sun2020openap.md) | 2026-10-11 |
| air-traffic-by-the-numbers-FY2024.pdf | `faa2025airTrafficByNumbers` (FAA ATO fact book, FY2024 data; the official IFR flight count; no conflict counts) | 3 | [3 - faa2025airTrafficByNumbers.md](literature-notes/summaries/3%20-%20faa2025airTrafficByNumbers.md) | 2026-11-05 |
| ModelingwithSysMLTutorial.pdf | `friedenthal2010modelingSysmlTutorial` (INCOSE 2010 tutorial slides; SysML v1, not v2) | 2 | [2 - friedenthal2010modelingSysmlTutorial.md](literature-notes/summaries/2%20-%20friedenthal2010modelingSysmlTutorial.md) | 2026-11-05 |
| A_Framework_for_Modeling_Air_T.pdf | `viswanathan2010atcFeedbackFramework` (SAE paper 2009-01-3253, journal issue 2010; qualitative) | 4 | [4 - viswanathan2010atcFeedbackFramework.md](literature-notes/summaries/4%20-%20viswanathan2010atcFeedbackFramework.md) | 2026-12-01 |
| Towards_a_functionally-formed_air_traffic_system-of-systems.pdf | `conway2005functionallyFormedSoS` (IEEE SMC 2005; position paper; found through Viswanathan's ref. 14) | 4 | [4 - conway2005functionallyFormedSoS.md](literature-notes/summaries/4%20-%20conway2005functionallyFormedSoS.md) | 2026-12-01 |
| US_2021_Aviation_Climate_Action_Plan.pdf | `faa2021aviationClimateActionPlan` (U.S. Government / FAA policy; net-zero U.S. aviation GHG by 2050) | 5 | [5 - faa2021aviationClimateActionPlan.md](literature-notes/summaries/5%20-%20faa2021aviationClimateActionPlan.md) | 2026-12-07 |
| ICAO_LTAG_REPORT ON THE FEASIBILITY OF A LONG-TERM ASPIRATIONAL GOAL_en.pdf | `icao2022ltagFeasibility` (ICAO CAEP feasibility report, main report only; not the adopted goal) | 4 | [4 - icao2022ltagFeasibility.md](literature-notes/summaries/4%20-%20icao2022ltagFeasibility.md) | 2026-12-07 |
| EU_Destination2050_Report.pdf | `nlrseo2021destination2050` (NLR/SEO for five European industry associations; not EUROCONTROL or EU policy) | 4 | [4 - nlrseo2021destination2050.md](literature-notes/summaries/4%20-%20nlrseo2021destination2050.md) | 2026-12-07 |

**Distribution as of 2026-12-07:** 18 x 5, 34 x 4, 23 x 3, 16 x 2, 3 x 1, 1 x 0 — 95 rows (the 2026-12-01 count plus `faa2021aviationClimateActionPlan` at 5, and `icao2022ltagFeasibility` and `nlrseo2021destination2050` at 4).

**Distribution as of 2026-12-01:** 17 x 5, 32 x 4, 23 x 3, 16 x 2, 3 x 1, 1 x 0 — 92 rows (the 2026-11-05 count plus `viswanathan2010atcFeedbackFramework` and `conway2005functionallyFormedSoS`, both at 4).

### Flags raised 2026-12-07 (3 files added by the owner)

- **Net-zero sources for report Section 6.** Added to correct the results discussion's attribution of the 2050 net-zero goal to EUROCONTROL. The U.S. goal is set by the U.S. Government in `faa2021aviationClimateActionPlan` (rated 5), whose operations chapter calls for better information distribution so operators can fly more fuel-efficient cruise trajectories, which is the project's improvement. `icao2022ltagFeasibility` (4) gives the operations share of the 2050 reduction for international aviation (4/6/11% across three scenarios). `nlrseo2021destination2050` (4) gives the European ATM share (5-6%) and names vertical cruise inefficiency.
- **Attribution cautions.** Destination 2050 is an industry roadmap (A4E, ACI EUROPE, ASD, CANSO, ERA), not EU or EUROCONTROL policy. The LTAG file is the feasibility study, not the adopted goal: the 41st Assembly's adoption needs its own source. The FAA plan gives no numeric operations share in the text.
- **Second-hand figure.** The 6.1% 2018 excess gate-to-gate emissions figure is EUROCONTROL (2019) as cited by Destination 2050; get the EUROCONTROL report for a primary citation.
- **File count not reconciled.** `evidence/sources/` holds 96 files besides `references.bib` (93 PDFs, 2 .xlsx, 1 .html) against 95 ledger rows; the one-file gap predates this sweep and was not traced. Nothing rated 0-1.

### Flags raised 2026-12-01 (2 files added by the owner)

- **`viswanathan2010atcFeedbackFramework` (rated 4).** GE Aviation paper modeling U.S. ATC as a system of systems: a hierarchy of cascaded feedback loops (ATCSCC → ARTCC → sector/oceanic → TRACON → tower → airspace users) partitioned into strategic planning, tactical planning and tactical execution. Two of its stated gaps back the project's thread (SN-AIR-05 → SLR-INF-02, D-019): planning tools ignore aircraft-specific performance, MEL and fuel; and airlines are the last to receive revised plans. Qualitative only, 2009-era facts, many web references (including Wikipedia): cite for framing, not for operational facts.
- **Bib year.** SAE paper number and copyright say 2009; the journal issue (SAE Int. J. Aerosp. 3(1)) is 2010. Verified on SAE Mobilus.
- **Highlights merged.** 7 digital highlights by the owner (all PDF p. 7) are in the summary's `## Highlighted passages`. One ink mark was counted, not extracted.
- **`conway2005functionallyFormedSoS` (rated 4).** Found through Viswanathan's ref. 14 and added by the owner. Describes ATM by function (over-demand regulation, route planning, sequencing, separation, spacing, collision avoidance) and argues each function's nature should set whether it is centralized or distributed. Citable for: constituents optimize for their own criteria (§9); no constituent has the whole picture, e.g. the dispatcher's company data (SLR-INF-02); conflict resolution is distributed across controllers "with little coordination"; aircraft rarely get the more efficient altitude they could fly. It argues for distributed ATC, which the project does not; cite it for framing. Last page of the bib range inferred.
- **Haraldsdottir et al. (2000) not obtainable.** "ATM Preliminary Design Process and Future Operational Concept Evaluation" (Free Flight DAG-TM Workshop, NASA Ames, May 2000) was not found online on 2026-12-01. Two related NEXTOR slide decks were checked (Schwab, Chicago case study; Haraldsdottir 1997, ATM operational concept synthesis); neither contains the efficiency / throughput / safety assignment per level, so neither was added. Cite that idea only as reported by `viswanathan2010atcFeedbackFramework`. Nothing rated 0–1.

**Distribution as of 2026-11-05 (recounted from the table rows):** 17 x 5, 30 x 4, 23 x 3, 16 x 2, 3 x 1, 1 x 0 — 90 rows, one per file in `evidence/sources/` (90 files besides `references.bib`). The recount settles the doubt in the 2026-10-11 note below: the Pilon row was not inside the 85, so that count was 88 (30 x 4), not 87.

### Flags raised 2026-11-05 (2 files: 1 added 2026-11-02, 1 added 2026-10-19 and never registered)

- **`faa2025airTrafficByNumbers` (rated 3).** The FAA's annual fact book, the official IFR flight count: 16.2 million IFR flights in FY2024, 5,500 en route per minute at the peak, 14,264 controllers, 21 centers and 4 combined control facilities. The report states no size for the NAS today; this is the source for one. **It does not count conflicts or resolutions**, so the experiment's per-conflict result cannot be scaled to a national figure from it. The p. 33 text misdates 1,026 losses of separation to FY2024 (the table says FY2023). Most tables are images; the key ones were read from rendered pages.
- **`friedenthal2010modelingSysmlTutorial` (rated 2).** INCOSE 2010 SysML v1 tutorial. In `evidence/sources/` since 2026-10-19 (commit 1785b6c) without a ledger row. Its slides 10 and 11 are the owner's two SysML pictures in `attachments/`. The only SysML language source held, but v1 and a slide deck: for any SysML claim in the report, the OMG SysML v2 specification or a current Friedenthal book would be stronger. Neither is held.
- **Ledger file names corrected.** Two rows did not match the file names on disk, so a name-by-name comparison reported them as unregistered: the NASA paper (the file uses a curly apostrophe) and the Bartolomei paper (the row was shortened with "..."). Both rows now carry the exact file name.
- No digital highlights in either PDF. Nothing rated 0–1.

**Distribution as of 2026-10-11 (the 2026-10-10 evening count plus one file added and processed on its own, `AC_61-107B_CHG_1_FAA.pdf`):** 17 x 5, 28 x 4, 21 x 3, 15 x 2, 3 x 1, 1 x 0 — 85 rows. Every file in `evidence/sources/` now has a ledger row.

**Distribution after the two files processed late on 2026-10-11 (`kulkarni2019ctopSlotSubstitution`, `sun2020openap`):** 17 x 5, 29 x 4, 22 x 3, 15 x 2, 3 x 1, 1 x 0 — 87 rows. The count assumes the Pilon row was already inside the 85; if it was not, the totals are one higher at 4.

### Flags raised 2026-10-11, late (2 files)

- **`sun2020openap` (rated 4): the paper and the installed package differ in two places.** The paper includes a wave-drag term above the critical Mach number (Eq. 34) and says compressibility "should not be ignored" there; openap 2.6.2 leaves it off by default. The paper's fuel-flow curve (Eq. 38 to 40) is not the curve the package now uses. The 737 MAX 9 is not in the paper. Validation is against BADA 3 and one Cessna Citation flight at about 10,000 ft. Details in the summary.
- **`kulkarni2019ctopSlotSubstitution` (rated 3).** A seven-page technical memorandum on one invented scenario; pre-departure flow management, not conflict resolution. Held for two sentences: a U.S. precedent for an airline stating a cost to the FAA, and a published statement that the airline gains by overstating it.
- `bartel2008thrustFuel` is not held as a file in `evidence/sources/`; the owner read it before submission (2026-12-12). Its thrust equations are reproduced in `sun2020openap` (Eq. 22 and 23).
- Nothing rated 0–1.

### Flags raised 2026-10-10, evening (3 files held since 2026-10-05 registered; 4 web-only method entries)

- **`sheth2010creditsConcept` (rated 4)** and **`sheth2010userPreferencesIcas` (rated 3).** The two Sheth papers held since 2026-10-05, registered at last. The credits paper is the source of the ten-factor dispatcher table (Figure 7, PDF p. 11) that SLR-INF-04 and case D rest on; the ICAS paper is cited for its problem statement (one route filed, replaced without the user's preferences; no mechanism to state a flight's importance; proprietary-data concerns). Read depth: first two pages and the figure; the owner's highlights are on those pages. The question of 17 responses from five dispatchers is still open; check Section VI of the credits paper before citing a count.
- **`sesarju2019solutionsCatalogue` (rated 2).** Registered from the title page, imprint and table of contents only. Held to cite specific European solutions (ADS-C EPP and the like) when the report positions the proposed airline-to-ATC share (D-019) against prior work.
- **Web-only entries, no file and no ledger row:** `sun2020openap` (no longer web-only: the paper was added and read on 2026-10-11 and has a ledger row); `incose2023gtwr` (INCOSE Guide to Writing Requirements v4) and `iso2023sysLifecycle15288` (ISO/IEC/IEEE 15288:2023), both catalogue entries written from memory of the documents and marked so in the bib; `incose2023seHandbook` already existed. Confirm the GtWR document number before citing.
- Nothing rated 0–1.

### Flags raised 2026-10-10 (6 files downloaded at the owner's request: pilot rules of thumb for the 737 MAX 9)

- **Purpose.** The owner asked for a web search for 737 MAX 9 pilot rules of thumb (deceleration on a 3 degree path, fuel per mile and the like), cited and documented. The collected rules are in `knowledge/models/b737-max9-rules-of-thumb.md`. None of the six belongs to the §2–§4 annotation tables. The owner has read none of them; there are no highlights.
- **Only two of the six hold 737 MAX 9 data:** `britchford2021max89FuelBurn` (flight-planning block fuel and weights) and `icao2026engineEmissionsDatabank` (LEAP-1B28 test-stand fuel flow). The other four are generic-jet, older-737 or Airbus material.
- **`faa2017iphCh3` (rated 4).** The government source for the 3 NM per 1,000 ft rule, its 2 NM per 10 knots wind correction, groundspeed x 5, and 1 NM per 10 knots of deceleration. Chapter 3 only; the handbook's other chapters are not held.
- **`britchford2021max89FuelBurn` (rated 4).** Trade press and software output. Its tables name the 737-9 engine LEAP-1B27B1 while its text says LEAP-1B28B1.
- **`roberson2007costIndex` (rated 4).** Boeing's definition of cost index. Predates the MAX. It is one of a series; the cruise and descent articles in the series were not located.
- **`airbus2005energyMgmtApproach` (rated 3).** An Airbus document offering "typical values". Never to be cited as 737 data.
- **`icao2026engineEmissionsDatabank` (rated 3).** Sea-level static values with no cruise point. The spreadsheet holds superseded rows for the same engine; the summary names the row used.
- **`brady2026b737RulesOfThumb` (rated 2).** Unofficial page; the author's name is not on the page; its two tables cite a Boeing manual that was not seen; nothing on it is stated for the MAX. Saved as an HTML snapshot because the page changes.
- **Web-only bib entry, no file and no ledger row:** `eurocontrol2026b39mPerformance` (EUROCONTROL Aircraft Performance Database page for the type). Read through an automated summary; re-read the page before citing its figures.
- **Looked for and not obtained (no file, no bib entry):**
  - The Boeing 737 Flight Crew Training Manual: proprietary, no copy found.
  - Boeing's fuel conservation slides by Dave Anderson (ICAO/Transport Canada workshop, 2006): the ICAO addresses did not resolve or returned HTTP 404.
  - AirInsight's 737 MAX fuel burn analysis (`airinsight.com/boeings-737-max-delivers-market-leading-fuel-burn/`): HTTP 403.
  - A NASA cruise altitude and speed study (NTRS 20110014792): the automated read returned unreadable content. Not downloaded into `evidence/sources/`.
- Nothing rated 0–1.

**Distribution as of 2026-10-09:** 17 x 5, 24 x 4, 17 x 3, 13 x 2, 3 x 1, 1 x 0 — 75 rows.

### Flags raised 2026-10-09 (1 file promoted from the prior-work folder at the owner's request)

- **`engility2014tasarAlaska` (rated 4).** The 2014 TASAR benefits study for Alaska Airlines. Moved from `evidence/prior-work-experiment-definition/` to `evidence/sources/` so it can be cited in the report. The owner wants it for general practice around requests to ATC and for coordination detail: the sector controller is generally not aware of overloaded ("red") sectors elsewhere, and a supervisor may tell the controller not to send traffic into one.
- **Author is corporate.** The document says it was prepared by Engility Corporation under contract NNL12AA06C, with David Wing as NASA Technical Monitor, and names no personal author. It is cited that way. A web search summary names Jeffrey Henderson as author of a later published version (NASA/CR-2015-218787); not confirmed, not used.
- **Its controller model is stated, not measured.** The report itself lists facility observations as future work.
- **"Monitor alert parameter value" and "red sector"** are explained in the summary from `faa2025jo72103ee` §18-9. The order does not define red against yellow, and "area manager" is the report's term, not the order's; both are marked [C] in the summary.
- **`icao2024icecMethodology` (rated 3), added later the same day.** ICAO's methodology for its Carbon Emissions Calculator, downloaded from icao.int at the owner's direction. Used for one constant, 3.16 kg of CO2 per kg of fuel (p. 6). The calculator counts CO2 only; criticisms of it are listed in the summary and are unregistered leads. No highlights (not read by the owner).
- **Still held but not registered:** the Sheth et al. credits-concept paper, now confirmed as the source of the ten-factor dispatcher table (Figure 7, PDF p. 11).
- **Related, unregistered material:** 19 further papers remain in `evidence/prior-work-experiment-definition/`. The write-up's section 11 now points to this registered copy.
- Nothing rated 0–1.

**Distribution as of 2026-10-04, evening (computed from the ledger rows above):** 17 x 5, 23 x 4, 16 x 3, 13 x 2, 3 x 1, 1 x 0 — 73 rows.

### Flags raised 2026-10-04, evening (4 files added by the owner)

- **Purpose.** Controller behaviour and the ground system's aircraft assumptions, for the §11 experiment's baseline. None belongs to the §2–§4 annotation tables. All four PDFs carry digital highlights, which are listed in each summary's "Highlighted passages" section.
- **`rantanen2012conflictManeuvers` (rated 5).** U.S. radar-track evidence of what controllers do. For crossing tracks with both aircraft level, 23 of 36 maneuvers were descents. These are responses to the short-range conflict alert, not strategic resolutions, and speed changes were not analysed. Some of the paper's table rows do not add to their stated totals.
- **`kirwan2001coraStrategies` (rated 4).** Rules, principles and factors from 45 European controller interviews. Interim: the resolutions actually chosen were not yet analysed. Most principles were cited by one to three controllers.
- **`fothergill2013resolutionHeuristics` (rated 3).** Thirteen heuristics with their instruction counts. Self-reported, no frequencies, one Australian center.
- **`coppenbarger1999climbPrediction` (rated 4).** Primary source for the nominal-weight-per-type assumption and for observed take-off weight spreads. **The file name says 2012; the paper is 1999.** Climb phase only. It is the source that `schultz2012adaptiveClimb` cites, so the two are not independent.
- **Disagreement to carry forward, not a duplicate:** on whether controllers prefer descent. `rantanen2012conflictManeuvers` observes descent as the most common choice for level aircraft; `fothergill2013resolutionHeuristics` reports controllers saying it is not preferred because of fuel.
- **Related, unregistered material:** 20 further papers on the same topic are in `evidence/prior-work-experiment-definition/` with a write-up. They are deliberately not in this ledger.
- **Scenario figures** from two of these papers were saved by the owner to `attachments/` and are described in the corresponding summaries.
- Nothing rated 0–1.

**Distribution as of 2026-10-04, after the experiment-definition additions:** 16 x 5, 21 x 4, 15 x 3, 13 x 2, 3 x 1, 1 x 0 — 69 rows.

### Flags raised 2026-10-04, experiment-definition additions (3 files: 1 added by the owner, 2 downloaded on request)

- **Purpose.** These three support the §11 experiment definition worked in the 2026-10-04 journal (crossing conflict, what ATC knows about weight and cost index). None belongs to the §2–§4 annotation tables.
- **`schultz2012adaptiveClimb` (rated 4).** The citable statement that weight and speed intent "are considered competitive parameters by airlines and are not available for use" to ground automation, and that the predictor starts from a nominal weight. Climb phase only, simulation only. Venue and paper number are not on the PDF.
- **`mori2022massCruise` (rated 4).** The only cruise-phase weight source. Gives the cost-index form of the cost function, an altitude-versus-mass curve, and three reasons aircraft fly below their cost-optimal altitude. One type, 39 flights, oceanic.
- **`bilimoria2004stateVectorProbe` (rated 3).** Missed and false alert rates by look-ahead time, but for a velocity-vector probe without flight plan intent. **It does not measure URET or EDST.** Its references [2] and [3] are the URET accuracy studies.
- **Requested but not obtained (no file, no bib entry):**
  - The MITRE URET functional performance assessment (`mitre.org/sites/default/files/pdf/rozen_functional.pdf`) and MITRE's URET overview (`celio_user_request.pdf`): the site returned HTTP 403 to automated download.
  - The cost index and take-off mass estimation paper (`core.ac.uk/works/43963944`): HTTP 403; title and authors were never confirmed.
  - The FAA Technical Center wind-forecast-error study behind the "at most six percent" false alert figure: not located. The ICAS 2004 paper 216 that the search pointed to turned out to be the state-vector paper above.
- **Downloaded and discarded:** a Kochi University of Technology file returned by the same search was a Japanese undergraduate thesis abstract on flight-simulator data, not a mass or cost-index estimation paper. Removed, not registered.
- Nothing rated 0–1.

**Distribution as of 2026-10-04, before these additions:** 16 x 5, 19 x 4, 14 x 3, 13 x 2, 3 x 1, 1 x 0 — 66 rows.

**Distribution as of 2026-09-27:** 15 x 5, 19 x 4, 12 x 3, 12 x 2, 3 x 1, 1 x 0 — 62 rows. The paragraph that follows is the 2026-09-13 text and predates the 2026-09-19 re-rating of `delaurentis2005sosTransportation` (5 → 0) and the eight 2026-09-20/21 additions.

**Distribution (2026-09-13 text):** thirteen 5s, sixteen 4s, eleven 3s, eleven 2s, three 1s, zero 0s — 52 files, 50
distinct works (one remaining draft/published pair, see Flags below, plus the `jain2011pkm`
duplicate PDF pair found 2026-09-05; the exact-duplicate `jagtap2025mbseEngineInlet` PDF pair
was resolved during the 2026-09-05 PKM reorg — one copy removed). No exact duplicates found
among the 18 files added 2026-09-13, though several overlap topically with existing sources —
see the Flags entry below. Two more files (a PhD thesis and its companion journal paper) were
added and processed later the same day — see the follow-up flags note below.

### Flags raised by the 2026-10-04 sweep (3 files: 2 new, 1 found unregistered)

- **`faa2025aim` (Aeronautical Information Manual, Basic + CHG 1–3; rated 5).** The pilot-side companion to `faa2025jo711065bb`. It closes the flight-crew side of the nominal-IFR literature gap. Section 5-5 lists pilot and controller responsibilities side by side for 15 procedures and says they "intentionally overlap." ¶5-2-2 shows the PDC departure clearance passing through "airline/service provider computers" before reaching the aircraft by ACARS. **The AIM is guidance, not regulation:** ¶5-5-1 places pilot responsibilities in the CFRs, so authority claims still need 14 CFR 91/121, which is not registered. It never mentions a dispatcher or AOC.
- **`faa2025jo711010ee` (FAA JO 7110.10EE, Flight Services, Basic only; rated 3).** Flight service specialists mainly serve general aviation, which is outside the Part 121 scope. Its value is narrow: Appendix A (flight plan content, FAA Form 7233-4) and Section 6-2 (what is sent to the ARTCC, and per-ARTCC filer lockout times). Do not cite it as evidence of airline filing practice; that path is `faa2025jo72103ee` §6-5. This copy does not include Changes 1–3.
- **Overlap, no exact duplicates:** the Pilot/Controller Glossary is now bound into three registered files (`faa2025jo711065bb`, `faa2025jo711010ee`, `faa2025aim`); the AIM copy is the newest. The AIM's Appendix 4 and JO 7110.10EE's Appendix A carry the same form title and were not compared.
- **Flight-plan change cutoff:** the AIM says 46 minutes, JO 7210.3EE says 45, and JO 7110.10EE TBL 6-2-1 shows it varies by ARTCC (43 to 61 minutes).
- **`faa2026order51906cCh12` (FAA Order 5190.6C Ch. 12, Review of Aeronautical Lease Agreements; rated 2).** The file was in `evidence/sources/` since 2026-09-28 without a ledger row; registered at the owner's request. One usable principle: the sponsor may delegate airport operation to a tenant but "has the ultimate responsibility for the management and operation of the airport" (12.6a). It does not mention gates, terminals, or air carriers, so the gate-allocation split stays C. Its URL was not recorded (flagged in the bib `note`).
- **AIM second pass (same day):** the 14 sections the owner marked in the contents but had not highlighted were read in full. Findings and a novelty check against the existing notes are in the summary's "Second pass" section. The strongest new items: first-come-first-served landing priority (¶5-4-26), fuel conservation as a stated ATC aim (¶5-4-2), and "descend via" as a transfer of vertical-profile discretion to the crew (¶5-4-1).
- Nothing rated 0–1.

### Flags raised 2026-09-28 (1 new file, added on request, not by a sweep)

- **`faa2026order51906cCh9` (FAA Order 5190.6C, Airport Compliance Manual Ch. 9; rated 3).** Grade-A evidence that the airport sponsor keeps authority over terminal and gate space: signatory leases (9.2b), no exclusive rights to air carriers, and a duty to accommodate them (9.8a, Grant Assurances 22/23/39). **It does not cover preferential- vs common-use gate allocation.** Chs. 8, 12, and 14 were checked and don't cover it either, so that split stays C. A DWU Consulting AI-generated article was briefly registered for the split the same day, then removed at the owner's direction as insufficient.

### Flags raised by the 2026-09-27 sweep (1 new file)

- **`faa2025jo72103ee` (FAA JO 7210.3EE, Facility Operation and Administration, Basic + CHG 1–3; rated 5).** This is the facility/traffic-management companion to `faa2025jo711065bb`. Chapter 18 (Traffic Management) gives **grade-A evidence for the operator ↔ ATCSCC/TFMS exchange** (EDCTs to "linked system users," FSM schedule changes, GDP user options coordinated "directly with the ATCSCC," TOS and Early Intent to TFMS, hotlines, the Operations Plan webinar with airline planners). The 7110.65BB pass had left this exchange at B/C. The summary also checks the 09-27 pasted TMU → ATCSCC note claim by claim: most claims are confirmed, but three are corrected (the ATCSCC issues EDCTs, not the TMU; operators send TOS, not TMUs; MAP alerts stay inside the facility and only MAP value changes go to the ATCSCC).
- The order never says "AOC" or "dispatch," only "system users/customers/flight operators." Mapping those terms to `airlineOperationsCenter` is an abstraction to record.
- The copy is consolidated through CHG 3, so it is newer than the BB file (Basic only). Not a duplicate. Nothing rated 0–1. No digital markup.

### Flags raised by the 2026-09-21 sweep (1 new file)

- **`faa2025servicesHierarchy` (`faa-services-hierarchy.pdf`, rated 4)** — a one-page FAA slide of nine
  service groups with numbered component services (ATM 101-109, ..., ATM Infrastructure Management
  901-908). It was already committed in `d99fee5` but never registered. It is the service-oriented
  counterpart to `faaNasInfrastructureRoadmaps2025` (domain-oriented) — complementary, not a duplicate.
  Year is the PDF creation date (2025-02-24), not a stated issue date; the "ANG-B2" author field and whether
  this is the current issue on the FAA site were not verified (recorded in the bib `note`). It has no
  definitions or rationale, so it supports decomposition cross-checks but not claims about what a service does.
- No exact duplicates; nothing rated 0-1.

### Flags raised by the 2026-09-20 sweep (7 new files)

- **The "Eric C. Honour ... (University of South Australia)" PDF is the 2010 INCOSE paper, not the 2013
  doctoral thesis.** `references.bib` already carried `honour2013seRoi` (the thesis) as a web-only entry
  with "PDF not obtained"; the file on disk got its own entry, `honour2010seRoi`, and the thesis entry
  was left in place and annotated. The second Honour file (`honour2011sizingSE`) is a 2011 (Denver)
  follow-on; its filename says 2014, which is wrong.
- **Claim in `knowledge/models/systems_engineering.md` not supported by these sources:** the "40%+
  shorter schedules, 30% lower development costs, 3.5:1 to 7:1 ROI" figures (cited "Honour, 2013")
  are in neither Honour paper (both searched). Both papers do support the ~15% (15-20%) optimum SE
  effort. Verify against the thesis or re-cite; not edited automatically.
- **Cluster on AOC/FOC roles** — `berry2011aocActors` and `seamster2011collabSystems` are both FAA
  AJP-61 NextGen human-factors work on AOC/FOC roles (complementary);
  `munro2018managingVariability` is the ethnographic counterpart on dispatcher work. All three feed the
  OCC-group persona stubs in `knowledge/models/stakeholder-personas.md`.
- **`seamster2011collabSystems` is a draft report** (unfilled documentation-page fields); look for a
  final before citing page-specific claims.
- **`munro2018managingVariability`** has no masthead on the PDF — venue/volume/pages/DOI confirmed by
  web search (SAGE; also in NASA NTRS).
- **`icao2005doc9854`** is a topical parallel to `sesarju2025masterPlan` and `great2020d21tboConcept`
  (same concept family); the front-matter text layer is garbled but the body is clean.
- **No exact duplicates; none rated 0-1.** The lowest is `honour2011sizingSE` at 2 (marginal, a
  sequel to a 3).
- **Added later the same day:** `faa2025jo711065bb` (FAA JO 7110.65BB, Basic, effective 2025-02-20; rated 5) — the ATC
  procedures order. Basic edition only (change notices after it are not in the file); the main secondary source on ATC roles,
  `seamster2011collabSystems`, cites the 2010 edition (7110.65T), so paragraph numbers were re-located by text search.
  Its deep extraction is in `annotations/seamster2011collabSystems*` (the 700-row interaction tables and BB keyword rules).

### Flags raised by this sweep (2026-09-13, 18 new files)

- **No exact duplicates.** All 18 files are distinct works from the 32 already in the register.
- **Three GreAT (Greener Air Traffic Operations, EU-China H2020, Grant 875154) project
  deliverables added** — `great2020d21tboConcept` (D2.1, TBO concept baseline), 
  `great2021d22operationalArch` (D2.2, MBSE-derived operational + system architecture), and
  `great2021d51avionicsArch` (D5.1, avionics-level functional architecture). Confirmed
  complementary volumes of one project's concept -> architecture -> avionics progression, not
  duplicates of one another. `great2021d22operationalArch` (rated 5) is arguably the single most
  directly useful new source in this batch for the capstone's core architecture work (§6, §10) —
  a rare real-world precedent for deriving ATM system architecture from an operational concept via
  MBSE.
- **`sesarju2025masterPlan`** (SESAR European ATM Master Plan, 2025 edition) is flagged, per the
  task instructions, as a **topical parallel** (not a duplicate) to the already-registered
  `faaNasInfrastructureRoadmaps2025` — the European and US counterparts of the same kind of
  national/regional ATM roadmap document; natural to cite as a comparative pair.
- **`sesarju2025eatmCapabilities`** (the SESAR eATM capability-model .xlsx) is a structured-data
  extraction from the public ATM Master Plan website, not an authored publication — flagged as
  such in its bib `note` and summary. It complements `sesarju2025masterPlan` as its structured-data
  counterpart.
- **`lu2022karmaRoadmap`** (INCOSE 2022, general KARMA-methodology research roadmap) is flagged as
  a companion/precursor to the already-registered `liu2025mbseAtmSmt` (KARMA applied to ATM
  architecture modeling, KSEM 2024/Springer) — same KARMA language, overlapping Jinzhi Lu
  authorship, but a distinct paper (general methodology vs. ATM-domain application), not a
  duplicate.
- **`delaurentis2008airportsSos`** (2008 journal article on airports under distributed/on-demand
  air transportation, using an SoS approach) is flagged as a **same-author, different-paper**
  relationship to the already-registered `delaurentis2005sosTransportation` (2005 AIAA conference
  paper on general SoS-for-transportation taxonomy) — extends rather than duplicates that source;
  worth citing as a pair.
- **`mcdermott2020ai4seSe4ai`** shares co-author Dan DeLaurentis with
  `delaurentis2005sosTransportation`, `mudumba2022mbseUml5uam`, and `maheshwari2015sysmlAbmAtc`,
  but is a distinct, broader SERC research-roadmap paper (no ATM-specific content) — not a
  duplicate of any of those.
- **One bibliographic detail flagged as unconfirmed:** `faaFixmUsExtension2024`'s exact release
  year is not stated in the document itself (no title-page byline or date); inferred as ~2024 from
  FIXM's known v4.3.0 (2023) release cadence — **verify against fixm.aero before citing precisely.**
  Similarly, `maiden2004rescueDman` and `kern2011metametamodels` had their year/venue confirmed via
  web search rather than the PDF text itself (neither showed a visible masthead/header on the pages
  captured) — both confirmed against independent sources (City Research Online; ACM Digital
  Library) with reasonable confidence.
- **No files rated 0 or 1 in this batch.** Lowest ratings were six 2s (`hossain2022uavSysml`,
  `mhenni2016fcsSysml`, `chami2018d3MbseAdoption`, `mcdermott2020ai4seSe4ai`,
  `axholt2004atcScenarios`, `kern2011metametamodels`) — all methodologically sound but tangential
  to the NAS-as-SoS/trajectory-intent storyline (vehicle/component-level MBSE case studies,
  organizational-adoption process papers, or pure modeling-theory background); none flagged as
  candidates for removal.

### Flags raised by the follow-up 2026-09-13 sweep (2 new files)

- **No duplicates; the two files are a matched pair, not independent sources.**
  `castro2013aoccMasThesis` (António Castro's 2013 FEUP PhD thesis) originates MASDIMA, a
  distributed Multi-Agent System for AOC disruption management, plus the GQN negotiation
  protocol and the PORTO AOSE methodology. `bouarfa2018masDisruption` (Bouarfa, Müller & Blom,
  *Journal of Air Transport Management* 2018) is a later TU Delft benchmark/evaluation of that
  same MASDIMA policy against human-team AOC coordination policies. Cite together.
- **`castro2013aoccMasThesis` rated 5/5** — the strongest new source found since the 18-file
  sweep earlier today: a real, implemented distributed-agent decomposition of AOC disruption
  management with explicit per-stakeholder (aircraft/crew/passenger) utility functions, directly
  useful for both the architecture-decomposition work (§6, §10) and the
  objective/cost-ontology and myopic-optimization-conflict analysis (§7-9). Only skimmed (front
  matter) on this triage pass — flagged as a priority candidate for a full
  `annotate-source.md` deep-read.
- No bibliographic ambiguity — both sources had complete author/venue/DOI (or thesis
  institution) metadata directly on the pages read.
- No files rated 0-1 in this follow-up batch.

### Flags raised by this sweep

- **Two citation-integrity errors found and corrected in `references.bib`:**
  - `deng2023airline` → renamed `xu2024airlineSchedOpt`: the old entry's author list
    ("Deng, Qi and Santos, Bruno F.") did not match the actual PDF (authors are Xu,
    Wandelt & Sun). Old key preserved in the new entry's `note` for traceability.
  - `schultz2017turnaround`: author corrected from "Schultz, Michael" to the PDF's actual
    byline, "Schmidt, Michael." Bib key kept as-is for continuity.
  - `to-do-list.md`'s section headers for these two sources still say
    "Schultz" and imply "Deng & Santos" — not edited automatically; flagged for the user.
- **Two exact-duplicate PDF pairs** found in `references/` (as it then was):
  - `MBSE Approach for designing aircraft engine inlet - cinar.pdf` ==
    `Model-Based Systems Engineering Approach for a Systematic Design of Aircraft Engine Inlet.pdf`
    (identical paper, same DOI 10.2514/6.2025-1410). **Resolved 2026-09-05** — the
    `- cinar` copy and its duplicate summary stub were removed during the PKM reorg.
  - `de Neufville_Engineering Systems.pdf` is a 2009 conference-manuscript draft of the
    same work published as `Systems Engineering - 2011 - Bartolomei - ...pdf` (2012 journal
    version, DOI 10.1002/sys.20193). Draft vs. published, not byte-identical — kept as two
    files; still a candidate for consolidation if a user decision is made later.
- **Two filename/version mismatches** worth double-checking against the source:
  - `NAS-Infrastructure-Roadmaps-v20.pdf`'s title page reads "v19.1," not v20.
  - `delaurentis-2005-...pdf`'s filename says 2012; the paper itself is AIAA 2005-123
    (year 2005). Bib entry uses the verified 2005 date.
- Also fixed a **stray trailing `}`** at the end of the previous `references.bib` (a
  syntax error left over from an earlier edit).

### Flags raised by this sweep (2026-09-05, 3 new files)

- **Exact-duplicate PDF found:** `PritiJainpaperaspublishedliasa_v77_n1_a2.pdf` is the
  same paper as the already-registered `jain2011pkm`
  (`Personal knowledge management the foundation of organisational knowledge
  management.pdf`) — identical title, author, journal, volume/issue/pages (SA Jnl Libs &
  Info Sci, 77(1), 1-14). No new bib entry or summary written; the new file is just noted
  in the ledger row above. **Recommend a user decision** on which copy to keep (or remove
  both, given the existing 1/5 off-topic rating) — same pattern as the resolved
  `jagtap2025mbseEngineInlet` duplicate pair, not resolved automatically.
- **Two new MBSE-methodology papers added, no duplicates:** `liu2025mbseAtmSmt` (ATM
  architecture modeling + SMT-based requirements verification, KSEM 2024/Springer) and
  `mudumba2022mbseUml5uam` (SysML modeling of UAM Maturity Level 5 operations, AIAA 2022,
  Purdue/DeLaurentis group). Neither overlaps with an existing source; `mudumba2022mbseUml5uam`
  extends the existing UAM-as-SoS cluster (`sinharoy2024ontologyUAM`, `sadik2025holonicUAM`,
  `yao2026loAltitudeSoSSafety`) from a state-machine/activity-diagram angle rather than
  duplicating it, and its own reference list independently confirms
  `delaurentis2005sosTransportation`'s title and DOI as already registered.

### Flags raised by the 2026-09-04 sweep (10 new files)

- **No exact duplicates** among the ten new files, but several overlap topically with
  existing or other new sources — treated as complementary, not redundant, per each
  summary's Flags section:
  - `hu2024disruptionOptReview` (2010-2024 optimization-methods review) and
    `santana2023arpReview` (aircraft-recovery-specific SLR) both extend/complement
    `hassanDisruptionReview` rather than duplicating it — different scope/framing/cutoff.
  - `sadik2025holonicUAM` (holonic + LLM architecture) and `yao2026loAltitudeSoSSafety`
    (safety-literature review) both cover UAM/low-altitude airspace as an SoS but from
    different angles (architecture/coordination vs. safety) — not duplicative of each
    other or of `sinharoy2024ontologyUAM` (ontology-driven MBSE approach to the same
    general topic).
  - `lu2025digitalTwinTurnaround` (robotics/digital-twin automation) and
    `kontodimou2026turnaroundBuffer` (ML + stochastic-MILP buffer optimization) both
    address turnaround efficiency but via distinct methods — complementary additions to
    §3 alongside `schultz2017turnaround`.
- **`younus2026fmeaOntology`** cites the same Lu et al. design-ontology work as
  `luDesignOntologyMBSE2020` but with a different venue/year (*IEEE Systems Journal*,
  2022, vs. the registered arXiv 2020 entry) — worth reconciling which is the
  authoritative citation.
- **`yao2026loAltitudeSoSSafety`** cites a DeLaurentis 2005 SoS-taxonomy paper ("A
  Taxonomy-Based Perspective for Systems-of-Systems Design Methods," IEEE SMC 2005) that
  may be a *different* work from the PDF registered as `delaurentis2005sosTransportation`
  — flagged in `evidence/sources/references.bib` and
  `knowledge/questions/open-questions.md` for confirmation.
- **`jain2011pkm`** (Personal Knowledge Management) rated 1/5 — off-topic for this
  register (library/information-science survey, zero aerospace/MBSE content). Resolved
  2026-09-14: kept in `evidence/sources/` — relevant for personal PKM practice tied to
  project execution, even though off-topic for the NAS/MBSE literature itself.
- **Filename correction:** the file on disk named "roactive Aircraft Turnaround Buffer
  Optimization..." (truncated) was renamed to "Proactive Aircraft Turnaround Buffer
  Optimization Integrating Machine Learning and Scenario Analysis.pdf" to match the
  verified title (`kontodimou2026turnaroundBuffer`).
- **DOI not confirmed on the pages read** for `sadik2025holonicUAM` (IEEE Xplore document
  ID found, not the DOI string) and `wittenborg2025kbeAerospace` (arXiv preprint, no DOI
  exists yet) — verify before final citation.

## Annotation status (by `projects/nas-sos-capstone/to-do-list.md` section)

Only the identifying columns are filled in below — the deep-annotation analysis columns
(NAS lifecycle phase, systems, stakeholders, architectural evidence, optimization
evidence, SysML artifacts) are genuinely unstarted, matching every unchecked box in
§1–§4 of the to-do list as of 2026-08-29. Fill a row in as its "Read and annotate"
checklist gets worked, using
[workflows/annotate-source.md](../workflows/annotate-source.md) and
[templates/source-annotation-template.md](../templates/source-annotation-template.md).

Status values: `not started` · `in progress` · `annotated` · `mapped to architecture`.

### Airline planning & operations (to-do §2)

| Source (file) | Bib key | Type | Status |
|---|---|---|---|
| Airline Schedule Planning A Review and Future Directions.pdf | `eltoukhy2017airline` | journal review | not started |
| Airline_scheduling_optimizatio.pdf | `xu2024airlineSchedOpt` | journal review | not started |
| Airline Schedule Planning Integrated Models and Algorithms for Schedule Design and Fleet Assignment.pdf | `lohatepanont2004airline` | journal article | not started |
| — (no PDF yet) | `yan2008integrated` (Integrated Airline Scheduling) | journal article | not started — bib entry removed from `references.bib` 2026-09-14 (never had a PDF; author/volume/DOI were also unverified); re-add once a PDF is found and metadata confirmed |
| — (no PDF yet) | `timetableFleetPassengerChoice` (timetable/fleet assignment + passenger choice) | journal article | not started — bib entry removed 2026-09-14, no PDF ever collected |
| — (no PDF yet) | `crewSchedulingReview` (Airline Crew Scheduling: Models, Algorithms, Data Sets) | journal review | not started — bib entry removed 2026-09-14, no PDF ever collected |
| — (no PDF yet) | `aircraftMaintenanceRoutingReview` | journal review | not started — bib entry removed 2026-09-14, no PDF ever collected |
| — (no PDF yet) | `garg2024integrated` (Integrated Airline Planning) | journal article | not started — bib entry removed 2026-09-14, no PDF ever collected |

### Turnaround & day-of-operations (to-do §3)

| Source (file) | Bib key | Type | Status |
|---|---|---|---|
| A review of aircraft turnaround operations and simulations.pdf | `schultz2017turnaround` | journal review | not started |
| — (no PDF yet) | `turnaroundCDM` (Managing Turnaround Performance through CDM) | journal article | not started — bib entry removed 2026-09-14, no PDF ever collected |
| eurocontrol-specification-for-acdm.pdf | `eurocontrolACDMSpec` | EUROCONTROL spec | not started |
| — (no PDF yet) | `eurocontrolACDMManual` (A-CDM Implementation Manual) | EUROCONTROL manual | not started — bib entry removed 2026-09-14, no PDF ever collected |
| — (no PDF yet) | `loadControl2026` (Automated Load Control and W&B Validation) | journal/technical article | not started — bib entry removed 2026-09-14, no PDF ever collected |
| Harnessing Digital Twin Technology for Enhanced Aircraft Turnaround Efficiency.pdf | `lu2025digitalTwinTurnaround` | journal article | not started |
| Proactive Aircraft Turnaround Buffer Optimization Integrating Machine Learning and Scenario Analysis.pdf | `kontodimou2026turnaroundBuffer` | journal article | not started |
| Airport surface operations - A holistic framework for operations modeling and risk management.pdf | `wilke2014airportSurface` | journal article (Safety Science) | not started |

### OCC, dispatch & flight execution (to-do §4)

| Source (file) | Bib key | Type | Status |
|---|---|---|---|
| Airline Disruption Management A Literature Review.pdf | `hassanDisruptionReview` | journal review | not started |
| Irregular airline operations a review of the state-of-the-practice in airline operations control centers.pdf | `clarke1998irregular` | journal review | not started |
| Workload Balancing for Flight Dispatchers.pdf | `dispatcherWorkload2025` | journal article | not started |
| Review of Optimization Problems, Models and Methods for Airline Disruption Management from 2010 to 2024,.pdf | `hu2024disruptionOptReview` | journal review | not started |
| The Aircraft Recovery Problem A Systematic Literature Review.pdf | `santana2023arpReview` | journal review | annotated — see [santana2023arpReview.md](literature-notes/annotations/santana2023arpReview.md) |
| Tese_Doutoramento_AntonioCastro_18Julho2013.pdf | `castro2013aoccMasThesis` | PhD thesis | not started — high priority given 5/5 rating; see [5 - castro2013aoccMasThesis.md](literature-notes/summaries/5%20-%20castro2013aoccMasThesis.md) |
| Evaluation of a Multi-Agent System approach to airline disruption management.pdf | `bouarfa2018masDisruption` | journal article | not started |
| berry-pace-2011-examining-the-actors-and-functions-of-an-airline-operations-center.pdf | `berry2011aocActors` | conference paper (HFES) | not started — AOC actor/function inventory; feeds OCC-group personas |
| Managing Variability - A Cognitive Ethnography of the Work of Airline Dispatchers.pdf | `munro2018managingVariability` | conference paper (HFES) | not started |
| Collaborative Systems Assessment - Flightdeck, Air Traffic Control, Flight Operations Center and Automation.pdf | `seamster2011collabSystems` | NASA/FAA draft technical report | annotated — see [seamster2011collabSystems.md](literature-notes/annotations/seamster2011collabSystems.md) (tables extracted to `-interactions.md/.csv`; BB keyword rules in `-bb-rules.csv`)
| 7110.65BB_Basic_dtd_2-20-25.pdf | `faa2025jo711065bb` | FAA order (government) | not started — ATC-side source for to-do §4 identified 2026-09-20; paragraph pointers in `knowledge/models/interaction-catalog-flight-execution.md`, authority text not yet read |
| FAA Order 7210.3EE_Bsc_w_Chg_1_2_and_3_dtd_7-9-26.pdf | `faa2025jo72103ee` | FAA order (government) | not started — TFM-side source (Ch. 18) for to-do §4 and the AOC ↔ ATCSCC link; key ¶ pointers and the verified operator ↔ ATCSCC flows are in its summary |
| AIM_Basic_w_Chg_1_and_2_and_3_dtd_7-9-26_FINAL.pdf | `faa2025aim` | FAA manual (government; guidance, not regulation) | not started — flight-crew-side source for to-do §4, registered 2026-10-04; Section 5-5 read in full and the owner's highlights (Ch. 4, §5-1 to §5-3) merged into its summary; §5-4 arrivals not yet read |
| 7110.10EE_Bsc_dtd_2-20-25.pdf | `faa2025jo711010ee` | FAA order (government) | not started — flight plan content (Appendix A) and handling (§6-2) only; feeds the §10 information-object model more than §4 |
| A_Framework_for_Modeling_Air_T.pdf | `viswanathan2010atcFeedbackFramework` | journal article (SAE) | not started — registered 2026-12-01; ATC hierarchy as feedback loops, planning-vs-execution gaps (airlines last to learn of revised plans; planners ignore aircraft performance) |
| — (nominal IFR flight-crew and dispatch authority: 14 CFR 91/121, AC 121-32A, airline FOM) | none yet | FAA/airline source(s) TBD | not started — still to identify per to-do §4 |

### MBSE methodology & systems-architecture references (not yet tied to a to-do §; background/methods reading)

| Source (file) | Bib key | Type | Status |
|---|---|---|---|
| Design Ontology Supporting Model-based Systems-engineering formalisms.pdf | `luDesignOntologyMBSE2020` | arXiv preprint | not started |
| FROM ONTOLOGY TO SYSTEM ARCHITECTURE - AN MBSE APPROACH TOWARD THE REALIZATION OF URBAN AIR MOBILITY.pdf | `sinharoy2024ontologyUAM` | conference paper (ICAS) | not started |
| Model-Based Systems Engineering Approach for a Systematic Design of Aircraft Engine Inlet.pdf | `jagtap2025mbseEngineInlet` | conference paper (AIAA) | not started |
| NASA's Use of MBSE and SysML Modeling to Architect the Future of Human Exploration.pdf | `hill2024nasaMbseHumanExploration` | conference paper (INCOSE) | not started |
| an-approach-for-system-analysis-with-model-based-systems-engineering-and-graph-data-engineering.pdf | `schummer2022mbseGraphAnalysis` | journal article | not started |
| Systems Engineering - 2011 - Bartolomei - Engineering Systems Multiple-Domain Matrix.pdf | `bartolomei2012esmdm` | journal article | not started |
| de Neufville_Engineering Systems.pdf | `bartolomei2012esmdm` | conference manuscript draft | not started — confirmed earlier draft of the row above, not a distinct de Neufville-authored work |
| delaurentis-2005-understanding-transportation-as-a-system-of-systems-design-problem.pdf | `delaurentis2005sosTransportation` | conference paper (AIAA) | not started — rated 0 (not relevant) by user 2026-09-19, so no annotation planned; year corrected from filename's "2012" to verified 2005 |
| NAS-Infrastructure-Roadmaps-v20.pdf | `faaNasInfrastructureRoadmaps2025` | FAA/government roadmap document | not started |
| FAA_data_standards_initiative_systems_engineering_base_for_air_traffic_modernization.pdf | `mitreFAADataStandards` | conference paper (IEEE/MITRE) | not started |
| 2026_SciTech_Lupp_et_al_REACT_Database.pdf | `lupp2026reactMbseMdo` | conference paper (AIAA SciTech) | not started |
| A Predictive Services Architecture for Efficient Airspace Operations.pdf | `romanideoliveira2026predictiveservices` | conference paper (IEEE ICNS) | annotated — see [romanideoliveira2026predictiveservices.md](literature-notes/annotations/romanideoliveira2026predictiveservices.md) |
| AI- and Ontology-Based Enhancements to FMEA for Advanced Systems Engineering - Current Developments and Future Directions.pdf | `younus2026fmeaOntology` | journal review | not started |
| Knowledge-Based Aerospace Engineering A Systematic Literature Review.pdf | `wittenborg2025kbeAerospace` | arXiv preprint | not started |
| System-of-systems safety for low-altitude aviation transportation.pdf | `yao2026loAltitudeSoSSafety` | journal review | annotated — see [yao2026loAltitudeSoSSafety.md](literature-notes/annotations/yao2026loAltitudeSoSSafety.md) |
| Urban Air Mobility as a System of Systems An LLM-Enhanced Holonic Approach.pdf | `sadik2025holonicUAM` | conference paper (IEEE SOSE) | not started |
| 51.Model-BasedSystemsEngineeringSupportingArchitectureModelingofAirTrafficManagementSystemandModelVerifyingBasedonSMT.pdf | `liu2025mbseAtmSmt` | conference paper (KSEM/Springer) | not started |
| mudumba-et-al-2022-model-based-systems-engineering-approach-for-simulating-uml-5-uam-operations.pdf | `mudumba2022mbseUml5uam` | conference paper (AIAA) | not started |
| Article Modeling and Analysis of Unmanned Aerial Vehicle System Leveraging Systems Modeling Language (SysML).pdf | `hossain2022uavSysml` | journal article (MDPI Systems) | not started |
| Conceptual Modeling of Cyber-Physical Gaps in Air Traffic Control.pdf | `mordecai2018cyberPhysicalGapAtc` | conference paper (Procedia CS) | not started — likely relevant to trajectory-intent framing |
| Creating Executable Agent-Based Models Using SysML.pdf | `maheshwari2015sysmlAbmAtc` | conference paper (INCOSE) | not started |
| Towards_a_functionally-formed_air_traffic_system-of-systems.pdf | `conway2005functionallyFormedSoS` | conference paper (IEEE SMC) | not started — registered 2026-12-01; ATM functions and their centralized/distributed bias; SoS framing for report Section 1 and §6 |
| FIXM_US_Extension_v4.4.0_Logical_Model_Diagrams.pdf | `faaFixmUsExtension2024` | FAA data-standard diagram export | not started — candidate reference for §6/§10 data-model work |
| Flight Control System Modeling with SysML to Support Validation, Qualification and Certification.pdf | `mhenni2016fcsSysml` | conference paper (IFAC) | not started |
| Formal modeling of a complex adaptive air traffic control system.pdf | `jarrar2018formalAtcEventB` | journal article | not started |
| GREAT_D2.1_Concept_VF - Good Content.pdf | `great2020d21tboConcept` | EU-China project deliverable (GreAT) | not started — likely directly relevant to trajectory-intent/ConOps framing |
| GREAT_D2.2_Modelling_operational_system_architecture_VF - Good Content.pdf | `great2021d22operationalArch` | EU-China project deliverable (GreAT) | not started — priority candidate for §6/§10 architecture work |
| GreAT_D5.1-ATM-avionic-system-architecture-development_VF.pdf | `great2021d51avionicsArch` | EU-China project deliverable (GreAT) | not started |
| INCOSE International Symp - 2018 - Chami - Towards Solving MBSE Adoption Challenges  The D3 MBSE Adoption Toolbox.pdf | `chami2018d3MbseAdoption` | conference paper (INCOSE) | not started |
| INCOSEInternationalSymp-2022-Lu-SemanticModelbasedSystemsEngineeringbasedonKARMAAResearchandPractice.pdf | `lu2022karmaRoadmap` | conference paper (INCOSE) | not started |
| INSIGHT - 2020 - McDermott - AI4SE and SE4AI  A Research Roadmap.pdf | `mcdermott2020ai4seSe4ai` | journal article (INSIGHT) | not started |
| Model-Driven Requirements Engineering - Synchronising Models in an Air Traffic Management Case Study.pdf | `maiden2004rescueDman` | conference paper (CAiSE) | not started — likely relevant to §7-§9 stakeholder/goal ontology methodology |
| Modelling Traffic Scenarios for Realistic Air Traffic Control Environment Testing.pdf | `axholt2004atcScenarios` | master's thesis | not started |
| SESAR Master Plan 2025.pdf | `sesarju2025masterPlan` | SESAR JU roadmap document | not started — priority candidate, European counterpart to faaNasInfrastructureRoadmaps2025 |
| SESAR_eATM_ATM_Capabilities.xlsx | `sesarju2025eatmCapabilities` | extracted capability taxonomy (data) | not started |
| Towards a Comparative Analysis of Meta-Metamodels (Kern, Hummel, Kuhne).pdf | `kern2011metametamodels` | workshop paper (DSM'11/SPLASH) | not started |
| Understanding the Implications for Airports of Distributed Air Transportation Using a System-of-Systems Approach.pdf | `delaurentis2008airportsSos` | journal article | not started — likely relevant to §6 (decomposition), extends delaurentis2005sosTransportation |
| icao-doc-9854-global-atm-ops-concept.pdf | `icao2005doc9854` | ICAO operational concept document | not started — priority candidate for §5 ConOps / §6 decomposition and the trajectory-intent chain |
| faa-services-hierarchy.pdf | `faa2025servicesHierarchy` | FAA service taxonomy (one slide) | not started — cross-check for §6/§10 decomposition against the domain list and `faaNasInfrastructureRoadmaps2025`; too short to need deep annotation beyond transcribing the tree (done in its summary) |

### Off-topic / process background (not tied to any to-do §; flagged for a keep-or-remove decision)

| Source (file) | Bib key | Type | Status |
|---|---|---|---|
| Personal knowledge management the foundation of organisational knowledge management.pdf | `jain2011pkm` | journal article | not started — rated 1/5, off-topic for this register (library/information science, no aerospace/MBSE content); see Flags above for the keep-or-remove decision |
| PritiJainpaperaspublishedliasa_v77_n1_a2.pdf | `jain2011pkm` (duplicate) | journal article | n/a — duplicate PDF of the row above, found 2026-09-05; see Flags above |
| Eric C. Honour - Systems Engineering Return on Investment (University of South Australia).pdf | `honour2010seRoi` | conference paper (INCOSE) | not started — SE-practice background (rated 3, not off-topic in the jain2011pkm sense); backs a claim in `knowledge/models/systems_engineering.md`, see 2026-09-20 flags |
| INCOSE International Symp - 2014 - Honour - 10 4 1 Sizing Systems Engineering Activities to Optimize Return on Investment.pdf | `honour2011sizingSE` | conference paper (INCOSE) | not started — rated 2; sequel to the row above; filename year (2014) is wrong |

## Housekeeping

- Rows with "no PDF yet" mean the bib entry exists in `evidence/sources/references.bib`
  but no PDF has been added to `evidence/sources/` — chase these down before annotating.
- Rows with "no bib entry yet" mean a PDF exists in `evidence/sources/` with no matching
  `references.bib` entry — add one when the source is first processed, using the
  citation-key style already in use (`lastname+year+shorttitle`, e.g.
  `schultz2017turnaround`).
- `de Neufville_Engineering Systems.pdf` and the Bartolomei Multiple-Domain Matrix paper
  are the same work (draft + published version) — general engineering-systems background,
  not airline-ops literature. Relevant to the "Explore Alternative System Decompositions"
  work (to-do §6), not §2–§4.
