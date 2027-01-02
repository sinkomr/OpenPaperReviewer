# Group D: Angular sweeps

### D-01: cos2 θ as the coherent-rotation reference

**Claim (verbatim).** "In a uniformly magnetized state undergoing coherent rotation, the AMR is expected to follow a simple cos2 θ dependence." (p. 4)

**Internal evidence.** No derivation. The usual cos2 law is in the angle of the magnetization relative to the current. Here θ is the field angle, and below saturation the sublattice moments of an anisotropic antiferromagnet do not point along the field.

**Literature.** Stoner-Wohlfarth rotation of an anisotropic moment gives discontinuous jumps at critical fields (abstract) [C-011].

**Alternatives.** Field-induced canting, spin flop and ordinary orbital MR all give non-cos2 angle dependence without non-uniform states.

**Standard practice.** The reference model should be computed from the anisotropy and exchange (P-12).

**Strongest reading.** cos2 θ is expected only when the moments follow the field, well above saturation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 4a; C-011
- **Would settle it:** A macrospin or linear-chain prediction of ρxx(θ) at each field.
- **Summary:** Coherent rotation below saturation does not imply cos2 θ in field angle.

### D-02: Reversibility and cos2 form at high field

**Check.** At 8 T the ρxx trace is close to a + b cos2θ (residual 0.04 mΩ.cm). At 7 T it is flat-bottomed (0.22), and for ρxx only one sweep direction is drawn at 7 and 8 T; ρyx overlaps at both (RMS 0.01) (P-12).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Both ρxx directions at 7 and 8 T.
- **Summary:** Holds at 8 T for the shape; ρxx reversibility at 7-8 T is not drawn.

### D-03: Deviations at intermediate field

**Check.** RMS residuals of my cos2 fits to Fig. 4a are 0.74, 0.74, 0.71, 0.77, 0.56 mΩ.cm at 2-6 T against 0.04 at 8 T, so deviations are clearly larger at intermediate fields.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Large non-cos2 structure is visible at 2-6 T.

### D-04: The Fig. 5 deviation values

**Claim (verbatim).** "These deviations are quantified by the root-mean-square (RMS) difference between the measured AMR and the expected angular dependence as shown in the left panel of Figure 5" (p. 4; Fig. 5)

**Internal evidence.** Least-squares a + b cos2θ fits to each Fig. 4a sweep give RMS residuals of 0.26, 0.74, 0.74, 0.71, 0.77, 0.56, 0.22, 0.04 mΩ.cm at 1-8 T (scale bar 2.2 mΩ.cm). Fig. 5 shows about 0.009, 0.029, 0.063, 0.067, 0.051, 0.047, 0.017, 0.009: roughly ten times smaller and with a different shape (2 T/4 T: 1.04 against 0.43). A best-fit reference gives the smallest possible residual for this form. Fitting the mean of the two sweeps instead gives 0.24, 0.69, 0.28, 0.56, 0.10, 0.32 mOhm.cm at 1-6 T, which does not reproduce Fig. 5 either; nor does dividing by the square root of the number of points. The enhancement at 2-6 T itself stands (D-03). The right panel (peak 0.33) also differs from the CW-CCW RMS of Fig. 4b (peak 1.57).

**Literature.** No outside source applies.

**Alternatives.** A different reference function (extra harmonics or per-branch offsets), unstated, or different data could give other values.

**Standard practice.** The fitted function and parameters are needed (P-5, P-6).

**Strongest reading.** Fig. 5 shows a field dependence that cannot be reproduced from Fig. 4 with the stated definition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 5
- **Would settle it:** The fit function, parameters and the code for both panels.
- **Summary:** Fig. 5 magnitudes and shape do not follow from Fig. 4.

### D-05: CW-CCW separation

**Check.** Fig. 4b branches separate at 2-6 T (RMS 0.4-1.6 mΩ.cm) and coincide at 7-8 T (0.01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 4b.

### D-06: Angular hysteresis excludes coherent rotation

**Claim (verbatim).** "This angular Hall hysteresis directly reflects a history-dependent evolution of the out-of-plane magnetization component and cannot be explained within a coherent rotation model." (p. 5)

**Internal evidence.** The CW-CCW separation shows history dependence. The step from there to "cannot be explained within a coherent rotation model" has no calculation.

**Literature.** A single-domain moment with uniaxial anisotropy rotating coherently has two energy minima over a range of field angle, and jumps between them (Stoner-Wohlfarth) [C-011]. The energy K sin2φ - MB cos(θ-φ) is double-welled at θ = 90 degrees for B < 2K/M, and over a narrower range of B at other angles.

**Alternatives.** Coherent switching between metastable states produces rotational hysteresis without domain walls. Sweep lag is not discussed.

**Standard practice.** The coherent model would have to be computed and shown to fail (P-12).

**Strongest reading.** The angular sweeps are history dependent at intermediate field; non-reversible rotation is shown, non-uniformity is not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-011
- **Would settle it:** A macrospin or linear-chain simulation of the CW and CCW sweeps.
- **Summary:** Coherent models with anisotropy also give rotational hysteresis.

### D-07: Common maximum of the two angular measures

**Check.** Fig. 5 puts both maxima at 4 T. From Fig. 4, the CW-CCW ρyx RMS is largest at 3 T (1.57 against 1.34 at 4 T) and the ρxx cos2 residual is flat from 2 to 5 T. Co-occurrence at intermediate field holds; a common maximum at one field does not follow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 5
- **Would settle it:** Finer field steps with uncertainties.
- **Summary:** Both are large at 2-5 T, but no common peak is resolved in Fig. 4.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06 (E-06)
- Registry changes made in this phase: none
