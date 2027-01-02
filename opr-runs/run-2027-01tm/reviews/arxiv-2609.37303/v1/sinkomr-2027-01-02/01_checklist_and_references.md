# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis choices available? | C-AVAILABILITY | Raman fits, EDS |
| P-2 | Do reported quantities carry defined uncertainties, propagated into ratios? | C-UNCERTAINTY | Fig. 5, Table S1 |
| P-3 | Is the calibration of Raman and EDS described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison where the effect should be absent (bare substrate, source, thick reference)? | C-CONTROLS | Raman, EDS |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Headline interpretations |
| P-6 | Is every fitting step described and robust? | C-PROCESSING | Figs. 4, 5, S3 |
| P-7 | Does evidence match the size of each claim, with independent lines? | C-EVIDENCE | H3, H5 |
| P-8 | Do conclusions match results? | C-EVIDENCE | Conclusion |
| P-9 | Same samples and values everywhere? | C-CONSISTENCY | Thickness range, Fig. 5c vs Table S1 |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | R², ratios, averages |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4, 5 |
| P-12 | Are separate panels separate data? | C-CONSISTENCY | Figs. 4, S2, S3 (Fig. S2c is replotted as the top panel of Fig. 4, which is expected) |
| P-13 | Sample size, unit of replication, number of growth runs? | C-STATISTICS | All trends |
| P-14 | Do scatter and fit quality fit the measurement? | C-STATISTICS | Fig. 5c |
| P-15 | SEM-EDS: is the analysed volume confined to the platelet, are substrate elements and peak overlaps handled, and is the quantification adequate to state a formula? | ad hoc (C-011, Newbury and Ritchie 2012) | Table S1 |
| P-16 | Raman: is laser-induced damage or segregated Te excluded as the source of 120–140 cm⁻¹ bands? | ad hoc (C-006, Manjón et al. 2021) | Figs. 4, S3 |
| P-17 | Raman: can the claimed substrate signal pass through the film, given its absorption at 633 nm? | ad hoc (C-001, Ermolaev et al. 2023) | H3 |
| P-18 | Is the phase of the grown platelets identified by a structural method? | ad hoc (unverified judgement) | H1, H9 |

Techniques used: vapor transport growth, AFM, SEM-EDS, micro-Raman, XRD (source only). Ad hoc items were written for SEM-EDS and micro-Raman, and one for phase identification. Dropped: expectation-bias item of C-CONTROLS (no blinded design applies) and effect-size/threshold item of C-STATISTICS (no significance tests).

## Part B: Reference triage

All 49 references were looked up by identifier (verify_citations.py): 48 match their records (no correction or retraction reported); [26] does not: it is cited as J. Cryst. Growth 483 (2018) with a ResearchGate DOI (10.13140/RG.2.2.10879.5176) that the DOI registry does not know.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [33] Livneh and Spanier | basis for MoS2 band assignments | p. 5, Table 1 | matches | high |
| [21] Tu et al. | BSTS growth on mica; "three peaks" | pp. 2, 5 | matches | high |
| [30] German et al. | disorder-activated modes, mode agreement | pp. 5, 9 | matches | high |
| [43] Sharma et al. | two-component Eg | p. 9 | matches | high |
| [37] Kahn et al. | incongruent sublimation of Bi2Te3 | pp. 7, 12 | matches | high |
| [47] Noro et al. | Bi2Se3 less volatile than Bi2Te3 | p. 13 | matches | medium |
| [22] Abdelrahman et al. | Se shift of A21g; CVT growth | pp. 2, 13 | matches | medium |
| [38] Hammo et al. | Bi2Te3/MoS2 thickness range | p. 7 | matches | medium |
| [24], [31], [45] | thickness-dependent shifts | p. 10 | match | low |
| [29], [46] | shift directions, mode descriptions | pp. 10, 13 | match | low |

Background, low priority, records match: [1]–[20], [23], [25], [27], [28], [32], [34]–[36], [39]–[42], [44], [48], [49].

Incomplete or placeholder citations in the text: none found. [6] has a stray bracket in the list. Relevant work not cited: none named.
