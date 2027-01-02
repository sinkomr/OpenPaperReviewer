# Group B: Exponential-kernel example

### B-01: Exponential-kernel curves and simulation

**Check.** The autocorrelation (Eq. B4) and Omega (Eq. B8) were recomputed independently and agree; the recomputed mean matches the orange line for v(-1) = -0.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Fig. 6
- **Summary:** Symbols follow the lines; the analytic curves were recomputed.

### B-02: Mutual information curve

**Claim (verbatim).** "We also see at short times the mutual information is large as we can predict the state of the bath well." (Sec. II, Fig. 2)

**Internal evidence.** Recomputed from Eq. 19 with A = T = m = kBT = 1: at t = 0.005 the value is 0.498 bit. Fig. 2 shows 0.345 ± 0.005, which equals 0.498 ln 2 = 0.3455, the value in nats. The decay to zero is correct.

**Literature.** None needed.

**Alternatives.** A different conditioning set would not give the exact factor ln 2.

**Standard practice.** Units of information should be stated on the axis.

**Strongest reading.** The information is largest at short times (about 0.50 bit) and decays to zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Eqs. 18-19
- **Would settle it:** Replot with log base 2, or state nats and change Eqs. 18-19.
- **Summary:** Trend holds, but Fig. 2 is in nats although Eqs. 18-19 are in bits.

### B-03: Printed variance of the simulated force

**Claim (verbatim).** "Then, we again recursively define the mean and standard deviation via …" (App. B2, Eqs. B11-B12)

**Internal evidence.** For a Gaussian process the conditional variance is AkBT minus the double sum; Eq. B12 prints the double sum alone. The paper's own Eq. A2 has the subtracted form. As δt goes to 0 the printed sum tends to AkBT while the true conditional variance tends to 0. The simulated autocorrelation in Fig. 6 matches the target, so the code very probably used the correct form.

**Literature.** None needed.

**Alternatives.** A typographical omission is the simplest reading.

**Standard practice.** Also "N = 5T" should read Nδt = 5T, and Eq. B2 carries a stray a in the exponent.

**Strongest reading.** The simulated force has the right statistics (Fig. 6); the printed formula is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. B12; paper: Eqs. A2, B13
- **Would settle it:** Correct Eq. B12 or publish the simulation code.
- **Summary:** Eq. B12 as printed is the explained variance, not the conditional variance.

### B-04: Axis label of Fig. 2

**Check.** The caption says v(-1) ≈ -0.5, App. B selects |v(t*-1)+0.5| ≤ 0.05, and Eq. B9 gives a positive curve only for negative v(-1). The axis label has the wrong sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption; paper: App. B2
- **Would settle it:** Correct the label.
- **Summary:** Caption and App. B give v(-1) = -0.5, which also reproduces the plotted sign.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
