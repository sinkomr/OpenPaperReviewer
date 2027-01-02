# Phase 1: Checklist and reference triage

## Part A: Checklist
Core cards (all apply):
- P-1 Data available in a findable form? (C-AVAILABILITY 1) Data statement, p. 5.
- P-2 Analysis and code described well enough to repeat? (C-AVAILABILITY 2) Fit, DFT.
- P-3 Uncertainty on each headline quantity? (C-UNCERTAINTY 1) Delta_rho, sigma_s, exponents.
- P-4 Uncertainty carried into derived values? (C-UNCERTAINTY 2) S/V, rho.
- P-5 Instrument and geometry calibration described? (C-UNCERTAINTY 3) Fig. 2, lattice parameters.
- P-6 A control where the effect should be absent? (C-CONTROLS 1) Surface conduction.
- P-7 Blinding or pre-fixed analysis? (C-CONTROLS 2) Fit windows.
- P-8 Ordinary alternatives tested by measurement? (C-CONTROLS 3) FIB damage, impurity band, inclusions.
- P-9 Processing steps described? (C-PROCESSING 1) MR, fits.
- P-10 Raw data shown or available? (C-PROCESSING 2)
- P-11 Features robust to processing choices? (C-PROCESSING 3) Fit range.
- P-12 Evidence strong enough for tier-3 claims? (C-EVIDENCE 1)
- P-13 More than one independent line per headline claim? (C-EVIDENCE 2)
- P-14 Conclusions no stronger than results? (C-EVIDENCE 3)
- P-15 Values beyond established limits accounted for? (C-EVIDENCE 4)
- P-16 Same samples and values everywhere? (C-CONSISTENCY 1)
- P-17 Derived numbers reproducible? (C-CONSISTENCY 2)
- P-18 Figures show what the text says, with units? (C-CONSISTENCY 3)
- P-19 Separate panels show separate data? (C-CONSISTENCY 4)
- P-20 Number of independent samples stated? (C-STATISTICS 1)
- P-21 Effect sizes with uncertainties? (C-STATISTICS 2)
- P-22 Selection of samples and fits disclosed? (C-STATISTICS 3)
- P-23 Scatter consistent with measurement? (C-STATISTICS 4)
No user concerns.

Ad hoc, for resistivity of a candidate topological Kondo insulator (techniques: FIB micromachined transport, two-channel analysis, magnetoresistance, DFT+U):
- P-24 Is the surface channel separated from the bulk by a thickness or geometry series (sheet conductance per surface)? Benchmark: Syers et al., arXiv:1408.3402 [C-003].
- P-25 Is preparation damage of the surface (FIB, polishing) shown not to set the plateau? Benchmark: Ale Crivillero et al., arXiv:2105.13057 [C-010].
- P-26 Is a residual-resistance plateau distinguished from a topologically protected state, which needs spectroscopy or spin- or phase-sensitive transport? Benchmark: Thomas et al., arXiv:1307.4133 [C-004].
For MR:
- P-27 Is the MR form compared with the channel balance at the measurement temperature? Benchmark: internal logic; Singh et al., arXiv:1702.00950 [C-005].
For DFT+U:
- P-28 Is the DFT+U solution the lowest-energy one, and is it compared with DMFT on the same low-energy scale? Benchmark: Deng et al., arXiv:1308.2245 [C-001].

## Part B: Reference triage
| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| 31 Deng | theoretical basis and comparison | abstract, intro, DFT | matches | high |
| 62 Lu and Huang | comparison | DFT | matches (doi:10.1088/1361-648x/ac5b01) | high |
| 54 Syers | basis of fit method | p. 3 | matches | high |
| 9 Choi | source of PuB4 values | p. 3 | matches | medium |
| 61 Singh | MR interpretation | p. 4 | matches (arXiv:1702.00950) | medium |
| 60 Thomas | comparison, MR | p. 3 | matches | medium |
| 32, 39-41 | lattice parameter literature | p. 2 | Eick matches; McDonald and Stuart matches | medium |
| 19 Alexandrov | background, surface cones | intro | matches | low |
| 29 Kang, 30 Neupane | support an intro statement | intro | matches | low |
| 69 Alekseev | phonon comparison | p. 4 | matches | medium |

Other references (1-8, 10-18, 20-28, 33-38, 42-53, 55-59, 63-68, 70-74): background or method, low priority; record not checked (the list gives no identifiers). Notices: none seen in the records looked up.

Incomplete citations: Refs [33], [51], [67] give "[URL]" for the Supplemental Material.

Relevant work not cited: surface-damage studies of SmB6 plateaus (Ale Crivillero et al. [C-010]; Wakeham et al. [C-011]), which bear directly on a FIB-prepared sample whose plateau is the evidence for surface states.
