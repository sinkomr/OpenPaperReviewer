# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Techniques central to the headline: (a) vector-current angle-resolved transport in a multi-terminal disc; (b) BKT analysis of nonlinear I–V; (c) critical current as a depairing measurement; (d) TAFF extraction of stiffness. Ad hoc items are written for (a)–(c); (d) is covered under consistency (P-12).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and code behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Are Methods and supplementary material available in the reviewed version? | C-AVAILABILITY | whole paper |
| P-3 | Do headline values carry uncertainties, propagated into derived quantities? | C-UNCERTAINTY | Figs. 2–4 |
| P-4 | Is there a control in which the angular pattern should be absent (isotropic film, rotated device)? | C-CONTROLS | Figs. 2, 3 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 3–7 |
| P-6 | Are processing choices (fit windows, thresholds) disclosed and robust? | C-PROCESSING | α fits, Ic peaks, A1 |
| P-7 | Is the evidence proportionate for tier-3 claims, with independent lines? | C-EVIDENCE | abstract |
| P-8 | Do values agree across text, figures and supplement, and do separately presented measurements agree? | C-CONSISTENCY | all |
| P-9 | How many independent devices support each result? | C-STATISTICS | Fig. 2g |
| P-10 | Does the correlation analysis use independent points and account for shared symmetry? | C-STATISTICS | Figs. 3e, 4e,f |
| P-11 | Is the current distribution in the disc and leads established for each φ, including which element switches first? | ad hoc (a). Benchmark: Chen et al., PRB 106, 214519 (2022), for the angle-resolved resistance method (unverified judgement: the paper could not be opened) | p. 3; v1 ED Fig. 1 |
| P-12 | Do stiffness values from independent methods agree in magnitude? | ad hoc (b) | v1 ED Figs. 4, 5 |
| P-13 | Is the BKT assignment tested beyond α = 3 (jump in α, linear resistance vanishing at TBKT, Halperin–Nelson), against inhomogeneity? | ad hoc (b). Benchmark: Venditti et al., PRB 100, 064506 (2019) | Fig. 2 |
| P-14 | Is the critical current compared with the depairing magnitude and temperature law, with self-heating assessed? | ad hoc (c). Benchmark: Kunchur, Condens. Matter 4, 54 (2019) | p. 4 |
| P-15 | Is the dependence of depairing current on stiffness/effective mass accounted for when Ic is read as pairing? | ad hoc (c). Benchmarks: Kunchur 2019; Zhang et al., Nat. Phys. 22, 527 (2026) | p. 4 |

## Part B: Reference triage

Record checks by `verify_citations.py` (DOIs supplied by the reviewer from memory, then checked against the registry). "Not checked": no identifier looked up.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 25 Xu et al. 2025 | method basis; earlier anisotropic-stiffness result | pp. 2–4 | matches (doi:10.1038/s41467-025-61654-9) | none seen | high |
| 9 Zhang et al. 2026 | cited for the practice the paper argues against; same geometry and observables | p. 1–2 | not checked (identifier not resolved; preprint arXiv:2503.15767 opened) | none seen | high |
| 37 Kunchur 2019 | basis of depairing identification | pp. 3, 4, 6 | matches | none seen | high |
| 28 Cho et al. 2019 | only prior spatial comparison | pp. 2, 3 | matches | none seen | medium |
| 34–36 Nelson–Kosterlitz; Halperin–Nelson; Minnhagen | BKT theory | p. 3 | 34, 35 match; 36 not checked | none seen | medium (no open copy) |
| 38, 41 Bardeen; Romijn | depairing theory | pp. 3, 4 | match | none seen | medium (no open copy) |
| 27 Chen et al. 2022 | angle-resolved method | p. 3 | matches | none seen | medium (no open copy) |
| 43–45 Uemura; Chen; Randeria | Uemura comparison | p. 6 | 43 matches; 44, 45 not checked | none seen | low |

Background, low priority (record matches unless named): 1–8, 10, 12, 14, 15, 17, 20, 22, 23, 26, 31, 39, 50. Not checked (no identifier looked up): 11, 13, 16, 18, 19, 21, 24, 29, 30, 32, 33, 40, 42, 46–49.

**Incomplete or malformed citations.** Ref. 3 prints "TI2Ba2CuO6+δ" (Tl); ref. 4 has no volume or page; ref. 42 reads "Bardeen, J., Cooper, Schrieffer."; Fig. 1i is cited but does not exist.

**Relevant work not cited.** Venditti et al., "Nonlinear I–V characteristics of two-dimensional superconductors: BKT physics versus inhomogeneity", PRB 100, 064506 (2019), arXiv:1905.01221: an inhomogeneous superconductor gives nonlinear I–V without BKT physics, the main alternative to the reading of α here.
