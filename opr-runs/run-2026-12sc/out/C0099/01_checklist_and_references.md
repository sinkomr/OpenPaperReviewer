# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply).

- P-1 (C-AVAILABILITY 1): Are the data for the main results available? Whole paper.
- P-2 (C-AVAILABILITY 2): Are fits and criteria described well enough to redo? Methods.
- P-3 (C-CONSISTENCY 1): Same samples and values everywhere? Text, Figs. 2, 5, S-figures.
- P-4 (C-CONSISTENCY 2): Do derived numbers follow from their inputs? GL lengths, gaps, vdW gaps.
- P-5 (C-CONSISTENCY 3): Do figures show what the text says? Figs. 2e, 5.
- P-6 (C-CONSISTENCY 4): Are separate measurements separate data? Figures.
- P-7 (C-CONTROLS 1): Is there a comparison where the effect should be absent (same Te, different stacking; same stacking, different Te)?
- P-8 (C-CONTROLS 2): Selection of crystals and criteria fixed or disclosed?
- P-9 (C-CONTROLS 3): Are ordinary alternatives (disorder, Nb excess, mixed phases, criterion) tested?
- P-10 (C-EVIDENCE 1): Is the tier-3 evidence strong enough?
- P-11 (C-EVIDENCE 2): Independent lines of evidence for headline claims?
- P-12 (C-EVIDENCE 3): Do conclusions match results?
- P-13 (C-EVIDENCE 4): Values beyond established limits?
- P-14 (C-PROCESSING 1): Every processing step described?
- P-15 (C-PROCESSING 2): Unprocessed data shown?
- P-16 (C-PROCESSING 3): Robust to the Bc2 criterion and fit range?
- P-17 (C-STATISTICS 1): Number of crystals stated?
- P-18 (C-STATISTICS 2): Effect sizes with uncertainties?
- P-19 (C-STATISTICS 3): Exclusions and choices disclosed?
- P-20 (C-STATISTICS 4): Scatter consistent with noise?
- P-21 (C-UNCERTAINTY 1): Uncertainty on headline quantities?
- P-22 (C-UNCERTAINTY 2): Uncertainty propagated to derived quantities?
- P-23 (C-UNCERTAINTY 3): Calibration (field angle, thermometry, EDS)?

Ad hoc items. Techniques: magnetotransport critical fields (items written), heat capacity (one item), diffraction/STEM (none beyond core), ARPES (none).

- P-24 (ad hoc; benchmark Devarakonda et al. 2020, ref 23): Is two-dimensionality shown by more than the angular cusp (coherence length against layer spacing, BKT scaling)? Figs. 2, S10-S16.
- P-25 (ad hoc; benchmark ref 23): Is the near-plane enhancement tracked against temperature and angle? Fig. 2f.
- P-26 (ad hoc; benchmark Martino et al. 2026, ref 18): Is stacking disorder separated from polytype as the source of anisotropy?
- P-27 (ad hoc; unverified judgement, elementary thermodynamics): Do heat-capacity model curves obey C ≥ 0 and follow from the stated gaps? Fig. S17.

## Part B: Reference triage

Record check: all 50 references with identifiers were looked up with verify_citations.py: all 50 match (ref 24 was first reported not found because text extraction cut its DOI at a line break; the full DOI, 10.1007/s41365-021-00858-2, matches). Ref 33 (Tinkham, book) has no identifier and was not checked. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 16 Luo 2024 | prior work on NbSe2-xTex superlattices; formation energies | pp. 4, 13, 23 | matches | high |
| 17 Mahatha 2024 | prior 6R-NbSeTe | pp. 4, 13 | matches | high |
| 22 Patra 2024 | 1T-NbSeTe Tc comparison | pp. 4, 17 | matches | medium |
| 23 Devarakonda 2020 | narrow-angle enhancement; mechanism | pp. 17, 56 | matches | high |
| 46 Zhao 2026 | narrow-angle enhancement | p. 17 | matches | medium |
| 18 Martino 2026 | 4H, interlayer disorder | pp. 3, 14 | matches | high |
| 15 Luo 2015 | TaSe2-xTex Tc | p. 4 | matches | medium |

Background (low priority, records match): 1-14, 19-21, 25-32, 34-45, 47-51.

Incomplete or placeholder citations: none found.

Relevant work not cited: Yadav et al., arXiv:2612.21011, is later than this paper and so could not have been cited; it is used here only as a comparison. The paper cites refs 16-18 but does not discuss that their reported phase ranges or explanations differ from its own.
