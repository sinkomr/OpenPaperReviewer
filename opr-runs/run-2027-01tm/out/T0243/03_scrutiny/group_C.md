# Group C: Observations

### C-01: Steps from octupole reversal

**Check.** Fig. 2c shows two steps on each branch. Ref. [39] reports stepwise Nernst hysteresis in Mn3Sn, a related material [C-015]. The step also shows that the device has octupole-dependent DC voltages of several uV under rf drive, comparable with V_S (see D-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-015
- **Summary:** Steps are visible between about 0.72 and 0.85 kOe; a Nernst-type octupole signal is a reasonable reading.

### C-02: Octupole pinned in the out-of-plane device

**Claim (verbatim).** "It indicates that magnetic octupole moments are pinned and irreversible within the applied magnetic field range." (Sec. III, p. 3)

**Internal evidence.** Fig. 2d has no step, and the V_A lineshape differs between the two field signs, at phi = 45 deg only.

**Alternatives.** Reversal without a resolvable Nernst step (the Nernst projection differs in this orientation, since an octupole in the ac plane has no y component and so gives no longitudinal voltage for a vertical heat gradient, so a missing step is expected even if it reversed); reversal outside the sweep; a multidomain state. At phi = 90 deg the field, up to 2.5 kOe, lies along a, in the kagome plane, well above the 0.72 kOe of the other device.

**Full-turn data.** The z terms of Figs. 3c,d are constant over the whole turn. Adding a term that follows sign(sin phi), as a reversing octupole would give, to the refit yields 0.15 +/- 0.51 uV in V_A, against 1.3 uV expected for the reported MSHE anti-damping torque. So the torque assigned to MSHE does not reverse with the field, which is what the separation needs.

**Strongest reading.** No reversal is observed at 45 deg; the constant V_A term in Fig. 3d (-1.57 uV) is consistent with an octupole-independent or fixed-octupole torque.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3c,d
- **Would settle it:** Hysteresis of the anomalous Hall or MOKE signal of the out-of-plane lamella with field along a up to 2.5 kOe, or V_mix sweeps at phi = 90 deg with opposite saturation histories.
- **Summary:** The missing step does not show pinning by itself; the full-turn data of Fig. 3 do show no reversing z torque.

### C-03: Polarity symmetry of spectra

**Check.** Fig. 2d peaks differ between signs; Fig. 3d gives V_A of about -13 uV at 45 deg and +17 uV at 225 deg.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3, Fig. 2c,d
- **Summary:** The out-of-plane spectra differ visibly between field signs.

### C-04: In-plane signals identical under both polarities

**Claim (verbatim).** "the magnetic octupole and the magnetization of Py remain parallel in the vicinity of the resonance field, resulting in the identical Vmix signals under negative and positive field regimes" (Sec. III, p. 3, Fig. 2c)

**Check.** From the fit to the extracted Fig. 3a points, V_S(45) = -(0.657 x 0.707 - 2.549) = 2.08 uV and V_S(225) = -(-0.465 - 2.549) = 3.01 uV. V_A: -22.9 and +23.6 uV (3%). The field-even constant term assigned to SSW itself breaks the symmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Quote V_S and V_A for both polarities.
- **Summary:** Nearly so for V_A, not for V_S: the fitted V_S at 45 and 225 deg differs by about 45%.

### C-05: Comparison implies MSHE

**Claim (verbatim).** "These comparative measurements suggest that the spin-torque response depends sensitively on the magnetic octupole order, implying the existence of MSHE." (Sec. III, p. 3)

**Internal evidence.** The difference is between two lamellae with different crystal faces and different current-flow tensor components.

**Literature.** MSHE with octupole reversal is established for Mn3Sn [C-002], and [30] found z polarization unrelated to the antiferromagnetic order there [C-001].

**Alternatives.** Anisotropic conventional SHE [C-004]; different interface scattering; current non-uniformity. None is excluded.

**Strongest reading.** The result is consistent with an octupole-dependent torque.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; C-004
- **Would settle it:** Reverse the octupole within one device and compare torques (P-21).
- **Summary:** The two devices differ, which is consistent with MSHE but does not isolate octupole order from crystal orientation.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
