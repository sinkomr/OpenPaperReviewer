# Group D: Smoothing results

### D-01: inrush reduction

**Claim (verbatim).** "substituting the default sine signal with the smooth signal caused a reduction of the inrush by about 80%, as listed in Table 1." (Results, p. 3; Conclusion)

**Assessment.** Table 1: 200 → 33, a drop of 83 %. The unit cannot be right as printed. For a capacitive load i = C dV/dt and di/dt ≈ ω²CV = (1728 s⁻¹)² · 5 µF · 15 V ≈ 220 A/s (C from [C-001], V of the order of Figs. 1 and 4; 30-600 A/s for 1-10 µF and 10-20 V). At 200 mA/s the current would change by about 1.5 mA in a 7 ms pulse, against ωCV ≈ 0.13 A. The number may be a current step in mA or a rate in A/s. How it was measured is not stated. The spline replaces only the first quarter period; Eq. (1) leaves the rest a sine, whose later zero crossings keep the slope ωV, so the peak current of the pulse is not reduced. The paper does say that the inrush meant is the one at the pulse onset (Introduction, p. 2), so the unchanged peak is a matter of scope, not an error in the claim; and the 200/33 ratio does not depend on the unit. What the reader cannot tell is which physical quantity fell. The narrower statement: the tabulated onset quantity falls about sixfold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Eq. (1); C-001
- **Would settle it:** Measured current waveforms with and without the smooth start, with the definition and unit of 'max. inrush'.
- **Summary:** A sixfold drop is tabulated, but the quantity's unit is inconsistent with the load and only the onset is changed.

### D-02: settling time and energy unchanged

**Check.** 119.3 ± 2.6 s against 119.9 ± 0.4 s, and 0.71 against 0.71. The meaning of ± and the settling-time definition are not given, but the equality does not depend on them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table 1 values agree within their quoted spread.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
