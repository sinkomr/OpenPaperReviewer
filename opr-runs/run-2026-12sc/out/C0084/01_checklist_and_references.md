# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Card items on randomization and blinding (C-CONTROLS 2) were dropped as not meaningful for single-sample spectroscopy.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data, analysis and supplement available? | C-AVAILABILITY | p. 13 |
| P-2 | Do headline quantities carry uncertainties, carried through the fits? | C-UNCERTAINTY | Figs. 2-3 |
| P-3 | Are there controls in which each effect should be absent (field, pressure, temperature)? | C-CONTROLS | Figs. 2-3 |
| P-4 | Are background subtraction and fitting described and robust? | C-PROCESSING | Figs. 2-3 |
| P-5 | Is each claim's evidence proportionate, with independent support for tier 3? | C-EVIDENCE | abstract |
| P-6 | Do text, figures and captions agree? | C-CONSISTENCY | all |
| P-7 | Are sample number, replication and scatter stated? | C-STATISTICS | Methods |
| P-8 | Raman symmetry: are the channel assignments valid for the actual crystal symmetry and free of polarization leakage in the DAC? Benchmark: Devereaux and Hackl, Rev. Mod. Phys. 79, 175 (2007). | ad hoc (polarized Raman) | Figs. 1-2 |
| P-9 | Do the model gap curves obey the symmetry-required low-frequency power laws (d(x2-y2): B1g cubic, B2g linear)? Benchmark: same review. | ad hoc (superconducting Raman) | Fig. 3 |
| P-10 | Is the gap inversion unique: broadening, background, other gap forms? Benchmark: same review. | ad hoc (superconducting Raman) | Fig. 3 |
| P-11 | Are laser heating and intensity stability controlled when spectra at different T or B are compared? Benchmark: none verified; unverified judgement. | ad hoc (DAC and magneto-Raman) | Figs. 2f, 3i-l |
| P-12 | Is a new mode distinguished from a phonon, a density-wave gap excitation or an amplitude mode? Benchmark: unverified judgement (group theory). | ad hoc (polarized Raman) | Sec. II B, III |

Techniques with ad hoc items: polarized Raman, superconducting-state Raman, diamond-anvil-cell magneto-Raman.

## Part B: Reference triage

Records were looked up with scripts/verify_citations.py (identifiers resolved through Crossref, as the paper gives none): 53 match, 1 mismatch. The mismatch is [33], where the lookup found the Research Square preprint (2025) and not the cited Nat. Commun. record; the work was read as arXiv:2602.07998v2. Notices: corrections are attached to [5], [10] and [27]; no claim verdict leans on them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [20] | point-contact comparison; d-wave report | p. 3, 8, Fig. 3h | matches | high |
| [32] | theory basis of the Raman analysis | pp. 4, 6, 7 | matches | high |
| [52] | theory: Raman signatures of s± and d-wave | p. 11 | matches | high |
| [44] | source of TSDW(p) in Fig. 4; SDW under pressure | p. 9, Fig. 4 | matches | high |
| [2] | source of "comparable Tc"; TDW | p. 9, Fig. 4 | matches | high |
| [33] | SDW response and symmetry | pp. 4, 5, 9 | see above | high |
| [46] | structural transition pressure | p. 9 | matches | medium |
| [18] | point-contact gap comparison | p. 8 | matches | medium |
| [48] | T3 anomaly tied to the HO | p. 10 | matches | medium |
| [30], [26] | TSDW and TDW data | Fig. 4 | matches | low |
| [49], [50] | theory input for the HF calculation | p. 10 | matches | medium |
| [12], [14], [15], [17], [19] | gap comparison | Fig. 3h | matches | medium |

Background, low priority: [1], [3]-[11], [13], [16], [21]-[25], [27]-[29], [31], [34]-[43], [45], [47], [51], [53], [54] (records match).

Incomplete citations: none found. Uncited relevant work: none named.
