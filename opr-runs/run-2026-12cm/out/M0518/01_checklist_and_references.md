# Checklist and reference triage

## Part A: Checklist

Techniques: low-temperature magneto-PL with circular polarization (ad hoc items), gate-dependent PL, twist-angle series with SHG and reflectivity (ad hoc item), DFT. No ad hoc items for gating or DFT.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY 1 | p. 9 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2d, 3, 4c |
| P-3 | Do samples and values agree everywhere, and are all samples listed with data? | C-CONSISTENCY 1 | devices, twist angles |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | g factors, 2.4 T, doping |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 1, 2 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | monolayer WS2 region |
| P-8 | Was anything done against expectation bias? | C-CONTROLS 2 | twist series |
| P-9 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Figs. 3, 4 |
| P-10 | Is each processing step described? | C-PROCESSING 1 | peak fits |
| P-11 | Are unprocessed data shown? | C-PROCESSING 2 | Figs. 2, 4 |
| P-12 | Do features survive other processing choices? | C-PROCESSING 3 | splitting, polarization |
| P-13 | Do conclusions match results in strength? | C-EVIDENCE 3 | abstract, Discussion |
| P-14 | Is there an independent second line of evidence? | C-EVIDENCE 2 | headline claims |
| P-15 | Are the number of devices and the unit of replication stated? | C-STATISTICS 1 | Fig. 4c |
| P-16 | Are effect sizes given with uncertainties? | C-STATISTICS 2, C-UNCERTAINTY 1-2 | all quantities |
| P-17 | Are exclusions and selection disclosed? | C-STATISTICS 3 | twist series |
| P-18 | Is the scatter in keeping with the method? | C-STATISTICS 4 | Figs. 2d, 3, 4c |
| P-19 | Is instrument calibration described? | C-UNCERTAINTY 3 | spectrometer, polarization optics |
| P-20 | Is the valley Zeeman splitting and g factor consistent with established values for WS2? | ad hoc: Stier et al. [C-008], Zinkiewicz et al. [C-009] | Fig. 2d |
| P-21 | Is valley polarization of the excitation shown by co- versus cross-polarized detection, PC = (Ico - Icross)/(Ico + Icross)? | ad hoc: Das et al. [C-012] | Fig. 3 |
| P-22 | Is the Zeeman-driven population imbalance separated from the proposed spin-dependent transfer? | ad hoc: unverified judgement | Fig. 3 |
| P-23 | Does the momentum-matching argument use folding by the CrSBr reciprocal lattice? | ad hoc: unverified judgement (Bloch momentum conservation) | Fig. 4d |

Dropped: C-EVIDENCE 1 (no tier-3 claim); C-EVIDENCE 4 is covered by P-20.

## Part B: Reference triage

Record checks by `verify_citations.py` (Crossref) on all 37 entries: 35 match; refs 28 (2019 volume, record year 2018) and 32 (no year printed) differ in year only. Notices: corrections on refs 2, 10 and 18; none is leaned on for a number.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 21 Serati de Brito 2023 | prior work, support for the type-III and limited-coupling statement | p. 2-3, p. 5 | matches | none | high (main support of A-10, B-07) |
| 22 Beer 2024 | same | p. 2-3, p. 5 | matches | none | high |
| 23 de Toledo 2025 | same | p. 2-3, p. 5 | matches | none | high |
| 24 Huang 2025 | same | p. 2-3, p. 5 | matches | none | high |
| 25 Zinkiewicz 2021 | assigning doping from trion intensities; comparison for g | p. 4 | matches | none | medium |
| 26 Das 2024 | same | p. 4 | matches | none | medium |
| 28 Koperski | sign of the K/K' shifts | p. 6 | year differs | none | medium |
| 3 Wang 2018 | splitting reflects local field | p. 4 | matches | none | low |
| 11 Wilson 2021 | CrSBr magneto-optics, determination of axes | p. 2, p. 7 | matches | none | medium |
| 27 Xu 2014 | spin-valley locking | p. 5 | matches | none | low |

Background, low priority: refs 1, 2, 4-10, 12-20, 29-37.

Incomplete citations in the text: none. The g factor of about 4.8 is compared with "previous reports" with no reference.

Uncited work a reader would expect: a source for the CrSBr band anisotropy and effective masses on which the twist argument rests, for example Klein et al., arXiv:2205.13456 [C-005].
