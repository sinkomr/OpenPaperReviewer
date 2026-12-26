# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped: C-CONTROLS "protection against expectation" (instrument characterisation, no subjects); C-EVIDENCE tier-3 item (no tier-3 claim). Techniques with ad hoc items: balanced-amplifier port-isolation measurement; parametric-amplifier characterisation.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties? | C-UNCERTAINTY | Figs. 3–5 |
| P-3 | Are calibrations and reference planes described? | C-UNCERTAINTY | Figs. 2–5, 7 |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 3 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Secs. 3.3, 4 |
| P-6 | Is every processing step (averaging, loss correction) described? | C-PROCESSING | Figs. 4, 5, 7 |
| P-7 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | abstract, Sec. 5 |
| P-8 | Do values agree across text, figures and appendices? | C-CONSISTENCY | Secs. 3, 4, 6 |
| P-9 | Do derived numbers follow from their inputs? | C-CONSISTENCY | App. 6.2, Eq. 33 |
| P-10 | How many devices and repeats? | C-STATISTICS | Sec. 3 |
| P-11 | Are port leakages measured for signal and idler frequencies separately, with the method stated? | ad hoc (benchmark: Longden et al. 2024, balance tolerances, C-004) | Figs. 4, 7 |
| P-12 | Is balance compared with the hybrid and TWPA tolerances needed for the stated rejection? | ad hoc (C-004) | Sec. 4.1 |
| P-13 | Is added noise measured for a low-noise claim? | ad hoc (benchmark: Eom et al. 2012, C-005) | Sec. 5 |
| P-14 | Is gain-ripple behaviour tied to measured reflections at matched operating points? | ad hoc (C-005) | Sec. 4.2 |

## Part B: Reference triage

Records were looked up with `verify_citations.py` on DOIs found by a Crossref bibliographic search (the paper prints no DOIs). "matches" means first author and year agree.

| Ref | Role; where cited | Record | Notices | Priority |
|---|---|---|---|---|
| [16] Longden 2024 | theoretical basis, proposal; Secs. 1, 2 | matches | none | high |
| [31] Renberg Nilsson 2024 | support for balanced architecture; Sec. 1 | matches | none | high |
| [34] Mantegazzini 2023 | support for the improvement route; Sec. 4.1 | matches | none | medium |
| [33] Klimovich 2024 | device design, film variation; Sec. 4.1, App. 6.1 | matches | none | medium |
| [4] Eom 2012 | TWPA performance; Sec. 1 | matches (record surname "Ho Eom") | none | medium |
| [1] Petrovnin 2024 | TWPA attributes; Sec. 1 | matches | none | medium |
| [2] Rodrigues 2024 | TWPA attributes; Sec. 1 | matches | none | medium |
| [3] Frasca 2024 | TWPA attributes; Sec. 1 | matches | correction on the record | medium |
| [20] Brookes 2021 | idler separation benefit; Sec. 1 | matches | none | medium |
| [21] Mercier de Lépinay 2019 | idler separation benefit; Sec. 1 | matches | none | low |
| [29] Abdo 2013 | two-mode applications; Sec. 1 | mismatch: PRX 3 031001 is by Abdo, Sliwa, Frunzio and Devoret, not Abdo, Kamal and Devoret | none | low |
| [32] Hougland 2025 | pump filtering remark; Sec. 1 | matches | none | medium |
| [14] Tan 2024 | mm-wave extension; Sec. 1 | matches | none | low |

Background, low priority, records match (first author, year): [5]–[13], [15], [17]–[19], [22]–[28], [30], [35]. Notice: [11] carries a correction on its record.

Incomplete or placeholder citations: none found. [17] is listed without volume or article number.

Relevant work not cited: none identified that could be verified.
