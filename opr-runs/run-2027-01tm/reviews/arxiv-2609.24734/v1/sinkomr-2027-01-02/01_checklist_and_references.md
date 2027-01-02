# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; dropped from them: randomization and blinding, which do not apply to a single-device transport study).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported values carry uncertainties, carried into derived quantities? | C-UNCERTAINTY | Figs. 2f, 3, 4 |
| P-3 | Are instruments, geometry and excitation described? | C-UNCERTAINTY | methods |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | p. 8, Figs. 2–3 |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | p. 8 |
| P-6 | Are processing steps (symmetrization, fits, windows) described and robust? | C-PROCESSING | Figs. 2–4 |
| P-7 | Is the evidence strong enough for the tier-3 claims, with independent lines? | C-EVIDENCE | abstract, conclusion |
| P-8 | Are conclusions worded no more strongly than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do values agree between figures and text, and can they be recomputed? | C-CONSISTENCY | Figs. 1–4 |
| P-10 | Number of devices and repeat measurements stated? | C-STATISTICS | methods |
| P-11 | Is the scatter in keeping with the measurement? | C-STATISTICS | Figs. 2e, 4 |

Ad hoc items. Techniques: (a) low-temperature magnetotransport of a gated moiré device, (b) Kondo-lattice identification from transport, (c) Fermi-liquid T² analysis. Items were written for all three.

| Id | Question | Benchmark |
|---|---|---|
| P-12 | Is the Fermi-surface size (Hall number or quantum oscillations) shown to change between screened and broken states, in the direction Kondo-lattice theory gives? | C-001, C-002 |
| P-13 | Is the field scale of breakdown compared quantitatively with gμB·B ≈ kB·T*, with a stated g? | C-002, C-003 |
| P-14 | Is a quantized or helical-edge resistance supported by geometry-dependent or non-local measurements? | C-003 |
| P-15 | Is a Hall-coefficient anomaly separated from skew scattering and multi-carrier effects? | C-010 |
| P-16 | Is the T² coefficient distinguished from the Kadowaki–Woods ratio and fitted over a stated window of Fermi-liquid data? | C-014 |

## Part B: Reference triage

Records checked with `verify_citations.py` for [1], [3], [10], [11], [13], [34], [56]–[58], [60], [73]–[75], [78]–[82]: all match (DOIs for [34], [56], [13] found through Crossref); the script's "year" flag on [57], [58] arose because the text given to it had no year. No notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [10] Coleman review | sole support: field releases conduction carriers | p. 3 | matches | high |
| [11] Zhao 2023 | theoretical basis and comparison: Kondo breakdown, Bc(ν), metamagnetism | p. 6, 7, 10 | matches | high |
| [13] Han 2026 | comparison: breakdown signatures, insulating state at ν=2 | p. 3, 6, 7, 10 | matches | high |
| [78] Xiang 2022 | form of Eq. 1 | p. 8–9 | matches | high |
| [79] Hayes 2021, [80] Čulo 2021 | same | p. 9 | matches | medium |
| [56] Zheng 2025 | g-factors | p. 8 | matches | high |
| [57] Xie, [58] Li | rejection of alternatives | p. 8 | matches | medium |
| [75] Burdin 2000 | A ∝ (m*)²; U/W | p. 6, 8 | matches | medium |
| [81] Kitagawa 2011 | metamagnetic comparison | p. 10 | matches | medium |
| [82] Nair 2012 | skew scattering | p. 10 | matches | medium |
| [34] Zhang 2026 | thermal decoupling; skew scattering | p. 4, 10 | matches | medium |

Background, low priority, not checked individually unless listed above (most carry no DOI in the reference list): [1]–[9], [12], [14]–[33], [35]–[55], [59]–[74], [76], [77], [83], [84]. Of these [1], [3], [60], [73], [74] were record-checked and match.

- Incomplete citations: [61] (Supplemental Material) has "[url]" as a placeholder.
- Uncited work a reader would expect: A. C. Jacko et al. on the Kadowaki–Woods ratio (C-014), because the text uses the term for the coefficient A itself (loose usage that [13] shares).
