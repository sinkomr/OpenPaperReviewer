# Review of "Layer-engineered quantum anomalous Hall effect in twisted rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2601.14014v2 |
| Notices on the paper | none found on arXiv or on the publisher page of the published version (doi:10.1038/s41563-026-02711-6) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport measurements on seven dual-gated twisted rhombohedral graphene devices: quantum anomalous Hall (QAH) states with Chern number C = 3, 4, 5 in monolayer-on-N-layer stacks at one electron per moiré cell, gate-controlled reversal of the sign of C, and a displacement-field-driven change from C = 3 to C = 4 in a bilayer-on-tetralayer stack. These central observations are supported by zero-field hysteresis loops and Landau-fan slopes, and independent preprints cited by the paper report similar results. Two things need narrowing. The rule that the layer number sets C holds for the devices measured, but the paper's own calculations show that C also depends on twist angle and interlayer potential. The statement that quantization and suppressed longitudinal resistance hold across seven devices is not borne out by the Extended Data for several states.

**In plain language.** The experiments show that stacking different numbers of graphene layers with a slight twist gives electrical channels along the edges whose number can be chosen and, in one case, changed with a voltage. The main measurements are convincing. The claim that the layer count alone fixes the number is too simple, and not every state in every device is as clean as the text says.

## 2. What the paper establishes

- QAH states with C = N at ν = 1 for N = 3, 4, 5 (C-01, C-03, C-04), with plateaus near h/3e², h/4e², h/5e² at zero field and matching fan slopes for N = 3 and 4. For N = 5 the fan data are in ref. 39 and the plateau reads about 2.5% high.
- The sign of C near ν = 3 in a (1+3) device is reversed by density or displacement field, shown at B = 0.1 T, with quantized ρxy persisting at zero field (D-01, D-02, D-04).
- A displacement-field change between C = 3 and C = 4 QAH states in device D4, with two zero-field plateaus, a longitudinal-resistance maximum between them and matching fan slopes (E-01 to E-03).
- Layer choice and gating therefore both change C on this platform (F-03).
- Supporting observations: twist angles that agree between two methods (A-02), an isolated calculated Chern band at the stated parameters (B-01), temperature robustness to a few kelvin (C-06), anomalous Hall response at non-integer filling and a C = 2 signature at ν = 3/2 (C-08, C-09).
- Method strengths: dual graphite gates on the new devices, symmetrization stated explicitly, replicate (1+3) devices, and a calculated θ–Δ scan of Chern numbers.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The rule that the layer number sets C is stated without its conditions (C-02)

N = 4 and N = 5 each rest on one device at one twist angle. In the paper's ED Fig. 10, the calculated C for (1+4) is 1 below about θ = 1.15–1.3°, and (1+5) gives C = 5 only above about 1.35°, with C = 1 or 2 elsewhere. D2 (θ = 1.16°) sits near the edge of its calculated window. The figure shows this dependence, but the abstract and conclusion state the rule without it. The supported statement is that C equals N in the measured window (θ = 1.16–1.40°, negative D, ν = 1). Devices at other twist angles for N = 4 and 5 would test the rule.

#### I-2: Robustness across seven devices is overstated (F-01)

The Discussion says the states show "well-developed quantization and suppressed longitudinal resistance … across seven devices". In ED Fig. 8c (D6, ν = 3) ρxx is about 0.17–0.19 h/e² (about 4.6 kΩ) beside ρxy = h/3e². In ED Fig. 9c (D7, ν = 2.88) ρxx is about 0.12 h/e² at saturation and up to 0.27. In ED Fig. 7c (D5) the C = 3 state has ρxy near 0.19 h/e² at zero field and reaches h/3e² only above about 0.6 T. The ν = 1 states of D1, D2, D4 and D7 do fit the description; D6 at ν = 1 keeps ρxx ≈ 0.065 h/e² (1.7 kΩ, ED Fig. 8b). Fig. S5, cited for the sentence, was not read. A table of zero-field ρxy and ρxx for every device and state would settle it.

![Extended Data Fig. 7c: hysteresis loop of device D5](figures/ed7c_d5.png)

*What to look at: at B = 0 the Hall trace (blue) sits near 0.19 h/e², well below the dashed h/3e² line. From ED Fig. 7c of Chen et al., arXiv:2601.14014v2; cropped.*

## 4. Minor and cosmetic points

- A-01: only the D4 Raman spectra visibly separate rhombohedral from Bernal stacking; D1 and D2 spectra look the same.
- A-03: no graphene–hBN alignment angles are given.
- B-02: the Hartree-Fock versus single-particle comparison is not shown in the material read.
- B-03: theory agreement is in ordering only; no D-to-Δ mapping.
- C-07: screening is not separated from twist angle as the reason for the larger |D|.
- C-10: translational symmetry breaking at ν = 3/2 is inferred from an unquantized state.
- D-03: sign reversal of C with D within one sweep was reported earlier with unequal |C| (C-007).
- D-05: a direct effect of D on valley energetics is not separated from a shift of the gap.
- E-04: the Arrhenius window (about 2–6 K) overlaps the collapse of the Hall signal, so 2.1 and 1.0 meV are effective slopes.
- E-05: an independent report of the (2+4) transition (C-003) predates v1.
- F-02: "improved robustness compared to other systems" names no comparison.
- F-04: extension beyond N = 5 is not calculated, and the calculated window narrows with N.
- F-06: the statement that access to designed high-C QAH states "remains elusive" conflicts with works the paper cites (C-001, C-008, C-003, C-002).
- Cosmetic: ED Figs. 3 and 4 captions swap ρxx and ρxy; ED Fig. 4 writes Δxx twice; "Cuire temperature".
- Missing: numerical plateau values with uncertainties; contact configurations; W/L.

## 6. References

Refs. 39, 54, 55, 40 report what they are cited for; 39, 54 and 55 also overlap the paper's results. Refs. 48 and 49 support the doping-reversal mechanism. Ref. 33 supports earlier electrical switching of chirality. Ref. 32 supports the narrow comparison on D switching only in part, as a priority check. All were read as arXiv versions. Other references were not opened; refs. 16, 26 and 47 (C-010 to C-012), which bear on C-07 and C-10, are unverified and no verdict rests on them.

## 7. Methods

Transport and symmetrization procedures are standard and zero-field loops are shown. Gaps: no numerical quantization values or uncertainties; Středa lines placed without a fit; activation fits near the ordering temperature; single devices for N = 4 and 5; calculation parameters only in unread supplementary material; data on request in v2.

## 8. What would settle the open questions

1. (1+4) and (1+5) devices at other twist angles (C-02).
2. Zero-field ρxy and ρxx, with uncertainties, for every device and state (F-01, C-03).
3. Gap against fit window (E-04).
4. D sweeps at densities tracking the gap, and repeated write cycles at B = 0 (D-01, D-05).
5. Deposited raw data and model parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: QAH with C = N, N = 3, 4, 5 | established |
| C-02: layer number directly sets C | established in part |
| D-01: sign of C switched by doping or D | established |
| E-01: D-driven C = 3 to C = 4 transition | established |
| F-03: C programmable and electrically tunable | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Raman confirms stacking in final stacks | 1 | Partially Supported | Minor | Medium |
| A-02 | θ from filling and Brown-Zak | 1 | Supported | none | Medium |
| A-03 | Graphene misaligned with hBN | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Calculated isolated band with C = N | 2 | Supported | none | Medium |
| B-02 | HF leaves topology unchanged | 1 | Cannot Evaluate | Minor | High |
| B-03 | (2+4) transition agrees with calculation | 2 | Partially Supported | Minor | Medium |
| C-01 | QAH with C = N at ν = 1 | 2 | Supported | none | High |
| C-02 | Layer number directly sets C | 2 | Partially Supported | Major | Medium |
| C-03 | Quantized ρxy, vanishing ρxx (D1–D3) | 2 | Supported | none | High |
| C-04 | Středa slopes C = 3, 4 | 2 | Supported | none | High |
| C-05 | States at electrons away from interface | 1 | Supported | none | Medium |
| C-06 | Quantization to 3 K, ordering to 8 K | 1 | Supported | none | Medium |
| C-07 | Screening explains larger |D| | 1 | Partially Supported | Minor | Medium |
| C-08 | AHE at non-integer filling | 1 | Supported | none | Medium |
| C-09 | C = 2 signature at ν = 3/2 | 2 | Supported | none | Medium |
| C-10 | Translation breaking / charge order | 2 | Partially Supported | Minor | Medium |
| D-01 | Sign of C switched by n or D | 2 | Supported | none | High |
| D-02 | Quantization persists at B = 0 | 2 | Supported | none | High |
| D-03 | Novelty of opposite C in one D scan | 2 | Partially Supported | Minor | Medium |
| D-04 | Doping reversal via edge magnetization | 1 | Supported | none | Medium |
| D-05 | D changes valley energetics directly | 2 | Partially Supported | Minor | Medium |
| E-01 | D-driven C = 3 ↔ 4 transition | 2 | Supported | none | High |
| E-02 | Plateau D ranges | 1 | Supported | none | High |
| E-03 | ρxx maximum between plateaus | 1 | Supported | none | High |
| E-04 | Activation gaps 2.1 and 1.0 meV | 1 | Partially Supported | Minor | Medium |
| E-05 | Such transition not realized before | 2 | Partially Supported | Minor | High |
| F-01 | Suppressed ρxx across seven devices | 2 | Contradicted | Major | Medium |
| F-02 | Improved robustness vs other systems | 2 | Unsupported | Minor | High |
| F-03 | C programmable and tunable | 2 | Supported | none | High |
| F-04 | Extension to higher C | 2 | Unsupported | Minor | Medium |
| F-05 | Topological transistor | 1 | Supported | none | Medium |
| F-06 | High-C designed QAH still elusive | 2 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Liu et al., Diverse high-Chern-number quantum anomalous Hall insulators in twisted rhombohedral graphene, arXiv (2025) | full_text | confirmed |
| C-002 | X. Wang et al., High-Chern-number orbital magnetism in twisted rhombohedral graphene, Nature Materials (2026) | full_text | confirmed |
| C-003 | Z. Li et al., Fractional high-Chern insulator in twisted rhombohedral graphene, Nature (2026) | full_text | confirmed |
| C-004 | Y. Choi et al., Superconductivity and quantized anomalous Hall in rhombohedral graphene, arXiv (2024) | full_text | confirmed |
| C-005 | H. Polshyn et al., Electrical switching of magnetic order in an orbital Chern insulator, Nature 588, 66 (2020) | full_text | confirmed |
| C-006 | J. Zhu, J.-J. Su, A. H. MacDonald, Voltage-controlled magnetic reversal in orbital Chern insulators, Phys. Rev. Lett. 125, 227702 (2020) | full_text | confirmed |
| C-007 | J. Ding et al., Electric-field switchable chirality in rhombohedral graphene Chern insulators stabilized by tungsten diselenide, Phys. Rev. X 15, 011052 (2025) | full_text | confirmed |
| C-008 | J. Dong et al., Observation of integer and fractional Chern insulators in high Chern number flatbands, arXiv (2025) | full_text | confirmed |
| C-009 | C.-Z. Chang, C.-X. Liu, A. H. MacDonald, Colloquium: Quantum anomalous Hall effect, Rev. Mod. Phys. 95, 011002 (2023) | full_text | confirmed |
| C-010 | R. Su et al., Moiré-driven topological electronic crystals in twisted graphene, Nature (2025) | metadata | unverified |
| C-011 | Y. Shi et al., Electronic phase separation in multilayer rhombohedral graphite, Nature (2020) | metadata | unverified |
| C-012 | H. Polshyn et al., Topological charge density waves at half-integer filling, Nature Physics (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Not read: Supplementary Information and Figs. S1, S2, S5, Tab. S1 (the publisher's file host was refused by this session's network settings); the peer-review file was deliberately not opened.
- Not read: the Zenodo deposit named by the published version (HTTP 429 twice).
- The published Nature Materials version was not reviewed.
- Outside sources were read as arXiv versions. Refs. 16, 26, 47 and other background references were not opened, so citation verification is partial.
- Values read from plots carry the stated reading uncertainties; no numerical data were available.
- No check was made of the Hartree-Fock calculations themselves.
