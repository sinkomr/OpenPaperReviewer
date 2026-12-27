# Group B: Residual metrics and criteria

### B-01: The diagnostics separate the two causes

**Claim (verbatim).** "Here we present residual diagnostics that separate the two causes." (Abstract, p. 1; the two causes are a data problem and a model problem)

**Internal evidence.** The metrics are defined (Eqs. 5–8) and behave as designed in the paper's simulations (Table S5: mean DW 1.97, P(DW < 1.46) = 0.138, mean RMR 1.55 at NMAE about 3 %). My own shot-noise re-run (N = 49, n = 2, Ith = 5.0 eV, Ymax ≈ 700, MAE fit at the true n, 150 spectra) gave mean DW 2.01, P = 0.140, RMR 1.55; the separate agent that checked the review in Phase 7 could not reproduce the last two with its own version of the noise model, which S6 specifies only as a standard deviation proportional to √Y (it found mean DW 2.06–2.08, P 0.06–0.09, RMR 1.9–2.6, depending on the baseline noise), so only the mean DW near 2 and the binomial window arithmetic are independently confirmed. The median-of-ten false-flag probability for p = 0.138 is 8.8 × 10⁻⁴ from a binomial (at least 6 of 10), against 9 × 10⁻⁴ stated. For PL, DW is 0.3–1.1 in all 60 spectra while the means of NMAE (4.5 %) and RMR (1.34) pass (Fig. 3, Table 2), and the two-component fit of spectrum 30 whitens the residuals (DW 0.86 → 1.99, Fig. 4). That is a real demonstration that DW responds to a smooth misfit while NMAE and RMR do not.

What is not shown: (1) a known-answer test, with spectra built from two overlapping components or with injected spikes or noise, to give the detection power and false-alarm rate of each check; the S6 simulations contain only single-component noise. (2) Operating characteristics on the paper's own reference: in Fig. S3 (300 dpi) the data-quality check (NMAE > 5 % or RMR > 1.7) fails in 4 of 10 Au spectra (measurements 1, 3, 4, 7); and in 13 to 14 of 60 PL spectra (NMAE above 5 % in 13, RMR above 1.7 in 1) and in 9 and 13 of the PH and NH spectra (RMR) it fails, and in those DW is "not interpreted", so for them the two causes are not separated (by design: Sec. 2.4 and Table 1 interpret DW only after the data-quality check passes, so the Major rating rests on the missing known-answer test and the untested drift alternative, not on this gate). (3) The data-quality and model-adequacy metrics are both computed from the same residuals, and DW rises when the residuals are serially correlated for any reason, including drift during the 8-minute scan: Table S3 shows PL's Φ falling by about 0.36 eV after one PYS scan, so the surface changes on the time scale of one spectrum. Nothing excludes this; the Au control has no such drift.

**Literature.** DW is a standard test for serial correlation (C-007 for the statistic; reached as metadata only). Its use as a model-misfit detector in a nonlinear MAE fit is the paper's own extension; the paper states that dL is not strictly valid here (Sec. 5, S6).

**Alternatives.** Time-dependent surface change during a scan; lamp or monochromator structure (the Au control over the same 3.8–6.2 eV range argues against a smooth instrument response, DW 2.15); a different single-origin shape (a broadened onset, a distribution of thresholds).

**Standard practice.** A new diagnostic is normally checked on synthetic data with known truth, with sensitivity and specificity reported (P-6, P-8, P-13). The paper gives one real series in which DW is clearly low, plus null-hypothesis simulations.

**Strongest reading.** DW detects a smooth misfit of the single power law in the PL, PH and NH series, and NMAE and RMR describe noise and isolated outliers; for spectra that pass the data-quality check the DW flag is meaningful as a misfit flag, whatever its cause. The detection power and the false-alarm rate of the three checks are not established, and the separation does not hold for spectra that fail the data-quality check.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. S3; Fig. 3; Table 2; Table S5; Table S3
- **Would settle it:** run the diagnostics on synthetic spectra with known two-component overlap and known noise (and injected spikes), and on a PYS series acquired with the energy sweep reversed to separate drift from a spectral misfit.
- **Summary:** DW responds to smooth misfit as designed, but detection power, false-alarm rate and drift as a cause are untested.

### B-02: RMR responds to isolated spikes

**Check.** An isolated large residual raises RMSE far more than MAE, and the fit minimises MAE, so a spike remains in the residuals: elementary. Table S5 shows RMR 1.03 for Gaussian noise and 1.55 for shot noise; the paper explains the 1.55 by the concentration of residuals on the high-yield side. No spike-injection test is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** RMSE/MAE rises with outliers by construction; simulated values are given.

### B-03: DW responds to smooth misfit

**Check.** Fig. 4 shows the effect on one real spectrum: smooth undulating residuals, DW 0.86, and DW 1.99 once a better model is used. Textbook behaviour of DW under a smooth misfit; shown on one spectrum, not on synthetic two-component data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** smooth residual structure lowers DW, shown by Fig. 4.

### B-04: dL ≈ 1.46 (N ≈ 50)

**Check.** The 5 % lower bound for N = 50 with two regressors besides the constant is 1.46 in the standard Durbin–Watson tables as I recall them (dU 1.63; with three regressors 1.42 and 1.67), matching S6. The sources C-005 and C-007 were reached as metadata only. The paper states that the bound does not strictly apply to a nonlinear MAE fit and uses it as an indicator, and S6 gives the simulated null distribution (14 % below dL under shot noise), which does not rely on the tabulated value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: S6, Table S5; C-005; C-007
- **Summary:** the tabulated bound matches recall; the null distribution is simulated.

### B-05: 14 % false flags per spectrum and below 10⁻³ per window

**Check.** For p = 0.138 the binomial probability of at least six of ten below the bound is 8.8 × 10⁻⁴; for p = 0.036 it is 4.0 × 10⁻⁷ (paper 9 × 10⁻⁴ and 4 × 10⁻⁷). Both window probabilities follow from the paper's single-spectrum rates. The single-spectrum rate itself (0.138) rests on the paper's Table S5: my first-pass re-run gave 0.140 (B-01), but it was not reproduced in Phase 7 under a different reading of the noise model, so it is not independently confirmed. The window probability assumes independent spectra and a fit at the true n; real series have drift, which the paper does not model. NL individual values fall below dL in 20 of 60 spectra (33 %), 4.3 standard deviations above the 8.4 ± 2.7 expected at 14 %, so the shot-noise null does not describe NL (see C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S5; S6
- **Summary:** window probabilities follow from the stated rates; the 14 % rate rests on Table S5, not independently reproduced.

### B-06: Mean DW stays near 2 under heteroscedastic independent noise

**Check.** Reproduced: my shot-noise simulation gave mean DW 2.01 (paper 1.97), and the Phase 7 re-run gave 2.06–2.08. Mean DW is close to 2 for independent residuals of unequal variance; only its scatter grows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** simulation confirms mean DW ≈ 2 with unequal variances.

### B-07: Criteria set from the Au reference

**Claim (verbatim).** "We set the criteria empirically 5–20% above these means: NMAE ≤ 5%, RMR ≤ 1.7 (upper warning level 2.0), ∆R2 ≤ 0.05, and P × ∆n ≤ 0.3." (Sec. 4.1, p. 6; Abstract: "With criteria set from an Au reference")

**Internal evidence.** The criteria come from the means of ten spectra of one Au plate, set 5–20 % above the means. A criterion set that close to the mean cannot be satisfied by every reference spectrum. Reading Fig. S3 at 300 dpi: NMAE exceeds 5 % in measurements 1 and 4 (6.5, 5.8); RMR exceeds 1.7 in 3 and 7 (1.71, 1.75); ΔR² exceeds 0.05 in 1 and 4 (0.058, 0.053); P × Δn exceeds 0.3 in 1, 8 and 10 (0.34, 0.36, 0.38). That is 6 of 10 reference spectra failing at least one criterion and 4 of 10 failing the data-quality check; only measurements 2, 5, 6 and 9 pass all. Table 1 attaches actions ("repeat the measurement") to these thresholds. The DW criterion is not from Au but from tables plus the S6 simulation. The paper states that NMAE and RMR criteria depend on the measurement conditions, including "the fraction of baseline points" (Sec. 5); the Au threshold is about 5.0 eV (Fig. S3) against 4.4–5.1 eV for Si, so the fraction of baseline points among the 49 differs. The Si series are used with means and a moving median in the paper, which reduces the impact on the series-level statements in Sec. 4.2.

**Literature.** none needed beyond the paper's own earlier work (C-004 for the RMR bands, reached as metadata only).

**Alternatives.** A criterion set at the reference mean marks about half of reference spectra as flagged by construction; a criterion set from the upper range of a larger reference set would not.

**Standard practice.** A threshold used for decisions is normally set from a distribution of a reference measured many times, with the stated false-alarm rate (P-6, P-7, P-11, P-20). Ten spectra of one plate give no such distribution.

**Strongest reading.** The Au values give typical levels of NMAE, RMR, ΔR² and P × Δn for a single-component spectrum on this instrument. They are not calibrated thresholds with a stated false-alarm rate, and for a per-spectrum decision they would reject 40–60 % of the reference.

**Phase 7 re-rating.** The claim as worded is a statement of how the criteria were set, and it is correct (the criteria are 11 %, 5 %, 19 % and 11 % above the Au means for NMAE, RMR, ΔR² and P × Δn). The paper states the limitation itself: Sec. 4.1, p. 6, "Because the criteria were derived from the means, some individual Au spectra exceeded them: NMAE in 2 and RMR in 2 of the 10 measurements"; S3, p. 20, names measurements 1, 4, 3 and 7; Sec. 5, p. 8, says the NMAE and RMR criteria depend on the measurement conditions and "should be set from a single-component reference measured under the same conditions". The Si conclusions that carry the paper (PL, NL) use series means, the moving median and DW against dL, not the Au-set criteria per spectrum, so they stand as written. What is not stated is the ΔR² and P × Δn exceedances (see B-08) and the lack of a false-alarm rate for the per-spectrum use in Table 1; the second point is part of B-01. A limitation the paper states is at most Minor, and a headline claim that stands as written is Supported, so the verdict is Supported; the residual caveat is carried by B-08 (Minor) and B-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Sec. 4.1; S3; S6; Fig. S3; Sec. 5
- **Would settle it:** many more reference spectra (and several Au thresholds or a second single-component material) with thresholds set at a stated percentile of the pass rate.
- **Summary:** the criteria were set 5–20 % above the Au means, as stated; the resulting exceedances on Au are partly reported by the paper.

### B-08: Which Au spectra exceed the criteria

**Claim (verbatim).** "Because the criteria were derived from the means, some individual Au spectra exceeded them: NMAE in 2 and RMR in 2 of the 10 measurements." (Sec. 4.1, p. 6; S3)

**Internal evidence.** The counts for NMAE (measurements 1 and 4) and RMR (3 and 7) are correct; the stated NMAE and RMR values (6.5, 5.8; 1.71, 1.75) match Fig. S3. The sentence says "some individual Au spectra exceeded them" about all the criteria but lists only two. Two of the four criteria that the same section lists are also exceeded: ΔR² in 2 (0.058, 0.053) and P × Δn in 3 (0.34, 0.36, 0.38).

**Literature.** none.

**Alternatives.** none; this is a counting matter.

**Standard practice.** Report every exceedance on the reference (P-16, P-19).

**Strongest reading.** The NMAE and RMR counts are right, and the text omits the ΔR² and P × Δn exceedances. Because the criteria sit at the Au means, 4 of the 10 reference spectra fail the data-quality check and 6 of 10 fail at least one criterion (Fig. S3 at 300 dpi; only measurements 2, 5, 6 and 9 pass all). They are therefore typical levels, not thresholds with a stated false-alarm rate, and the NMAE criterion also depends on the fraction of baseline points, which differs between Au (threshold about 5.0 eV) and Si (4.4–5.1 eV). The paper states the dependence on conditions (Sec. 5), so this is a caveat after which every conclusion stands (moved here from B-07 in Phase 7).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Fig. S3; Sec. 4.1; S3; Sec. 5
- **Would settle it:** list the exceedances for all four criteria, and set thresholds at a stated percentile of a larger reference set.
- **Summary:** ΔR² (2) and P × Δn (3) exceedances are not reported; the criteria sit at the Au means, so 6 of 10 reference spectra fail one.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07 (C-03), B-01 (F-01), B-05 (C-05)
- Registry changes made in this phase: none (Phase 7 re-rated B-07 to Supported and moved its caveat to B-08; see 07_verification.md)
