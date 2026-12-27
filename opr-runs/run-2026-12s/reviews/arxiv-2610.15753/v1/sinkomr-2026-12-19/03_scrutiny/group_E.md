# Group E: Scaling, temperature and fractional states

### E-01: Network resistance unchanged between 300 mK and 1.2 K

**Check.** In Fig. 4a (ν = 2) the three curves coincide on the plateau (3.1 to 3.4 T) to within the line width (about 0.003 in 2R); the plateau shortens on the high-field side with temperature, as usual. The statement is limited to ν = 2 and to the plateau value, which is what the figure shows. Plateau stability to 1.2 K is typical for ν = 2 in GaAs and, by itself, would be shown by any quantum Hall network.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ν = 2 plateau level is the same at 0.3, 0.6 and 1.2 K to within about 0.003.

### E-02: Network follows the 1/ν line with slope √3 times that of the Hall bar

**Claim (verbatim).** "the network resistance for the IQH states follows the same dependence with a slope smaller by a factor of √3" (p. 7)

**Internal evidence.** Fig. 4b shows R_n = √3 R_H, so the slope is larger by √3, not smaller; the text direction is wrong. Offsets of the network points above √3/ν (reading ±0.004): +0.003 to +0.005 (0.2 to 0.3 %; the stated value gives +0.0029) at ν = 1, +0.004 to +0.005 (0.5 to 0.6 %) at ν = 2, +0.011 (1.8 %) at ν = 3, +0.016 (3.7 %) at ν = 4; the control R_H points lie on y = x. No error bars.

**Literature.** None needed.

**Alternatives.** Not applicable beyond D-02.

**Standard practice.** Fit the slope with uncertainty (P-21).

**Strongest reading.** The network resistance is proportional to 1/ν with a slope √3 larger than the control's, to about 0.2 to 0.6 % at ν = 1, 2 and 2 to 4 % at ν = 3, 4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, p. 7
- **Would settle:** A fitted slope with uncertainty and the corrected sentence.
- **Summary:** The slope is larger, not smaller, by √3 and holds to 0.2 to 4 % depending on ν.

### E-03: "Quantitative verification of the predicted irrational scaling"

**Claim (verbatim).** "The agreement across multiple integer filling factors provides a quantitative verification of the predicted irrational scaling." (p. 7)

**Internal evidence.** Fig. 4b only, without error bars. Offsets in E-02 are 0.2 to 0.3 % and 0.5 to 0.6 % at ν = 1, 2 and 1.8 and 3.7 % at ν = 3, 4, growing with ν, against a quoted precision of 0.06 % at ν = 1.

**Literature.** None opened for this point. By derivation from the paper's own Landauer picture (Eq. 2): with ideal contacts every link conductance is ν e²/h, so every network resistance is exactly proportional to 1/ν. The 1/ν scaling therefore checks that the contacts and edges behave ideally at each ν; it does not test the value √3 independently of the ν = 1 measurement.

**Alternatives.** A conventional contact artefact would give the same 1/ν scaling with a different coefficient; the ratio test cannot exclude a coefficient that is a rational near 1.73.

**Standard practice.** Quantitative agreement means a stated difference with uncertainty at each ν (P-21, P-3, P-13).

**Strongest reading.** The network has the same 1/ν dependence as the Hall bar with ratio about √3, within 0.2 to 0.6 % at ν = 1, 2 and 2 to 4 % at ν = 3, 4; the four points are repeated readings of one ratio under different contact conditions, not four independent tests of irrationality.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 7
- **Would settle:** The ratio R_n/R_H at each ν with uncertainties, and an independent determination of the coefficient (for example by changing L).
- **Summary:** The ratio is near √3 at four ν, but the agreement is only 0.2 to 4 %, with no error bars, and 1/ν scaling does not test the coefficient.

### E-04: The coefficient comes from the network, not from one plateau

**Check.** R_n/R_H is about √3 at ν = 1 to 4 (within 0.2 to 3.7 %), so the coefficient is not specific to one plateau. Modest claim; the evidence is that of E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratio is near √3 at four filling factors, so it is a property of the network.

### E-05: Hall resistances at 4/3 and 5/3 are "quantized with acceptable uncertainty"

**Check.** Fig. 4b: R_H at ν = 4/3 reads 0.758 (expected 0.75, +1.0 %) and at 5/3 reads 0.615 (expected 0.6, +2.5 %) (±0.004). Fig. S1: plateaus near 0.757 and 0.61. These are plateau-like and near the expected values, but 1 to 2.5 % is more than the 0.1 % precision claimed for the network, and "acceptable" is not defined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle:** The control's FQH plateau values with uncertainties.
- **Summary:** The fractional Hall plateaus are near the expected values to 1 to 2.5 %, with "acceptable" undefined.

### E-06: Network resistances at 4/3 and 5/3 deviate from the √3 scaling

**Check.** Fig. 4b and Fig. S1 agree: R_n ≈ 1.38 at ν = 4/3 (expected 1.299, +6 %) and ≈ 1.14 at 5/3 (expected 1.039, +10 %); the dashed target lines of Fig. S1 are not met. The paper reports this discrepancy plainly, including in the supplementary section.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A 6 to 10 % discrepancy at the fractional states, reported as such.

### E-07: Contact resistance or edge equilibration as the cause at 60 mK

**Check.** A hedged hypothesis ("may") with an alternative offered in the next sentence; nothing tests either. The paper states this as a limitation. The explanation matters for the paper's use of FQH states "as the basic building blocks" (p. 6), which the data show do not work in this network.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle:** Temperature dependence of the FQH network resistance, and a four-terminal measurement of the same network.
- **Summary:** An untested hedged explanation for the fractional-state discrepancy.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
