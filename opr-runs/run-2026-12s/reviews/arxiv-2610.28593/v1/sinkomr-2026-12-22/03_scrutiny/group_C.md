# Phase 3: Group C, Tier 2 (single-stage AFM)

### C-01: AFM and SIMS co-registration

**Check.** Recomputed: nominal scale 39 nm / 78 nm = 0.500; 0.496 and 0.495 differ by 0.2 % and are within 1 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: VII-A
- **Summary:** Arithmetic consistent.

### C-02: Tier 2 accurate on device, fails on lines

**Check.** From Fig. 6e readings, linear interpolation between cycles 0 and 239 predicts about -3 to +5 nm error on the device and about 37–44 nm too low on the lines at cycle 135; Fig. S5(e-h) shows the same pattern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6e, S5
- **Summary:** Recomputed from Fig. 6e within reading error.

### C-03: Single-stage fails next to the device

**Claim (verbatim).** "AFM before and after the profile fixes the start and end surfaces but assumes uniform sputtering in between, which fails next to the device, where the surroundings change material during the profile." (Abstract; VII-D; XI)

**Internal evidence.** Intermediate AFM shows line errors of 21–27 nm RMS and up to about 40 nm (C-02); the model test gives a 69 nm TE step and 25 nm BE-stack jumps.

**Literature.** Temporal changes of sputter rate between materials are well established [C-002].

**Alternatives.** Other contributions to non-linearity (the unexplained slow interval at cycles 110–135, the trench) also break linearity; the failure is established whichever dominates, and the material-rate model (Fig. 6e) reproduces the main trend.

**Standard practice.** P-5 is met: the prediction is tested against held-out AFM stages.

**Strongest reading.** The claim as written, for this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6e, Table 2
- **Summary:** Held-out AFM stages show the failure directly.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
