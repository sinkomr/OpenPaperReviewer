# Checklist and reference triage

## Part A: checklist
Techniques: low-temperature STM/STS, McMillan two-band fitting, local wave-vector (phase-gradient) mapping, Ginzburg-Landau modelling. Ad hoc items were written for the last three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is each quantity given with an uncertainty and its origin? | C-UNCERTAINTY | gaps, δ, Q |
| P-2 | Are calibration and energy resolution stated? | C-UNCERTAINTY | STS, STM |
| P-3 | Is there a control where the effect should be absent? | C-CONTROLS | strain, vortices |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | stacking attribution |
| P-5 | Are processing steps described with parameters? | C-PROCESSING | wave-vector maps, fits |
| P-6 | Do features survive processing choices? | C-PROCESSING | vortices, Bragg maps |
| P-7 | Are numbers and samples consistent everywhere? | C-CONSISTENCY | whole paper |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | GL, ratios, Bc2 |
| P-9 | Is the number of samples, areas and spectra stated? | C-STATISTICS | all |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-11 | Are data and code available? | C-AVAILABILITY | all |
| P-12 | Are fitted gap parameters constrained and is the fit shown to reproduce the features it is used for? Benchmark: the tunneling model, McMillan, Phys. Rev. 175, 537 (1968) [C-013]; the item itself is reviewer judgement. | ad hoc | Fig. S2 |
| P-13 | Is the strain sensitivity of the wave-vector map compared with the strain that produces the competing phase? Benchmark: strain estimate of Soumyanarayanan et al. [C-001]. | ad hoc | Fig. 3c,d |
| P-14 | Does the free energy respect momentum conservation and reproduce its own phase diagram? Unverified judgement (first principles). | ad hoc | Eqs. 1-5 |

No core card was dropped.

## Part B: references

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [30] Soumyanarayanan 2013 | strain-induced 1Q in 2H; comparison | p. 2, 3 | matches | none seen | high |
| [27] Zhou 2025 | gap comparison | p. 2 | matches | none seen | high |
| [29] Islam 2025 | gap comparison | p. 2 | matches | none seen | high |
| [28] von Rohr 2019 | gap comparison | p. 2 | matches | none seen | high |
| [24] Patra 2025 | Tc, TCDW, splitting | p. 2, 11 | preprint found; DOI not looked up | not checked | medium |
| [17] Martino 2026 | background | p. 1 | found (10.1038/s41699-025-00659-w) | none seen | high (bears on sample structure) |
| [19] Zhou 2023 | 4Ha background, gap comparison | p. 1, 2 | matches | none seen | medium |
| [31] Gao 2018 | strain-induced CDWs | p. 2 | matches | none seen | medium |
| [38] McMillan 1968 | basis of fit method | p. 10 | record is the Tc paper, not the tunneling model | none seen | medium |
| [40] Moncton 1975 | TCDW | p. 11 | matches | none seen | medium |
| [22] Shin 2005 | cited for NbSe2 CDW and SC | p. 1 | matches; subject is LaTe1.95 and CeTe2 | none seen | low |

Background, low priority: [1]-[16], [18], [20], [21], [23], [25], [26], [32]-[37], [39], [41]. Looked up: [2], [4], [34], [35] match; [15] record says Advanced Materials Letters 2019, paper says Applied Materials Letters (2018). Others not checked.

Incomplete citations: none found. Relevant work not cited: none that bears on a verdict. A later preprint on the same data (arXiv:2610.10255, October 2026) describes and benchmarks the wave-vector algorithm [C-007].
