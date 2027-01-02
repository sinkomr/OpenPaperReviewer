# Phase 1: Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: magnetotransport / anomalous Hall loop analysis (P-5, P-6, P-8, P-11), XRR (P-7), XRD and STEM defect analysis (P-9). No core card was dropped; the blinding part of C-CONTROLS does not apply. Figure-duplication (C-CONSISTENCY 4) was looked at and no repeated panels were seen beyond the intended replotting of 2 K data.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Do quoted and plotted values carry uncertainties, and does the scatter fit the measurement? | C-UNCERTAINTY, C-STATISTICS | Table 1, Fig. 4 |
| P-2 | Is every processing step (antisymmetrization, background fit) described consistently with the data? | C-PROCESSING | p. 6, Fig. S3 |
| P-3 | Do the features survive reasonable changes of the background or fit window, and are raw data shown? | C-PROCESSING | Fig. S3 |
| P-4 | Are there replicate films and a control that separates parity from film-to-film differences? | C-CONTROLS, C-STATISTICS, C-EVIDENCE | Figs. 3, 4 |
| P-5 | Is a multi-component Hall loop decomposed, and are alternative origins of each component tested? | ad hoc (C-005, C-001) | Figs. 3b, 4 |
| P-6 | Are carrier density, sheet resistance and defect content given for each transport film? | ad hoc (C-001) | Methods, Figs. 3, S3 |
| P-7 | Is each XRR thickness given with a fit uncertainty, and is the integer assignment within it? (unverified judgement) | ad hoc | Table 1, Fig. S2 |
| P-8 | Is the ordering temperature of each film fixed by an independent signature, such as an R(T) anomaly? | ad hoc (C-001) | pp. 7-8 |
| P-9 | Is the intergrowth or defect limit from XRD/STEM quantified for the films measured? | ad hoc (C-003) | Fig. 2 |
| P-10 | Is each conclusion and outlook matched by a result? | C-EVIDENCE | Abstract, p. 9-10 |
| P-11 | Is the Hall sign convention relative to magnetization stated, and compared like for like with prior work? | ad hoc (C-001, C-004) | p. 9 |
| P-12 | Do text, figures, captions, supplement and reference numbers agree? | C-CONSISTENCY | throughout |
| P-13 | Are data and analysis code available? | C-AVAILABILITY | Data Availability |

## B. Reference triage

Record check: 39 references with a DOI were looked up with verify_citations.py (38 in one run plus [42]) and all match; no retraction or correction notice was reported for them.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [38] Zhao 2021 | comparison for sign; source of defect TC | pp. 8-9 | matches | high |
| [19] Lapano 2020 | growth recipe, temperature window | pp. 3-5 | matches | high |
| [20] Mazza 2022 | growth recipe; surface-driven sign | p. 3 | matches | high |
| [25] Bansal 2011 | step-flow growth analogy | p. 6 | matches | medium |
| [40] Tai 2022 | two-component AHE (p. 8 group [22,38,41] and background) | list | matches | medium |
| [27] Yang 2021, [31] Chen 2024, [29] Li 2024 | even-odd behaviour | p. 7, p. 9 | matches | medium |
| [22] Zhu 2024 | two temperature dependences | pp. 5, 8 | matches | medium |
| [36] Lian 2025 | spin-flop onset near 2 T | p. 7 | matches | medium |
| [23] Björck 2007 | GenX software; also cited for the growth window | p. 5 | matches | low |

Background, low priority (records match): [1]-[18], [22] and [26]-[37], [39], [41], [42], [43] other than those above. [21] (supplement), [24], [44], [45] (books and chapters) have no DOI in the list and were not checked.

Incomplete citations: [21] reads "supplementary material, (n.d.)"; the data statement and supplement carry "[URL will be inserted by publisher]"; p. 9-10 "previous studies suggest" has no citation.

Relevant work not cited: none named.
