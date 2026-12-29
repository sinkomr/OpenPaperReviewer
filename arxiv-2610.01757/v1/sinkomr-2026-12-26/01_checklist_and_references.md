# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: Ni L3 REXS with polarization analysis of the incident beam; O K-edge XAS/XLD; transport; DFT/Wannier susceptibility. Ad hoc items are written for REXS, XAS and the calculation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, or a repository, available? | C-AVAILABILITY 1 | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Methods |
| P-3 | Are the same samples and values given everywhere? | C-CONSISTENCY 1 | Whole paper |
| P-4 | Do derived numbers follow from the plotted values? | C-CONSISTENCY 2 | Figs. 2, 3 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-6 | Do separately labelled panels show different data, or say otherwise? | C-CONSISTENCY 4 | Figs. 1b/2d, 2e/3c |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | A-site series, ozone series |
| P-8 | Were selection and analysis protected against expectation? | C-CONTROLS 2 | REXS fits |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | σ-channel, TSDW, c-axis |
| P-10 | Is evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | Headline claims 4, 5, 7, 8 |
| P-11 | Is there more than one independent line of evidence? | C-EVIDENCE 2 | Headline claims |
| P-12 | Do conclusions match results? | C-EVIDENCE 3 | Abstract, conclusion |
| P-13 | Every processing step described? | C-PROCESSING 1 | Fits, XAS normalization |
| P-14 | Unprocessed data shown? | C-PROCESSING 2 | Temperature series |
| P-15 | Are features robust to processing choices? | C-PROCESSING 3 | TSDW, σ fits |
| P-16 | Number of independent samples stated? | C-STATISTICS 1 | All films |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS 2 | TSDW, spectral weight |
| P-18 | Analysis choices disclosed? | C-STATISTICS 3 | TSDW criterion |
| P-19 | Scatter consistent with error bars? | C-STATISTICS 4 | Figs. 2, 3c |
| P-20 | Uncertainty on headline quantities? | C-UNCERTAINTY 1 | TSDW |
| P-21 | Uncertainty carried into derived quantities? | C-UNCERTAINTY 2 | TSDW, spectral weight |
| P-22 | Calibration (photon energy, intensity normalization) described? | C-UNCERTAINTY 3 | Fig. 1c, Fig. 4 |
| P-23 | Is the reflection's resonance separated from La M4 and its energy stated consistently? Benchmark: Gupta et al., arXiv:2409.03210 | ad hoc (REXS) | Fig. 1c |
| P-24 | Does the polarization analysis separate charge-anisotropy from magnetic-moment components in σ? Benchmark: Gupta et al.; Ren et al., arXiv:2409.04121 | ad hoc (REXS) | σ-channel claims |
| P-25 | Is the order-parameter onset defined against background and noise? Benchmark: unverified judgement | ad hoc (REXS) | TSDW |
| P-26 | Are film structure (c-axis, XRD) and oxygen state characterized? Benchmark: unverified judgement | ad hoc (films) | A-site series |
| P-27 | Are XAS spectra normalized (edge jump or fixed window) before spectral weight is compared, and are impurity features excluded? Benchmark: unverified judgement | ad hoc (XAS) | Fig. 4 |
| P-28 | Does the calculation include interactions before claiming suppression of an instability, with inputs stated? Benchmark: unverified judgement | ad hoc (DFT) | Fig. 3d,e |

No core card was dropped whole; image-specific parts of the cards do not apply beyond Fig. 1d.

## Part B: Reference triage

Record checks used `verify_citations.py` on DOIs or arXiv identifiers supplied by the reviewer (the paper gives few). No notices were reported by the lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [28] Ren et al. (La3Ni2O7 films, REXS/XAS) | sole basis for the charge-like identification and band assignment | pp. 1, 3, 6 | matches as arXiv:2409.04121 (preprint year 2024); journal DOI tried did not resolve | high |
| [29] Gupta et al. (spin stripe domains) | SDW temperature dependence, robustness | pp. 1–2 | matches as arXiv:2409.03210 (preprint year 2024); journal DOI tried did not resolve | high |
| [38] Chen et al., NSR (2026) | TSDW unchanged by annealing | p. 1 | matches | high |
| [39] Zhang et al., Nat. Mater. (2026) | same; in-plane channel robust; γ delocalization | pp. 1, 5, 6 | matches | high |
| [36] Khasanov et al. | two orders respond differently to pressure | p. 1 | matches | medium |
| [43] Khasanov et al. (La2PrNi2O6.96) | bulk TN | p. 4 | matches | medium |
| [31] Plokhikh et al. | bulk TN | pp. 1, 4 | matches | medium |
| [42] K. Chen et al., µSR | bulk TN | p. 4 | found as doi:10.1103/blkt-x2ps (title search) | low |
| [30] Yashima et al., NQR | spin–spinless stripe | pp. 1, 6 | matches | medium |
| [37] L. Chen et al., neutrons | spin–spinless stripe | pp. 1, 6 | matches (arXiv title: "Single-stripe magnetic order and bilayer spin dynamics…", differs from the listed title) | medium |
| [48] Dong et al., Nature | apical oxygen vacancies in La3Ni2O7 | p. 5 | matches | medium |
| [49] Dong et al., Nat. Mater. | Pr suppresses vacancies in bulk | p. 5 | matches | medium |

Background, low priority, record matches: [6], [20], [34], [40], [41], [46], [50], [56]. [9] (ozone protocol): DOI tried not found by the lookup; not checked further. All other references: background, not checked (no identifier in the list).

Incomplete or placeholder citations: none seen. Ref. [37] is listed with a title that differs from the current arXiv record.

Relevant work: [38] and [39] are cited, but their reports of an absent or strongly suppressed SDW in superconducting films are not discussed against this paper's persistence result. [29] is cited, but its magnetic-domain reading of the non-monotonic σ signal is not discussed.
