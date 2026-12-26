# Group A: Samples and static optics

### A-01: Twist angles

**Check.** Fabrication is described (p. 15), but the 1.8° and 12° values carry no measurement or uncertainty, and the stated edge alignment tolerance is "within 2◦", larger than the smaller angle. Stacking near 0° or 60° is not stated, although it sets the spin–valley matching in the model (P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, p. 15
- **Would settle it:** Second-harmonic or other twist and stacking measurement on both devices.
- **Summary:** Two heterostructures were made; how 1.8° was measured, its uncertainty and the stacking type are not given.

### A-02: 12° spectrum resembles monolayers

**Check.** Fig. 1b shows three resonances at monolayer positions, shifted down by roughly 20–30 meV. This is what the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1b shows it.

### A-03: No hybridisation at 12°

**Check.** Consistent with Fig. 1b and with the twist dependence reported in [8] [C-001], which finds the effect at small mismatch and a plateau at large angles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Spectrum and prior work agree.

### A-04: Three features replace the B exciton

**Check.** In Fig. 1d the dip near 1.955 eV is plain; the features at 1.81 and 1.84 eV are barely visible in the plotted curve. The text says they are identified from the first derivative in Fig. S1, which was not available (P-17).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; p. 5
- **Would settle it:** Fig. S1.
- **Summary:** The two lower features rest on a derivative spectrum in supplementary material that was not supplied.

### A-05: Hybridisation assignment

**Check.** The assignment is the natural reading in the framework of [8] and [23] [C-001, C-002], and hX_B,3 is clearly seen. Support from the fit is not independent (A-06), and the two lower features are weak in the data shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: Fig. 1d
- **Would settle it:** Gate, field or twist dependence of the three resonances.
- **Summary:** Plausible and consistent with prior work; not independently tested for the two weak features.

### A-06: Calculated energies match

**Claim (verbatim).** "The calculated exciton energies almost perfectly match the experimental values, supporting the assignment of the higher-energy resonances to strongly hybridized B excitons." (Results, p. 6)

**Internal evidence.** t_e,B, t_h,B and E_Y,B were fitted to the minima of the first derivative of this spectrum, and intralayer energies were taken from RC (p. 17–18). Three free parameters against three resonances reproduce them by construction. In Fig. 1d the calculated hX_B,2 is at about 1.857 eV against a guide line at 1.84 eV; the calculated WS2 line is at 2.02 eV against an experimental dip near 2.045 eV.

**Literature.** The model is that of [23] [C-002].

**Alternatives.** A different assignment with three adjustable parameters could match as well; nothing in the main text tests this.

**Standard practice.** A fitted agreement is reported as a fit (P-26).

**Strongest reading.** The model can be fitted to the spectrum with plausible parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, p. 18; Fig. 1d
- **Would settle it:** A prediction of an unfitted quantity, such as field or twist dependence.
- **Summary:** The agreement follows from fitting three parameters and is no independent support.

### A-07: Layer composition

**Check.** Fig. 1e shows it. A re-implementation of the B-exciton part of the model for this review (05_methods.md, Topic 4) gives a mostly interlayer highest branch and a mostly intralayer lowest one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Model output, reproduced approximately.

### A-08: 12° calculation

**Check.** Evidence is only in Fig. S2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Fig. S2.
- **Summary:** Supplementary figure not available.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-05, A-07
- Registry changes made in this phase: none
