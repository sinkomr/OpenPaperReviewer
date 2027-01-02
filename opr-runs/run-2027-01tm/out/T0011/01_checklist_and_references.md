# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Dropped items: C-CONTROLS 2 (randomization and blinding: not applicable to single-crystal transport); C-CONSISTENCY 4 is kept.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis available and described well enough to repeat? | C-AVAILABILITY | Methods, Data availability |
| P-2 | Do derived quantities (AHC, n_h, mu_h, gamma, T_K) carry uncertainties, carried through? | C-UNCERTAINTY | pp. 4–6, S3 |
| P-3 | Is the AHE compared with a case where it should be absent (H ∥ c, LaAuAl3, T above ordering of moments)? | C-CONTROLS | Fig. 3, S4c |
| P-4 | Is each ordinary alternative to the headline interpretation tested? | C-CONTROLS | Discussion |
| P-5 | Is the extrapolation that gives sigma^A described and robust to the choice of window and to unsaturated M? | C-PROCESSING | Fig. 3b,c |
| P-6 | Is the evidence for tier-3 claims stronger than for routine ones, with independent lines? | C-EVIDENCE | abstract |
| P-7 | Do the conclusions match the results? | C-EVIDENCE | abstract, Discussion |
| P-8 | Do quoted values lie within established limits and agree with each other (recompute)? | C-EVIDENCE / C-CONSISTENCY | throughout |
| P-9 | Same samples and values in all places; do figures show what the text says? | C-CONSISTENCY | Figs. 1f, S2, S4 |
| P-10 | Is the number of crystals stated and the figure-to-crystal mapping given? | C-STATISTICS | Methods |
| P-11 | AHE analysis: is M(H,T) of the same field direction used, and is rho_AH decomposed with rho_xy = R0 B + R_S M at each temperature? Benchmark: Tian, Ye, Jin, PRL 103, 087206 (2009); Nagaosa et al., RMP 82, 1539 (2010). | ad hoc (magnetotransport) | Fig. 3 |
| P-12 | Is the intrinsic/extrinsic separation made with a sigma_xx range wide enough to discriminate the scaling laws? Benchmark: Tian et al.; Nagaosa et al. | ad hoc (magnetotransport) | Fig. 3c,d |
| P-13 | Is rho_zz measured for the tensor inversion in a tetragonal crystal? Benchmark: tensor algebra (no external source). | ad hoc (magnetotransport) | Methods |
| P-14 | DFT of a Ce 4f Kondo metal: is the treatment of correlation (U, DMFT) stated and adequate for claims about Kondo renormalization? Benchmark: Wang, Wu, Zhao, arXiv:2603.06966 (DFT+DMFT for CeCoGe3). | ad hoc (DFT) | Fig. 4, S6 |
| P-15 | Is the Berry curvature shown to come from the named band features (k-resolved or by removing them)? Benchmark: definition of intrinsic AHC (Nagaosa et al.). | ad hoc (DFT) | Fig. 4c |

Techniques: magnetotransport (P-11 to P-13), DFT/Berry curvature (P-14, P-15); thermodynamics and magnetization use core items only.

## Part B: Reference triage

Record check by `verify_citations.py` on DOIs. DOIs were supplied by the reviewer (the paper prints none); a failed lookup of a reviewer-supplied DOI is not a fault of the paper and is recorded as "not checked".

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 12 Xie 2021 | theoretical basis of KNLs | intro, II | matches | none found | high |
| 20 Hirschmann 2021 | tetragonal nodal lines | intro, II | matches | none found | medium |
| 28 Adroja 2015 | magnetic structure, M_sat | II | matches | none found | high |
| 55 Tian 2009 | scaling law used to classify skew scattering | III | matches | none found | high |
| 51 Nagaosa 2010 | Eq. (1), intrinsic/extrinsic | II, III | matches | none found | high |
| 47 Kotegawa 2024 | comparison values | II | matches | none found | medium |
| 7 Cheng 2023 | comparison values | intro | matches | none found | medium |
| 24 Xu 2024 | comparison values | intro | matches | none found | low |
| 23 Li 2025 | comparison values | intro | not checked | — | medium |
| 31 Paschen 1998 | T_N, resistivity | II | matches (title search; DOI 10.1007/s100510050237) | none found | medium |
| 33 Deyerling 2023 | prior DFT | intro list | matches | none found | medium |
| 38 Desgranges 1982 | T_K from entropy | II | not checked | — | medium |
| 48 Alam 2023 | comparison data | Fig. 3d | matches | record carries a correction flag that points to the article's own DOI; no separate notice found | low |
| 5 Siddiquee 2023 | intrinsic AHE example | III | matches (DOI 10.1038/s41467-023-36221-9) | author correction (10.1038/s41467-024-55351-2) | low |
| 21 Shen 2026 | Weyl CeCoGe3 | intro, III | not checked | — | medium |

Background, low priority (checked, match unless said): 1 (online year 2020 vs 2021 print), 2–4, 6, 8–11, 13–17, 19, 22, 27, 34, 37, 39, 40, 52 (not checked), 60, 74; others not checked (25, 26 not checked: reviewer-supplied DOIs were wrong; 18, 29, 30, 32, 35, 36, 41–46, 49, 50, 53, 54, 56–59, 61–73 not checked).

Incomplete citations: [50] "to appear"; no other (an apparent truncation of [73] was a column break).

Relevant work not cited: Y. Wang, W. Wu, J. Zhao, "Flat Topological Nodal Lines in Heavy-Fermion Compound CeCoGe3", arXiv:2603.06966, published as npj Comput. Mater. 12, 171 (2026) (DFT+DMFT: symmetry-protected nodal lines on Γ–Z and X–P near E_F in the isostructural I4mm Kondo compound).
