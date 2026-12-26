# Phase 3: Group D: Quantum-capacitance extraction

### D-01: Fixed lower plateau value

**Check.** Recomputed e^2 A (0.19 m0)/(π hbar^2) = 10.17 nF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic reproduces the bare value.

### D-02: Steps in extracted C_Q

**Check.** Fig. 3c shows the plateaus as described for the fitted background; the upper plateau at 100 V is short (about -1.7 to -1.3 V) before C_Qext climbs again.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted curves have the steps.

### D-03: Two equal steps

**Claim (verbatim).** "the quantum capacitance increases in two nearly equal steps of approximately 10 nF each." (p. 4)

**Internal evidence.** Fig. 3c shows about 10 and 20 nF. The lower value is not measured: C_Q1 = 10.17 nF is put in and C_G(0) is free. Since 1/C = 1/C_G + 1/C_Q, a constant moved from 1/C_Q into 1/C_G leaves C unchanged; With the sigmoid of Eq. 5, 1/C_QM = (1/C_Q1)[1/R + (1 - 1/R)/(1 + R e^((V - V_b)/w))]: a constant plus a logistic of the same width. The data therefore fix (1 - 1/R)/C_Q1, w and V_b - w ln R, not C_Q1 (up to the negligible difference between a background quadratic in C and in 1/C). A refit of the plotted model curve at 100 V confirms it: rms 0.0037 pF for every C_Q1 from 5.1 to 15 nF. The 0 to 10 nF 'step' is the input value appearing above threshold.

**Literature.** None needed.

**Alternatives.** Any lower value, with a shifted C_G, fits the data equally well.

**Standard practice.** P-22, P-23: an absolute C_Q needs C_G known independently. Here 1 pF in C_G changes C_Q near 10 nF by about 66% (C_Q^2/C^2 = 6.6e3 per pF relative to 1.0e4).

**Strongest reading.** The data fix the step in 1/C between the plateaus. The second step is about 10 nF only given the first value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Eq. 4-5; Fig. 3
- **Would settle it:** An independently determined C_G (or an SP calculation with no free offset) that fixes C_Q1.
- **Summary:** Only one of the two steps is measured; the other is the fixed input.

### D-04: Plateau ratio about two

**Claim (verbatim).** "a model-based analysis of the zero-field capacitance yielded a quantum-capacitance plateau ratio of approximately two, consistent with the onset of occupation of the upper valley branch." (Abstract; p. 4)

**Internal evidence.** R is fitted with C_Q1 fixed. Refitting the plotted model curves (the symbols hide the data) recovers R = 1.98 (100 V) and 1.86 (60 V); the paper prints no R values or uncertainties. R is a function of the input: at 100 V it is 1.33, 1.66, 1.98, 2.46, 3.70 for C_Q1 = 5.1, 8.1, 10.2, 12.2, 15 nF, all with identical residuals, as the identity under D-03 requires. What the data fix is the step Δ(1/C) = (1/C_Q1)(1 - 1/R) = 4.87e-5 pF^-1 (100 V) and 4.55e-5 pF^-1 (60 V); the bare one-to-two-valley value is 4.92e-5 pF^-1 (agreement 1% and 7%). That agreement is a real test. The paper's reply, that C_Q1 rests on valley polarization seen at 14 T (p. 4), gives a reason for the input but not for the statement that R was fitted freely, as if independent of it. It needs the quadratic background (C-04).

**Literature.** Takashina et al. find, by other means, upper-valley onset in SIMOX wells near these biases [C-001]. Interaction corrections to the thermodynamic density of states [C-007] are not considered.

**Alternatives.** A doubling from another source is excluded in part: an orbital state (E-02). A step from 2 to 4 degenerate branches would give half the Δ(1/C), so it is disfavoured if bare values hold.

**Standard practice.** P-3, P-4, P-10, P-23, P-24.

**Strongest reading.** With bare single-valley C_Q on the first plateau and a quadratic background, the observed step in 1/C matches the doubling of the density of states. The ratio itself is not determined independently of that assumption.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Eq. 4-5; Fig. 3b,c; C-007
- **Would settle it:** Fitted R with uncertainty from a fit in which C_Q1 is free and C_G is fixed independently; or state the result as a step in 1/C.
- **Summary:** R near 2 holds only for the assumed lower plateau and background; the data fix the step in 1/C, not the ratio.

### D-05: Voltage boundaries

**Check.** The boundaries follow Fig. 3c by eye. The fitted midpoints from the reviewer refit are -1.19 and -2.24 V, the paper's -1.3 and -2.4 V sit at the foot of the step; the difference (0.1-0.2 V) is a definition choice and no uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the curves within the step width.

### D-06: Agreement with 14 T features

**Check.** Fig. 2 at 60 V: onset -3.0 V and dotted line about -1.2 V, against -3.0 and -1.3 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agreement within reading error.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
