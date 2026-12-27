# Group A: irradiation conditions

### A-01: LET value in the depletion region

**Claim (verbatim).** "its variation within the depletion region at a reverse bias of −100 V is relatively small, allowing the LET to be treated as approximately constant at ~66.6 MeV/(mg/cm2) in this region." (p. 4)

**Internal evidence.** Fig. 2a, cited for this, plots LET from 35.75 at 0 µm to about 37.7 at the 7.5 µm depletion edge, not 66.6. The "small variation" (about 5%) is shown; the value is not. A constant-LET Bethe estimate for a 2.95 GeV Au ion in Ga2O3 (z_eff ≈ 55 from the Barkas expression, β = 0.177, Z/A = 0.459, I ≈ 200 eV assumed) gives 0.307 × 55² × 0.459 / 0.0314 × 5.07 ≈ 69 MeV cm²/mg, about ±20% for the assumed I and effective charge. That favours the text, so the axis or curve of Fig. 2a is the more likely error.

**Literature.** No reference is cited; the calculation tool is not named.

**Alternatives.** The figure could show a different ion, energy or quantity (for example one stopping component); nothing says so.

**Standard practice.** Name the stopping code and version (P-2); text and figure agree (P-12, P-13).

**Strongest reading.** LET varies little over the depletion region; its stated value is plausible but disagrees with the paper's own figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: p. 4
- **Would settle it:** the stopping-code output (LET and range) used for Fig. 2a.
- **Summary:** Text gives 66.6 MeV cm²/mg; Fig. 2a shows 36–38.

### A-02: ions traverse the drift layer

**Check.** A 2.95 GeV Au ion losing about 40–60 MeV/µm has a range of 50–75 µm, far beyond the 10 µm epilayer. The 55.8 µm value is asserted without a named code, but the conclusion holds for either LET in A-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Range far exceeds the epilayer under any of the stated LET values.

### A-03: ion arrival rate on the anode

**Check.** π(150 µm)² = 7.07×10⁻⁴ cm²; 1.0×10⁷ cm⁻² / 698.9 s = 1.43×10⁴ cm⁻² s⁻¹; product 10.1 s⁻¹.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 10.1 ions per second.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
