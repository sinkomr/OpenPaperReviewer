# Group C: Effective-medium fits

Re-read: p. 2 (Eq. 1 and fit description), Fig. 1(c)-(e), Fig. 2(b) and caption, SM II (Eqs. S1-S4), SM IV and Fig. S9. Reviewer calculations: the GEM (Eq. 1) and the 2D Bruggeman formula (SM II Eq. S2 with d = 2) were solved numerically for h = 4.7e-4.

### C-01: GEM fits over the full range

**Claim (verbatim).** "The fit is remarkable for being able to describe the data in the full range 0 ≤ p ≤ 1." (p. 2)

**Internal evidence.** In Fig. 1(c)-(e) the solid GEM lines overlie the data over three decades, for 1, 7 and 15 K/min. No residuals, fit uncertainties or weighting are given (P-40, P-41, P-44). The fit uses h from the data, a global t = 2.25 and one pc per pair.

**Literature.** The GEM was introduced and shown to fit binary composites over the full range [C-009]; McLachlan's printed dual media were fitted by it over 0-100% [C-011].

**Alternatives.** A two-parameter sigmoid on a log scale anchored at both ends will usually describe a smooth monotone curve well; the quality of fit is not itself evidence for the GEM's physical content, which the paper itself calls empirical.

**Standard practice.** Residuals across the range and parameter uncertainties (P-41, P-44): good to have; their absence does not change the descriptive claim.

**Strongest reading.** As claimed: the empirical GEM describes the curves well across 0 ≤ p ≤ 1.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)-(e); C-009

### C-02: Fit constraints

**Check.** The text and the Fig. 2 caption ("Here we fixed pc2 = 1 − pc1") state the constraints, and the figures are consistent with them. Reviewer note used under C-04 and D-05: with C = (1 - pc)/pc, substituting sigma~ -> h/sigma~, p -> 1 - p and pc -> 1 - pc maps Eq. 1 onto itself, and a numerical check (pc = 0.42 and 0.58, t = 2.25) gives sigma~heat(p) sigma~cool(1 - p)/h = 1.000 at p = 0.1-0.7. So a GEM pair with pc2 = 1 - pc1 obeys Eq. 2 exactly by construction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Maxwell-Garnett and Bruggeman do not fit and lack the symmetry

**Claim (verbatim).** "the more microscopically motivated formulations [67, 68] (e.g., Maxwell-Garnett's and Bruggeman's) do not fit the data and do not have this symmetry [69]." (p. 2)

**Internal evidence.** No Maxwell-Garnett or Bruggeman fit is shown. SM II gives the Bruggeman formula (Eq. S2). With d = 2 it reads (1-p)(sigma_I - sigma)/(sigma_I + sigma) + p(sigma_M - sigma)/(sigma_M + sigma) = 0; substituting sigma -> sigma_I sigma_M/sigma and p -> 1 - p returns the same equation, so the 2D Bruggeman solution satisfies sigma(p) sigma(1-p) = sigma_I sigma_M exactly (numerical check: ratio 1.000 at p = 0.1-0.7) and passes through sqrt(h) at p = 1/2. It is self-dual. What it cannot do is produce two different curves with pc != 1/2, since its threshold is fixed. Maxwell-Garnett is not symmetric in the two phases.

**Literature.** [67]-[69] not opened.

**Alternatives.** Not applicable.

**Standard practice.** Show the competing fits (P-42).

**Strongest reading.** Maxwell-Garnett lacks the phase-interchange symmetry; 2D Bruggeman has the self-dual symmetry but, with pc fixed at 1/2, cannot describe a hysteretic pair. "Do not fit" is asserted without a fit shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; SM II Eq. S2
- **Would settle it:** the Bruggeman and Maxwell-Garnett curves plotted with the data of Fig. 1(c)-(e).

### C-04: Thresholds consistent with the GEM fits

**Claim (verbatim).** "Note that the inferred thresholds pc1 and pc2 for each heating-cooling pair obey pc1 + pc2 ≈ 1 and are consistent with the generalized effective medium theory fits in Fig. 1 (c–e)." (p. 3)

**Internal evidence.** In Fig. 2(b) the GEM thresholds (circles) sum to 1 because pc2 = 1 - pc1 was imposed (Fig. 2 caption; C-02), so agreement in the sum is not a test. The individual values differ systematically from the sqrt(h)-crossing values (stars), increasingly with rate (at 15 K/min about 0.375/0.625 vs 0.41/0.58, read from the plot). This is expected: the GEM parameter pc is not the point where the GEM curve crosses sqrt(h) (reviewer calculation: for pc = 0.42, t = 2.25 the crossing is at p = 0.445).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** State which agreement is imposed and which is tested (P-43).

**Strongest reading.** The two threshold estimates follow the same trend with rate; their sums agreeing is by construction for the GEM values.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b) and caption; Eq. 1
- **Would settle it:** GEM fits with pc1 and pc2 free, reported with uncertainties.

### C-05: Thicker-film GEM fit

**Check.** Fig. S9(c) shows the GEM line through both branches of the ~100 nm film with t = 0.78 and pc = 0.8875. The descriptive fit claim holds; the parameter values (t below any percolation exponent, pc near 0.9) underline that the GEM is used empirically.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (D-05)
- Registry changes made in this phase: none
