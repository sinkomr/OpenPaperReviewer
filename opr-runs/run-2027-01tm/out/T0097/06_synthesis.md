# Review of "Observation of room temperature intrinsic nonlinear thermoelectric effects in low-dimensional semimetals"

| | |
|---|---|
| Paper | arXiv:2607.21808v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

Citation verification: all

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports all three symmetry-allowed in-plane nonlinear thermoelectric effects (Seebeck, Nernst, mixed-directional) at zero field in thin WTe2 and TaIrTe4, up to room temperature, and attributes them to Berry-curvature and scattering processes. Fourth-harmonic signals that survive the paper's two-heater symmetrization are shown, and the symmetry reasoning for the device geometries is sound. The measured coefficients are not yet secured as intrinsic, especially at room temperature and in the Nernst channel, and the values in Fig. 3 cannot be reproduced from the slopes in Figs. 1 and 2. The mechanism attribution is not established, mainly because the scaling fit omits terms the cited theory allows.

**In plain language.** The authors heat tiny flakes and look for a voltage that grows with the square of the temperature difference. They do see signals of that kind, but ordinary effects could produce much of them unless the two heaters warm the flake in exactly matched ways, which was not checked. The explanation of what causes the effect is not yet supported.

## 2. What the paper establishes

- Linear thermoelectric signals in the WTe2 devices (C-01) and fourth-harmonic signals rising with gradient squared in all three WTe2 geometries at 35 K (C-02).
- The allowed tensor components for a single bc mirror, and that thin WTe2 flakes have that symmetry (A-01, A-03). A Berry-curvature dipole cannot give the Seebeck component (the first half of A-05).
- The probe-swap test correctly shows that an along-channel gradient drives the transverse 4-omega signal (B-05).
- Crystal orientation was checked by Raman (A-06); vertical gradients are small in the model (B-08).
- Maxima near the linear-coefficient maxima (D-05) and magnitudes above the cited magnetic heterostructure value (D-06), taking the values as reported.
- Well-chosen practices: a forbidden-component device, raw heater-swap data in the SI, and dc-offset and higher-harmonic checks.

## 3. Main problems

### 3.1 Critical

#### I-1: The mechanism decomposition is not established (E-06)

The abstract says Berry-curvature and scattering contributions govern the responses. The support is the slope and intercept of a fit S = A sigma^2 + C (Fig. 3 insets). The cited theory [C-005] has Drude and side-jump terms that make S linear in sigma, and the fit omits them; the TaIrTe4 sigma is from bulk crystals [C-004]; and the fitted coefficients do not follow from the plotted signals (I-6). The one symmetry statement that holds is that a Berry-curvature dipole cannot produce the Seebeck component. Resolution: same-device sigma over a wide range and a three-term fit on signals first shown to be intrinsic.

### 3.2 Major

#### I-2: The scaling analysis has an incomplete model and a wrong input (E-01, E-02, E-03, E-04, E-05)

SI XI excludes the linear-in-sigma term by an argument that applies to the conductivity, not to S. The slope and intercept assignment inherits this. The TaIrTe4 conductivity labelled as thin-flake data comes from flux-grown bulk crystals [C-004]. The TaIrTe4 inset does not show a negligible NLS intercept: its line crosses sigma^2 = 0 near 0.35e-6 with negative slope, against low-temperature values of -0.55 to 0.15e-6. Resolution: as I-1.

#### I-3: Intrinsic signal not separated from temperature-dependent linear response (B-01, C-04, D-08, D-09)

Symmetrization after 2-omega normalization removes the dS/dT term only if both heaters raise the flake temperature in the same proportion to the gradient they make. That is not measured. For TaIrTe4 NLS at 292.5 K the symmetrized part (0.205 uV) is 2.4% of the odd part (8.65 uV), so a 4.7% mismatch would produce all of it; the two heaters differ by 9% in 2-omega response there. The evidence is strongest for WTe2 near 35 K, where dS/dT is near zero. Resolution: flake thermometry under each heater at room temperature, or a phase-shifted two-heater null.

#### I-4: The nonlinear Nernst channel may be parasitic Seebeck response (B-03, B-04)

In the TaIrTe4 NLN device neither the 2-omega nor the 4-omega voltage reverses on swapping heaters (Fig. S7). A transverse Seebeck voltage, the paper's attribution, would reverse. A non-reversing along-strip gradient carries its own dS/dT term that survives symmetrization, and the 4-omega/2-omega ratio (0.036, 0.053) matches that of the NLS device where 4-omega is almost all such a term (0.032, 0.027). The SI proposes a separation using the Nernst signal in field but shows none. Resolution: show it, or use a device with no parasitic signal.

#### I-5: Only one forbidden-component null, and symmetry origin rests on it (C-03, F-03)

The abb signal at 45 K in one WTe2 device is consistent with zero (within about 0.04 uV against 0.15 uV allowed). The other forbidden geometry shows 0.85 uV, explained but not tested, and there is no TaIrTe4 or room-temperature null. Resolution: nulls in both materials at the claimed temperatures.

#### I-6: Coefficient values do not follow from the plotted data and lack systematic uncertainty (D-01, D-02, A-07)

Fig. 3 divided by the slopes of Figs. 1-2 gives 0.47, 2.2 and below 0.15 (WTe2, 35 K: NLS, NLN, NLMT) and 2.8, 0.56 and 0.57 (TaIrTe4, 292.5 K). One lock-in convention would give the same ratio for all (allowing a factor 2 for the mixed channel). The flake was left out of the main thermal model although SI XII.C shows that with it the b gradient is about 39% smaller than the a gradient, which would otherwise be equal, and S scales as 1/gradient^2. Resolution: publish the V(I) data and conversion, and measure the gradient in the sample.

## 4. Minor and cosmetic points

- A-02: With the listed glide and mirror, every in-plane rank-3 component vanishes, including the mixed-directional one.
- A-04: Eq. 5 gives S_baa = -2 S_aab, not -S_aab.
- A-05: No Berry-dipole contribution to NLS is right; "only scattering" omits the nonlinear Drude term.
- B-02: Cancels like the other odd term, so it is removed only as well as the two heaters match.
- B-06: In Fig. S13 (silica, 5 K) the 4-omega signal is about 28% larger at 17.777 Hz, the measurement frequency, than at 7.777 and 11.111 Hz. The exclusion of capacitive coupling stands (SI VIII, Fig. S14).
- B-07: Eq. 14 gives about 13%.
- D-03: Only one point lies above 50 K, and NLMT also changes sign between 30 and 35 K.
- D-04: WTe2 NLS falls twelvefold, and WTe2 has no data above 250 K.
- D-07: Only the gradient overestimate is one-sided; the symmetrization remainder can have either sign.
- E-07: Symmetry is shared, but the temperature dependences differ.
- F-01: Nonlinear thermoelectric effects have been reported; not, as far as found, in these low-symmetry semimetals.
- F-02: No earlier report was found, but the three effects are not all secured as intrinsic.
- F-04: No scattering engineering is attempted.
- Cosmetic (no claim): p. 3 panel letters for WTe2 NLN, NLMT and linear transverse data do not match Fig. 1; the Fig. 3 inset sigma^2 unit label appears wrong by a constant factor; SI S10 caption names NLS for an NLN device; current units in Figs. S8c and S13 appear wrong.

## 5. Concerns raised at intake

None: standard review, automated run.

## 6. References

Supports: refs. 8, 10, 20, 21, 28, 34 (abstract only), 35. Supports in part: ref. 29, which does not support leaving out linear-in-sigma terms. Contradicts: SI ref. 9, cited for thin TaIrTe4, which measured bulk crystals. Other references were not checked beyond their place in the argument.

## 7. Methods

Sound: tensor reduction (Eqs. 1-2), a dedicated forbidden-component device, heater-swap data shown, checks for dc offset and sixth harmonic. Gaps: matching of flake heating between heaters, parasitic gradients, in-sample thermometry, reproducible conversion to coefficients, frequency dependence, the scaling model, and uncertainty and data availability (05_methods.md).

## 8. What would settle the open questions

The first three items are the smallest set that bears on the Critical finding.

1. Measured flake temperature rise under each heater (flake resistance) at every temperature, or a phase-shifted two-heater null.
2. V(I) data and the conversion that gives each Fig. 3 point from each panel of Figs. 1-2.
3. Conductivity measured on the same devices, gated or over a wider range, fitted with sigma^2, sigma and constant terms.
4. Separation of the parasitic along-strip response in the Nernst devices.
5. Forbidden-component nulls in TaIrTe4 at 292.5 K.
6. Frequency sweeps of the symmetrized signal on silica, and on-sample thermometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: TaIrTe4 responses in all three geometries up to room temperature | established in part |
| D-08: intrinsic nonlinear responses up to room temperature in both materials | established in part |
| D-09: all symmetry-allowed components resolved | established in part |
| E-06: Berry-curvature and scattering contributions govern the responses | not established |
| F-03: intrinsic origin in reduced crystal symmetry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thin Td-WTe2 and TaIrTe4 flakes, both pertaining to space group P m35,... | 1 | Supported | none | Medium |
| A-02 | when the entire set of crystal symmetry operations of bulk WTe2 and Ta... | 1 | Contradicted | Minor | High |
| A-03 | the linear and nonlinear thermoelectric responses in the two-dimension... | 1 | Supported | none | High |
| A-04 | to the components Sbaa and Saab , subject to the constraint Sbaa = −Sa... | 1 | Contradicted | Minor | High |
| A-05 | The component Sbbb , namely the NLS effect cannot arise from BCD and t... | 2 | Partially Supported | Minor | High |
| A-06 | The crystal orientation was independently confirmed by polarized Raman... | 1 | Supported | none | Medium |
| A-07 | We do not include WTe2 or TaIrTe4 as separate elements in the model, a... | 2 | Contradicted | Major | Medium |
| B-01 | exploiting the directional nature of linear thermoelectric effects, we... | 3 | Partially Supported | Major | High |
| B-02 | We additionally rule out contributions to the measured response arisin... | 2 | Partially Supported | Minor | Medium |
| B-03 | This enables an analysis analogous to that described above to isolate... | 3 | Unsupported | Major | High |
| B-04 | including the geometry used to measure the nonlinear Nernst effect whe... | 1 | Contradicted | Major | High |
| B-05 | These results demonstrate that the sign (directionality) of the observ... | 1 | Supported | none | High |
| B-06 | since the voltage responses are independent of the driving frequency o... | 2 | Partially Supported | Minor | Medium |
| B-07 | a direct estimate based on Eq. 14 shows that the sixth-order contribut... | 1 | Contradicted | Minor | High |
| B-08 | The temperature gradient within WTe2 along the z-axis is estimated to... | 1 | Supported | none | Medium |
| C-01 | We observe linear thermoelectric responses in all three devices, as sh... | 1 | Supported | none | High |
| C-02 | We observe a clear nonlinear thermoelectric response in all three geom... | 2 | Supported | none | Medium |
| C-03 | we observe no detectable nonlinear thermoelectric response (Supplement... | 2 | Partially Supported | Major | High |
| C-04 | we observe pronounced nonlinear thermoelectric responses at zero magne... | 3 | Partially Supported | Major | High |
| D-01 | The NLS coefficient reaches a maximum value of 4.3 × 10−6 µV K−2 cm in... | 3 | Partially Supported | Major | Medium |
| D-02 | The temperature dependence of the nonlinear thermoelectric coefficient... | 2 | Contradicted | Major | Medium |
| D-03 | In contrast, the NLN and NLMT coefficients display a local maximum aro... | 2 | Partially Supported | Minor | High |
| D-04 | Remarkably, in both materials, the nonlinear thermoelectric coefficien... | 2 | Partially Supported | Minor | High |
| D-05 | The temperatures at which the NLS and NLN coefficients reach their max... | 1 | Supported | none | Medium |
| D-06 | with a magnitude exceeding that reported in magnetic heterostructures2... | 2 | Supported | none | Medium |
| D-07 | the inferred nonlinear thermoelectric coefficients from the symmetrize... | 2 | Unsupported | Minor | High |
| D-08 | Here, exploiting harmonic detection with gradient-reversal techniques,... | 3 | Partially Supported | Major | Medium |
| D-09 | We resolve all symmetry-allowed components of the second-order thermoe... | 3 | Partially Supported | Major | Medium |
| E-01 | Below 55 K, where the Mott–Boltzmann framework remains valid, both the... | 2 | Partially Supported | Major | High |
| E-02 | The electrical conductivity data for thin TaIrTe4 were extracted from... | 1 | Contradicted | Major | High |
| E-03 | the slope (A) and intercept (C) correspond to contributions from skew... | 2 | Unsupported | Major | High |
| E-04 | Recent theoretical work has shown that intrinsic mechanisms that scale... | 2 | Partially Supported | Major | High |
| E-05 | While both the NLS and NLN coefficients exhibit a clear σii^2 dependen... | 2 | Partially Supported | Major | Medium |
| E-06 | demonstrate that both Berry-curvature-related and scattering-induced c... | 3 | Unsupported | Critical | High |
| E-07 | The NLN effect seems to share a common microscopic origin with the non... | 2 | Unsupported | Minor | Medium |
| F-01 | their thermoelectric counterparts have not been demonstrated.... | 2 | Partially Supported | Minor | High |
| F-02 | To our knowledge, this represents the first observation of three disti... | 2 | Partially Supported | Minor | Medium |
| F-03 | Our results show that nonlinear thermoelectricity arises intrinsically... | 2 | Partially Supported | Major | Medium |
| F-04 | engineering effects related to scattering in these materials provides... | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ma et al. 2019 (arXiv v1) | full_text | confirmed |
| C-002 | Kumar et al. 2021 (arXiv v1) | full_text | confirmed |
| C-003 | MacNeill et al. 2017 (arXiv v1) | full_text | confirmed |
| C-004 | Mutch et al. 2022 (arXiv v1) | full_text | confirmed |
| C-005 | Varshney and Agarwal 2026 (arXiv v1) | full_text | confirmed |
| C-006 | Hirata et al. 2025 (arXiv v1) | full_text | confirmed |
| C-007 | Arisawa et al. 2024 | full_text | confirmed |
| C-008 | Liu et al. 2025 | abstract | confirmed |
| C-009 | Sodemann and Fu 2015 (arXiv v1) | full_text | confirmed |

## Appendix C: Limits of this review

- Values such as slopes, ratios and frequency points were read from rendered figures; no raw data are available. Reading uncertainty is about 10-15%.
- The conversion from Figs. 1-2 to Fig. 3 is not given in full, so D-02 rests on the ratios needing to be equal.
- The sample heating estimate (about 100 K at 2.45 mA) extrapolates I^2 from one calibration and assumes the same heater.
- Ref. 34 was read as an abstract only. Refs. 8, 10, 21, 28, 29, 35 and SI 9 were read as arXiv preprints.
- Ref. 36 and other background references were not opened. The novelty search cannot show absence.
- No person has checked this review.
