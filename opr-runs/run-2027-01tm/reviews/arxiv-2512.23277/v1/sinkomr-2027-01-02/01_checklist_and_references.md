# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis code or detail sufficient to repeat? | C-AVAILABILITY | Methods |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY | gaps, ξ, positions |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | resolution, bounds |
| P-5 | Is calibration of distance, height and bias described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | edge states |
| P-7 | Were selection effects guarded against? | C-CONTROLS | representative data |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | headline interpretations |
| P-9 | Is every processing step described? | C-PROCESSING | maps, normalized spectra |
| P-10 | Are unprocessed data available? | C-PROCESSING | Fig. 4g |
| P-11 | Do features survive other processing choices? | C-PROCESSING | Fig. 4g |
| P-12 | Is evidence strong enough for tier-3 claims? | C-EVIDENCE | abstract |
| P-13 | Is there more than one independent line of evidence? | C-EVIDENCE | topology |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-15 | Does any value pass an instrumental or theoretical limit? | C-EVIDENCE | "< 4 meV" |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | text vs figures |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | resolution, spacing |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2–4 |
| P-20 | Are sample numbers stated? | C-STATISTICS | "all types" |
| P-21 | Are conclusions based on sizes with uncertainties? | C-STATISTICS | gap bound |
| P-22 | Are choices of what to show disclosed? | C-STATISTICS | representative steps |
| P-23 | Does scatter fit the measurement? | C-STATISTICS | spectra, decay fit |

Ad hoc items. Techniques: STM/STS at step edges; DFT topological classification; comparison with ARPES. Items were written for all three.

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-24 | Are tip double images and convolution excluded? | unverified judgement | bilayer steps |
| P-25 | Is energy resolution the FWHM including lock-in modulation and temperature? | [C-001] | Methods, Fig. 4g |
| P-26 | Is topological character of step states tested beyond in-gap DOS (field, geometry, spin)? | [C-005] | monolayer and bilayer |
| P-27 | Is the spin gap shown for the spin Chern number? | [C-007] | Fig. 4k,l |
| P-28 | Is the classification robust to functional and structure? | [C-006] | Methods |
| P-29 | Is the side-surface gap compared with measured values? | [C-002], [C-003] | Fig. 4i |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references below.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 53 Huang (PRX 2021) | gap comparison; α topology | pp. 3, 5 | matches | none | high |
| 54 Yoon (arXiv 2020) | α topology, structure | pp. 3, 4 | matches | none | high |
| 35 Lin (Nat. Commun. 2024) | definition of 3D QSHI | pp. 2–3, 9 | matches | none | high |
| 62 Yao (PRB 2024) | robustness of bulk-boundary correspondence | p. 9 | matches | none | high |
| 32 Shumiya (Nat. Mater. 2022) | prior edge states, monolayer | pp. 2–3 | matches | none | high |
| 33 Zhuang (ACS Nano 2021) | decay length, monolayer QSHI | pp. 3, 5 | matches | none | medium |
| 34 Deng (PRB 2022) | 3D QSHI concept | pp. 2, 9 | matches | none | medium |
| 37 Vergniory (Nature 2019) | symmetry indicators | p. 7 | matches | correction published | medium |
| 52 Noguchi (Nature 2019) | β-phase weak TI | p. 3 | matches | correction published | low |
| 18 | TCI/Weyl/HOTI stacking | p. 2 | mismatch: listed authors Xue et al.; the title, venue, pages and DOI belong to Schindler et al. [C-009] | two corrections on the record | low |

Background, record matches, low priority: 1–6, 9, 10, 11, 13, 16, 19, 47, 48, 49, 55. The remaining references (7, 8, 12, 14, 15, 17, 20–31, 36, 38–46, 50, 51, 56–61, 63–76) are background or method references and were not checked.

Incomplete or placeholder citations: none found. References 75 and 76 were not found cited in the text; 76 repeats 42.

Relevant work not cited:

- Zhao et al. 2024 [C-003]: ARPES of the α-Bi4I4 (100) gap, about 40 meV at Γ̄ and 5–7 meV at Z̄. Bears directly on the interlayer-coupling claims.
- Yang et al. 2024 [C-004]: STM and ARPES of α-Bi4I4 reporting massive side-surface states and predicting a gap at double-layer step edges.
