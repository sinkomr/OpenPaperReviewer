# Group B: Low-temperature power laws

Passages re-read: Sec. II opening and II.A (pp. 3-4), Eq. 1-2, Table I, Fig. 2 (both panels and insets), Sec. III first paragraph, Conclusions.

### B-01: No systematic dependence of alpha or alpha_R on current direction

**Claim (verbatim).** "As with the CVT samples discussed in Ref. [31], we find no systematic dependence of α or αR on the crystallographic contributions as shown in Fig. 2." (Sec. II.A, p. 3)

**Internal evidence.** Fig. 2 plots alpha and alpha_R against (w_a, w_c) in 3D with interpolated contours. By eye, most points lie between about 1 and 3 with scattered large values (up to about 4-5) that do not cluster, which matches the text. No quantitative test is given (no fit of alpha against w_i, no correlation coefficient, no comparison of means by region), so "no systematic dependence" rests on visual inspection of a 3D projection (P-18). Table I shows something the text passes over: the three runs of the same crystal give alpha = 1.36 +/- 0.47 (28a), 2.00 +/- 0.17 (28b) and 2.16 +/- 0.19 (28c), where the +/- values are standard deviations across modes. Reconstructing the sample-28 aggregate (1.44 +/- 0.50 for alpha; 1.90 +/- 0.12 for alpha_R) from the per-run values requires about 85-89% of the sample-28 modes to come from run 28a (see B-05). With, say, 50 modes in 28a and a few in each of 28b and 28c, the standard error of the 28a mean is about 0.07 and the 28a-28b difference of 0.64 is many standard errors; mode counts are not given (Q-1), but for any count above a handful per run the difference is not explained by scatter. Because each run samples a different part of w-space, a run-to-run difference in alpha is either a dependence on current direction or a dependence on the run (mounting, surface condition); the paper discusses neither. For alpha_R the three runs agree (1.88, 2.05, 1.98, each +/- about 0.1), and the CVT samples agree with each other. Sample 23B differs (alpha 2.34, alpha_R 3.39).

**Literature.** Ref. [31] [C-001] reported isotropic, sub-T^2 exponents for the CVT crystals. Ishihara et al. (Ref. [14], [C-005], full text) measured axis-resolved penetration depth and found exponents "all nearly equal to 2 or less than 2" in all three directions, with n_c smaller (1.60, 1.84) in two CVT crystals; an independent axis-resolved result that is broadly in line with near-isotropic exponents.

**Alternatives.** (1) Mixing in composite modes: with the linear weight decomposition the paper's method assumes [C-001], every mode with appreciable weight along a nodal direction has its low-T exponent pulled toward that direction's value, so composite exponents are expected to vary less than axis-resolved ones; isotropy of composite exponents is weaker evidence of isotropy of the tensor (see D-02). (2) Uncertainty in w_i of +/-0.1 to 0.2 blurs any dependence. Nothing in the paper quantifies either.

**Standard practice.** A statistical test of dependence on w_i, mode counts per run, and an explanation of the 28a vs 28b/28c difference (P-17, P-18, P-20, P-22).

**Strongest reading.** For alpha_R, no dependence on estimated current direction is visible and the runs agree. For alpha, no smooth trend with w_i is visible by eye, but the per-run means of sample 28 differ by more than their scatter allows, so isotropy of alpha is not established by these data.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Table I (rows 28a, 28b, 28c, aggregate); C-001; C-005
- **Would settle it:** report mode counts per run and a quantitative test (regression of alpha and alpha_R on w_i, and a comparison of runs at overlapping w_i), with standard errors rather than standard deviations.

### B-02: Similar exponents for lambda and Rs

**Claim (verbatim).** "We find similar power-law temperature dependencies at low-temperature for both the penetration depth and surface resistance" (Abstract)

**Internal evidence.** Table I: B39 1.70 vs 1.73; B40 1.72 vs 1.79; 28b 2.00 vs 2.05; 28c 2.16 vs 1.98: similar. 28a 1.36 vs 1.88 and the sample-28 aggregate 1.44 vs 1.90 differ by about 0.5; 23B 2.34 vs 3.39 differs by about 1. Sec. II.A acknowledges 23B and treats the differences as within the mode-to-mode standard deviations. Fig. 2a and 2b show broadly similar spreads.

**Literature.** Ref. [48] (unverified, [C-004]) is cited for the dependence of loss on scattering; there is no expectation that alpha_R equals alpha, as the paper says.

**Alternatives.** Not applicable to a comparison of fitted values.

**Standard practice.** Per-mode comparison of alpha and alpha_R (scatter plot) would show whether they track each other mode by mode; optional.

**Strongest reading.** alpha and alpha_R are similar for the two CVT crystals and for runs 28b and 28c; for run 28a (most of sample 28's modes) and for 23B the means differ by 0.5-1.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** a mode-by-mode plot of alpha_R against alpha with fit uncertainties.

### B-03: Exponents quadratic in aggregate

**Claim (verbatim).** "which in aggregate across modes, are quadratic and isotropic." (Abstract; the "quadratic" part)

**Internal evidence.** Table I averages: alpha_R is 1.73-2.05 for B39, B40 and all sample-28 runs (aggregate 1.90 +/- 0.12), close to 2; 23B is 3.39 +/- 0.84. For alpha: CVT 1.70 and 1.72, 23B 2.34, sample-28 aggregate 1.44 +/- 0.50 (runs 1.36, 2.00, 2.16). The most-measured crystal thus has a mean alpha of 1.44, and the CVT crystals 1.7; Ref. [31] [C-001] itself described the CVT exponents as "α < 2" and "sub-T^2". Sec. II text says "isotropic values near or less than 2", which is closer to the table than "quadratic". The fit window (T < Tc/3, from a base of about 150 mK per [C-001]) spans roughly a factor of four in temperature with three free parameters (lambda0, eta, alpha) (AH-1, P-24, P-25); no residuals or parameter correlations are shown.

**Literature.** Prozorov and Giannetta [C-007], discussing a power-law fit of superfluid density, note that "The uncertainty in the power law exponent comes predominantly from uncertainty in the zero temperature penetration depth."

**Alternatives.** Fit-range and lambda0 correlation could shift alpha by several tenths; not quantified.

**Standard practice.** Show fits with residuals, the fit window and the sensitivity of alpha to the upper limit of the window (AH-1).

**Strongest reading.** alpha_R is close to 2 in aggregate for four of six runs; alpha averages range from 1.4 to 2.3 by sample and run, near or below 2 rather than quadratic.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Sec. II.A; C-001
- **Would settle it:** a weighted aggregate with standard errors and the sensitivity of alpha to the fit window.

### B-04: alpha and alpha_R practically equivalent within uncertainties

**Check.** With the stated mode-to-mode standard deviations (e.g. 28a: 1.36 +/- 0.47 vs 1.88 +/- 0.11) the differences are within one standard deviation except for 23B, which the claim itself excepts. Judged with the paper's own uncertainty measure the statement holds; with standard errors it may not (see B-01, B-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Table I values for sample 28

**Check.** The aggregate is reproducible from the per-run values if run 28a holds about 89% (alpha: (2.08 - 1.44)/(2.08 - 1.36) = 0.89, using 2.08 for the mean of 28b and 28c) or 85% (alpha_R: (2.01 - 1.90)/(2.01 - 1.88) = 0.85) of the modes, and the pooled standard deviations then come out at about 0.50 and 0.12 as tabulated. The table is internally consistent, but the paper should state the counts.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: Common phenomenon behind lambda and Rs exponents

**Claim (verbatim).** "Furthermore, the similarity between the penetration depth and surface resistance power-laws suggests that these are probing a common phenomenon." (Sec. II.A, p. 4)

**Internal evidence.** Rests on B-02. Both quantities come from the same resonance data of the same modes.

**Literature.** The paper itself notes that low-T loss depends on scattering rate, phase shift and lambda (citing [48], unverified [C-004]).

**Alternatives.** Rs = (1/2) mu0^2 omega^2 lambda^3 sigma1 in the local limit, so Rs(T) contains lambda(T) explicitly; some similarity is expected from the shared lambda and from shared processing, not only from a common excitation spectrum.

**Standard practice.** Not applicable.

**Strongest reading.** As a hedged suggestion ("suggests"), it is reasonable for the runs where the exponents agree.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, Sec. II.A

### B-07: Rs power laws as a tool

**Check.** The claim is a hedged statement of motivation ("motivates its efficacy"); Fig. 2b and Table I show that Rs(T) is fitted by a power law for all runs. The paper itself states that the exponents have no established interpretation, which keeps the claim modest.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03 (D-03, D-06, E-02, E-05, F-01)
- Registry changes made in this phase: none
