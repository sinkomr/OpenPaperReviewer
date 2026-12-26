# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns. No core card dropped. Techniques: sputtered trilayer growth, sidewall-spacer lithography, dc I-V of tunnel junctions, wet-etch robustness test. Ad hoc items are written for the last two and for growth.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind Figs. 2–4 and Table 1 available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described enough to repeat? | C-AVAILABILITY | Sec. 3 |
| P-3 | Do quantities carry uncertainties, propagated? | C-UNCERTAINTY | Table 1, Fig. 3 |
| P-4 | Are thickness, area and bias calibrations described? | C-UNCERTAINTY | Sec. 2–3 |
| P-5 | Is there a control for the BHF comparison, and are alternatives tested? | C-CONTROLS | Fig. 4 |
| P-6 | Is every processing step (Vg, RN, Rsg extraction, fit) described? | C-PROCESSING | Sec. 3 |
| P-7 | Is each headline claim backed by evidence of matching strength and scope? | C-EVIDENCE | Abstract, Sec. 4 |
| P-8 | Do values agree between text, table and figures, and recompute? | C-CONSISTENCY | Table 1, Figs. 2–4 |
| P-9 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 4 |
| P-10 | How many junctions, chips and wafers, and how were the shown ones chosen? | C-STATISTICS | Sec. 3 |
| P-11 | Is structural evidence of epitaxy given (XRD, TEM)? | ad hoc, benchmark ref 22 (C-001) | Title, Sec. 2 |
| P-12 | Is Rsg/RN given across the whole claimed Jc range, at a stated voltage and temperature? | ad hoc, benchmark ref 22 (C-001) | Table 1, abstract |
| P-13 | Are actual junction sizes extracted (e.g. 1/RN against area) and near qubit scale? | ad hoc, benchmark ref 29 (C-002) | Sec. 3 |
| P-14 | Are BHF time and removal of SiO2 documented (e.g. SEM after etch)? | ad hoc, benchmark ref 29 (C-002) | Fig. 4 |
| P-15 | Is edge attack tested on junctions small enough to show it? | ad hoc, benchmark ref 40 (C-004) | Fig. 4 |

## Part B: Reference triage

Records were looked up with `verify_citations.py`: 41 of 42 match. Ref 8 differs only in how the collective author is given; its record carries a correction (doi:10.1038/s41586-026-10559-8); it is background. The correction (opened in Phase 7, C-018) changes labels in its Fig. 3a only, and no claim depends on it.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 22 | Benchmark for gap, leakage, barrier height; sole prior work for Jc range and epitaxy | Intro, Sec. 3 | matches | high |
| 29 | Prior NbN process; BHF removal of SiO2 | Intro | matches | high |
| 30 | Prior NbN qubit process; BHF | Intro, Sec. 3 | matches | high |
| 35 | Source of the spacer process; BHF at end | Intro, Sec. 3 | matches | high |
| 40 | Edge attack of Al barrier; high-Jc transmon | Sec. 3 | matches | high |
| 1 | Transmon Jc and frequency formula | Sec. 3 | matches | medium |
| 26, 27 | MgO substrate loss | Intro | matches | medium |
| 41, 42 | Jc ≈ 1 A/cm² for merged-element transmons | Sec. 3 | matches | medium |
| 23, 25, 31, 32 | Prior coherence times | Intro | matches | medium |
| 36, 37 | Spacer structures | Intro | matches | low |
| 2–9, 10–21, 24, 28, 33, 34, 38, 39 | background, low priority (ref 8: correction notice) | Intro, Sec. 3 | match | low |

Incomplete or placeholder citations: none found. Uncited work: none named beyond what the paper already lists.
