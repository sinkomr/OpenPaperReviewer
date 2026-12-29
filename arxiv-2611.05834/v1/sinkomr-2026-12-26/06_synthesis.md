# Review of "Gate-reconfigurable Josephson microwave source limited by thermal noise"

| | |
|---|---|
| Paper | arXiv:2611.05834v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a graphene Josephson junction shunted by a separately gated graphene resistor, emitting at 4-8 GHz, and argues that the emission linewidth is set by Johnson-Nyquist noise at the electron temperature, making the linewidth a thermometer. The device works as described: each gate moves its own parameter, emission follows the Josephson relation to the fourth harmonic, and power can be changed at fixed frequency. The thermal-linewidth result is established more narrowly than stated: at one gate setting and above about 0.5 K the width agrees with thermal noise at the bath temperature. Below that, and across shunt resistance, the electron temperature is computed from the width itself, the 8 MHz analyzer bandwidth is comparable to the narrowest lines with no correction described, and the resistance axis of Fig. 3c is not reproduced from the current-voltage curves of Fig. 2d.

**In plain language.** The authors built a tiny tunable microwave emitter, and the tuning demonstrations hold up. They also say the sharpness of the emitted tone tells you how hot the electrons are. That is checked when the chip is deliberately warmed, but not in the cold regime where the method would be new. Some of the numbers used there do not match other figures in the paper.

## 2. What the paper establishes

- Device and gating (A-01 to A-05): junction gate sets I_c, shunt gate sets resistance (about 0.9-4 Ohm), with I-V curves consistent with a resistively shunted junction.
- Emission (B-01, B-02, B-04, B-06): lines at V = hf/2ne for n = 1-4; power follows I_c^2 to within about 20% (10% above 2 uA^2); width grows with resistance and barely depends on I_c.
- Temperature dependence (C-02, C-06, D-02): above about 0.4-0.5 K the extracted T_el equals T_bath. Because the prefactor uses a resistance matching the gate setting, this is a good test of the thermal formula and a sound part of the work.
- A plain electron-phonon estimate with a published gold-film constant [C-001] gives 0.14-0.17 K, the curve of Fig. 3d (this review's calculation).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Thermal-noise linewidth is validated only in part of the claimed range (C-04, C-05, D-01, D-03)

- T_el is defined by inverting the linewidth formula, so agreement at base temperature cannot test it. The only independent temperature is T_bath in Fig. 4, at V_tg,sh = 3 V, above about 0.5 K.
- The widths near base temperature (10-13 MHz) are comparable to the 8 MHz resolution bandwidth (p. 9), and no lineshape fit or correction is described. With an assumed Gaussian filter, 10 MHz measured would mean about 3.5 MHz intrinsic, and 12.5 MHz about 7 MHz. The Fig. 2b peak wings lie between this case and a pure Lorentzian, so the paper does not let a reader tell how large the correction is. Above 40 MHz it is under 5%; at 20 MHz (T_bath near 0.5 K) it would be up to about 17%, inside the error bars of Fig. 4.
- The high-temperature agreement limits a temperature-independent excess width, but not instrumental-type broadening, which matters far less for broad lines.
- Excess noise at base temperature would appear as a higher T_el. The same gate setting gives 0.31 K (Fig. 4b), 0.25-0.29 K (Fig. 3b), 0.20-0.23 K (Fig. 3d) and about 0.17 K from the model.

Resolution: narrow-RBW or convolution-fit spectra, and an independent electron thermometer under bias.

#### I-2: The resistance dependence does not follow from the paper's other figures (C-03, D-05)

- Fig. 3c reaches R_d^2/R_total = 11.4 Ohm while R_total stops at 3.0 Ohm (Fig. 3d). From the Fig. 2d curve at about 3 Ohm and 5 GHz (V_JJ = 10.3 uV), R_d is about 3.5-3.8 Ohm and R_d^2/R about 4-4.8 Ohm; a sinusoidal resistively shunted junction gives about 4.6. A value of 11.4 would need a bias near 2 GHz. The frequency of Fig. 3c is not stated, so this may be a difference of conditions rather than an error.
- If the smaller abscissa applied at 5 GHz, T_el at the largest R would be about 0.39 K (about 0.33 K with the down-conversion factor), not 0.14 K, and T_el would rise with R, opposite to the model.
- Fig. 2e spectra at 5.0 GHz are about 22, 47 and 71 MHz wide at 0.9, 1.8 and 2.7 Ohm; Fig. 3 implies about half that at the first two.
- The line in Fig. 3c joins the data points; it is not a prediction. The formula also omits the factor (1 + I_c^2/2I^2) [C-002, C-003], about 1.18 at 3 Ohm.

Resolution: a per-point table of I_b, V_JJ, R_total, R_d, FWHM, and the conditions of Fig. 2e.

#### I-3: The impedance dependence of power cannot be checked (B-05)

Power rises only 1.6-fold (72 to 116 fW) from 0.9 to 3.0 Ohm, and the fit in Fig. 2f stays near 68 fW at zero resistance. A source current shunted by a resistor into 50 Ohm gives zero power at zero resistance and about 8-10 times more at 3.0 than at 0.9 Ohm. A series inductance of about 0.12 nH could produce the fitted form (though by a linear estimate not the measured size, at I_c near 2.5 uA), but the model is only in supplementary Fig. S2, which is not available.

#### I-4: The proposed route to a low-noise matched source works against itself (E-03)

By the paper's formula, R near 50 Ohm at 0.25 K gives a linewidth near 500 MHz, against about 10 MHz now. Allowing for the lower Joule heating at higher resistance (T_el near 0.13 K by the sixth-root law) still leaves about 260 MHz. Electron-phonon cooling with T^6 scaling [C-001] narrows the line by only about 32% for ten times the electrode volume.

## 4. Minor and cosmetic points

- A-06: "orthogonal" control needs bias retuning; the shunt gate also changes linewidth.
- B-03: strong harmonics do not show a non-sinusoidal current-phase relation; a sinusoidal shunted junction already predicts a fourth harmonic about 25 dB below the first at these biases.
- C-01: include the down-conversion factor.
- C-07: being above the shot-noise limit excludes shot noise as dominant, not other excess.
- D-04: the three base-temperature values agree only within wide error bars.
- D-06: the parameter-free model cannot be checked without Fig. S3 and parameter values.
- E-02: the thermometry route needs validation under bias.
- Fig. 1c colour bar (-250 to -230 dBm/Hz) is inconsistent with Fig. 2 (2.5 fW/MHz is -176 dBm/Hz).
- Fig. 1c voltages are 4-5% above hf/2e, probably calibration.
- The supplementary link reads "https://doi.org./"; there is no data-availability statement; the number of devices is not stated.

## 6. References

Karvonen et al. [C-001], Giazotto et al. [C-005] and Vervoort et al. [C-004] support their uses (all read as arXiv versions). Likharev and Semenov [C-006], Dahm et al. [C-007] and Spietz et al. [C-008] were not read; the linewidth formula was checked against two later full texts instead. Other records match where checked.

## 7. Methods

Sound: dual-gate design with each gate acting as a control for the other; T_bath sweep as a test of the linewidth prefactor; background subtraction and integration consistent between Figs. 2b and 2c. Gaps: instrument resolution (Topic 1), R_d determination (Topic 2), validation under bias (Topic 3), unlisted model parameters (Topic 4), unavailable calibration and power model (Topic 5), N and data (Topic 6).

## 8. What would settle the open questions

The first two form the smallest set for I-1 and I-2.

1. Per-point table of bias, voltage, R_total, R_d and FWHM for Figs. 2e, 3c, 3d, with frequency and T_bath.
2. Spectra at RBW of 1 MHz or less, or fits including the measured filter shape.
3. FWHM against T_bath at several shunt-gate settings.
4. Independent electron thermometry with the source biased.
5. Supplementary Figs. S1-S4 with circuit and thermal parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: gate-reconfigurable radiator | established |
| A-04: electrostatic power control at chosen frequency | established |
| B-02: harmonics to fourth order | established |
| B-04: power scales with source current | established |
| B-05: power scales with impedance as lumped model expects | not established |
| C-04: linewidth quantitatively thermal | established in part |
| C-05: no excess noise | established in part |
| D-01: thermometer under bias | established in part |
| D-05: heating captured by minimal model | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gate-reconfigurable radiator realised | 2 | Supported | none | High |
| A-02 | Each gate moves one parameter | 1 | Supported | none | High |
| A-03 | Shunt dominates the resistance | 1 | Supported | none | Medium |
| A-04 | Power control at chosen frequency | 2 | Supported | none | High |
| A-05 | Frequency and power tuned largely independently | 2 | Supported | none | Medium |
| A-06 | Orthogonal control | 2 | Partially Supported | Minor | Medium |
| B-01 | AC Josephson lines | 1 | Supported | none | High |
| B-02 | Harmonics to fourth order | 1 | Supported | none | High |
| B-03 | Harmonics attributed to non-sinusoidal CPR | 2 | Unsupported | Minor | High |
| B-04 | Power scales as Ic squared | 1 | Supported | none | High |
| B-05 | Power against impedance follows lumped model | 2 | Cannot Evaluate | Major | Medium |
| B-06 | Linewidth depends on R, not Ic (spectra) | 1 | Supported | none | High |
| C-01 | Thermal linewidth expression | 1 | Partially Supported | Minor | High |
| C-02 | FWHM independent of Ic | 1 | Supported | none | High |
| C-03 | FWHM linear in Rd^2/R, matching expression | 2 | Partially Supported | Major | Medium |
| C-04 | Linewidth quantitatively described by JN noise | 2 | Partially Supported | Major | Medium |
| C-05 | No excess noise | 2 | Partially Supported | Major | Medium |
| C-06 | FWHM rises with bath temperature | 1 | Supported | none | High |
| C-07 | Above shot-noise limit, so thermal | 2 | Partially Supported | Minor | Medium |
| D-01 | Linewidth is a thermometer under bias | 2 | Partially Supported | Major | Medium |
| D-02 | Tel follows Tbath when warm | 1 | Supported | none | High |
| D-03 | Saturation from Joule heating | 2 | Partially Supported | Major | Medium |
| D-04 | Saturation value matches Fig. 3 | 1 | Partially Supported | Minor | Medium |
| D-05 | Heating captured by minimal model | 2 | Partially Supported | Major | Medium |
| D-06 | Disordered-limit prediction, no free parameters | 2 | Cannot Evaluate | Minor | Medium |
| D-07 | Phonons at bath temperature | 1 | Supported | none | Medium |
| E-01 | Independent control not previously shown | 2 | Supported | none | Low |
| E-02 | Route to probe heating | 2 | Partially Supported | Minor | Medium |
| E-03 | Refinements give low-noise source | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Karvonen et al. 2004 | full_text | confirmed |
| C-002 | Sharafiev et al., arXiv:1603.08466 | full_text | confirmed |
| C-003 | Nagaev, arXiv:1911.09941 | full_text | confirmed |
| C-004 | Vervoort et al. 2025 | full_text | confirmed |
| C-005 | Giazotto et al. 2006 | full_text | confirmed |
| C-006 | Likharev and Semenov 1972 | none | unverified |
| C-007 | Dahm et al. 1969 | metadata | unverified |
| C-008 | Spietz et al. 2003 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S4 were not available (no arXiv ancillary files, no published version found).
- Values from figures were read or digitized from rendered images; raw data were not available.
- The Gaussian shape of the analyzer filter is an assumption; the maker's documentation could not be reached from this environment.
- The sinusoidal-junction expressions are a simplification for a graphene weak link; they were used for estimates only.
- Likharev and Semenov, Dahm et al. and Spietz et al. were not read.
