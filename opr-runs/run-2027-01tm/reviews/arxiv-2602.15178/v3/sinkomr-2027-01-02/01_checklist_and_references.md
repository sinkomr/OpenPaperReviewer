# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and analysis described enough to repeat? | C-AVAILABILITY | Methods, availability |
| P-2 | Do reported quantities carry uncertainties, carried through, with calibration? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Is there a control where the effect should be absent, protection against expectation, and a test of each alternative? | C-CONTROLS | Fig. 4 |
| P-4 | Is every processing step described, raw data shown, and features robust to choices? | C-PROCESSING | Figs. 2-4 |
| P-5 | Is the evidence proportionate, independent and matched by the conclusions; any value beyond limits? | C-EVIDENCE | Abstract, conclusions |
| P-6 | Is the paper consistent with itself (values, labels, scale bars, figures vs text)? | C-CONSISTENCY | All figures |
| P-7 | Are sample size, unit of replication, effect sizes and selection rules given? | C-STATISTICS | Fig. 4 |

Techniques that carry the headline: STM/S spectroscopy of vortex cores; multi-peak Lorentzian fitting; unsupervised clustering (UMAP + HDBSCAN); defect-vortex spatial correlation. Ad hoc items were written for all four.

| Item | Question | Source and benchmark | Where |
|---|---|---|---|
| P-8 | Is the achieved energy resolution stated and small against the level spacing and the zero-energy tolerance used? | ad hoc; Machida et al. [C-002] | p. 4, Fig. 3b |
| P-9 | Is the ZBP followed in space, magnetic field, temperature or tunnel barrier, as non-splitting? | ad hoc; Wang et al. [C-001] | p. 7 |
| P-10 | Is the vortex's bound-state level sequence (integer vs half-odd-integer) examined? | ad hoc; Kong et al. [C-003] | Figs. 1, 3 |
| P-11 | Are peak number, bounds, background, residuals and bound-hitting peaks reported? | ad hoc; unverified judgement | p. 6-7, Fig. 3 |
| P-12 | Are clusters stable to hyperparameters and features, and compared with a simple baseline or with labelled/synthetic data? | ad hoc; unverified judgement | p. 6-8 |
| P-13 | Is a defect-vortex correlation tested with a stated defect criterion, many vortices and a null model? | ad hoc; Machida et al. [C-002] | p. 9, Fig. 4g,h |

No core card dropped. No user concern (standard review).

## Part B: Reference triage

Record check by `verify_citations.py` with DOIs supplied by the reviewer (the list prints none). "matches" unless noted.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Wang 2018 | MZM signature benchmark; exclusion of trivial mechanisms; window | p. 3, 7 | matches | none | high |
| [7] Machida 2019 | earlier STM evidence; "point spectroscopy" | p. 3 | matches | none | high |
| [9] Kong 2019 | resolution and MZM evidence | p. 3, 4 | matches | correction (doi:10.1038/s41567-020-0870-4) | medium |
| [12] Yin 2015 | "trivial" Fe-site zero states | p. 3, 4 | matches | none | medium |
| [13] Wang 2021 | same; subsurface-defect states | p. 3, 5 | matches | none | medium |
| [15] Mesaros 2024 | subsurface-defect states | p. 3, 5 | matches | none | medium |
| [17] de Mendonça 2023 | theoretical basis for disorder-shifted CdGM | p. 3, 5, 9 | matches | none | high |
| [18] Chiu 2020 | "point spectroscopy" | p. 3 | matches | none | medium |
| [2] Zhang 2018 | E_F; intrinsic TSC | p. 3 | matches | none | medium |
| [4] Hanaguri 2010 | Δ_sc; lattice | p. 3, 4 | matches | none | low |
| [5] Chen 2018 | discrete CdGM without ZBP | p. 3 | matches | none | low |
| [6] Jäck 2021 | alternatives review | p. 3 | matches | none | low |

Record problems elsewhere:
- [26] is cited as "McInnes, L., et al."; the record (doi:10.1038/s43586-024-00363-x) lists two authors, Healy first and McInnes second [C-011].
- [16] not found under the DOI the reviewer supplied, and the Crossref title search failed to return; not checked.
- [23] matches (doi:10.1016/j.physrep.2024.10.005) after correcting the reviewer's first DOI guess.
- [28] carries a published correction (doi:10.1038/s41592-020-0772-5); it affects no claim.

Background, low priority, records match: [1], [8], [10], [11], [14], [19]-[22], [24], [25], [27], [28], [30]-[32]. [29] (LMFIT, Zenodo) not checked.

Incomplete citations: none; no placeholders found. The printed list is split into numbers and entries by the typesetting.

Relevant work not cited: Guo et al., arXiv:2302.09337 [C-009], applies unsupervised ML to STM vortex-core spectra in an Fe-based superconductor to screen out disorder-affected vortices. A reader would expect it beside the novelty statement on p. 4.
