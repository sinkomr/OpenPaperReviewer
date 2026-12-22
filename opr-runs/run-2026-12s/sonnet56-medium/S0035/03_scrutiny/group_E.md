# Group E: Temperature

### E-01: V_BO falls with temperature at CG = 2 V

**Claim (verbatim).** "From device-to-device variability, we can see that forward ON state voltage (Fig. 3d) and VBO (Fig. 3e) decrease with an increase in temperature." (p.9, Figs. 3a-e)

**Internal evidence.** Fig. 3e medians fall from about 57 to 10 V and Fig. 3a from 61 to 17 V; Fig. 3d falls from 26 to 10.5 V. The 21 C median at CG = 2 V (57 V) is about twice that in Fig. 2e at CG = 2 V (about 27 V), so device sets differ; this is not stated.

**Strongest reading.** Both fall with temperature at CG = 2 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3d, 3e
- **Summary:** Consistent in curves and statistics.

### E-02: Thermal carriers lower the barrier

**Claim (verbatim).** "The rise in thermally generated carrier multiplication increases leakage current and narrows the depletion width at the reverse-biased junction J2, triggering an early snapback of the thyristor." (p.9)

**Internal evidence.** Leakage at fixed voltage rises with temperature (Fig. 3b), which fits earlier turn-over. Depletion width and barrier are not measured; why CG = 0 and CG = 2 V have opposite coefficients is not explained.

**Alternatives.** Trap emission and contact injection rise with temperature too.

**Standard practice.** Activation energy of the leakage. (P-4)

**Strongest reading.** Higher leakage accompanies lower V_BO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Fig. 1g
- **Would settle it:** Arrhenius analysis of blocking current.
- **Summary:** Correlation shown; barrier narrowing not.

### E-03: Blocking-current linearity and its axis

**Claim (verbatim).** "Variation of IAK with anode blocking voltage for different temperatures (as in panel a), exhibiting a linear behavior up to 40 °C, followed by nonlinear deviation at higher temperatures" (Fig. 3 caption, Fig. 3c)

**Internal evidence.** The 21 and 40 C traces are straight lines. The current axis of Fig. 3c runs to 2.5 nA, but the same turn-over voltages (61, 54, 48 V) sit at about 24 nA in Figs. 3a,b: a factor of ten.

**Strongest reading.** Linear at 21 and 40 C; one current axis is wrong by a factor of ten.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a-c
- **Would settle it:** State the correct axis.
- **Summary:** Current scale disagrees with panels a and b.

### E-04: Linearity from space-charge-limited conduction

**Claim (verbatim).** "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction 38." (p.8)

**Internal evidence.** Fig. 3c shows current linear in voltage at 21 and 40 C. No power-law fit or length or thickness scaling is given.

**Literature.** Space-charge-limited current follows an ideal square law, and traps raise the exponent further [C-004]. Ref. 38 is about field-controlled thyristor temperature dependence and its abstract does not mention space-charge-limited conduction [C-006].

**Alternatives.** Ohmic leakage.

**Strongest reading.** Linear current points to ohmic-like leakage rather than space-charge limitation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-004
- **Would settle it:** Log-log I-V with fitted exponent.
- **Summary:** Linear I-V is not the space-charge-limited law.

### E-05: Stable operation to 160 C

**Claim (verbatim).** "The 2D thyristor continues to operate stably up to 160 °C, highlighting thermal resilience and electrical robustness." (Conclusion)

**Internal evidence.** Snapback is still seen at 160 C with CG = 2 V, but V_BO has fallen by about 80% and no repeated cycling, time-at-temperature or post-anneal comparison is shown. At CG = 0 the data stop at 120 C.

**Standard practice.** Cycling and stress tests. (P-9)

**Strongest reading.** Switching is still observed at 160 C with much lower V_BO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e, Fig. 1g
- **Would settle it:** Before-and-after curves and repeated sweeps at 160 C.
- **Summary:** Observed, but stability not tested and blocking degrades.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
