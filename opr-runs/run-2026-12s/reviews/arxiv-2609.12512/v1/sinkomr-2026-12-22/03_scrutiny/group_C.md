# Phase 3: Group C, Vortex path model

### C-01: True as a sufficient condition; the exact threshold is Γ >

**Claim (verbatim).** "if the value of the parameter Г exceeds unity, the angular Gaussian (2) has two peaks in the range from 0 to π" (p.4, vortex path model)

**Check.** With u = cot θ Eq. (2) is proportional to (1+u²)exp(−u²/2Γ²), with stationary points u = 0 and u² = 2Γ² − 1, so two maxima appear for Γ > 0.71; Γ > 1 is inside that range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Summary:** True as a sufficient condition; the exact threshold is Γ > 1/√2.

### C-02: The argument about constant energy at high path density is asserted,

**Claim (verbatim).** "The theoretical basis of this method is also questionable. A high density of vortex paths will result in the constancy of total energy during minimal vortex displacements" (p.5, vortex path model)

**Check.** No calculation or cited result shows that the volume pinning force falls with path density. Objections to a single-vortex picture at high fields are reasonable but are a different argument.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Would settle it:** A derivation or simulation of pinning force against path density.
- **Summary:** The argument about constant energy at high path density is asserted, not derived.

### C-03: Table 3 values reproduce the digitized YBCO

**Claim (verbatim).** "The YBCO sample, which has no features in the angular dependence, is well described by one Lorentzian with the determination coefficient R of no less than 0.96." (p.13, Table 3)

**Check.** Using I0 + I1Γ/(π(cos²+Γ² sin²)) with Table 3: R² = 0.98-0.99 on digitized data (table 0.97-0.99).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 3
- **Summary:** Table 3 values reproduce the digitized YBCO data.

### C-04: The listed I1 = 47.74 does not reproduce the plotted component or

**Claim (verbatim).** "I1=47,74 … I2=32,17" (Table 3, GdBCO 0.3 T, p.14)

**Check.** With Eq. (3) normalisation the narrow component peak is I1Γ1/π: 47.74·4.54/π = 69 A, but the plotted component peaks at ≈60 A (±0.5 A), implying I1 ≈ 41.8. On digitized data R² = 0.975 with 47.74 and 0.997 with 41.74 (Table 3 lists 0.99669). The second component (18.3 A) agrees. Probably a digit error; it affects only this entry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3; figure on p.12 (second "Fig. 8")
- **Would settle it:** The fit output for this row.
- **Summary:** The listed I1 = 47.74 does not reproduce the plotted component or data; about 41.7 does.

### C-05: Fits with up to two Lorentzians reproduce asymmetry and the extra

**Claim (verbatim).** "The incorporation of the required number of Lorentzians or Gaussians allows describing almost all the features observed in the angular dependences." (p.13, after Fig. 9)

**Check.** Reproduced: GdBCO R² 0.98-1.00 (except the C-04 row), (Y+Sm)BCO 0.94 (table 0.92).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 3
- **Summary:** Fits with up to two Lorentzians reproduce asymmetry and the extra peak.

### C-06: Both functions are

**Claim (verbatim).** "The exception is the dependence of the peak height on the polarity of the current or, what is the same, the different heights of the peaks at orientations of 0 and 180º." (p.13)

**Check.** Eqs. (2) and (3) depend on θ through sin² and tan², so a sum of them cannot make 0° and 180° differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2), (3)
- **Summary:** Both functions are 180°-periodic.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
