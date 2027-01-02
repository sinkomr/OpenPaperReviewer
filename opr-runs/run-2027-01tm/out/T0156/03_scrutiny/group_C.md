# Group C: Spurious effects

### C-01: Thermoelectric origin

**Claim (verbatim).** "Thermoelectric effects are expected to persist above the Néel temperature of MBT and grow with increasing temperatures, 39,40 very differently from our observed signals below." (p. 4)

**Internal evidence.** The odd harmonics in Fig. 2b fade into noise above about 20 K.

**Literature.** Bulk thermopower persists and grows with T above T_N [C-004]. Ref. 40 is a calculation for a monolayer at 300-700 K [C-005] and does not bear on 2-40 K.

**Alternatives.** A thermopower driven by Joule heating appears mainly at even harmonics. The thermal route to odd harmonics is modulation of R(T) by the oscillating temperature, which the argument does not address; it need not persist above T_N.

**Strongest reading.** The odd signals do not follow a thermoelectric temperature dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-004, C-005
- **Would settle it:** an estimate or measurement of the temperature oscillation and V_3ω from R(T) modulation.
- **Summary:** Argues against a thermopower, not against resistance modulation by heating.

### C-02: Only minor heating

**Check.** The evidence is in Supplementary Note 1, not available. An order-of-magnitude figure for Device 2: P = (80 µA)² × 75 Ω ≈ 0.5 µW; with an assumed thermal resistance of about 6e4 K/W (10 µm × 5 µm footprint, 300 nm SiO2 at 0.1 W/(m·K); neither given) ΔT ≈ 0.03 K. This makes large channel heating unlikely but rests on assumed geometry.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Supplementary Note 1 not supplied
- **Would settle it:** the current dependence of the transition fields.
- **Summary:** The supporting data are only in missing supplementary material.

### C-03: Current trend of the normalised 3ω signal

**Check.** No current dependence of the normalised signal is shown in the main text; it is presumably in Supplementary Note 1. Fig. 1c and Fig. 2b together suggest V3ω/I³ falls with current, which also follows from the exponents in B-03 and does not by itself identify a cause.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** the Supplementary Note 1 data.
- **Summary:** Not shown in the material supplied.

### C-04: Capacitive coupling excluded by frequency independence

**Check.** No frequency sweep is in the main text; the devices were run at 17, 37 and 433 Hz (p. 9), which is not a sweep on one device. The cited ref. 31 preprint reports a fixed 137 Hz in the passage on method and no frequency test was found in it [C-007].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 9
- **Would settle it:** V_nω at several frequencies on one device.
- **Summary:** The frequency data are only in missing supplementary material.

### C-05: Contacts and geometry

**Claim (verbatim).** "Ohmic contact behavior and highly symmetric shapes of the MBT flakes indicate no effects from the device geometry or contact interfaces." (p. 4)

**Internal evidence.** No two-terminal I-V or device image in the main text. A linear two-terminal I-V at DC would not exclude a contact nonlinearity at the 0.1-1 % level of the harmonics (V3ω/Vω ≈ 0.9 % at 2 µA).

**Alternatives.** Contact or junction nonlinearity, current-path inhomogeneity; these are candidates for the exponents of B-03.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Supplementary Note 1 not supplied
- **Would settle it:** swapping current and voltage probes, several probe pairs, and contact resistances with their I-V on the measured device.
- **Summary:** No contact data are shown, and contact nonlinearity is a live alternative.

### C-06: Mixing and lock-in phase

**Check.** Neither the analysis nor the phase values are in the main text; Figs. 1-3 do not say whether X, Y or magnitude is plotted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** X and Y for each harmonic against I and f.
- **Summary:** Phase and mixing evidence is only in missing supplementary material.

### C-07: Spurious effects ruled out as main contributors

**Claim (verbatim).** "In this way, spurious effects could be ruled out as main contributors to the observed nonlinear transport signals" (p. 4)

**Internal evidence.** The paragraph is a list of assertions whose data are in Supplementary Note 1. In the main text, the 3ω, 5ω, 7ω current dependence is not that of an intrinsic perturbative response (B-03), and at 80 µA the symmetry-forbidden 2ω signal shows field structure as large as the 5ω and 7ω structure (Fig. 3a), so some non-ideal contribution is present at that level in Device 2.

**Alternatives.** As in C-05; source distortion of the SR830 output is an unlikely explanation for a 0.9 % third harmonic.

**Strongest reading.** Cannot be decided from the material supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-04, C-05, C-06
- **Basis:** paper: p. 4, Figs. 1c, 3a
- **Would settle it:** the Supplementary Note 1 data plus a dummy-resistor and probe-swap control.
- **Summary:** The exclusion rests on unavailable data while the current scaling is unexplained.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 6 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
