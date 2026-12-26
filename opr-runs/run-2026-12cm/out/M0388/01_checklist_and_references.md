# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped whole; "protection against expectation" is kept only as disclosure of analysis choices):

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis files available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties with a stated origin, carried through model assumptions? | C-UNCERTAINTY | Table 3, Fig. 6 |
| P-3 | Is instrument calibration described? | C-UNCERTAINTY | Sec. 2.5–2.6 |
| P-4 | Is there a control in which gelation should be absent, and are alternatives tested? | C-CONTROLS | Sec. 3 |
| P-5 | Are all processing and fitting steps described, raw data shown, and results robust to choices? | C-PROCESSING | Sec. 2.6, 3 |
| P-6 | Is evidence proportional, with independent lines and conclusions matched to results? | C-EVIDENCE | abstract, Sec. 4 |
| P-7 | Do samples and values agree across text, tables, figures and captions? | C-CONSISTENCY | whole paper |
| P-8 | Do derived numbers recompute? | C-CONSISTENCY | Tables 1–3, Sec. 2.5 |
| P-9 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 5, 7 |
| P-10 | Are replicates and the unit of replication stated? | C-STATISTICS | Sec. 2 |
| P-11 | Are analysis choices (frames selected, parameters fixed, bounds) disclosed? | C-STATISTICS | Sec. 3.2–3.3 |
| P-12 | Is the scatter in keeping with the error bars? | C-STATISTICS | Figs. 1, 6 |

Ad hoc items, written for three techniques (slit-smeared VSANS; fractal and hard-sphere model fitting; aggregation-kinetics interpretation):

| Id | Question | Benchmark | Where |
|---|---|---|---|
| P-13 | Is the resolution function applied to the model, and checked against a standard? | Zuo et al. 2024 [C-004] | Sec. 2.6 |
| P-14 | Does the Q range span 1/ξ to 1/R widely enough for Df and ξ, and are fits shown over the data? | Teixeira 1988 [C-007] | Fig. 6 |
| P-15 | Are contrast, volume fraction and absolute intensity mutually consistent? | unverified judgement (first-principles) | Eq. 1–3 |
| P-16 | Is a DLCA or RLCA assignment consistent with the fitted Df? | Jungblut et al. [C-001] | abstract |
| P-17 | Is the driving variable (pH, gel time) measured alongside the kinetics? | Moitzi et al. 2011 [C-006] | Sec. 3.3 |

## Part B: Reference triage

| Reference | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| Ramya et al. 2026 (arXiv:2611.34194) | basis of the analysis; comparison; rheology length scales | intro, 2.6, 3 | found on arXiv; matches | none seen | high |
| Teixeira 1988; Chen & Teixeira 1986 | theoretical basis of the fit | 2.6, 3.2 | matches | none reported | high (1988) |
| Zuo et al. 2024 | instrument, reduction, calibration | 2.5–2.6 | found (PMC11001394) | none seen | high |
| Bauland et al. 2024 | method (Kratky, compensated plot), comparison | 3.1–3.2 | matches | none reported | medium |
| Gu & Mildner 2016; Adams et al. 2019 | slit-smearing exponent rule | 3.2 | Gu & Mildner found by title | none seen | medium |
| van Heijkamp et al. 2010 | reaction-limited aggregation; rearrangement | intro, 3.2 | matches | none reported | medium |
| Moitzi et al. 2011 | concentration-dependent restructuring | 3.4 | matches | none reported | medium |
| Han et al. 2024; Zhu et al. 2025 | smearing function | 2.6 | not checked | — | medium |

Background, low priority: all other entries; record lookup was not run for them (the reference list gives no DOIs). Kotlarchyk & Chen 1983, Smith 2021 and de Kruif 2014 match their records.

- Listing defect: "Bouchoux et al. 2015a" is titled "Correction: …" but carries the same pages as 2015b.
- Missing citation: none named beyond the DLCA literature needed for the abstract's final sentence, for which the paper cites nothing.
