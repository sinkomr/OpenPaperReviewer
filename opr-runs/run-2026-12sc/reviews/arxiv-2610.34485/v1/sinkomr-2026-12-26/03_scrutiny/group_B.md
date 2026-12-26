# Group B: Correlation of relaxation and dephasing

### B-01: Correlated increases in relaxation and dephasing

**Claim (verbatim).** "We observe correlated increases in qubit relaxation and dephasing rates that last for minutes to hours" (Abstract)

**Internal evidence.** Fig. 2d,e (dataset 1) and Fig. S3 panels 1, 3 and 8 show periods in which T1 and T2E fall together and Gamma_phi rises, for up to hours. Spearman 0.51 (Fig. 2f); Fig. S8 shows positive trends in datasets 1, 3, 5, 6.

**Literature.** Schlör et al. reported correlated fluctuations of relaxation and dephasing in a transmon [C-002].

**Alternatives.** A readout or drift artefact would act on both fits. Errors in T1 alone push the other way: Gamma_phi = 1/T2E - Gamma_1/2 makes noise in Gamma_1 anticorrelate the two, so the positive correlation is not produced by that.

**Standard practice.** Interleaving (P-3) is done well. Outlier removal (P-4) removes 44 of 3069 points, including the largest joint excursions (Fig. S6), which does not favour the claim.

**Strongest reading.** As written, for the datasets shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Joint excursions are visible in several datasets from an interleaved measurement.

### B-02: Spearman 0.51 and slope 0.89 +/- 0.02

**Claim (verbatim).** "the relaxation and dephasing rates are correlated with a Spearman correlation coefficient of 0.51 and fitted linear slope of Γϕ/Γ1 = 0.89 ± 0.02" (Sec. II)

**Internal evidence.** Fig. 2f and S7a. How the 0.02 was obtained is not stated.

**Recomputation.** The quoted error is about what independent points would give. With Pearson r about 0.63 (inferred: the value for which the textbook error is 0.02 at N = 3025), SE = 0.89 sqrt((1-r^2)/(r^2 (N-2))) = 0.02. The points are not independent: sample spacing is 53 h/3069 = 1.04 min and the T1 autocorrelation time is 34 min (A-04), so N_eff is of order N/(2 x 34/1.04) = 46. The same formula then gives 0.16. This is an order-of-magnitude estimate (the effective N for a slope depends on the autocorrelation of residuals too); a block bootstrap would give the right value.

**Alternatives.** The values describe dataset 1 after outlier removal only.

**Standard practice.** Time-series uncertainty needs block resampling (P-2, P-7).

**Strongest reading.** A positive slope of order 1 and rank correlation about 0.5 in dataset 1; the 2 % precision is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; App. C2; Table IV
- **Would settle it:** a block-bootstrap (block length several autocorrelation times) of the slope and coefficient.
- **Summary:** Slope uncertainty appears to treat autocorrelated points as independent.

### B-03: Uncorrelated above T1 = 683 us

**Claim (verbatim).** "relaxation and dephasing are uncorrelated in the high-T1 regime where T1 > 683 μs, while relaxation and dephasing are correlated in the low-T1 regime" (Sec. II)

**Internal evidence.** The evidence is the zero slope of the one-ReLU fit, Eq. (D3) with k = 1: f(x) = a max(0, wx + b) + C. For any parameter values this is constant on one side of x = -b/w. The flat segment is therefore built into the model, not measured. The k = 1 family contains no two-slope hinge; k = 2 can, but is charged eight parameters by Eq. (D5). The residual trend of the straight line (Fig. S7) shows curvature, not zero slope.

**Recomputation.** From the markers of Fig. S8, dataset 1, left of the fitted breakpoint, the Spearman coefficient is about 0.21 to 0.24 (about 400 to 1150 marker positions, depending on the marker finder) and a straight line has slope about 0.5, against about 1.1 above. In Fig. 2f the median rises from about 0.38 kHz at Gamma_1 = 1.15 kHz to 0.58 kHz at 1.43 kHz. Overlapping markers hide points in the dense core, so these are indicative. With the 34 min autocorrelation (App. C2) the effective number of independent points may be only tens, and a coefficient of 0.2 is then not clearly different from zero: these points do not by themselves refute the claim. Dataset 5 below its breakpoint gives about 0.11 to 0.17. Datasets 3 and 6 show no flat regime (App. D3).

**Alternatives.** Gamma_1 noise would bias the low side towards negative correlation, not positive.

**Standard practice.** Compare against a hinge with two free slopes, and report BIC for each k (P-4).

**Strongest reading.** The dependence of Gamma_phi on Gamma_1 is weaker at low Gamma_1 than at high Gamma_1 in dataset 1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (D3), Fig. 2f, Fig. S8 panel 1
- **Would settle it:** the fitted low-side slope with its block-bootstrap interval from a two-slope hinge on the raw points.
- **Summary:** The flat segment is imposed by the fit function; dataset 1 points below the break show a weaker upward trend, not a demonstrated absence.

### B-04: Similar behaviour on multiple qubits with comparable T1 and T2E

**Check.** Fig. S8 shows positive fitted trends for datasets 1, 3, 5, 6 (qubits 1, 1, 3, 4 in Table I). No coefficients are given for 3, 5, 6, and the scatter is much broader there. Datasets 4 and 7 (qubits 2, 5), with T2E far below T1, show no such trend in Fig. S3; the claim's condition excludes them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Positive trends appear in three of the five qubits, those meeting the stated condition.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
