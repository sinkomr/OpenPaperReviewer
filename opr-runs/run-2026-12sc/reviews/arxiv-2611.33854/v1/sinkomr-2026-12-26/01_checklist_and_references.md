# Checklist and reference triage

## Part A: Checklist

Techniques: (i) FFA SWAP spectroscopy and T1 fitting; (ii) distribution statistics (KS distance, medians) as a stationarity and discrimination metric. Ad hoc items are written for both.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, and is that stated? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to rewrite? | C-AVAILABILITY 2 | fits, KS, permutation |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | text, figures, tables |
| P-4 | Do the quoted numbers recompute? | C-CONSISTENCY 2 | spreads, ratios, KS |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–4, S2–S4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2–4 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | bandwidth, die comparison |
| P-8 | Are analysis choices protected from expectation (fixed in advance)? | C-CONTROLS 2 | filters, window choice |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | TC#4 offset |
| P-10 | Is strength of evidence in proportion to claim size? | C-EVIDENCE 1 | fabrication-metric claim (no tier-3 claims) |
| P-11 | Independent lines of evidence for headline claims? | C-EVIDENCE 2 | reproducibility |
| P-12 | Are conclusions no stronger than the results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Is every processing step described? | C-PROCESSING 1 | filters, pooling |
| P-14 | Are raw data shown or available for headline results? | C-PROCESSING 2 | P1 decays |
| P-15 | Do the results survive reasonable changes of processing parameters? | C-PROCESSING 3 | χ²r cut, window |
| P-16 | Is the number and unit of replication stated? | C-STATISTICS 1 | qubits, dies, cycles |
| P-17 | Are effect sizes given with uncertainties and matched wording? | C-STATISTICS 2 | die difference, medians |
| P-18 | Are exclusion and selection choices disclosed? | C-STATISTICS 3 | filters, representative sweeps |
| P-19 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Q spectra, CDF repeats |
| P-20 | Are uncertainties stated? | C-UNCERTAINTY 1 | T1, medians, D |
| P-21 | Are uncertainties carried through? | C-UNCERTAINTY 2 | Q, medians |
| P-22 | Is calibration described (flux pulses, f01)? | C-UNCERTAINTY 3 | FFA sequence |
| P-23 | Is each sweep fast compared with TLS spectral dynamics, and is its duration stated? Benchmark: Klimov et al., arXiv:1809.01043 (fluctuations on 15-minute time scales). | ad hoc (i) | Figs. 2–4 |
| P-24 | Is the single-exponential fit adequate, and does the result survive the goodness-of-fit cut? Benchmark: Minguzzi et al., arXiv:2610.11125 (non-exponential decay at coherent TLS). | ad hoc (i) | Q spectra |
| P-25 | Is a device-to-device difference tested against qubit-to-qubit and temporal variation, with the qubit or die as the replicate? Benchmark: Burnett et al., arXiv:1901.04417. | ad hoc (ii) | Fig. 4 |
| P-26 | Is the sampling floor appropriate to frequency-correlated data? Benchmark: Carroll et al., arXiv:2105.15201 (frequency autocorrelation of T1). | ad hoc (ii) | Fig. S3 |
| P-27 | Is a single frequency-averaged snapshot compared with what prior work already established? Benchmark: Carroll et al., arXiv:2105.15201. | ad hoc (ii) | novelty |

Core items dropped: none. P-8 has limited weight in a non-blinded physics measurement.

## Part B: Reference triage

Record check by `verify_citations.py` on all 35 entries: all match. Notices: ref. 5 carries a correction (doi:10.1038/s41534-019-0178-3); no other notice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 21 Minguzzi et al. 2026 | basis of the FFA method; support for non-exponential decay | p. 1–2, S1 | matches | high |
| 20 Dane et al. 2026 | one of several supports: electric-field methods need long times | p. 1 | matches | high (nearest prior method for stable Q) |
| 13 Carroll et al. 2022 | narrowband comparison method; frequency-averaged T1 | p. 1, p. 2 | matches | high |
| 12 Colao Zanuz et al. 2025 | TLS reshuffle on thermal cycling | p. 1 | matches | medium |
| 5 Burnett et al. 2019 | T1 variability masks process differences | p. 1 | matches; correction | medium |
| 11 Klimov et al. 2018 | TLS spectral dynamics; swap method; baseline limits | p. 1, p. 5 | matches | medium |
| 17 Weeden et al. 2026 | T1 repeated sweeps; 1/f baseline | p. 1, p. 2 | matches | medium |
| 34 Hellings et al. 2025 | limit of fast-flux calibration | S1 | matches | medium |
| 16 Martinis et al. 2005 | strongly coupled TLS features; junction size | p. 1, p. 5 | matches | low |
| 22 Phillips 1987 | standard tunneling model | p. 2 | matches | low (textbook) |
| 24 Feigelson & Babu 2012 | permutation resampling | p. 3, S3 | matches | low |

Background, low priority, records all match: 1–4, 6–10, 14, 15, 18, 19, 23, 25–33, 35.

Incomplete or placeholder citations: none found.

Relevant work not cited: none that can be named from a source opened in this run.
