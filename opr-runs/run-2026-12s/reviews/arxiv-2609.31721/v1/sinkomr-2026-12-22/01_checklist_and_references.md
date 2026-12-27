# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: thermal-laser epitaxy growth, XRD (θ-2θ, φ, rocking curves), XRR, AFM, RHEED, HAADF-STEM, Hall/van der Pauw and PPMS transport. Ad hoc items written for XRD, transport and interface microscopy/coverage.

| Id | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1-2 | Are data and analysis (Bloch-Grüneisen fit, XRR fits, φ widths) available or described? | p.6, p.17 |
| P-2 | C-UNCERTAINTY 1-2 | Do ρ, RRR, Tc, thickness carry uncertainties? | abstract, Figs. 2, 6 |
| P-3 | C-UNCERTAINTY 3 | Are pyrometer, thickness and geometry calibrations given? | p.6 |
| P-4 | C-CONTROLS 1,3 | Is there a like-for-like unseeded control for the seeded film, and are alternatives (thickness, growth rate, run-to-run) excluded? | III.C-D |
| P-5 | C-PROCESSING 1,3 | Are fits (ρ0, XRR, φ FWHM, rocking-curve widths) described? | Figs. 3, 6c, S4 |
| P-6 | C-EVIDENCE 1-4 | Are conclusions matched to results; do record values stand against other work? | abstract, IV |
| P-7 | C-CONSISTENCY 1-4 | Do values agree between text, captions, panels and SI; do derived numbers recompute? | all |
| P-8 | C-STATISTICS 1-4 | How many growths per condition; how much area was imaged? | all |
| P-9 | ad hoc XRD | Is a resolution-limited narrow rocking-curve component being over-read, and does its thickness dependence support the assigned origin? Benchmark: Kalanov et al., J. Appl. Phys. 139, 015302 (2026), doi:10.1063/5.0301746; Miceli and Palmstrøm, doi:10.1103/PhysRevB.51.5506 | III.B, SI III |
| P-10 | ad hoc transport | Are ρ and RRR compared at the same temperature, thickness and substrate as the benchmarks? Benchmark: Terai et al., doi:10.35848/1882-0786/ae72ea | III.D |
| P-11 | ad hoc interface | Is an interface or coverage statement based on enough area, with probe limits stated? Unverified judgement (no benchmark source). | III.C-D, SI IV |

No core card dropped. The "protection against expectation" item is not applicable in practice to this kind of growth study.

## Part B: Reference triage

Record checks: verify_citations.py on 23 references with a DOI or arXiv id.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 16 Terai review | comparison for headline ρ | III.D, I | matches | none | high |
| 20 Olson thesis | Tc comparison values | III.D, I | not checked (no identifier) | - | high |
| 15 Smart et al. 2026 | substrate preparation | I, II.A | matches (journal DOI 10.1088/1361-6668/aea939; listed only as preprint) | none | high (bears on growth-temperature claim) |
| 39 Miceli, Palmstrøm | model for rocking curves | III.B | mismatch: printed pages 4884-4891; record 5506-5509 | none | medium |
| 48 Kalanov | rocking-curve caveat | III.B | matches | none | medium |
| 50 Page | AlN identification | III.C | matches | none | medium |
| 24 Kim et al. (TLE nitrides) | twins; prior TLE TiN | I, III.B | matches | none | medium |
| 25 Takiguchi | bulk lattice parameter | I, III.B | matches | none | medium |
| 51, 52 Steneteg, Kozma | Debye temperature range | III.D | matches | none | medium |
| 19 Ithepalli | low-Q/MBE TiN context | I | matches | none | low |
| 6 Oh | 80 % TLS reduction | I | matches | none | low |
| 28 Smart 2021 | growth rate vs laser power | II.A | matches (same work as ref. 12) | none | low |
| 31 Vaz; 32 Kim (Ti-O) | blue colour, O supply | III.A | 31: printed 2003, record 2004; 32 matches | none | low |

Other background (low): 1, 2, 3, 9, 11, 12, 13, 14, 21, 23 match; 9 carries a publisher's note (doi:10.1063/1.5129931). 4, 5, 7, 8, 10, 17, 18, 22, 26, 27, 29, 30, 33-38, 40-47, 49: background, not checked (no identifier in the list).

Incomplete or placeholder citations: none found. Refs. 12 and 28 are the same paper.

Uncited or under-used work a reader would expect: Kim et al. (ref. 24) is cited for twinning and nitride growth but not compared, although it already reports superconducting TiN on c-sapphire by TLE with NH3 (Tc 5.7 K, per its abstract).
