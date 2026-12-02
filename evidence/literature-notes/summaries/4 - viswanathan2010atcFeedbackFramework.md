# A Framework for Modeling Air Traffic Control Systems

- **File:** `evidence/sources/A_Framework_for_Modeling_Air_T.pdf` (8 pp, ProQuest download of the SAE copy)
- **Bib key:** `viswanathan2010atcFeedbackFramework`
- **Authors:** Ramanathan Viswanathan, Mark Darnell (GE Aviation)
- **Year:** 2010 (journal issue); SAE paper number 2009-01-3253, copyright 2009
- **Venue:** SAE International Journal of Aerospace, vol. 3, no. 1, pp. 87–94
- **DOI:** 10.4271/2009-01-3253 (confirmed on SAE Mobilus, 2026-12-01)

## What it is

A short, qualitative conceptual paper that models U.S. air traffic control as a system of systems: a hierarchy of nested, cascaded feedback control loops (ATCSCC at the top, then ARTCC, sector and oceanic control, TRACON, tower, and airspace users at the bottom), joined by one bi-directional communication channel. Forward (planned) information flows down the hierarchy; feedback loops carry the unplanned events (weather, equipment failure, traffic volume, pilot emergencies) that planning did not foresee. The authors map today's ATC onto the model by walking a flight from gate to gate, list where execution departs from the plan, rank the controller's delay actions by cost, and map two NextGen improvements (4-D weather, ADS-B) onto the communication channel. There is no simulation or data; the authors say the analysis is qualitative and a quantitative extension is future work.

## Why it's valuable, and to what

- **The trajectory-intent chain (center of gravity).** Its functional partition of ATC into **strategic planning** (ATCSCC, more than a day ahead), **tactical planning** (ATCSCC and ARTCC, 24 h to 1 h before the flight) and **tactical execution** (tower, TRACON, sector, on the flight) is a published, citable version of the middle of the chain in `index.md` (flight plan → ATC constraints → trajectory negotiation). Its framing, that inefficiency comes from "the widening gap between the planning and execution functions", is close to the project's argument that intent is lost as it passes down the levels.
- **The project's thread (SN-AIR-05 → SLR-INF-02 → the `AirlinePerformanceShare` interface, D-019).** Two of its four "differences in planning and execution" are this thread's problem statement, from outside the project:
  - *Individual flight characteristics* (p. 92): planning tools "do not take into account the specific performance of the aircraft types"; the MEL and the fuel each aircraft carries are not considered.
  - *Communication breakdown* (p. 92): "the airlines are the last to receive revised planning, and thus the feedback loop is not closed when aircraft are re-routed or put on hold"; an AOC cannot account for ground, en route and miles-in-trail delays (p. 91). These support the claim that today's NAS does not share aircraft performance or airline priorities across the airline-to-ATC boundary (SLR-INF-02, tagged `improved`, D-018).
- **Objective / cost ontology (§8) and the experiment's scoring (§11–§13).** It ranks control actions by cost to the airline: ground stop over ground delay, ground delay over miles-in-trail or reroute, en route holding over terminal holding (lower altitude, more fuel). Approach holds are named "the leading cause of inefficiency for the airlines". It also passes on Haraldsdottir et al.'s assignment of a figure of merit to each level (ATCSCC: efficiency; ARTCC: throughput; tactical: safety), which is a ready-made, cited example of different objectives at different levels of the hierarchy (useful for the myopic-optimization conflict, §9).
- **Decomposition / architecture (§6, §10) and the report's System Identification section.** Its hierarchy and its "airspace users are at the bottom … mostly recipients of information and instructions" match the context diagram's actors. It treats the TRACON as a subset of sector control, an abstraction the project can cite or contrast with its own. Its single bi-directional channel, carrying ADS-B and CPDLC, is a precedent for modeling the information exchange as one interface rather than as point-to-point links.
- **Literature review:** §4 (OCC/dispatch and the AOC ↔ ATCSCC link: ground delay, slot swaps, AAR routed through the ATCSCC). Also the SoS-in-ATM framing alongside `delaurentis2005sosTransportation`.
- **Glossary / terminology:** no new terms. ATCSCC, ARTCC, GDP/GS, TMI and MAP are already in `knowledge/concepts/glossary.md`.

## Rating

**4/5.** Strong supporting. It is one of very few held sources that frames NAS ATC explicitly as a hierarchical system of systems, and two of its findings (planners ignore aircraft-specific performance; airlines are the last to learn of revised plans) back the project's central thread almost word for word. It falls short of 5 because it is qualitative, unvalidated and dated (2009, pre-TBO), and many of its references are web pages, including Wikipedia; cite it for its framing and its stated observations, and pair the operational facts with the FAA orders already held (`faa2025jo72103ee`, `faa2025jo711065bb`).

## Flags

- **Rigor.** No data, no model equations, no validation; the "stability" analysis is narrative. The delay-action ranking is the authors' judgment, not measured. The cost and growth numbers in the introduction (Joint Economic Committee 2007, ICAO 2009) are dated.
- **Dated facts.** "About 30 sector controls in each of 20 ARTCCs", the 2020/2015 ADS-B mandate comparison, and NextGen as a future programme are all 2009 views. For today's facility counts use `faa2025airTrafficByNumbers`.
- **Year.** SAE paper number and copyright say 2009; the journal issue is 2010. The bib uses 2010 with the paper number in the DOI.
- **Not a duplicate** of anything registered. Its ref. 14, Conway and Consiglio (2005), is now held as `conway2005functionallyFormedSoS`. Its ref. 11, Haraldsdottir et al. (2000), the source of the efficiency / throughput / safety figure of merit per level, could not be found online (2026-12-01); cite that idea only as reported here ("Haraldsdottir et al., as cited in Viswanathan and Darnell").
- **Ink annotation not extracted.** The PDF carries one handwritten mark besides the highlights below; re-run `tools/extract_pdf_annotations.py --include-handwritten` if it matters.

## Highlighted passages

_7 digital highlights by the owner, extracted 2026-12-01 via `tools/extract_pdf_annotations.py`, all on PDF p. 7 (journal p. 93). No typed comments; one ink mark, not extracted._

- **Summary:** "This paper analyzes the efficiency of the current air transportation system and the negative impact it has on the economy." / "With the predicted growth in air traffic, the situation will likely worsen and have a huge impact on the economy, the environment, and safety." / "This circumstance has motivated the NextGen and SESAR initiatives in the United States and Europe."
- **ADS-B in the model:** "The ADS-B functionality is represented in the abstract model by the bi-directional communication channel shown in Figure 1. This communication transports the situational awareness information to both the flight crews and the controllers."
- **US vs. Europe:** "There is a growing concern for equipment compatibility among the airspace stakeholders. While SESAR and NextGen both state common goals to increase capacity and improve safety and efficiency,"
- **Generality and purpose:** "Nevertheless, the abstract model is sufficiently general to represent both systems" / "By modeling the ATC system hierarchically with different levels of abstraction, the interplay between systems and policies can be evaluated. Accordingly, this framework fosters the work to identify the best-value approach, and thereby promote uniform practices, procedures, and airplane equipage globally."

## Processing metadata

- **Read depth:** fully read (all 8 pages; Figures 1–3 described from the text, not viewed)
- **Date processed:** 2026-12-01
