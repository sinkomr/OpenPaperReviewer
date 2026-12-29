# Phase 3: group E, Transport model

### E-01: Both torques can drive 1f and 2f in the model

**Check.** (1 + A cos x)^2 = 1 + A^2/2 + 2A cos x + (A^2/2) cos 2x, so both torques carry 1f and 2f, with a 2f/1f modulation ratio of A/4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1-2
- **Summary:** Follows algebraically.

### E-02: Agreement with measured spectra

**Claim (verbatim).** "The simulations show good qualitative agreement with the experimental data in Fig. 2(a), reproducing the linear dependence of each harmonic on frequency and the large second-harmonic peak amplitude." (p. 5, Fig. 5a)

**Internal evidence.** Resonance at nf = gμB B/h follows from any two-level model, so it does not test the mechanism. The 2f/1f modulation ratio is AT/4; AT is stated to be proportional to the rf amplitude, with its value in the unread supplement. Fig. 5a is computed at -900 mV while Fig. 2a was measured at -450 mV.

**Literature.** Not applicable.

**Alternatives.** Other harmonic sources give the same field-frequency lines.

**Standard practice.** State how A was fixed and compare at the measured bias. (P-7, P-8)

**Strongest reading.** The model produces 1f and 2f peaks of broadly similar relative size for some parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Fig. 2a
- **Would settle it:** A from the calibrated Vrf, then predicted 2f/1f against the measurement at -450 mV.
- **Summary:** Linear frequency dependence is automatic, the bias differs and the parameters were not seen.

### E-03: Spin-polarized transport alone suffices

**Check.** Within the model, which contains no mechanical or drive-harmonic channel, both peaks appear. Parameters were not inspected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** A statement about the model, which has no motion or drive harmonics.

### E-04: Third harmonic from higher junction nonlinearities

**Claim (verbatim).** "this indicates that the third harmonic arises from junction nonlinearities beyond Eq. (1)" (p. 5)

**Internal evidence.** The inference excludes only the modelled terms. No higher-order term is computed to give the observed 3f size.

**Literature.** [C-004] discusses higher harmonics of tunnel rates in general.

**Alternatives.** Drive-chain third harmonic; mechanical terms; level-alignment modulation.

**Standard practice.** Compute the proposed term or test the alternatives. (P-5, P-10)

**Strongest reading.** Eq. (1) with this Floquet treatment does not explain 3f.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** A model with the higher-order terms that reproduces 3f amplitude, and the filter control.
- **Summary:** A model that lacks 3f does not show where 3f comes from.

### E-05: Simulated bias dependence captures the trend

**Claim (verbatim).** "The simulated bias dependence of the peak amplitude, maintaining a fixed hopping rate, in Fig. 5(b) also captures the general trend of the experimental data." (p. 5)

**Internal evidence.** Both show maxima near the orbital onsets and a ΔIs sign change at negative bias. But simulated ΔIa is equal at both polarities (about 24-25 %) where measured 1f ΔIa differs by about a factor of four (6.35 against 1.65 pA), measured ΔIa turns negative at high bias while the simulated curve does not, and the large simulated positive ΔIs below SUMO (+12 to +16 %) has no experimental counterpart. The paper notes only the slower 2f onset.

**Literature.** Not applicable.

**Alternatives.** Constant-current tip retraction, which the normalization does not capture.

**Standard practice.** State the discrepancies or include the junction asymmetry. (P-7, P-8)

**Strongest reading.** Onset-related maxima and a negative-bias sign change are reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; paper: Fig. 4b,c
- **Would settle it:** Simulation with measured tip height and tunnel asymmetry, overlaid on the data.
- **Summary:** Polarity asymmetry, negative ΔIa and the positive-bias ΔIs shape are not reproduced.

### E-06: Sign change reproduced on approaching both orbitals

**Claim (verbatim).** "the model reproduces the sign change of the symmetric peak amplitude for both harmonics when approaching the SOMO and SUMO." (p. 5)

**Internal evidence.** At negative bias both measurement and simulation reverse. At positive bias measured ΔIs is near zero and then negative (apart from about +0.4 pA for 1f at 400 mV).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Overlay the curves. (P-8)

**Strongest reading.** The negative-bias reversal is reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; paper: Fig. 5b
- **Would settle it:** Overlay of simulation and data.
- **Summary:** The comparison holds at negative bias; measured data show no clear reversal at positive bias.

### E-07: Predicted tip-angle dependence

**Check.** Fig. 5c shows zeros at 0° and 180° and maxima at intermediate angles (about 6 % at 140°), as driving needs a perpendicular and detection a parallel component. It is untested, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Summary:** Figure matches the stated symmetry; presented as a prediction.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none
