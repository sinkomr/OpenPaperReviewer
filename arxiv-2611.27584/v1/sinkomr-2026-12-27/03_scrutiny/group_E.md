# Phase 3: Group E: Asymptotic behaviour

C-008 is the authors' own Zenodo dataset; recomputations below use its spreadsheets.

### E-01: Error saturates the ECRB

**Claim (verbatim).** "the estimation error of all three protocols scales as 1/k with the number of measurements k and saturates the expected Cramér-Rao bound." (Sec. IV, p. 16)

**Internal evidence.** The plotted error is the posterior variance of log T (Eq. 11), computed with the likelihood model; the bound is computed from the Fisher information of the same model. Agreement to about 10 % follows for a regular posterior whether or not the model is right. Against TOF the adaptive estimates differ by 14 % while the threshold width is 1 %. The unoptimised curve sits about 8 % below the bound at large k, and the adaptive bound uses an upper limit on F. Ratios error/bound for k = 401-550: 0.92, 1.01, 0.91 [C-008].

**Literature.** Under a misspecified model the posterior width is not a valid confidence statement [C-007].

**Alternatives.** A self-consistency of numerics, not an experimental test.

**Standard practice.** Compare the scatter of final estimates over repeated preparations at one temperature with the bound (P-16, P-23).

**Defence.** The paper defines the estimation error as the posterior quantity of Eq. 11 and the bound from the same model (Eq. 27), and the abstract calls this testing consistency. Accuracy against TOF is treated separately (Sec. III B).

**Strongest reading.** As written, with that definition: the posterior widths fall as 1/k and match the model bound to about 10 %. It is not a test of scatter about the true temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Eq. 11; paper: Eq. 27; C-008
- **Summary:** With the paper's model-based error definition it holds to about 10 %; it does not test accuracy.

### E-02: Unoptimised approaches bound from above

**Claim (verbatim).** "For the unoptimized protocol, the estimation error initially lies above the expected Cramér–Rao bound and approaches it from above as the asymptotic regime is reached." (Sec. III D 2, p. 15)

**Internal evidence.** Error/bound for the unoptimised protocol: mean 1.69 (k = 1-10), 0.95 (101-200), 0.95 (201-300), 0.92 (401-550); no point above 1 after k = 200 [C-008].

**Alternatives.** The bound is averaged over the prior while the data are averaged over a few temperatures, which can put the curve on either side.

**Standard practice.** State the offset (P-9).

**Strongest reading.** The curve starts above the bound and settles about 8 % below it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-008
- **Would settle it:** Evaluate the bound at the dataset temperatures.
- **Summary:** The deposited curve crosses the bound and stays below it beyond k = 200.

### E-03: Bernstein-von Mises for all strategies

**Claim (verbatim).** "In all three strategies, we observe that the posterior width follows tightly the predictions of the theory." (Fig. 8 caption, p. 15)

**Internal evidence.** Deposited inverse variance over accumulated Fisher information: unoptimised 0.95, 0.77, 0.78, 1.33, 1.40, 1.26, 1.18, 0.96, 1.17; a priori within 0.97-1.02; adaptive within 1.00-1.03 [C-008]. As in E-01, both sides come from the same model.

**Literature.** [C-007] shows that a normal posterior arises under misspecification too, without credible sets being confidence sets.

**Alternatives.** For the unoptimised protocol the x-axis uses the mesh-averaged Fisher information (Eq. 29) while k = 190 covers one pass of 140 settings plus 50, so realised information differs from the average; that may explain part of the spread.

**Standard practice.** Use the realised settings in the accumulated information (P-16).

**Defence.** The departures may come from the x-axis (Eq. 29, a mesh average) rather than from the posterior, and Sec. III D 3 warns that asymptotic behaviour is not guaranteed; neither makes the plotted agreement tight for all three.

**Strongest reading.** For the a priori and adaptive runs the posterior variance equals the model inverse Fisher information to a few percent; unoptimised runs scatter by -23 % to +40 %.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8(b); C-008
- **Would settle it:** Recompute Fig. 8(b) for the unoptimised runs with the settings actually used.
- **Summary:** Tight for the optimised protocols; unoptimised ratios range from 0.77 to 1.40.

### E-04: Early onset from probe number

**Claim (verbatim).** "We attribute its early onset to the µ ≈ 40 probe atoms measured simultaneously in each round." (Sec. III D 3, p. 15)

**Internal evidence.** The linear factor mu follows from the Poisson model. No run varies mu. The deposited Fig. 2 totals are 29 and 27 atoms, not "typically around 40" [C-008]. The paper says other factors may contribute.

**Strongest reading.** About 30-40 atoms per shot make each shot informative, which favours early normality in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 25; paper: Fig. 2; C-008
- **Would settle it:** Subsample or vary mu and follow the posterior shape.
- **Summary:** Eq. 25 gives the factor mu, but mu was not varied and Fig. 2 runs hold under 30 atoms.

### E-05: Probe at the standard quantum limit

**Claim (verbatim).** "Since these atoms are uncorrelated, the Fisher information scales linearly with their number, i.e., our probe operates at the standard quantum limit (SQL)." (Sec. IV, p. 16)

**Internal evidence.** Checked: for n ~ Poisson(mu q), F_theta = mu (d_theta q)^2 / q. This is a property of the model, not a measured scaling.

**Strongest reading.** As written, as a model statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 25; paper: Sec. V H
- **Summary:** Linear scaling follows for independent atoms in the Poisson model.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
