# Checklist and reference triage

Techniques behind the headline: strong-drive threshold spectroscopy of transmons; ac-Stark amplitude calibration; Floquet branch analysis and semiclassical Poincaré analysis; power-law fitting. Ad hoc items were written for the first, second and fourth, and for the model–experiment parameter mapping.

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Are measured and derived quantities given with calibration and uncertainties? | C-UNCERTAINTY | Fig. 4, Table I |
| P-3 | Are there controls or nulls (e.g. leakage not due to chaos: TLS, heating, readout)? | C-CONTROLS | Secs. III–IV |
| P-4 | Is processing (threshold definition, spline calibration, exclusion of resonances) stated and applied evenly? | C-PROCESSING | Secs. III–IV |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures, table and equations agree? | C-CONSISTENCY | whole paper |
| P-7 | Are sample size and fit statistics adequate? | C-STATISTICS | Fig. 4 |
| P-8 | Is the drive amplitude calibration checked for linearity up to threshold? Benchmark: Stark-shift calibration as described in Dai et al. [C-004]. | ad hoc | p. 5 |
| P-9 | Is the dependence of threshold on pulse duration and ramp controlled across devices? Benchmark: Xia et al. [C-001]. | ad hoc | p. 5 |
| P-10 | Are experimental and simulated γ defined identically? Benchmark: the paper's Eq. 3, checked by diagonalizing Eq. 1. | ad hoc | pp. 2, 7 |
| P-11 | Is a claimed power law tested over sub-ranges with an uncertainty? (standard fitting practice; unverified judgement) | ad hoc | Fig. 4b |
| P-12 | Is the semiclassical-threshold interpretation consistent with earlier work? Benchmarks: Cohen et al. [C-002], Dumas et al. [C-003]. | ad hoc | Sec. II |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [40] Xia et al., arXiv:2506.03456 | prior observation; pulse-shape effects; strong-hybridization mechanism | pp. 2–5 | matches | none found | high |
| [31] Cohen et al., PRX Quantum 4, 020312 | theoretical basis (impedance rescaling, semiclassical picture) | pp. 2, 4 | matches | none found | high |
| [28] Dai et al., PRX 16, 011011 | identical-dynamics statement; Stark calibration | pp. 2, 5 | matches | none found | medium |
| [29] Dumas et al., PRX 14, 041023 | hybridization below resonance; semiclassics | pp. 3–4 | matches | none found | medium |
| [26] Baskov et al., arXiv:2501.07784 / PRApplied 24, 054038 | Bessel-function rates, roll-over | pp. 1, 8, 9 | matches | none found | medium |

Background, low priority: [1]–[25], [27], [30], [32]–[39], [41]–[50]. Records were looked up with `verify_citations.py` for every entry with a DOI or arXiv identifier. Not looked up: [43] (publisher URL only) and [44] (book). [5] and [7] differ only in how the collaboration author is listed. [21] is cited as 2026 and the record gives 2025. Notices: [5] has a correction (doi:10.1038/s41586-026-10559-8) and [20] has a correction (doi:10.1038/s41467-023-41822-5); both are background citations and no claim leans on them.

Incomplete citations: none found.

Uncited relevant work: none named.
