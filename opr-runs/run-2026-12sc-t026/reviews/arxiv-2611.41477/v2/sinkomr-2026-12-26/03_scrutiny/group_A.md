# Group A

### A-01: sample values

**Check.** Calculation: 0.4 × 1.4e-9 kg × (35.5e-6 m)^2 = 7.06e-19 kg m^2; density m/(4πR^3/3) = 7.5e3 kg/m^3, right for NdFeB. No uncertainty on R or m, but I cancels from T_eff/T (the calibration a^2 scales with I).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed; consistent with a NdFeB sphere.

### A-02: cross-talk C to A negligible

**Check.** App. A: M_CA = 22.8 pH, M_CB = 10.4 nH, ratio 2.19e-3. Calculation: at low pressure the B cross-talk g·η is at most a few times 10 (Fig. 7), so the A term is of order 1e-2 of the feedback path or less; negligible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured ratio; the residual term is small at the gains used.

### A-03: cross-talk bound

**Check.** Calculation: App. A gives 2.2e-3 = 0.22% (22.8 pH / 10.4 nH = 0.219%), which is not "less than 0.2 percent". The conclusion that the term is negligible is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II against App. A 2
- **Would settle it:** Quote 0.22% in Sec. II.
- **Summary:** The paper's own measured ratio is 0.22%, above the stated bound of 0.2%.

### A-04: thermalization at high pressure

**Check.** Equipartition calibration at 4.2 K. Calculation: any excess torque noise that adds (7.9 - 4.2) K at low pressure adds about 200 times less, about 0.02 K, at high pressure because the gas torque noise is about 200 times larger. The assumption holds unless the excess depends on pumping state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Excess torque noise is diluted about 200-fold at high pressure.

### A-05: noise floors independent of pressure

**Check.** Figs. 3 and 6 floors are compatible near 1e-11 V^2/Hz for A. For B the low-pressure window (125-135 Hz) is dominated by the resonance tails, so the B floor at low pressure is not visibly demonstrated; it does not enter T_eff.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A floor visibly unchanged; B floor not used for temperature.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
