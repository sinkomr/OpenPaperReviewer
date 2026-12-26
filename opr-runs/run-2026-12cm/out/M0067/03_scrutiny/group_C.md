# Phase 3: Group C, Data processing and noise calibration

### C-01: Integer samples per period

**Check.** 666 666.7 Hz / (111.111 Hz x m) = 6000/m, integer for m = 1-6. The 2.0 ms period in the Fig. 5(b) example (498 Hz = 4.48 x 111.111 Hz) does not correspond to an integer m; the paper should say which frequency that trace used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** L = 6000/m is an integer for m = 1 to 6.

### C-02: Throughput and averaging time

**Check.** 6 x 111.1 Hz x 2 branches = 1333 traces per second at most; Figs. 6(c) and 7(c) show usable noise curves at about 1000 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Up to 1333 half-cycles per second; Figs. 6 and 7 use about 1000 s.

### C-03: Trace rejection

**Claim (verbatim).** "This removes sweeps affected by transient mechanical disturbances, short changes of the tip-sample distance, electrical interference, or tunneling instabilities" (Sec. V)

**Internal evidence.** Eq. (4) defines the metric. D_crit1, D_crit2, the fraction rejected and the effect on I-V or noise are not given, and no rejected sweep is shown.

**Literature.** Not a literature question.

**Alternatives.** Selection on I-V similarity could bias the accepted set of junction states, though selecting on current rather than noise limits the effect on F.

**Standard practice.** State thresholds, rejected fractions and F with and without rejection (P-6).

**Strongest reading.** A rejection on I-V shape is a reasonable design; its effect is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** F from Figs. 6 and 7 computed with and without rejection.
- **Summary:** Thresholds, rejected fraction and a before/after comparison are not reported.

### C-04: Calibration accounts for three contributions

**Claim (verbatim).** "calibration algorithm for the noise chain based on a calibration transistor, which makes it possible to account for the dependence of the noise gain on the equivalent load resistance, the intrinsic current noise of the cryogenic amplifier, and the background contribution" (Abstract)

**Internal evidence.** Eq. (9) separates P_bg, G(R) and S_I^Amp. The 1.47 uW to 0.78 uW curve in Fig. 5(d) is followed closely by the model over the whole range of R. From the drawn line: slope about 0.0105 uW/kOhm and high-R intercept about 0.34 uW above P_bg give S_I^Amp = 4kT x slope/intercept of about 7e-27 A^2/Hz (my estimate).

**Literature.** Johnson-noise calibration against a variable resistance is used in [27] (the gated device itself, in its main text) and [28] (an ATF-55143 transistor) [C-005, C-006]; both calibrate at two bath temperatures.

**Alternatives.** The fit could absorb an error in R(V_gate) or T into G and S_I^Amp; how R is determined is not stated.

**Standard practice.** Uncertainties on the fitted terms (P-2). Not needed for the claim that the dependences are accounted for.

**Strongest reading.** The method accounts for the load dependence, amplifier current noise and background.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(d), Eqs. (7)-(9); C-006
- **Summary:** Fig. 5(d) follows the model from below 100 Ohm to 33 kOhm, fixing the three terms.

### C-05: Full calibration of the noise chain

**Claim (verbatim).** "We developed protocols for capacitive search of a structure ... tip landing, capacitive and touch scanning, and full calibration of the noise chain." (Sec. VIII)

**Internal evidence.** Fig. 5 calibrates the shape of the detector response. No measurement checks the resulting absolute S_I against a known value. The one natural check, a Au junction, returns F = 0.61 (Fig. 6c), and points near zero bias fall below the fitted 4kT/R floor of 0.18e-27 A^2/Hz (values down to about 0.02e-27). No uncertainty is given for G, P_bg, S_I^Amp, T or F.

**Literature.** STM noise work treats a Au junction as the F = 1 reference: Massee et al. calibrate gain and impedance on it and then find F = 1 within a few percent on Bi2212 outside the gap [C-003]; Bastiaans et al. show Poissonian noise on Au(111) [C-004]. Shpagina et al. use two temperatures [C-006].

**Alternatives.** The scale is absolute in principle: the Johnson noise 4kT/R is the known source (Eq. (9)). It rests on the assumed T = 4.2 K at a single temperature, on R(V_gate) and on the model, so a gain error from these scales S_I and F directly. To first order F scales with the assumed T: F = 1 would need the calibration load near 6.9 K (Au) or 5.4 K (Bi2212) instead of 4.2 K (this review's estimate; no thermometer reading is given, A-06). A real junction effect could also give F < 1 (D-07). Nothing shown separates the two.

**Standard practice.** A known-F junction or a temperature series, with an error budget (P-11, P-12).

**Strongest reading.** A transistor-based calibration against Johnson noise is implemented and fits its own data well. Its accuracy in absolute units is not independently checked.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c), Sec. VI; C-003; C-006
- **Would settle it:** Noise of a clean metal-vacuum-metal junction (several resistances, atomically clean tip) or of a planar tunnel junction in place of the tip, returning F = 1 within a stated uncertainty.
- **Summary:** The Johnson-noise calibration at one assumed temperature has no independent check or uncertainty; Au gives F = 0.61.

### C-06: Background extrapolation

**Check.** At 200 Ohm and about 87 pF the width 1/(2 pi RC) is 9 MHz, wider than the 4 MHz filter; G then goes as R^2 and G x 4kT/R as R. Fig. 5(d) is consistent; residuals at low R are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** For R below 200 Ohm the tank is broader than the filter, so P is linear in R.

### C-07: Extraction in nonlinear regime

**Claim (verbatim).** "allows one to extract the shot noise of the tunnel current even in a nonlinear transport regime using Eq. (9)" (Sec. VI)

**Internal evidence.** Eq. (9) with a bias-dependent R is correct in form. In Fig. 7 the junction's differential resistance is 16-83 MOhm (12-64 nS), so R_parallel = 33.3 kOhm || r_d varies by only about 0.2 %; for Au at 1.3 MOhm it is constant.

**Literature.** Massee et al. describe the same substitution of dynamical resistance when R_J is not much larger than the tank impedance [C-003].

**Alternatives.** None needed: the Bi2212 result is insensitive to this term.

**Standard practice.** A demonstration with r_d comparable to tens of kOhm (P-13).

**Strongest reading.** The procedure applies in the nonlinear regime; it has only been used where the correction is negligible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b), Sec. VI; C-003
- **Would settle it:** Noise on a junction whose differential resistance changes from about 30 to 300 kOhm over the sweep.
- **Summary:** The one nonlinear demonstration changes the total load by about 0.2 %, so the load correction is barely exercised.

### C-08: Units of the resonance spectra

**Claim (verbatim).** "The frequency-dependent noise spectral density measured with the spectrum analyzer is shown in Fig. 5(c) by symbols together with the theoretical fits" (Sec. VI)

**Internal evidence.** Peak about 3.3e-7 W/Hz and width about 70 kHz integrate to 3.3e-7 x (pi/2) x 7e4 = 0.036 W. Fig. 5(d) gives 1.47e-6 W for the same load. From the circuit: (4kT/R + S_I^Amp) R^2 = 1.43e-26 x (32e3)^2 = 1.5e-17 V^2/Hz; x 10^7.6 (76 dB) / 50 Ohm = 1.2e-11 W/Hz.

**Literature.** Not a literature question.

**Alternatives.** The analyzer may have been placed after further gain, which the paper does not say; a units or scale-factor error is simpler.

**Standard practice.** Consistent units (P-9).

**Strongest reading.** The spectra and fits show the resonance narrowing as expected; the absolute axis is inconsistent with the rest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(c,d)
- **Would settle it:** The analyzer's connection point and the corrected axis.
- **Summary:** The line shapes are shown, but the printed units disagree with the 1 uW total power by about four orders of magnitude.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
