# Review of "Band-Resolved Superconducting Gaps via the Thermal Hall Effect in CeRu2"

| | |
|---|---|
| Paper | arXiv:2610.22361v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures specific heat, magnetotransport, thermal conductivity and thermal Hall conductivity of CeRu2 and argues that a low-field sign change of κxy puts the larger of two gaps (13 and 8 K) on heavy Ce 4f electron sheets and the smaller on hole sheets. The sign change itself is shown, and within a two-isotropic-gap model with unchanged scattering times it does favour that ordering. The assignment is not established as unambiguous. The mean free paths are printed ten times too small, so the dirty-limit argument for constant lifetimes and for the Caroli-Cyrot mechanism fails; and the fitted model misses part of the low-field data, including the 2.1 K peak it is said to explain.

**In plain language.** A superconductor can have different "energy gaps" for different groups of electrons. The authors use how heat is deflected by a magnetic field to work out which group has which. Their measurement points in the direction they say, but the steps that would make it certain have errors or are missing.

## 2. What the paper establishes

- The normal state is described well by a compensated two-band fit with µh/µe = 0.68 (A-01), and the Wiedemann-Franz law is recovered near 2 K at 9 T (A-02).
- A two-gap model reproduces the zero-field specific heat (B-02); recomputing it from Table S1 matches the data.
- κxx/T rises strongly below Tc (C-01).
- At 0.5 T, κxy changes sign on cooling, from electron-like to hole-like, and the effect fades with field (D-01).
- Above about 0.3 Hc2, κxy normalized to its normal-state value is linear in field (E-01); the analytic statement that a mean-field gap law gives a 3/2 power near Hc2 is correct (E-03).
- Bulk superconductivity is shown (E-05). The related niobium preprint is reported correctly (F-06), as is the open state of the gap question (F-08).
- Methods done well: the same piece of crystal for magnetization and transport, zero-field cooling before each sweep, field antisymmetrization, and Hall data whose two-band fit is self-consistent.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The dirty-limit premise is wrong by the paper's own numbers (A-06, A-07, E-04)

With n = 1.8 × 10²¹ cm⁻³ per band, kF = 3.76 nm⁻¹ and ℓ = ħkFµ/e gives 63 nm (electrons) and 42 nm (holes), not 6.3 and 4.2 nm. With ξ0 = 7.1 nm the crystals are on the clean side, ℓ/ξ0 ≈ 9 and 6. Two steps rest on the opposite: that scattering times are pinned below Tc, and that the Caroli-Cyrot dirty-alloy result explains the linear recovery (Ref. [37] could not be opened [C-012], unverified). The residual resistivity ratio and the Wiedemann-Franz recovery still support impurity scattering dominating the normal state, but neither constrains lifetimes in the vortex state. In clean CeCoIn5 a low-field κxy peak was traced to a lifetime increase below Tc [C-010]; see also [C-011]. Resolution: lifetimes measured or constrained below Tc.

#### I-2: The model misses low-field data, including the 2.1 K peak (D-05, D-02, D-07)

The curves of Fig. 3(a), with one free coefficient per field, follow the sign change but miss the 0.5 T points by up to 0.6 × 10⁻³ W K⁻² m⁻¹ T⁻¹. At 0.5 T, Fig. 2(b) gives κxy/T = 1.4 × 10⁻³ at 2.1 K and Fig. 2(a) gives 0.30 × 10⁻³ at 2.23 K (W K⁻² m⁻¹). Eq. (1) with the Fig. 3(d) coefficients gives 0.26-0.46 × 10⁻³ between 0.25 and 1 T, against a measured 2.1 × 10⁻³ at 0.25 T. The zero-field readings are ±0.4 × 10⁻³ instead of zero. Vortex history, imperfect antisymmetrization or a steep temperature dependence are all open. Resolution: repeated sweeps by both protocols with error bars.

![The 2.1 K field sweep, the temperature sweeps and the model](figures/peak_2p1K.png)

*What to look at: the blue field sweep lies several times above the red temperature-sweep points and the black model. Redrawn from the vector coordinates of Figs. 2(a,b) of Hall et al., arXiv:2610.22361v1; model added by this review.*

#### I-3: The assignment is model-dependent, not resolved (F-02, F-03, B-03, C-03, D-03, E-02)

The logic holds inside the model: with electrons dominating above Tc, a positive κxy needs hole quasiparticles to freeze out more slowly, and swapping the two gaps in Eq. (1) removes the sign change. The model assumes two isotropic gaps, although earlier work describes an anisotropic gap [C-002], [C-003], [C-004], [C-005]; unchanged lifetimes (I-1); and no other Hall channel. Fig. 3(b) is model output, so it cannot exclude phonon skew scattering. The intermediate-field intercept is an extrapolation whose single-band behaviour is asserted. The zero-field κxx split is about 95% phonons at 2.1 K, so it does not test the electronic assignment. What would hold: a smaller effective gap for hole-like quasiparticles, if lifetimes do not change.

#### I-4: The 4f, heavy-sheet character is not measured (F-04)

Table S1's weights 0.83 and 0.18 are labelled electron and hole on the strength of the κxy argument, so the fivefold mass ratio is not independent confirmation. The labelled weights imply masses of about 37 and 8 electron masses, not compared with quantum oscillations. The cited band calculation was readable only as an abstract, which mentions a large hole sheet [C-007]; a photoemission study not cited by the paper reports dispersive hole bands around Γ [C-015]. Resolution: orbital- and sheet-resolved data or calculation.

## 4. Minor and cosmetic points

- D-04: the curves of Fig. 3(a) multiply the gaps by sqrt(1 − H/Hc2(T)). The supplement states this scaling for κxx (Eq. (19)) but Eq. (1) writes field-independent Re,h(T). With the scaling, the drawn curves are reproduced to 0.02 × 10⁻³; without it they differ by up to 0.85 × 10⁻³ rms. Eq. (1) should say so.

![Fig. 3(a) curves against Eq. (1)](figures/fig3a_eq1.png)

*What to look at: the grey curve (drawn in the paper) follows the dashed blue line (with the field scaling), not the red one (Eq. (1) as written). Curves redrawn from the vector coordinates of Fig. 3(a) of Hall et al., arXiv:2610.22361v1, with two calculations by this review added.*

- A-05: the fivefold mass ratio "confirms" nothing independently, since the band labels of the specific-heat weights come from the κxy argument (p. 2).
- A-03, A-04: Lxy/L0 ranges over 0.70-0.95; the "excellent agreement" for λ0 uses the low end, Eq. (11) a higher value.
- B-01: the single-gap deviation shrinks from 5.7% to 1.9% rms in C/T when its residual is free (calculation against the two-gap curve).
- B-04: the weight sum gives 29.1, not 28.1 ± 0.3; it is not an entropy balance. B-05: asserted without analysis.
- C-02: ℓb = 0.9 mm is twice the Casimir length, and the Eq. (23) prefactor is about 25 times below the standard Debye one.
- C-04: the free-ch fit is not shown. C-05: "rather than ... phonon background" conflicts with Fig. 1(d) as worded. C-06: c̃h = 0.5 and a 12.1 K curve are used where ch = 0.4 and 13.0 K are discussed.
- D-06: the 1 T crossover depends on the fit model.
- F-01: a cited κ study did assign gaps to sheets [C-014]. F-05: generality not shown. F-07: the earlier ranges are largely maxima and minima of one anisotropic gap, which the comparison does not say.
- Cosmetic: kF is printed as "3.8 nm" (should be nm⁻¹); Fig. 3(c) clips low-field points at −1 without saying so.

## 6. References

Supported as used: [19], [22], [24], [38]. Supported in part: [15], [23] (its 1/(1+αH) form applies to electrons with the phonon term constant), [27], [28], [29], [30] (each reports an anisotropic single gap). Could not be judged: [26], [31], [32], [33] (abstracts only) and [37] (record only). Compensation is also stated by the paper as an assumption. No retraction or correction notice was found on records checked.

## 7. Methods

Specific heat: dense data, reproducible fit, unequal model comparison. Normal-state transport: sound; length scales miscomputed. Thermal conductivity: good description, weak constraint on the electronic split. Thermal Hall: sensible protocol, no error bars or noise floor. Analysis: the fitted gap field law is not stated with Eq. (1). One crystal per technique; no data or code statement.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Major findings; there are no Critical ones.

1. Publish the fitting code, state the gap field law in Eq. (1), give be and bh with uncertainties, and a refit with the gap assignment reversed.
2. Repeat the 2.1 and 2.25 K data by field and temperature sweeps, on a second crystal, with error bars.
3. Measure or constrain per-band lifetimes below Tc, and recompute ℓ/ξ0.
4. Fit the specific heat with anisotropic and two-gap models under equal freedom.
5. Obtain sheet-resolved gaps and 4f weights by momentum-resolved probes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: compensated two-band normal state | established |
| B-03: gaps of 13 and 8 K | established in part |
| D-01: low-field sign reversal | established |
| F-02: κxy resolves the assignment | established in part |
| F-03: larger gap on heavy 4f electron sheets | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two-band magnetotransport fixes the normal-state carriers | 1 | Supported | none | High |
| A-02 | Wiedemann-Franz recovery fixes the electronic thermal conductivity | 1 | Supported | none | High |
| A-03 | Constant normal-state thermal Hall prefactor | 1 | Partially Supported | Minor | Medium |
| A-04 | Predicted prefactor agrees with the measured one | 1 | Partially Supported | Minor | High |
| A-05 | Band mass and scattering-time ratios | 2 | Unsupported | Minor | High |
| A-06 | Crystals are in the moderately dirty limit | 1 | Contradicted | Major | High |
| A-07 | Scattering time is pinned below Tc | 2 | Unsupported | Major | Medium |
| B-01 | Deviation from a single isotropic gap | 1 | Partially Supported | Minor | Medium |
| B-02 | Two-gap model describes the specific heat | 1 | Supported | none | High |
| B-03 | Two gap magnitudes of 13 and 8 K | 2 | Partially Supported | Major | Medium |
| B-04 | Sum rule and thermodynamic consistency | 1 | Partially Supported | Minor | High |
| B-05 | Why earlier studies saw smaller second gaps | 2 | Unsupported | Minor | Medium |
| C-01 | Zero-field thermal conductivity enhancement | 1 | Supported | none | High |
| C-02 | Debye-Callaway description of the lattice channel | 1 | Partially Supported | Minor | Medium |
| C-03 | Electronic channel fixed without free parameters | 2 | Partially Supported | Major | Medium |
| C-04 | Free band weight converges to the same value | 2 | Unsupported | Minor | High |
| C-05 | Field recovery argues against a large phonon background | 2 | Partially Supported | Minor | Medium |
| C-06 | Mixed-state profile corroborates the two-band split | 2 | Partially Supported | Minor | High |
| D-01 | Low-field sign reversal on cooling | 2 | Supported | none | High |
| D-02 | Sharp low-field peak at 2.1 K | 2 | Partially Supported | Major | Medium |
| D-03 | Phonon skew scattering excluded | 2 | Unsupported | Major | High |
| D-04 | Curves are Eq. (1) with zero-field BRT factors | 2 | Partially Supported | Minor | High |
| D-05 | Fit captures the temperature evolution and sign reversal | 2 | Partially Supported | Major | High |
| D-06 | Crossover near 1 T | 2 | Unsupported | Minor | Medium |
| D-07 | Coefficients account for the low-field peak | 2 | Contradicted | Major | High |
| E-01 | Linear intermediate-field recovery | 2 | Supported | none | High |
| E-02 | Intercept sign change as signature of the small hole gap | 3 | Unsupported | Major | Medium |
| E-03 | Mean-field gap suppression is not linear near Hc2 | 1 | Supported | none | High |
| E-04 | Caroli-Cyrot origin of the linear recovery | 2 | Unsupported | Major | Medium |
| E-05 | Bulk superconductivity and phase boundaries | 1 | Supported | none | High |
| F-01 | Bulk probes cannot assign gaps to sheets | 2 | Partially Supported | Minor | High |
| F-02 | Thermal Hall transport resolves the assignment | 3 | Partially Supported | Major | Medium |
| F-03 | Larger gap on the 4f electron sheets | 3 | Partially Supported | Major | Medium |
| F-04 | Electron sheets near Gamma are 4f and heaviest | 2 | Cannot Evaluate | Major | Low |
| F-05 | General blueprint | 2 | Unsupported | Minor | Medium |
| F-06 | Related result in niobium | 1 | Supported | none | High |
| F-07 | Comparison with earlier gap values | 1 | Partially Supported | Minor | Medium |
| F-08 | State of the question before this work | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bardeen: doi:10.1103/PhysRev.113.982 | abstract | confirmed |
| C-002 | Kittaka: doi:10.7566/JPSJ.82.123706 | full_text | confirmed |
| C-003 | Mielke III et al.: doi:10.1088/1361-648X/ac9813 | full_text | confirmed |
| C-004 | Gerguri et al.: doi:10.1038/s42005-026-02553-3 | full_text | corrected |
| C-005 | Kiss et al.: doi:10.1103/PhysRevLett.94.057001 | abstract | confirmed |
| C-006 | Hedo et al.: doi:10.1143/JPSJ.64.4535 | abstract | corrected |
| C-007 | Higuchi: doi:10.1143/JPSJ.65.1302 | abstract | corrected |
| C-008 | Hedo et al.: doi:10.1143/JPSJ.67.272 | abstract | confirmed |
| C-009 | Huxley et al.: doi:10.1088/0953-8984/5/41/018 | abstract | confirmed |
| C-010 | Onose: doi:10.1209/0295-5075/80/37005 | full_text | confirmed |
| C-011 | Checkelsky et al.: doi:10.1103/PhysRevB.86.180502 | full_text | confirmed |
| C-012 | Caroli: doi:10.1007/BF02422842 | metadata | unverified |
| C-013 | Zhang: arXiv:2609.15663 | full_text | confirmed |
| C-014 | Boaknin et al.: doi:10.1103/PhysRevLett.90.117003 | full_text | confirmed |
| C-015 | Huang et al.: arXiv:2304.09066 | full_text | confirmed |
| C-016 | Johnston: doi:10.1088/0953-2048/26/11/115011 | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [26], [28], [31], [32], [33], [24] were read as abstracts only and [37] as a record only, after OpenAlex and arXiv title searches found no open copy.
- Preprint versions were read for [15], [19], [22], [23], [27], [29], [30].
- Background references without identifiers were not checked.
- No raw data or code exist to inspect. Values were taken from the PDF's vector graphics and printed numbers.
- The recomputations (BRT, α-model, length scales, Debye prefactor) are this review's own, in Python.
- The Eq. (23) prefactor comparison assumes 24 atoms per cubic cell, matching the paper's three atoms per formula unit in ΘD.
