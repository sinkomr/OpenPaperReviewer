# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped: C-CONTROLS 2 (randomization and blinding; not meaningful for a delay scan); C-STATISTICS 2 (no significance tests).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or fully described? | C-AVAILABILITY | whole paper |
| P-2 | Do chirp, gap, delay shift and model outputs carry uncertainties? | C-UNCERTAINTY | Figs. 2-4, S4 |
| P-3 | Are delay axis, intensity and field calibrations described? | C-UNCERTAINTY | pp. 2, 11 |
| P-4 | Is there a control in which each claimed effect should be absent? | C-CONTROLS | Figs. 2, 4, S1 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 4-5 |
| P-6 | Are processing steps (normalization, envelope fit, moments) described and robust? | C-PROCESSING | Figs. 2, 4 |
| P-7 | Is evidence proportional, with independent lines, and conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values agree between main text, captions, supplement and figures, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-9 | Is the number of scans or samples stated, and analysis choices disclosed? | C-STATISTICS | methods |
| P-10 | Is the sign and zero of the two-color phase fixed, and is the map from optimal phase to emission time taken from a model? | ad hoc: two-color HHG (Vampa et al., arXiv:1605.06345; Dudovich et al. 2006) | Figs. 2, 3d |
| P-11 | Is the second harmonic shown to be perturbative (even/odd ratio, its intensity dependence)? | ad hoc: two-color HHG (arXiv:1605.06345) | Fig. S1 |
| P-12 | Is the field inside the sample used in the model, including reflection losses? | ad hoc: solid HHG (arXiv:1605.06345) | p. 3 |
| P-13 | Is carrier-induced dephasing tested by changing the carrier density (intensity or pre-excitation)? | ad hoc: HHG dephasing (Heide et al., Optica 9, 512; Wang et al., Nat. Commun. 8, 1686) | Fig. 4 |
| P-14 | Do the semiclassical inputs reproduce the stated experimental conditions and the stated outputs? | ad hoc: trajectory analysis (Murakami et al., PRB 103, 035110) | Fig. 3, SI II |

Techniques with ad hoc items: two-color high-harmonic spectroscopy, high-harmonic dephasing analysis, semiclassical trajectory modelling.

## Part B: Reference triage

| Ref | Role; where cited | Record check | Notices | Priority |
|---|---|---|---|---|
| [62] Murakami 2021 | theoretical basis of the model; p. 3, SI | matches | none seen | high |
| [33] Dudovich 2006 | basis of the two-color method; p. 2, SI | matches | none seen | medium |
| [34] Vampa 2015 | basis of the method; p. 2 | matches | correction (doi:10.1038/nature20809), content not read | medium |
| [78] Vampa 2016 | method precedent; p. 2 | matches (year not in the list entry) | none seen | medium |
| [79] Luu 2018 | four-per-cycle modulation; p. 2 | matches | none seen | medium |
| [67] Murakami 2025 | long-trajectory suppression by interchain hopping; p. 4 | matches | none seen | medium |
| [39] Brown 2024 | long-trajectory suppression; p. 4 | matches | none seen | medium |
| [70] Heide 2022 | carrier-induced dephasing; p. 4 | matches | none seen | medium |
| [90] Wang 2017 | carrier-induced dephasing; p. 4 | matches | none seen | medium |
| [71] Purschke 2025 | dephasing; pp. 2, 4 | matches (year not in the list entry) | none seen | medium |
| [84] Zaliznyak 1999 | material properties; p. 2 | matches | none seen | medium |
| [85] Zaliznyak 2004 | material properties; p. 2 | matches | none seen | medium |
| [86] Hammerath 2014 | material properties; p. 2 | mismatch: compound printed as Sr1.9Ca0.1CuO2, record title says Sr1.9Ca0.1CuO3 | none seen | medium |
| [57] Ikeda 2025 | prior HHG in correlated materials; p. 1 | matches | none seen | low |

Background, low priority, record not checked except where a DOI or arXiv id was looked up: [1]-[32], [35]-[38], [40]-[56], [58]-[61], [63]-[66], [68], [69], [72]-[77], [80]-[83], [87]-[89], [91]. Looked up and matching: [1], [58], [87], [88]. Lookups of [30] and [82] failed (rate limit, timeout); the arXiv text of [82] opened.

Incomplete or placeholder citations: none found. The CT gap of 2.1 eV (p. 2) carries no citation at that sentence.

Uncited relevant work: optical study of SrCuO2 (Popovic et al., Phys. Rev. B 63, 165105 (2001); arXiv:cond-mat/0101302), which reports gap features of 1.42 and 1.77 eV in the parent compound, relevant to the gap assigned here.
