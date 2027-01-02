# Review of "Evolution from Landau Quantization to Discrete Scale Invariance Revealed by Quantum Oscillations in Topological Materials"

| | |
|---|---|
| Paper | arXiv:2604.02630v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all (preprint versions read) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper's Supplementary Information (Figs. S1–S12) was not available.

## 1. Summary

The paper reports magnetotransport of p-type HfTe5 crystals to 56 T. Shubnikov–de Haas (SdH) oscillations, periodic in 1/B, appear at low field and log-periodic oscillations, periodic in log B, at high field in the same sweep; the SdH frequencies map an anisotropic ellipsoidal hole pocket; and across ten crystals the log-periodic scale factor λ falls as the SdH frequency F rises. These observations largely hold. The quantitative interpretation does not. The stated law λ ∝ F^-1/2 is contradicted by the paper's own Fig. 4b, whose line has an offset of about −2 (the data follow roughly λ ∝ 1/F), so the "quantitative" vacuum-polarization explanation is not established. Lesser points: the quoted carrier densities are about nine times too low for sample A1 by the paper's own three frequencies, and the λ–s0 formula has the wrong exponent for a field ratio.

**In plain language.** The measurements show two different kinds of wiggles in the electrical resistance as the magnetic field is raised, and a trend between crystals. The authors say a quantum screening effect explains that trend in numbers. The graph offered for this does not follow the formula they derive, so the explanation remains a possibility and not a demonstrated result.

## 2. What the paper establishes

- Hole-type transport and a series of crystals with F from 0.99 to 1.81 T (A-01, A-02, A-04).
- 1/B-periodic structure at low field and log B-periodic structure at high field in one sweep, in two samples and several angles (B-01, B-03), over about three periods.
- A hole pocket whose SdH frequencies follow an ellipsoid with F_a : F_b : F_c about 11 : 1 : 7 (C-01, C-02, E-04); g ≈ 33 and m_b* = 0.015 m0 recompute or agree with the plotted fits (B-05, B-06). The static-field data resolving Zeeman splitting complement the pulsed data.
- λ decreases and the onset field tends to increase with F across ten crystals (D-01).
- To the extent searched, no earlier single-sweep report of both oscillation types was found (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The quantitative law and explanation for λ(n) do not follow from the data (D-02, D-04)

**Established from the paper (calculation).** Fig. 4b's dashed line reaches λ = 1 at F^-1/2 = 0.61 and λ ≈ 3 at 1.0: λ ≈ 5.0 F^-1/2 − 2.0. Values read from Fig. 4a give an intercept of −2.0 ± 0.26 and λ ∝ F^(−0.95 ± 0.07). A law λ ∝ F^-1/2 needs zero intercept (rms residual 0.22 against 0.08). The formula does allow a fitted power λ ∝ kF^(−p) (p ≈ 1.9 here), but nothing predicts p. The derivation step from ln λ ∝ ln(1/κa) to λ ∝ 1/κ is also not valid: it gives λ ∝ κ^(−p) with p set by Q and α*. No Z, Q, α* or a is given. The Z* formula is derived for 2D graphene [C-003]; the authors of the earlier flake study wrote that no complete 3D theory was known to them [C-002]. The Bc formula on p. 10 uses vF = ħkF/m, so α* ∝ 1/kF, under which λ would rise with density, not fall (assumes ln(1/κa) > 1).

**What would resolve it.** A fit of λ(F) with free exponent and stated uncertainties, compared with a prediction from independently estimated parameters with one consistent α*(n).

### 3.2 Major

#### I-2: Vacuum polarization is a candidate, not a demonstrated mechanism (D-03)

The sign is right at fixed α*, and the same proposal, with the same formula, was made for ZrTe5/HfTe5 flakes in ref. 23 [C-002]; the paper does not present it as prior. No measurement separates it from a density-dependent velocity, dielectric or disorder differences.

#### I-3: The Bc fit cannot be checked and needs a non-atomic cutoff (D-07)

No parameters are reported. For s0 ≫ 1 the stated formula has d ln Bc/d ln F ≥ 1.5 − 1/ln(1/κa). The observed slope of about 0.5 needs ln(1/κa) ≲ 1.1, a ≳ 5 nm for β = 1 (calculation; sensitive to β). The formula also omits ε in ξ. The paper cites ref. 11 for the expression; the version read does not contain it [C-001], while ref. 23 does [C-002].

#### I-4: λ for B∥a is not established (C-04)

The 90° trace in Fig. 3c, magnified eight times, shows no evident periodicity, yet gives λ = 1.43 with a very small error bar. The B∥c reduction rests on about two cycles.

#### I-5: "Only after the quantum limit" is partly built into the labelling (D-06)

The log index starts at "the first peak beyond the SdH QOs" (p. 5), so Bc > BQL in every sample follows from the definition. A fit over the whole field range with both components would test it.

#### I-6: The interaction-driven spectrum is an inference (E-01)

The crossover is observed. Quasi-bound states are the established model for the log-periodic part [C-001], [C-005], but this paper adds no independent probe of them or test of alternatives.

## 4. Minor and cosmetic points

- A-03: n = (1/3π²)(2e/ħ)^(3/2) sqrt(F_a F_b F_c) = 4.8×10^16 cm^-3 for A1, against 5.57×10^15 quoted (factor 8.7), from the paper's own frequencies. The values still show relative variation, which is what p. 5 says they are for.
- D-05: the critical density 2.52×10^16 cm^-3 inherits this and extrapolates an unsupported fit form; other forms put λ = 1 at F ≈ 3.2 or 4.0 T instead of 2.71 T.
- C-05: for λ = B_{i+1}/B_i the relation is λ = e^(2π/s0) [C-002], not e^(π/s0), which is the radius ratio [C-001]. No number in the paper depends on it.
- A-05: absence of SdH in B1, C1, C2 rests on Fig. S1; B-07: the anomalous Hall analysis rests on Fig. S3.
- B-02: λ = 2.57 has no uncertainty; single-period ratios span 2.2–2.75.
- C-03: B cos θ scaling to 45° is expected from the 3D ellipsoid itself.
- C-06: the velocity explanation has the right direction; velocity ratios (about 2.2–2.7) and implied Z*α* ratios (1.45–3) agree only roughly. The b-axis comparison with ref. 48 could not be confirmed.
- E-02: SdH and log-periodic oscillations had been reported in one material (Cr-doped Te), though at different field orientations, not in one sweep [C-010].
- E-05: "controllable platform" has no stated test.
- Text: Fig. 2f cited for the LK fit (2j); Fig. 3i cited for the λ reduction (3h); the θ2 plane is called a–c on p. 7 but is b–c; "critical field of F" is a frequency.

## 6. References

Refs 24, 33, 35 (as a spherical approximation) and 36 support their use. Ref. 11 supports the phenomenon; the version read does not contain the Bc expression cited to it. Ref. 15 supports the Z* formula for 2D graphene only. Ref. 23 states the field-ratio formula with exponent 2π/s0, against the paper's π/s0, and had already proposed vacuum polarization. Ref. 48's b-axis velocity comparison could not be confirmed from the preprint text. Ref. 12 was read only as the 2018 preprint.

## 7. Methods

Sound: pulsed and static fields combined; LK, fan-diagram and ellipsoid analyses consistent with the plotted data. Gaps: background function and robustness not given; few uncertainties; current, heating and angle accuracy unstated; densities from a sphere; model parameters unreported; supplement and data not available.

## 8. What would settle the open questions

Smallest set for the Critical issue: (1) λ with uncertainties for each crystal and a free-exponent fit; (2) vF(n) from angle-resolved LK analysis per crystal; (3) a single model with stated Z, Q, a, ε predicting λ(n) and Bc(n).

Further: ellipsoid and Hall densities; crystals with F > 2 T; background-independent extraction and log-B FFT; a quieter B∥a measurement; whole-range two-component fits; the supplement and raw R(B).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: SdH to log-periodic in one sample | established |
| C-01: ellipsoidal hole pocket | established |
| C-04: λ falls for in-plane fields | established in part |
| D-01: λ falls, Bc rises with F | established |
| D-02: λ ∝ F^-1/2 agrees with data | contradicted |
| D-03: vacuum polarization as mechanism | established in part |
| D-04: quantitative explanation | not established |
| D-06: log-periodic only beyond quantum limit | established in part |
| E-01: transition to interaction-driven DSI spectrum | established in part |
| E-03: first continuous evolution | established |
| E-04: anisotropy modulates both | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | p-type transport | 1 | Supported | none | High |
| A-02 | SdH frequencies | 1 | Supported | none | Medium |
| A-03 | carrier densities from an isotropic sphere | 1 | Partially Supported | Minor | High |
| A-04 | density series exists | 1 | Supported | none | Medium |
| A-05 | no SdH in low-density samples | 1 | Cannot Evaluate | Minor | Low |
| B-01 | SdH then log-periodic in one sweep | 2 | Supported | none | Medium |
| B-02 | λ = 2.57 in A4 | 1 | Partially Supported | Minor | Medium |
| B-03 | log-periodicity signals DSI | 2 | Supported | none | Medium |
| B-04 | quantum-limit field of A4 | 1 | Supported | none | Medium |
| B-05 | g ≈ 33 | 1 | Supported | none | Medium |
| B-06 | m* = 0.015 m0 | 1 | Supported | none | Medium |
| B-07 | intrinsic anomalous Hall effect | 2 | Cannot Evaluate | Minor | Low |
| C-01 | ellipsoidal hole pocket | 1 | Supported | none | Medium |
| C-02 | band masses | 1 | Supported | none | Medium |
| C-03 | quasi-2D then 3D | 2 | Partially Supported | Minor | Medium |
| C-04 | λ falls for in-plane fields | 2 | Partially Supported | Major | Medium |
| C-05 | scale-factor formula | 1 | Contradicted | Minor | High |
| C-06 | velocity anisotropy explains λ | 2 | Partially Supported | Minor | Medium |
| D-01 | λ falls and Bc rises with F | 2 | Supported | none | Medium |
| D-02 | λ ∝ F^-1/2 | 2 | Contradicted | Critical | High |
| D-03 | vacuum polarization as mechanism | 2 | Partially Supported | Major | Medium |
| D-04 | quantitative explanation | 3 | Unsupported | Critical | High |
| D-05 | critical frequency and density | 2 | Unsupported | Minor | High |
| D-06 | log-periodic only beyond the quantum limit | 2 | Partially Supported | Major | Medium |
| D-07 | screening fit of Bc | 2 | Unsupported | Major | Medium |
| E-01 | transition to interaction-driven DSI spectrum | 2 | Partially Supported | Major | Medium |
| E-02 | never seen together before | 2 | Partially Supported | Minor | Medium |
| E-03 | first continuous evolution | 2 | Supported | none | Low |
| E-04 | anisotropy modulates both | 2 | Supported | none | Medium |
| E-05 | controllable platform | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang, H. C. et al., Discovery of log-periodic oscillations in ultraquantum topological materials, Sci. Adv. 4, eaau5096 (2018) | full_text | confirmed |
| C-002 | Liu, Y. Z. et al., Tunable discrete scale invariance in transition-metal pentatelluride flakes, npj Quantum Mater. 5, 88 (2020) | full_text | confirmed |
| C-003 | Katsnelson, M. I., Nonlinear screening of charge impurities in graphene, Phys. Rev. B 74, 201401 (2006) | full_text | confirmed |
| C-004 | Liu, H. W. et al., Discrete scale invariance in topological semimetals, Phys. Rev. B 112, 035115 (2025) | full_text | confirmed |
| C-005 | Wang, H. C. et al., Log-periodic quantum magneto-oscillations and discrete-scale invariance in topological material HfTe5, Natl. Sci. Rev. 6, 914 (2019) | full_text | confirmed |
| C-006 | Galeski, S. et al., Unconventional Hall response in the quantum limit of HfTe5, Nat. Commun. 11, 5926 (2020) | full_text | confirmed |
| C-007 | Li, Q. X. et al., Shubnikov-de Haas oscillations and planar Hall effect in HfTe2, Phys. Rev. B 108, 235155 (2023) | full_text | confirmed |
| C-008 | Liu, Y. Z. et al., Induced anomalous Hall effect of massive Dirac fermions in ZrTe5 and HfTe5 thin flakes, Phys. Rev. B 103, L201110 (2021) | full_text | confirmed |
| C-009 | Li, Q. et al., Chiral magnetic effect in ZrTe5, Nat. Phys. 12, 550 (2016) | full_text | confirmed |
| C-010 | Zhang, S.-J. et al., Coexistence of logarithmic and SdH quantum oscillations in ferromagnetic Cr-doped tellurium single crystals, arXiv:2307.09139 (2023) | full_text | confirmed |
| C-011 | Wang, H. C. et al., Chiral anomaly and ultrahigh mobility in crystalline HfTe5, Phys. Rev. B 93, 165127 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S12 not available; no published version found.
- No raw data; values were read from figures (uncertainties given where used). Fit results above are from read-off points.
- Outside sources were read as arXiv versions, not published versions; ref. 12 as a 2018 preprint. Text only was read; their figures were not examined.
- Priority claims were checked by a limited search.
- Other references were record-checked only where an identifier was found, or not checked.
