# Group A: sample, optics and measurement

### A-01: PL polarization at the detection line

**Check.** Fig. 1 shows ρ of about 22–26 % at 767 nm, next to the PL peak; consistent with the value used later (P-7). Fig. 3 starts at 21 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 1.

### A-02: Hanle half width

**Claim (verbatim).** "A Lorentzian fit to the measured data (red dashed curve) gives an estimated half width of B1/2 ≈ 1700 G." (p. 3, Fig. 2)

**Internal evidence.** Fig. 2 read at 300 dpi: fit ρ(0) = 22.1 %, ρ(±1700 G) = 19.75 %, ρ(±2500 G) = 18.9 %. A half width of 1700 G means half of the Lorentzian part is gone at 1700 G. That gives a depolarizable amplitude A = 2(22.1 − 19.75) = 4.7 % on a constant y0 = 17.4 %; the check at 2500 G, 17.4 + 4.7/(1 + (2500/1700)²) = 18.9 %, agrees. Without the constant the same data would need a half width near 1700/(22.1/19.75 − 1)^½ ≈ 4900 G. The paper mentions no constant.

**Literature.** Not applicable.

**Alternatives.** The constant could be PL polarization that does not come from the electron mean spin that precesses, or the far tail of a second, much broader depolarization component. The ±1700 G sweep reaches only an 11 % drop, so it cannot tell these apart.

**Standard practice.** State the full fit function and the uncertainty of each parameter (P-3, P-9).

**Strongest reading.** 1700 G is the half width of a Lorentzian that accounts for about a fifth of the polarization, sitting on a constant of about 17 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 2
- **Would settle it:** The fit function and parameters, and a Hanle curve over a range wide enough to show the baseline.
- **Summary:** The half width holds only with an unstated constant background of about 17 % of polarization.

### A-03: agreement of the two setups

**Claim (verbatim).** "Over the field range common to both setups, the Hanle curve measured on this setup agreed well with the curve shown in Fig. 2." (p. 3)

**Internal evidence.** No data are shown. The second magnet reaches 200 G. A Lorentzian of amplitude 4.7 % and half width 1700 G changes by 4.7 × (1 − 1/(1 + (200/1700)²)) = 0.06 % over that range, about the noise in Fig. 3 or less.

**Literature.** Not applicable.

**Alternatives.** Any curve that is flat over 200 G would agree, whatever its half width or baseline.

**Standard practice.** Show both curves, or measure the Hanle curve under the excitation used for the data (671 nm, 3 mW, not 713 nm, 5 mW) (P-9).

**Strongest reading.** Both setups show a nearly flat curve within ±200 G.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 2
- **Would settle it:** The Hanle curve of the nuclear-field setup at its own excitation conditions.
- **Summary:** No data shown, and the common range is too narrow to constrain the half width.

### A-04: conversion of polarization to nuclear field by Eq. (3)

**Claim (verbatim).** "To determine the nuclear field 𝐵𝐵𝑁𝑁 acting on the electron spins immediately after adiabatic demagnetization, each experimental curve obtained in this work was fitted to Eq. (3)" (p. 5)

**Internal evidence.** Eq. (3) is ρ = ρ0 B½²/(B½² + B²), with all of ρ0 depolarizable. Fig. 2 does not have that form (A-02): its fit levels off at about 17.4 %. The Fig. 3 minimum, 15.8 %, lies below that level, and the Fig. 4 value BN ≈ 1500 G at Bx = 100 G corresponds in Eq. (3) to ρ = 11.7 % (calculation). So Fig. 2 and Eq. (3) cannot both describe the conditions of Figs. 3 and 4. The paper does not say which B½ and ρ0 entered the fits, or justify using a 713 nm, 5 mW curve for 671 nm, 3 mW data.

**Literature.** The same functional form, without a constant, is Eq. (5) of the three-stage protocol in [C-001], where B½ ≈ 40 G. The method is established; what is open is its calibration here.

**Alternatives.** The Hanle curve at 671 nm, 3 mW may have no baseline. Then Eq. (3) is right but Fig. 2 is not its calibration.

**Standard practice.** The Hanle curve of the measurement conditions, with its fitted parameters and their uncertainties (P-3, P-9).

**Strongest reading.** BN values are proportional to an assumed Hanle scale. Their field dependence, which fixes BL and BKL, is much less sensitive to that scale than their magnitude, which fixes the temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, 4 and Eq. (3); C-001
- **Would settle it:** A Hanle curve measured with the pump wavelength and power of Figs. 3–5, fitted with the function used to extract BN.
- **Summary:** The Hanle curve shown does not have the form of Eq. (3), so the absolute BN scale is not established.

### A-05: nuclear field of the Fig. 3 example

**Claim (verbatim).** "The red line is a fit to Eq. (3), with the nuclear field 𝐵𝐵𝑁𝑁 ~800 G, spin-lattice relaxation time and steady-state field b as the fitting parameters." (Fig. 3 caption)

**Internal evidence.** Minimum 15.8 %, pre-switch level 21.05 %, Bx = 9.5 G. With B½ = 1700 G, Eq. (3) gives BN = 1700 (21.05/15.8 − 1)^½ − 9.5 = 970 G, or 1060 G with ρ0 = 22 % (calculation). The dip is a single data point, so the reading is uncertain by the noise of one point (about ±0.2 %, or ±30 G). 800 G would need B½ near 1400 G.

**Literature.** Not applicable.

**Alternatives.** A different B½ or ρ0 in the fit than the text states.

**Standard practice.** State the fixed constants of the fit (P-3, P-7).

**Strongest reading.** BN of order 1 kG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 3; p. 3
- **Would settle it:** The values of ρ0 and B½ used in the fit.
- **Summary:** The stated constants give about 1000 G for the plotted dip, not 800 G.

### A-06: recovery time

**Check.** No figure or table of T1 against Bx is given (P-2), and at the lower end T1 ≈ 1 s equals the stated 1 s time resolution. The claim may well be right; it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3, 5–6
- **Would settle it:** A plot of fitted T1 against Bx with uncertainties.
- **Summary:** Asserted without data.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: Eqs. (1)–(2) are treated within C-01 and D-01
