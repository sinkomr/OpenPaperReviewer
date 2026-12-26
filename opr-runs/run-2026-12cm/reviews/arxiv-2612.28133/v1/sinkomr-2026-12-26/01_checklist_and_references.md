# Checklist and reference triage

## Part A: Checklist

Techniques: ZF-µSR (ad hoc items written), muon-site and dipole-field calculation (ad hoc), SRIM stopping simulation (covered by P-19), XRD (core only). Dropped core items: C-CONTROLS 2 (blinding; not meaningful for this measurement).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2–3 available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Eq. (1), scaling |
| P-3 | Do the same values and attributions appear everywhere? | C-CONSISTENCY 1 | text, captions |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | scaling, ν, Δ, field ratio |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY 4 | Fig. 2 panels |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Ag/background, LF |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | static fields, run-to-run |
| P-9 | Does evidence match claim size, with independent lines? | C-EVIDENCE 1, 2 | headline claims |
| P-10 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, summary |
| P-11 | Any value beyond established limits? | C-EVIDENCE 4 | λ, Δ |
| P-12 | Is every processing step described and robust? | C-PROCESSING 1, 3 | fixed fractions, global fs, scaling, guide line |
| P-13 | Are unprocessed values shown for headline results? | C-PROCESSING 2 | unscaled λ1 |
| P-14 | Are uncertainties stated and propagated, instruments calibrated? | C-UNCERTAINTY 1–3 | λ, scale factors, TN |
| P-15 | Number of independent runs and points; choices disclosed; scatter consistent with errors? | C-STATISTICS 1–4 | three runs |
| P-16 | Is static versus dynamic relaxation decided by a longitudinal-field measurement? Benchmark: the earlier study of this compound used ZF and LF [C-003, abstract] | ad hoc (µSR) | B-05, E-07 |
| P-17 | Are sample fraction, initial asymmetry and background calibrated independently of the fit? (unverified judgement) | ad hoc (µSR) | Eq. (1) |
| P-18 | Are the muon-site and dipole inputs (supercell stacking, moment direction and size, settings) stated? (unverified judgement) | ad hoc (calculation) | Table 2, Fig. 4 |
| P-19 | Is the stopping profile measured or checked against the sample thickness? (unverified judgement) | ad hoc (µSR) | Table S1 |

## Part B: Reference triage

Record checks by identifier lookup (scripts/verify_citations.py); no retraction or correction was reported for any looked-up record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [11] Sheng 2022 | exchange values; Cm/T data; XRD reference | pp. 1, 2, 4–6 | matches | high |
| [12] Xiang 2024 | TN, BKT, Cm/T, Y state | pp. 1, 5–7 | matches | high |
| [13] Xu 2025 (NMR) | 1/T1, width of anomaly | pp. 2, 5, 7 | matches (DOI 10.1103/gsk8-1k9q) | high |
| [17] Lee 2021 | earlier ZF-µSR | p. 2 | matches | high |
| [25] Gao 2022 | Y-state configuration | p. 5 | matches | high |
| [24] Foronda 2015 | λ ∝ field squared | p. 5 | matches | medium |
| [34] Shen (arXiv:2305.10376) | U(1) to Zn breaking by defects | p. 10 | year differs (cited 2024; arXiv 2023, revised 2024) | medium |
| [35] Huang (arXiv:2509.03489) | pseudo-Goldstone gap | p. 10 | matches | medium |
| [16] Hillier 2022 | µSR sensitivity to transverse fields | pp. 2, 7 | matches | low |

Background, low priority: [1]–[3], [8]–[10], [14], [19], [22], [23], [27]–[33] records match or were found (Posselt [32] is doi:10.1016/0168-583X(94)95574-3); [26] is dated 1956 in the record and 1955 in the list; [4]–[7], [15], [18], [20], [21] not checked (no identifier or books).

- Incomplete or placeholder citations: none. [4] is given as "early view e00005".
- Relevant uncited work: none named.
