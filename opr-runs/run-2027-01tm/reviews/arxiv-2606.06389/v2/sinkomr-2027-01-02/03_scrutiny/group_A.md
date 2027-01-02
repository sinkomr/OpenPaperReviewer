# Scrutiny, group A: Device, optics and conditions

### A-01: Normal incidence within 0.5 deg

**Check.** The back-reflection alignment method is standard for a fibre-coupled head; no calibration figure is shown, but a half-degree tilt would couple only weakly to any oblique-incidence tensor. A note, not a reason to lower the verdict.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM S1.c, Fig. S1
- **Summary:** Standard alignment procedure; the bound is asserted but plausible.

### A-02: No linear light on the sample

**Check.** The Fig. S1 scheme (incoherent mixing of the two fibre axes, then a quarter-wave plate) gives no linear light for ideal parts. The polarization at the sample, after a zero-order plate used with a 90 nm bandwidth, lenses and cold optics, is not reported (P-4). Established narrower statement: nominally no linear polarization for ideal optics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM S1.c, Fig. S1
- **Would settle it:** A polarimetric measurement of both states after the complete lens tube, cold.
- **Summary:** True for ideal components; the state at the sample was not measured.

### A-03: Zero displacement field

**Check.** Sec. III says all data were taken at zero displacement field. S1.c says the bottom gate was swept with the top gate floating, so D = C_B(V_BG - V0)/(2 eps0) follows the filling. With n_s = 8 theta^2/(sqrt(3) a^2) = 2.6e12 cm^-2 at 1.05 deg, single-gate operation gives |D|/eps0 = e n_s/(2 eps0) = 0.23 V/nm at |nu| = 4. The cited preprint of ref. [4] (C-002), read here, also describes the floating top gate and no displacement-field test was found in its text.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3; SM S1.c, p. 11
- **Would settle it:** State which data were dual-gated, or show CPGE maps in (n, D).
- **Summary:** The stated gate configuration does not hold D at zero.

### A-04: Heating and photodoping

**Check.** Fig. 2b shows broadening with peaks at unchanged filling, which supports little photodoping. The 2 K figure has no method or data here; the ref. [4] preprint calibrates about 4 K at 200 uW (C-002).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-002
- **Would settle it:** The heater-temperature comparison at 40 uW.
- **Summary:** Broadening and little photodoping are shown; the 2 K value is not derived.

### A-05: Device and twist angle

**Check.** The device and stack are described (S1.a, Fig. 2a) and match the earlier device report (C-002). The twist angle carries no uncertainty here, a note only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM S1.a; C-002
- **Summary:** Sample description, consistent with the earlier report on the same device.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
