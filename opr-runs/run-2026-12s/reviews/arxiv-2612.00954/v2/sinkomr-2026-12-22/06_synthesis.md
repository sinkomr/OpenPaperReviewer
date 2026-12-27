# Review of "Nonlinear Quantum Transport in a Ge/SiGe Two-Dimensional Hole Gas"

| | |
|---|---|
| Paper | arXiv:2612.00954, v2 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports second-harmonic voltages on gated Ge/SiGe hole-gas Hall bars in a perpendicular field and attributes them to skew scattering from remote charged impurities in a Rashba system with a directional symmetry-breaking term. The observations are largely borne out by the figures: quadratic in current, oscillating with filling factor, even/odd in field along [100], about a quarter period from the SdH oscillations, and with a different parity mix along [110]. The mechanism is not established. The scaling analysis uses a quantity that exceeds the largest conductivity the Hall resistivity permits, and it treats large intercepts as zero. The most important gap is that capacitive self-gating of the hole gas under the top gate, reported for a gated 2D system in the paper's own ref. [46], is not considered; an order-of-magnitude estimate gives signals comparable with the longitudinal finite-field ones, though smaller than the zero-field and transverse values.

**In plain language.** The measurements show that the voltage at twice the drive frequency is real and structured. The paper explains it by subtle spin-dependent scattering. A much simpler electrical effect, the drive voltage itself slightly changing the number of carriers under the metal gate, could produce part or all of some of these signals and was not tested.

## 2. What the paper establishes

- B-01, B-02, B-03, B-04, B-09: a quadratic, frequency-independent second-harmonic response with oscillations in B; along [100] the longitudinal part is mainly even and the transverse mainly odd; a longitudinal signal remains at B = 0.
- C-01: the longitudinal oscillations are shifted by about a quarter period from SdH below about 3 T.
- F-01: along [110] the longitudinal channel is mainly even below 1 T and, modestly, mainly odd above.
- A-01: density and mobility are mutually consistent. E-01: the C2z symmetry argument is correct. D-01: the plotted coefficient is linear in the plotted variable.
- Methods done well: lock-in quadrature check, reversal and contact-pair tests, five drive frequencies, and temperature series that are linear in Ex².

## 3. Main problems

### 3.1 Critical

#### I-1: The scaling analysis does not identify a mechanism (D-02, D-03, D-04)

At 2.25 T, Fig. 1b gives ρxy ≈ 9.1 kΩ, so σxx = ρxx/(ρxx² + ρxy²) cannot exceed 1/(2ρxy) ≈ 55 µS. Figs. 3c and S12 show 570 µS. The quantity behaves like I/Vx, and Eq. (2) converts current to field with a scalar, ignoring the Hall components that the supplement's Eq. S43 includes. The paper then states that b and c are nearly zero, but every line in Fig. 3e,f extrapolates to zero signal at a finite σ² (0.81 to 0.06 mS²), with intercepts 0.24 to 1.4 times the largest plotted values. Temperature at fixed B also damps the SdH oscillations, which can move both axes together. The scaling law cited was derived for zero field [C-002].

Separately, the channel potential modulates the carrier density through the top gate. With C ≈ 1.1 mF/m² (from the stated layers) d ln p/dV ≈ 4.3 V^-1. Assuming one end of the bar is grounded, the estimate is about 0.9 µV longitudinal at 2.25 T and 70 nA for d lnρxx/d ln p ≈ 10, about 0.5 µV transverse per unit logarithmic slope of ρxy, and about 0.3 µV at B = 0 and 1 µA. Observed values in Fig. 1e,f are 1.5 to 4 µV longitudinal, 9 µV transverse at 2.25 T (21 µV at 3.38 T) and about 2 µV at B = 0 (calculation; order of magnitude; sensitive to ground position, series resistance and the assumed slopes). So the estimate does not account for the zero-field or the larger transverse values as it stands. Self-gating would also give I² scaling, frequency independence, a quarter-period shift, weak temperature dependence at B = 0, and can give an even longitudinal and odd transverse signal. The paper's best reply is that the two sides of the bar give the same longitudinal signal (Fig. S6b); this limits gating by the Hall potential, as in [C-001], but not by the mean channel potential. Such a signal was reported in gated 2D systems [C-001] [C-007]. The paper's controls do not separate it. This is an untested alternative, not a demonstration that it is the cause.

What would resolve it: balanced drive or a moved ground, an ungated or different-dielectric device, comparison of the 2ω traces with C·(dρ/dn)·I², and Fig. 3 redone with the conductivity tensor.

### 3.2 Major

#### I-2: The model does not yet account for the observations (E-02, E-03, E-05, E-04)

The mirror symmetry that gives the parities is chosen to match them. Fig. 4a is positive where Fig. 1c is negative above 4 T, and its scale differs; the paper does not say that a background was removed. Model parameters needed to reproduce it are missing. A uniform λ of 1 meV nm would need gradients that cannot persist across the bar, and no average over local gradients is given [C-004] [C-005]. The zero-field signal is assigned to side-jump by elimination, without the gating alternative.

#### I-3: The absolute scale of R2ω is not reconciled (B-05)

V/I² from Fig. 1e,f exceeds Fig. 1c,d by factors of about 2 to 17 (longitudinal) and from about 2 to over 100 (transverse, 3.38 T). Fig. 1e,f agrees with Fig. 3a,b. The drive current for the field sweeps is not stated.

#### I-4: Spin texture does not follow from the phase shift (C-03)

Any signal proportional to a derivative of the resistivity is shifted by a quarter period.

#### I-5: The linear growth with B is not explained (D-05)

The slopes of Fig. 3g,h extrapolate to zero near 0.8 to 0.95 T, not at the origin a Zeeman term proportional to B suggests, and no calculation is given.

#### I-6: The [110] explanation and contrast are incomplete (F-02, G-01)

Tensor rotation permits both parities but predicts neither their sizes nor the crossover. No linear data, density or mobility are shown for the [110] device. Onsager symmetry (S2.B) already fixes the field parity of linear resistivity for any orientation, but it does not show that the two devices are otherwise alike, so the contrast drawn from them cannot be judged.

#### I-7: The ν = 8/3 state is not demonstrated (B-06)

A shallow split peak in one trace at 1.7 K, with no plateau, activation or density dependence.

#### I-8: The mobility exponent does not match its figure (A-02)

The fit in Fig. S4 has α ≈ 0.98 ± 0.06, not 1.52. Remote impurities are still allowed [C-008], but this is not the stated second criterion.

## 4. Minor and cosmetic points

- A-03: no Dingle plot or uncertainty for τq.
- B-07, B-08: contact and heating controls are less conclusive than worded.
- C-02: R_yxx is not fully suppressed at the 1.58 T line.
- F-03: the stated 1.2-3.5 T range exceeds Fig. 2 (ends near 3.1 T); the odd ratio runs from 0.81 (1.2-2 T) to 0.22 (2-3 T).
- G-02: the device-design outlook is too general to test.
- Fig. 1f signs correspond to negative fields although positive B values are labelled. The supplement omits α1 and one cubic term listed in Table I. Ref. [52] still has a placeholder URL. Fig. S2 names Al/Pd contacts while the text names Al.

## 6. References

Ref. [46] is cited only for sensitivity to field and contacts; its gating mechanism bears directly on this work. Ref. [62] gives a zero-field scaling law. Ref. [44] is cited accurately as a prediction with in-plane field. Refs. [18] and [65] support local spin-orbit terms, not a device-uniform value. Ref. [58] concerns a different filling factor and system; only its abstract was read. Ref. [54] allows, but does not single out, remote impurities.

## 7. Methods

Lock-in detection, frequency and contact checks are sound. Gaps: drive current and grounding unspecified, gating not tested, scaling variable and fit, missing [110] linear data, incomplete model parameters, no data or code statement, no uncertainties.

## 8. What would settle the open questions

Smallest set for the Critical issue: items 1 to 3.
1. Balanced (±V/2) versus single-ended drive at fixed current.
2. Gate sweep giving dρxx/dn and dρxy/dn, compared quantitatively with the 2ω traces.
3. Fig. 3 redone with tensor conductivity and all fitted coefficients with uncertainties.
4. Ungated or differently gated device; more than one device per orientation, with linear data.
5. Drive current for every trace; Dingle plot; µ(p) table.
6. Density and millikelvin temperature dependence of the 8/3 substructure.
7. Full model parameters and an overlay with data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: second-order oscillations emerge | established |
| B-03: [100] parities | established |
| F-01: [110] odd component develops | established |
| C-01: quarter-period shift at low field | established |
| D-04: remote-disorder scattering identified by scaling | not established |
| E-02: single-mirror model accounts for observations | established in part |
| F-02: rotation explains [110] crossover | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Density and mobility | 1 | Supported |  | High |
| A-02 | Mobility exponent | 2 | Contradicted | Major | High |
| A-03 | Dingle ratio and impurity distance | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | Second-order oscillations exist | 2 | Supported |  | High |
| B-02 | Quadratic current scaling | 1 | Supported |  | High |
| B-03 | [100] field parity | 2 | Supported |  | High |
| B-04 | Zero-field response | 1 | Supported |  | High |
| B-05 | Size of the second-order resistances | 2 | Partially Supported | Major | Medium |
| B-06 | ν = 8/3 feature | 3 | Unsupported | Major | Medium |
| B-07 | Contact rectification control | 2 | Partially Supported | Minor | Medium |
| B-08 | Thermoelectric exclusion | 2 | Partially Supported | Minor | Low |
| B-09 | Frequency independence | 1 | Supported |  | High |
| C-01 | Quarter-period shift | 2 | Supported |  | Medium |
| C-02 | Suppression at SdH extrema | 1 | Partially Supported | Minor | Medium |
| C-03 | Phase shift as proof of spin texture | 3 | Unsupported | Major | High |
| D-01 | Linear dependence on σ² | 2 | Supported |  | High |
| D-02 | Scaling variable and field conversion | 2 | Contradicted | Critical | High |
| D-03 | Negligible b and c | 3 | Contradicted | Critical | High |
| D-04 | Mechanism from scaling | 3 | Unsupported | Critical | High |
| D-05 | Linear growth with B from Zeeman splitting | 3 | Unsupported | Major | Medium |
| E-01 | C2z forbids second order | 1 | Supported |  | High |
| E-02 | Accounting for observations | 3 | Partially Supported | Major | High |
| E-03 | Fit of Fig. 4 | 2 | Contradicted | Major | High |
| E-04 | Zero-field signal as side-jump | 3 | Unsupported | Major | Medium |
| E-05 | Source and size of λ | 3 | Unsupported | Major | Medium |
| F-01 | [110] parity change | 2 | Supported |  | Medium |
| F-02 | Rotation explains the crossover | 2 | Partially Supported | Major | High |
| F-03 | Mixed-term contribution | 2 | Partially Supported | Minor | Medium |
| G-01 | No orientation fingerprint in linear transport | 2 | Cannot Evaluate | Major | High |
| G-02 | Outlook | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Iwakiri et al.: arXiv:2306.09907 | full_text | corrected |
| C-002 | Du et al.: arXiv:1812.08377 | full_text | confirmed |
| C-003 | Nakazawa et al.: arXiv:2601.13510 | full_text | confirmed |
| C-004 | Abadillo-Uriel et al.: arXiv:2212.03691 | abstract | confirmed |
| C-005 | Miserev et al.: arXiv:1610.03169 | abstract | confirmed |
| C-006 | Huang et al.: doi:10.1103/PhysRevLett.123.206602 | abstract | confirmed |
| C-007 | Xu et al.: arXiv:2401.00679 | abstract | confirmed |
| C-008 | Das Sarma et al.: arXiv:1304.4668 | abstract | confirmed |

## Appendix C: Limits of this review

- Plot values were read from embedded figure images; reading uncertainties are those of the traces (about ±0.3e8 Ω/A in Fig. 1, ±0.05 µV in Fig. 2) and no raw data were available.
- The self-gating estimate assumes relative permittivities (Al2O3 9, Si0.2Ge0.8 15.1, SiO2 3.9), a grounded bar end, a gate at ac ground, and two-terminal resistances without contact or series resistance; none is stated in the paper.
- Refs. [18], [65], [54], [58] and C-007 were read as abstracts only; most other references and the supplement's thermopower sources were not opened.
- The quantum kinetic derivation (S6) was not re-derived in full, and Fig. 4 could not be recomputed.
