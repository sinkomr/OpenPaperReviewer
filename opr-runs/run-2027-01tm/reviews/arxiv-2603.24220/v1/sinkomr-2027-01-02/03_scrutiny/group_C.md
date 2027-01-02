# Group C: Zeeman interpretation and extraction

### C-01: Consistent with Zeeman

**Claim (verbatim).** "We find that the axial magnetic-field dependence of the shifts is consistent with the Zeeman shift of a trap state coupled to the SET" (Abstract)

**Internal evidence.** The shift positions are linear in B over the ranges shown (B-02), with both signs. A Zeeman shift predicts this. The lever arm is then solved from the slope with g = 2, so the comparison cannot fail for any linear line; see C-03 for the identification.

**Literature.** [23] describes the same signature and analysis [C-001].

**Alternatives.** Orbital shifts (C-03) could also be linear over a limited range.

**Standard practice.** No independent α (P-16).

**Strongest reading.** Compatibility, not a test.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4; C-001
- **Summary:** The linear field dependence is compatible with a Zeeman shift, as worded.

### C-02: Charging of a trap

**Check.** Stability diagrams show the usual diamond distortion near the line, the shift is below one period and it moves smoothly with field; all fit charging of a nearby localized state [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A coupled trap is the natural explanation of the distortions.

### C-03: Zeeman identification

**Claim (verbatim).** "The linear evolution of the signature position in energy with B|| field points to the role of the Zeeman effect." (Sec. II B)

**Internal evidence.** The trap lever arm is obtained only from the field slope, assuming g = 2 and one electron, so neither g nor α is tested. The two traps then need α differing by about 9 (2.4×10⁻⁴ and 2.15×10⁻³, using the corrected trap-1 value). The nanowire thickness is not given; for an assumed 120 nm × 20 nm section one flux quantum h/e corresponds to about 1.7 T, so orbital shifts of states in the wire are not negligible by scale (an estimate resting on the assumed thickness).

**Literature.** [23] fixes α independently from the width of the trap signature and only then compares the predicted Zeeman slope with the data [C-001].

**Alternatives.** Orbital (flux-dependent) shift of a state inside the TINW; field-dependent change of screening. Neither is discussed or excluded. Perpendicular-field or angle dependence was not measured.

**Standard practice.** Independent α from bias spectroscopy of the trap lines or from thermal width, then g as output (P-16); field-angle dependence (P-6).

**Strongest reading.** The shift positions are linear in field; Zeeman is a plausible cause, not yet an identified one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II B, Eq. 1; C-001
- **Would settle it:** Determine α from the diamond distortions at fixed field and compare the implied g with 2; or rotate the field.
- **Summary:** The Zeeman assignment has no independent test because α is derived by assuming it.

### C-04: Trap-1 lever arm

**Check.** Eq. 1 with g = 2 and |ΔSz| = 1/2 gives αt = µB/(e·|∂Vbg/∂B|⁻¹) = (57.9×10⁻⁶ V/T)(4.2 T/V) = 2.4×10⁻⁴; the SI formula S21 gives the same. The printed 1.38×10⁻⁵ equals (57.9×10⁻⁶)/4.2, the slope inverted, and is 18 times too small. The slope itself agrees with the raw data (B-02). The Discussion uses the wrong value (E-04). No other conclusion rests on it: the simulation uses trap 2's αt (Table S1), and β ≫ α still holds (Sec. III).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B, Eq. 1, Eq. S21
- **Would settle it:** Recompute αt and every number derived from it.
- **Summary:** αt for trap 1 is 2.4×10⁻⁴, not 1.38×10⁻⁵.

### C-05: Trap-2 lever arm

**Check.** (57.9×10⁻⁶ V/T)(37.14 T/V) = 2.15×10⁻³. The slope was set by hand in the notebook with no uncertainty; raw data give roughly 40 T/V. Conditional on g = 2 (C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic and slope agree with the data, given the model.

### C-06: Deterministic charging

**Check.** The jump position recurs across sweeps and segments taken at different times, unlike stochastic offset-charge switching. [24] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproducible positions support gate-controlled charging.

### C-07: Opposite spin in region 2

**Claim (verbatim).** "In this region, the resonances move toward higher gate-voltage with increasing B|| , indicating a trap state with spin orientation opposite to that in region ‘1’." (Sec. II B)

**Internal evidence.** The direction of motion is shown (B-02). The paper also states single occupation for both traps. For an empty spin-degenerate level with positive g, the first electron enters the lower Zeeman branch, so its charging point moves one way only (to lower Vbg, as in region 1). Motion to higher Vbg corresponds to adding a second electron, of opposite spin, to a level already holding one. The claimed opposite orientation then holds; "single occupation" (Sec. II B) does not describe trap 2. |ΔSz| = 1/2 either way, so αt and the fit are unchanged, and Sec. III itself says puddles can hold several electrons.

**Literature.** [23] states that a singly occupied trap shifts to lower gate voltage with field, and that filling with a second electron shifts towards higher gate voltage [C-001]. The simulation code applies the upward shift to a trap modelled as empty or singly occupied [C-006].

**Alternatives.** Second-electron filling; negative g; orbital shift (C-03).

**Standard practice.** State the occupation that gives each sign (P-17).

**Strongest reading.** The two traps move in opposite directions; under Zeeman with g > 0, trap 2 would be receiving its second electron.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B; C-001
- **Would settle it:** Independent occupation or g determination for trap 2.
- **Summary:** Opposite motion is observed; the spin reading rests on Zeeman and implies a second electron, not the single occupation stated.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
