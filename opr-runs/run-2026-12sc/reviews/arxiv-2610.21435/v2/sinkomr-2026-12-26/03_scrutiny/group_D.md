# Scrutiny, group D: DC properties of interconnects

### D-01: Superconducting transitions

**Check.** Fig. A3c shows the step; 3.42 K matches the indium value near 3.41 K (reviewer's recall, not checked against a source).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. A3
- **Summary:** A clear step to zero resistance at 3.4 K.

### D-02: Low interconnect resistance

**Claim (verbatim).** "an upper bound is extracted using a 2σ interval: RIn < 0.37 + 2 × 4.67 = 9.71 nΩ, comparable to existing literature [9, 11]." (App. D; Abstract)

**Internal evidence.** 1.43 µΩ/3810 = 0.375 nΩ and 17.77/3810 = 4.66 nΩ agree. The 4.67 nΩ is the noise of single chain readings divided by 3810, not a spread among joints, and using it rather than the standard error makes the bound conservative. The excitation current is not stated.

**Literature.** Rosenberg reports 240 nΩ per bump [C-003]; Kosen bounds a unit at 50 nΩ [C-001].

**Alternatives.** Zero resistance below Tc shows a continuous superconducting path through every joint.

**Standard practice.** State the excitation current and four-wire setup.

**Strongest reading.** Each joint contributes less than about 10 nΩ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. D; C-003; C-001
- **Summary:** A conservative noise-limited bound below or near published values.

### D-03: Critical current

**Claim (verbatim).** "setting a lower bound of Ic > 105 mA for T ⩽ 1 K, exceeding previously reported values and typical flux-bias currents used in superconducting quantum circuits [9, 39, 40]." (App. D, Fig. A3d)

**Internal evidence.** Fig. A3d shows no switching up to about 105 mA at 1 K. The joint size is not stated, so current per joint cannot be compared by area.

**Literature.** Foxen reports a mean 26.8 mA for its interconnects [C-004], which supports a larger value here. Of the cited works, Rosenberg as read gives no critical current [C-003] and the Akhtar abstract gives none [C-006]; Lucas was not opened [C-007].

**Alternatives.** Larger joints carry more current.

**Standard practice.** Give bump area and compare current density.

**Strongest reading.** A 10-joint chain carries at least 105 mA at 1 K, ample for flux bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. A3d; C-004; C-003; C-006
- **Would settle it:** Bump dimensions and a sourced comparison.
- **Summary:** The bound is shown; "exceeding previously reported" is not established by the sources.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
