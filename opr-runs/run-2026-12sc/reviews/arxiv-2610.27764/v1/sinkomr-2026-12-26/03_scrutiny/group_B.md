# Group B: Calibration

### B-01: transfer efficiency

**Check.** 1.5/(18 + 0 + 1.5) = 0.077. A = 0.8 cm² is a 5.0 mm radius loop. Inductances from an LCR bridge; no uncertainties given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the stated inductances.

### B-02: SQUID period and M_in

**Claim (verbatim).** "According to the data shown in Fig. 8 (b), the period of Vs was 1.1 µA, so Min = Φ0/1.1 µA ≈ 1.5 nH." (p. 7)

**Internal evidence.** Φ0/1.1 µA = 2.07e-15 Wb / 1.1e-6 A = 1.88 nH, not 1.5 nH. Fig. 8b has maxima near −1.18, 0.13 and 1.52 µA: period 1.35 ± 0.03 µA, giving 1.53 nH.

**Literature.** Not needed.

**Alternatives.** A typing error in the period is the simplest reading; the figure supports M_in = 1.5 nH.

**Standard practice.** Text and figure agree (P-15, P-16).

**Strongest reading.** M_in ≈ 1.5 nH; the stated period is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8b, App. C
- **Would settle it:** Correcting the period.
- **Summary:** The stated 1.1 µA conflicts with Fig. 8b and with the quoted 1.5 nH.

### B-03: μ_r and G are fixed by M_c

**Check.** Fig. 5b shows M_c and G rising monotonically with μ_r, so the inversion is unique for the modelled geometry. The geometry, mesh and uncertainties of the model are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Monotonic mapping, given the finite-element model.

### B-04: direct calibration agrees with the model

**Claim (verbatim).** "They are consistent with the values calculated from the values for G, A, Min, Lp, LT, and Lin." (p. 7)

**Internal evidence.** The calculated value is GAη = G × 6.15e-6 Wb/T. With G from Fig. 2a this is 0.49, 0.62, 0.53, 0.46, 0.34 (×1e-4) at 5, 15, 30, 40, 59 kHz. The curve in Fig. 9c labelled GAη reads 0.41, 0.54, 0.45, 0.38, 0.26: 12–23 % lower. It matches (G − 1)Aη (0.43, 0.55, 0.47, 0.39, 0.28). A real calibration field should give G, not G − 1. Against GAη the data are about 0.72 at 5 kHz (ratio 1.5) and 0.30 at 40 kHz (ratio 0.66, about 3 error bars low).

The calibration itself needs a finite-element factor ζ = G/G′ of 0.14–0.23, a 4- to 7-fold correction with no uncertainty. The printed B_e = μ0 I_e r²/(r²+z²)^{3/2} lacks the factor 1/2 of the on-axis field of a loop. The readout coil is given the SQUID's mutual inductance M_in without explanation.

**Literature.** SHAFT calibrated with loops at several positions and compared with an inductive model [C-001].

**Alternatives.** The curve may be mislabelled; the 1/2 may be a typing error. Neither removes the frequency-dependent departure of the data.

**Standard practice.** An end-to-end calibration independent of the model, with its residuals and uncertainty (P-5, P-23).

**Strongest reading.** Measurement and model agree in order of magnitude and, between about 15 and 30 kHz, within roughly 20 %. Elsewhere they differ by up to about 1.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-01
- **Basis:** paper: Figs. 2a, 9b, 9c, Eqs. C3–C5
- **Would settle it:** Fig. 9c redrawn with GAη from the stated values, residuals, the corrected B_e, and the uncertainty of ζ.
- **Summary:** The plotted model curve is not GAη as stated, and data depart from GAη by up to about 1.5.

### B-05: readout gain

**Check.** Fig. 7 shows a drive of about ±2.5 V; 5 V / 7 periods = 0.71 V/Φ0, and R_f = R_t gives the same magnitude in closed loop.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from Fig. 7.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
