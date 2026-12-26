# Group E

### E-01: zero-gain temperature

**Claim (verbatim).** "Estimating a temperature of 7.9 ± 1.3 K in absence of feedback" (Abstract; App. B)

**Internal evidence.** No zero-gain spectrum or energy is measured at low pressure. T comes from App. B: T = T0 X_A (sin θ0 / sin θ̃0)^2 with X_A = 3.03. Calculation: with θ0 = 20.4 and θ̃0 = 26.0 deg this gives 8.0 K; with the printed 20.2 and 26.3 deg it gives 7.7 K. Equivalently T = (c_A + c_B)/(a_A^2 + a_B^2) = 8.0 K, which makes the assumption plain: the quadrature sum of the couplings is taken as unchanged. The same fit values give T = 12.7 K if a_A alone is unchanged, 7.4 K if a_B alone is unchanged, and 4.2 K if the couplings rose with no extra noise. The ±1.3 K does not include this model uncertainty. The other values are what alternative assumptions give, not measured bounds: a pure in-plane rotation of the magnet, with orthogonal identical coils, does keep the quadrature sum, and this is the most natural reading of the geometry (Sec. II). The paper says the coupling change is "compatible with" that and that it has no full picture (Sec. VI A), and the gain ratios (D-08) do not show the rise of a_A that a rotation implies; the abstract and conclusions nevertheless carry ±1.3 K.

**Literature.** Calibration transfer between pressures has been found to shift by a factor 1.6 in an optical system and was recalibrated with a known drive [C-012].

**Alternatives.** See D-10.

**Standard practice.** Calibrate at the pressure where the temperature is quoted, or measure the zero-gain mean-square angle there with a ringdown-time-long record (P-3, P-11).

**Strongest reading.** T ≈ 8 K if the overall coupling is unchanged; other assumptions about what changed give roughly 4 to 13 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-10
- **Basis:** paper: App. B, Fig. 8
- **Would settle it:** a driven calibration at low pressure.
- **Summary:** 7.9 K holds only if the overall coupling did not change; the quoted error omits that assumption.

### E-02: three orders of magnitude of cooling

**Claim (verbatim).** "Figure 9 shows that the angular motion is cooled by three orders of magnitude." (Sec. V)

**Internal evidence.** Figure 9 is model output: the points are Eq. (C4) evaluated with the fitted g and c_A, not integrals of measured spectra. My numerical integration gives T_eff/T = 6.9e-4 at g = 2540 (a factor 1450), matching the figure. The in-loop spectra follow the model (Fig. 6a). The ratio depends on g and on Θn ∝ 1/c_A, both fitted from the data, and near the optimum is insensitive to g: taking g_B instead changes it by under 10%. It does not use T or the a_A, T0 split.

**Literature.** The minimum of cold damping at large gain is standard [C-007].

**Alternatives.** Extra in-loop noise not in the model would raise the true motion; the out-of-loop residuals (D-07) are the one hint and are not quantified.

**Standard practice.** Out-of-loop check (P-10); not done, noted under D-06 and D-07.

**Strongest reading.** Within the fitted linear model the low-pressure mode energy is reduced about a thousandfold.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratio reproduced numerically from the paper's parameters; it is a model inference, not an integrated measurement.

### E-03: 6 ± 1 mK

**Claim (verbatim).** "we cool the librational mode down to a temperature of 6 ± 1 mK at low pressure." (Abstract)

**Internal evidence.** Calculation: T_eff = T × (T_eff/T) = 7.9 K × 7.5e-4 = 5.9 mK at G = 100 with that data set's c_A (2.6 a_A^2 T0); with the mean c_A (3.03) it is 5.5 mK. So the number follows from the paper's inputs. Its ±1 mK is about the T error alone (16%). The absolute scale carries the calibration assumption of E-01: with T between 4.2 and 12.7 K the same analysis gives about 3 to 9 mK. There is no independent temperature from detector B (D-06).

**Literature.** See E-01.

**Alternatives.** Coupling change other than pure rotation (D-10); unmodelled motion (D-07).

**Standard practice.** Error budget including calibration transfer (P-2, P-11).

**Strongest reading.** A mode temperature of a few millikelvin (about 3-9 mK), 6 mK under the pure-rotation assumption.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: App. B, Figs. 8, 9
- **Would settle it:** low-pressure calibration by known drive, and T_eff from the out-of-loop channel.
- **Summary:** Millikelvin cooling is well indicated; 6 ± 1 mK rests on an untested calibration assumption not in the error.

### E-04: near-optimal cooling reached

**Check.** Calculation: the minimum of 1/g' + g Θn, g' = g/1.053, is at g ≈ 3070 (G ≈ 120); at G = 100 T_eff is within 2% of it. Within this detector noise and filter the claim holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** G = 100 sits at the model minimum.

### E-05: two or three orders under the two pressures

**Check.** High pressure: the largest gain is g ≈ 26-32 (Fig. 5), so T_eff/T ≈ 1/(1 + g/1.053) ≈ 1/25 to 1/31, about 1.4-1.5 orders. Only the low-pressure regime reaches three.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, Eq. (13)
- **Would settle it:** State the factor for each regime.
- **Summary:** High-pressure cooling is a factor of about 25-30, under two orders.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
