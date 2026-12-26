# Phase 5: methods deep-dive

## Topic 1: Thermometry and Seebeck/Nernst geometry

**What the paper does.** Steady-state gradient, type-E thermocouple, Sxx = Vxx/ΔT, Sxy = (Vxy/ΔT)(l/w), heater 0.5-2 mA, ΔT 0.5-2 K; linearity check at 50 K (Methods; Fig. S5).

**What standard practice requires.** Thermocouple calibration and its field dependence, lead-thermopower correction and sample dimensions (unverified judgement).

**Assessment.** Sound in part: ΔT ∝ I² and linear voltages at 50 K are a good check, and ΔT(I) is the same at 0 and ±4 T. Gap: no lead correction, no l, w or thickness for Q1 or Q2, no linearity check at 5-10 K where ΔT is a large fraction of T and close to Tm.

**Claims affected.** B-01, A-05, C-02.

**What would close it.** State lead material and correction, dimensions, average sample temperature, and a heater series at 5 K.

## Topic 2: Crystal orientation and reproducibility between Q1 and Q2

**What the paper does.** Q2 in the main text, Q1 in the supplement; Laue shown for Q1 only; Fig. 1(c) axis triad.

**What standard practice requires.** For an orthorhombic crystal whose ordered state is anisotropic in plane [C-002], state the axis along ∇T and along the in-plane field.

**Assessment.** Gap. Axes are not stated, the triad labels the plate normal b although c is the stacking axis, and the two crystals give opposite angle ordering of Sxx at 10-100 K. Nernst results agree better: same sign, similar angle law and size (50 K: 0.18 and 0.19 µV/K at 4 T; 100 K: 0.46 and 0.67; 200 K: 1.0 and 1.15).

![Sxx at 50 K in the two crystals](figures/sxx_q1_q2_50K.png)

*The θ = 0° curve (blue, left; dark grey, right) changes most in Q2 and least in Q1. From Figs. 3(c) and S2(b) of J. Chen et al., arXiv:2612.20398v1; cropped and placed side by side, titles added.*

**Claims affected.** A-03, B-03, B-06.

**What would close it.** Oriented crystals, a third sample, and both current directions.

## Topic 3: Controls and alternative explanations for Sxy

**What the paper does.** Compares Sxy with M (Figs. 2, 4) and with the in-plane orientation.

**What standard practice requires.** Before naming a term anomalous, account for multicarrier Hall and Nernst response with independent transport data [C-001, C-007].

**Assessment.** The in-plane null and the comparison with M are sound. Gap: no multiband analysis, although σxx, σxy and αxy are in hand and the compound is known to be multiband [C-001]. No nonmagnetic analogue. No intrinsic anomalous term isolated.

**Claims affected.** D-04, E-02, E-03, F-02.

**What would close it.** A joint multicarrier fit of σ and α; YbTi3Bi4 as a reference.

## Topic 4: Curve fitting

**What the paper does.** Fits Eq. (1) at five temperatures (Fig. 7); quotes SA at three.

**What standard practice requires.** Parameters with uncertainties, constraints, and a comparison with competing forms.

**Assessment.** Gap. The fits follow the data, but µ, B0, SN, constraints and uncertainties are absent.

*Reviewer's refit.* The black "experiment" polylines of Fig. 7(a-e) were read from the PDF vector paths (`pdftocairo -svg`), converted with the axis ticks, resampled on 400 field points from -3.98 to 3.98 T, and fitted by unweighted least squares with several starting points. The plotted curves are the authors' processed (antisymmetrized) data; the residuals measure shape agreement, not a likelihood, because noise is not given and the residuals are correlated.

| T (K) | Eq. (1): SN, µ (1/T), SA, B0 (T) | rms/max | Two ordinary terms: A1, µ1, A2, µ2 | rms/max | arctan step: rms/max (SA) |
|---|---|---|---|---|---|
| 5 | 0.0101, 0.59, 0.0046, 0.22 | 1.4% | 0.0095, 1.78, 0.0148, 0.38 | 1.9% | 1.1% (0.0054) |
| 10 | 0.0113, 0.75, 0.0169, 0.21 | 0.65% | 0.031, 2.13, 0.033, 0.33 | 1.4% | 0.47% (0.027) |
| 50 | 0.177, 0.43, 0.116, 0.32 | 0.54% | 0.186, 1.68, 0.337, 0.32 | 0.56% | 0.92% (0.15) |
| 75 | 0.331, 0.34, 0.248, 0.44 | 0.56% | 0.675, 0.27, 0.363, 1.33 | 0.41% | 0.95% (0.36) |
| 100 | -0.791, -0.26, 0.275, 0.49 | 0.36% | 1.186, 0.24, 0.387, 1.24 | 0.30% | 0.57% (0.45) |

Amplitudes in µV/K. The two-term mobilities were not checked against ρxx or ρyx, and no physical reading of them is claimed. The point is only that the shape of Sxy at 50-100 K does not require a saturating term.

![Both forms against the data at 75 and 100 K](figures/fit_comparison.png)

*Top: the two forms overlie the data. Bottom: residuals. Redrawn by the reviewer from the vector data of Fig. 7(d,e) of J. Chen et al., arXiv:2612.20398v1.*

**Claims affected.** D-03, D-04, D-05, E-03.

**What would close it.** Report all parameters; fit σ and α together.

## Topic 5: Field-scale and size estimates

**What the paper does.** Invokes Berry curvature without a number.

**What standard practice requires.** A field scale and size consistent with the proposed mechanism [C-005].

**Assessment.** Gap. At 75-100 K M is linear to 6 T and the fitted step saturates below about 1 T (calculation: Eu2+ polarization about 1% of saturation at 0.49 T and 100 K). The size does not discriminate: SA = 0.26 µV/K gives, with σxx of order 7e5 S/m at 75 K, αxy of order 0.2 A m⁻¹ K⁻¹, about a tenth of kB e/(h d) ≈ 2.6 A m⁻¹ K⁻¹ for d ≈ 1.3 nm (estimate; σ at 100 K was not reported). An ordinary signal of this size is also unremarkable [C-007].

**Claims affected.** E-03.

**What would close it.** A calculated αxy(B, T) for the paramagnetic state.

## Topic 6: Processing, noise and availability

**What the paper does.** Symmetrizes and antisymmetrizes in field; data on request.

**What standard practice requires.** Every step described; data deposited.

**Assessment.** Gap, minor. Averaging, smoothing and field-sweep settings are not stated, although Q2 curves at 5 K look noise-free at a signal near 10 nV. Components of α = σS and the assumption Syy = Sxx are not written. Data are on request only.

**Claims affected.** C-03, D-01.

**What would close it.** Deposit raw voltages and describe the processing.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 4, 6; D-01 |
| P-3 | Uncertainties stated | departs | Topic 4 |
| P-4 | Uncertainties propagated | departs | D-05 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Null comparison | complies | C-01, C-02 |
| P-7 | Alternatives tested | departs | Topic 3 |
| P-8 | Processing described | departs | Topic 6 |
| P-9 | Unprocessed data shown | departs | Topic 6 |
| P-10 | Model-choice robustness | departs | Topic 4 |
| P-11 | Evidence for tier-3 claim | departs | E-03 |
| P-12 | Independent lines of support | departs | E-02 |
| P-13 | Conclusions match results | departs | E-03, F-02 |
| P-14 | Samples agree | departs | Topic 2 |
| P-15 | Numbers recomputable | complies | D-01 |
| P-16 | Figures match text | departs | A-03, B-06 |
| P-17 | Distinct data in panels | complies | Figs. 3 and S2 differ, as separate crystals |
| P-18 | Number of crystals | complies | two crystals |
| P-19 | Scatter versus noise | not enough detail to tell | Topic 6 |
| P-20 | Multicarrier alternative | departs | Topics 3, 4 |
| P-21 | Empirical form conditions | departs | Topic 4 |
| P-22 | Field scale versus magnetization | departs | Topic 5 |
| P-23 | Lead correction | not enough detail to tell | Topic 1 |
| P-24 | Crystal axes stated | departs | Topic 2 |

## Effect on verdicts

No verdict changed.
