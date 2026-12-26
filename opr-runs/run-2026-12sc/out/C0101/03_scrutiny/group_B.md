# Group B: Methods

### B-01: Common setpoint from mean cavity parameters

**Check.** The construction follows from Eqs. (3)-(4): the time derivative of the drive phase gives one detuning setpoint, computed from mean k and f1/2. It is a design choice and was used as described (V = 10 MV, f1/2 = 39.9 Hz, k = -0.9, Δf0 = +90 Hz = -k V²).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the model and matches the stated settings.

### B-02: Piezo delay handled by n, remaining dynamics by iteration

**Claim (verbatim).** "The delay of the piezo-detuning transfer function is accounted for by setting 𝑛 in Eq. (5) accordingly, [4]. The remaining mechanical dynamics are addressed by iterative adaptation." (Detuning ILC)

**Internal evidence.** Fig. 4 shows RMSE falling and staying bounded over 200 pulses, so the chosen n gives a convergent loop. n is "tuned experimentally"; its value and the step size for this experiment are not given. No transfer function or residual spectrum is shown.

**Literature.** [4] could not be read beyond its abstract [C-003].

**Alternatives.** Part of the late improvement may come from the RF feedback enabled at pulse 53 (see D-04).

**Standard practice.** n, α and the plant delay would be reported (P-4, P-8).

**Strongest reading.** With an experimentally chosen n the loop converges on this module.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Convergence in Fig. 4 shows the procedure works; settings not given.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
