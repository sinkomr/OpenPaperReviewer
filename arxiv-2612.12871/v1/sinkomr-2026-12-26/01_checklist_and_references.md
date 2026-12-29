# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply; no core item was dropped (blinding in P-6 is of limited relevance to instrument-read quantities). Techniques: PE-ALD deposition; ms-FLA; DHM, PUND and endurance cycling; small-signal C–V; GIXRD; STEM/EDS. Ad hoc items are written for PUND/endurance, C–V memory window, and GIXRD.

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the results available? | C-AVAILABILITY 1 | SI, whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | Methods |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | 2Pr, Ec, CMW, FWHM |
| P-4 | Are uncertainties carried into ratios? | C-UNCERTAINTY 2 | 25%, 15%, 66%, 10% |
| P-5 | Are instrument calibrations and geometry described? | C-UNCERTAINTY 3 | area, thickness |
| P-6 | Is there a control, and protection against selection? | C-CONTROLS 1–2 | SS reference, device choice |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | NL1 advantage |
| P-8 | Is every processing step described? | C-PROCESSING 1 | GIXRD, normalization |
| P-9 | Is unprocessed data shown? | C-PROCESSING 2 | GIXRD, PUND |
| P-10 | Do features survive reasonable processing choices? | C-PROCESSING 3 | monoclinic fit |
| P-11 | Is evidence in proportion to each claim? | C-EVIDENCE 1 | all |
| P-12 | Is there a second independent line of evidence? | C-EVIDENCE 2 | NL1 advantage |
| P-13 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusion |
| P-14 | Does any value exceed known limits? | C-EVIDENCE 4 | 2Pr, permittivity |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | percentages, offsets |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Fig. 2, 3, 6 |
| P-18 | Do separate measurements show separate data? | C-CONSISTENCY 4 | figures |
| P-19 | Are sample size and unit of replication stated? | C-STATISTICS 1 | Fig. 2–6 |
| P-20 | Are effect sizes given with spread? | C-STATISTICS 2 | comparisons |
| P-21 | Are selection and exclusion rules disclosed? | C-STATISTICS 3 | devices, images |
| P-22 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 3, 4 |
| P-23 | Are switching loops separated from leakage (PUND or equivalent) before 2Pr is quoted? | ad hoc (benchmark: J. F. Scott, J. Phys.: Condens. Matter 20, 021001) | Fig. 2, 3, 4 |
| P-24 | Does the stress and read voltage switch the capacitor far enough for endurance to mean full-switching endurance? | ad hoc (unverified judgement; compare with the paper's Fig. 3a) | Fig. 4 |
| P-25 | Is the read bias of the capacitive window shown not to disturb the state, on more than one device? | ad hoc (benchmark: ref. [34]) | Fig. 5 |
| P-26 | Are overlapping o/t and monoclinic reflections handled with every expected monoclinic line? | ad hoc (unverified judgement) | Fig. 6 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 34 references with a DOI found by title search: all 34 matched on first author and year (titles with markup were compared by eye). Ref. [15] (thesis) has no identifier: not checked. Ref. [19] was found later (doi:10.1038/s41467-025-61758-2): matches by title and first author. Notices: ref. [10] carries a publisher correction (doi:10.1038/s41578-022-00443-y); no claim leans on [10] for a number. No retraction seen.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [17] | sole support: ms-FLA comparable to RTA | Introduction | matches | high |
| [33] | basis for linking 2Pr/Ec to CMW; CMW definition | Results, Fig. 5 text | matches | high |
| [14] | thickness/starting-layer dependence | Introduction, Results | matches | high |
| [25] | prior capacitor result on same platform | Introduction | matches | high |
| [6], [12] | platform gives capacitive readout | Introduction | matches | high |
| [28] | programmable capacitance states | Introduction | matches | medium |
| [34] | CMW definition; read bias | Results | matches | medium |
| [35], [36] | mechanism for NL2 stability | Discussion | matches | medium |
| [21] | starting layer, sublayer thickness | Discussion | matches | medium |
| [20], [22], [24] | sublayer dependence | Introduction, Results | matches | medium |
| [16], [29], [31], [32] | wake-up and fatigue mechanisms | Results | matches | medium |
| [26], [27] | WOx interlayers; cited with CMW | Introduction | matches | low |

Background, low priority: [1]–[5], [7]–[11], [13], [15], [18], [19], [23], [30] (none with a mismatch; [10] has the correction above).

Incomplete or placeholder citations: none found.

Relevant uncited work: none named.
