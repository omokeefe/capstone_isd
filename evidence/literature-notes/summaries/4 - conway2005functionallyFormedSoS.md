# Towards a Functionally-Formed Air Traffic System-of-Systems

- **File:** `evidence/sources/Towards_a_functionally-formed_air_traffic_system-of-systems.pdf` (6 pp, IEEE Xplore copy)
- **Bib key:** `conway2005functionallyFormedSoS`
- **Authors:** Sheila R. Conway (Old Dominion University / NASA Langley), Maria C. Consiglio (NASA Langley Research Center)
- **Year:** 2005
- **Venue:** 2005 IEEE International Conference on Systems, Man and Cybernetics, Waikoloa, HI, 10–12 Oct 2005, vol. 4, pp. 3167–3172
- **DOI:** 10.1109/ICSMC.2005.1571633 (from an IEEE-derived record and NASA NTRS 20050239996)

## What it is

A short position paper. It describes air traffic management (ATM) by its functions rather than by its actors or facilities, then asks, for each function, whether its nature favors a centralized or a distributed form. The argument borrows from distributed-computing theory (mutual exclusion over a shared resource, asynchronous subsystems, no global control, decentralized data) and from Beer's viable system model. Its one example is NASA's SATS Higher Volume Operations concept at non-towered airports (automated sequencing at the airport, self-separation in the air). No data or model of its own; the SATS capacity figure is quoted from another paper.

## Why it's valuable, and to what

- **The SoS framing of the report (Section 1, System Identification; §6 decomposition).** It is a citable source for three framing claims the project makes:
  - ATM is itself a system of systems that gives "operational control for the larger ATS" (p. 2), and today's NAS is "not a 'system-of-systems' as commonly defined in the literature, but rather a collection of poorly integrated legacy elements" (p. 1).
  - The constituents "operate for their own purposes, optimizing or 'gaming the system' in accordance with their own set of criteria which may or may not overlap with those of others" (p. 1). That is the myopic-optimization premise of §9 in one sentence.
  - "Decentralized data: no single subsystem has complete knowledge about the system at any given time" (p. 3), with the example that the dispatcher holds company information (gate availability) that the controller and others do not. This backs the information gap behind SN-AIR-05 → SLR-INF-02 (D-019).
- **The experiment's conflict-resolution case (§11–§13).** It separates **separation** (a safety constraint that "offers no strategy to resolve conflicts"), **spacing** (one aircraft holds an interval to another; responsibility "lies largely with ATC" because aircraft have little data about each other) and **collision avoidance** (TCAS, very short horizon). It also notes that resolving a conflict looks centralized from the pilot's seat but is "distributed amongst many localized control facilities and controllers, with little coordination related to this function" from the NAS view (p. 4). And: aircraft can fly "more efficient altitude profiles" but "are unable to utilize these functions in ATC operations"; a user request for a more fuel- and time-efficient altitude is "still the exception rather than the rule" (p. 2). Together these support the experiment's premise that today's resolution choice ignores the airline's cost.
- **Architecture method (§10).** "Form follows function": define the SoS's functions first, then an idealized form, then morph it under practical constraints into interfaces between member and legacy systems (p. 5). This is close to the project's own function-before-allocation sequence and could be cited for it. Its closing rules of thumb (shared high-demand resources favor central mediation; optimization over sizable resources favors distributed, local action; very short-period functions such as collision avoidance need distributed, autonomic handling; many functions are best done locally with central oversight) are a ready vocabulary for saying where in the architecture a decision sits.
- **Stakeholder / objective ontology (§7–§9):** the functional list (regulate scheduled over-demand, regulate dynamic over-demand, route planning and hazard avoidance, sequencing, separation, spacing, collision avoidance) is an alternative to the actor-based view and names which actor does each today (e.g. route planning is "the lion's share" of pilots and dispatchers).
- **Literature review:** SoS-in-ATM framing alongside `delaurentis2005sosTransportation` and `viswanathan2010atcFeedbackFramework` (which cites this paper as its ref. 14). Not tied to a to-do §2–§4 topic.
- **Glossary / terminology:** "spacing" as distinct from "separation" may be worth a glossary line if the report uses both.

## Rating

**4/5.** Strong supporting. Short and argued rather than tested, but it says several things the project needs to say, in citable form: the constituents optimize for their own criteria, no constituent has the whole picture, and today's conflict resolution is uncoordinated and blind to the airline's preferred profile. Its function-first view also fits the project's method. Not a 5: it is a 2005 conference position paper with no evidence of its own, and its design example (SATS HVO at small airports) is outside the study.

## Flags

- **Bib detail.** The last page (3172) is inferred from the 6-page length; the record seen gave only the first page, 3167.
- **Not a duplicate.** Cited by `viswanathan2010atcFeedbackFramework` (ref. 14), which the owner found it through. Different argument: Viswanathan models the existing hierarchy as feedback loops; Conway argues from functions toward a redistributed form.
- **Distributed-ATC advocacy.** The paper leans toward redistributing ATC functions (free flight, self-separation). The project models today's NAS plus a bounded information-sharing improvement, not free flight; cite it for its framing and function list, not as support for distributed separation.
- No digital highlights, comments or ink in the PDF.

## Processing metadata

- **Read depth:** fully read (all 6 pages)
- **Date processed:** 2026-12-01
