# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (1) tight-binding slab and ribbon diagonalization with a Kubo layer Chern marker; (2) Green's-function local current; (3) multiterminal Landauer–Büttiker transport with virtual dephasing probes. Ad hoc items were written for (1)–(3). Core-card items dropped as not applicable: calibration of instruments, randomization and blinding, sample size of independent biological or physical units, unprocessed data.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are code and data available, or is the calculation specified well enough to rewrite? | C-AVAILABILITY | all |
| P-2 | Are derived numbers given with their numerical uncertainty or convergence? | C-UNCERTAINTY | ξ, α, 0.76 |
| P-3 | Is there a null configuration where the effect should vanish, and does it? | C-CONTROLS | Fig. 3 |
| P-4 | Are the fitting and processing steps stated? | C-PROCESSING | Figs. 1e, 2f |
| P-5 | Do numerical results survive changes of η, grid, size and fit window? | C-PROCESSING | Figs. 2, 6 |
| P-6 | Does each conclusion match a result, with the same scope? | C-EVIDENCE | Sec. V, App. C–D |
| P-7 | Do independent methods agree? | C-EVIDENCE | Figs. 2–4 |
| P-8 | Are values consistent between text, figures and appendices, and recomputable? | C-CONSISTENCY | all |
| P-9 | Do the calculations that are said to test something actually contain it? | C-CONSISTENCY | App. C |
| P-10 | Is the disorder ensemble size and spread stated? | C-STATISTICS | Fig. 7 |
| P-11 | With dephasing probes, are ρxx and ρxy shown as well as σ, since the reference method notes ρxy need not quantize? | ad hoc, benchmark [20] | Sec. IV |
| P-12 | Is the conversion from voltages to sheet conductivity (width, spacing, probe geometry) stated and tested? | ad hoc, unverified judgement | Sec. IV |
| P-13 | Is the plateau in Γϕ shown over a range of strong dephasing and size? | ad hoc, benchmark [24] | Figs. 4, 5 |
| P-14 | Is the local current or marker checked against the clean total and boundary conditions? | ad hoc, unverified judgement | Fig. 2 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 61 references (identifiers taken from the arXiv source's bibliography file, four added by hand): 57 match, 3 lookups failed on rate limiting ([28], [44], [48]; [44] and [48] were later confirmed by direct Crossref lookup), 1 "mismatch" ([59], diacritic in "Büttiker" only). Corrections are recorded on [13], [39] and [54]; none is a retraction, and no claim of this paper turns on the corrected content as far as the records show (the notices themselves were not opened).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [31] Fu 2011 | model, ν0, surface mass | Secs. II, V, App. D | matches | high |
| [36] Wan et al. 2026 | method for layer marker and ΔT | Secs. III, IV | matches | high |
| [20] Wan et al. 2025 | dephasing method; defines metallic QAH regime | Sec. IV, App. B | matches | high |
| [24] Zhou et al. 2022 | probe method, semimagnetic comparison | Sec. IV | matches | high |
| [30] Zou et al. 2022 | power-law boundary current | Sec. III | matches | high |
| [57] Assaf et al. 2015 | material precedent | Sec. V, App. D | matches | medium |
| [54] Hsieh et al. 2012 | SnTe surface cones | Sec. V | matches; correction on record | medium |
| [55] Fang et al. 2014 | QAH in TCI films | Sec. V, App. D | matches | medium |
| [56] Schindler et al. 2018 | strain gapping | Sec. V | matches | medium |
| [19] Bai et al. 2023 | metallic QAH context | Sec. I | matches | medium |
| [22] Liu et al. 2026 | probe method | Sec. IV | matches | medium |
| [35] Sun et al. 2009 | interaction-induced states | App. D | matches | low |

All other references are background, low priority; records as above.

Incomplete or placeholder citations: none seen.

Relevant work not cited: Yue et al., Nat. Phys. 15, 577 (2019), doi:10.1038/s41567-019-0457-0, on chiral hinge states and a surface quantum anomalous Hall effect, set by crystal symmetry and magnetization direction, in a ferromagnetic axion insulator. A reader would expect it beside the hinge-from-surface-Chern argument.
