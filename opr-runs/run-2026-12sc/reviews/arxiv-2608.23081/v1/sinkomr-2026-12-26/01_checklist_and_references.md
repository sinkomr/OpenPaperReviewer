# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: dc resistivity; DFT and DFT+U relaxation; symmetry analysis; partial charge densities; semiclassical Boltzmann transport. Ad hoc items are written for DFT, symmetry and Boltzmann transport. Dropped core items: C-CONTROLS 2 (blinding and randomisation do not apply to a calculation).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | Fig. 2, structures |
| P-2 | Are code settings enough to repeat? | C-AVAILABILITY | Sec. II |
| P-3 | Do numbers carry uncertainties or convergence estimates? | C-UNCERTAINTY | Tables I-IV |
| P-4 | Are calibration and measurement procedure described? | C-UNCERTAINTY | Fig. 2 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | Secs. IV |
| P-6 | Are ordinary alternatives tested? | C-CONTROLS | T*, resistivity contrast |
| P-7 | Is each processing step described? | C-PROCESSING | Fig. 2 dashed lines, Fig. 5 isosurfaces |
| P-8 | Do conclusions match specific results? | C-EVIDENCE | abstract, Sec. V |
| P-9 | Is there more than one line of evidence? | C-EVIDENCE | headline claims |
| P-10 | Are values beyond established limits or measurements accounted for? | C-EVIDENCE | gaps |
| P-11 | Same values and samples everywhere? | C-CONSISTENCY | text vs tables |
| P-12 | Can quoted numbers be recomputed? | C-CONSISTENCY | ratios, Appendix A |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 5, 6, 8 |
| P-14 | Separate panels, separate data? | C-CONSISTENCY | Fig. 8, Fig. 2 |
| P-15 | Is the number of samples stated? | C-STATISTICS | Fig. 2 |
| P-16 | Is sensitivity to U shown and U chosen against experiment or prior work? (benchmark C-001, C-002) | ad hoc, DFT | Table I |
| P-17 | Are computed gaps and moments compared with experiment? (benchmark C-002, C-003) | ad hoc, DFT | Table I |
| P-18 | Is spin degeneracy or splitting argued from spin-space-group symmetry? (benchmark C-018) | ad hoc, symmetry | Fig. 4 |
| P-19 | Are relaxed symmetries robust to starting structure and tolerance? (benchmark C-004, unverified judgement where no source applies) | ad hoc, DFT | Table I, IV |
| P-20 | Is constant-relaxation-time transport at fixed energy used only for what it can give? (benchmark C-019) | ad hoc, Boltzmann | Table II |

## Part B: Reference triage

Record check by identifier lookup (verify_citations.py). All records with a DOI match except those noted. No notices reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1] Takahashi 2015 | BaFe2S3 stripe order | pp. 1, 3 | matches | high |
| [3] Yamauchi 2015 | T* anomaly, resistivity | p. 1 | matches | medium |
| [5] Takubo 2017 | XAS anisotropy above TN | p. 1 | matches | medium |
| [7] Iwasaki 2025 | ARPES splitting | p. 1 | matches | medium |
| [8] Svitlyk 2013 | Ts1, Ts2 | p. 1 | matches | medium |
| [9] Aoyama 2019 | Pmn21 structure, orbital model | pp. 1-3 | matches | high |
| [13] Nambu 2012 | Block-B order | pp. 1-3 | matches | high |
| [14] Takubo 2025 | REXS on BaFe2S3 | p. 1 | matches | medium |
| [24] Zheng 2020 | Pm and Pmn21 starting structures | pp. 2, 8, 9 | matches | high |
| [29] Zheng 2018 | Cmcm structure of BaFe2S3 | p. 4 | matches | medium |
| [30] Aoyama and Ohgushi 2026 | hole carriers | p. 6 | matches | medium |
| [10] Weseloh 2022 | Pm symmetry | p. 1 | DOI not given; read as arXiv:2202.10039 | medium |
| [18] Dong 2014 | block order theory | p. 2 | matches | medium |
| [25] "Togo et al." | spglib | p. 3 | mismatch: cited as npj Comput. Mater. 10, 94 (2024); the spglib paper is Sci. Technol. Adv. Mater. Methods 4, 2384822 (2024) [C-011] | low |

Background, low priority, records match: [2], [4], [6], [11], [12], [15], [16], [17], [19]-[23], [26]-[28], [31].

Incomplete citations: Fig. 2 has no source or methods; "Aoyama et al." in Appendix C points to a pattern "shown in Fig. 1(c)" without a reference number.

Relevant work not cited: Suzuki, Arita and Ikeda, PRB 92, 085116 (2015), a GGA study of BaFe2S3 [C-002]; Zhang et al., PRB 97, 045119 (2018), a DFT study of BaFe2Se3 that adopts pure GGA [C-001]. A reader would expect both because they bear directly on the choice of U.
