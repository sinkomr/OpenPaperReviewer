# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available and described? | C-AVAILABILITY 1, 2 | whole paper |
| P-2 | Same samples and values everywhere; do numbers recompute; do figures show what the text says? | C-CONSISTENCY 1-3 | Figs. 1-4, S1-S6 |
| P-3 | Do panels presented as separate measurements show different data, and is repeated data stated? | C-CONSISTENCY 4 | Figs. 1, S3, Ref. 20 |
| P-4 | Is there a null or control in which the 8a0 feature should be absent? | C-CONTROLS 1 | Figs. 1, 2, 4, S2 |
| P-5 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS 3 | pp. 3-5 |
| P-6 | Is the evidence for tier-3 claims proportionate, and are conclusions matched to results? | C-EVIDENCE 1-3 | Abstract, conclusion |
| P-7 | Are processing steps described, raw data shown, and features robust to the choices? | C-PROCESSING 1-3 | FT line cuts, masking, filtering |
| P-8 | Sample size, unit of replication, choice of representative regions | C-STATISTICS 1, 3 | linecuts, fields of view |
| P-9 | Do hole densities, periods and counts carry uncertainties? | C-UNCERTAINTY 1, 2 | p, q, holes per plaquette |
| P-10 | Is the tunneling setpoint stated and its effect on dI/dV maps removed or bounded? (benchmark: Kohsaka et al. 2007, C-004) | ad hoc, SI-STM | Figs. 1-3, S1-S3 |
| P-11 | Is a claimed FT wavevector a resolved peak above background, with width or correlation length and q-resolution? (benchmark: standard Fourier analysis; unverified judgement) | ad hoc, FT-STM | Figs. 1g, 2f, S1, S3 |
| P-12 | Is pair-density modulation separated from density-of-states modulation in gap-feature maps, or checked by a pairing-sensitive probe? (benchmark: Du et al. 2020, C-005) | ad hoc, PDW | Fig. S1 |

Ad hoc items were written for spectroscopic-imaging STM, Fourier analysis and pair-density-wave detection. None for Monte Carlo (core items cover it). Dropped from the core cards: C-CONTROLS 2 (blinding; not usual in this technique), C-EVIDENCE 4 (no value near a theoretical limit), C-STATISTICS 2 and 4, C-UNCERTAINTY 3 (beyond P-10).

## Part B: Reference triage

Records checked with `verify_citations.py` (refs. 1-28, 30-35, SI refs.) and a Crossref title query (ref. 29: doi:10.1103/hmqb-9q91; SI ref. 1: doi:10.1021/ja026680i). All match or were found. No retraction or correction was reported by the lookup.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 20 (Ye et al., arXiv:2309.09260; unrefereed preprint) | basis of molecular-orbital and plaquette picture; earlier data on p = 0.10 | pp. 2-4, SI III | matches | high |
| 16 (Du et al. 2020) | 8a0 PDW comparison | pp. 1, 2 | matches | high |
| 15 (Edkins et al. 2019) | 8a0 in vortex halos | p. 1 | matches | medium |
| 14 (Ruan et al. 2018) | earlier PDW work | p. 1 | matches | high |
| 17 (Li et al. 2021) | earlier PDW work | p. 1 | matches | medium |
| 13 (Hamidian et al. 2016) | earlier PDW work | p. 1 | matches | medium |
| 28 (Ye et al. 2023) | two holes per plaquette | p. 3, SI IV | matches | high |
| 29 (Xia et al. 2025) | two holes per plaquette; theory | pp. 3, 4, SI VI | found | medium |
| 27 (Cai et al. 2016) | 4a0 checkerboard | p. 2 | matches | medium |

Background, low priority (records match or found, no notice): refs. 1-12, 18, 19, 21-26, 30-36 (36 is a book, not checked), SI refs. 1 and 2.

- Placeholder or incomplete citations: none.
- Relevant work not cited: Kohsaka et al., Nature Physics 8, 534 (2012), arXiv:1205.5104 (C-011): unidirectional clusters about 4a0 wide emerging with doping in Ca2-xNaxCuO2Cl2, the same material.
