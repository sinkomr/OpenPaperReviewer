# Scrutiny, group B: Growth kinetics

### B-01: exponents about -0.6 and 0.2

**Claim (verbatim).** "𝑁 and ⟨𝑅⟩ exhibit slower power-law exponents of, respectively, approximately −0.6 and 0.2" (Abstract; Conclusion)

**Internal evidence.** Fitting the vector curves of Fig. 2 from 100 min to the end gives mu = 0.49 to 0.68 (mean 0.56, standard deviation between runs 0.05) and nu = 0.14 to 0.20 (mean 0.17, standard deviation 0.015). lambda = 0.24 to 0.34 (mean 0.28), consistent with mu/2. Every run is far from 1 and 1/3. The stated values are rounded; nu sits nearer 0.17 than 0.2.

**Literature.** Smoluchowski exponents of 1/3 and -1 for 3D diffusion are the textbook benchmark; Berry et al. report them for FIB-1 droplets imaged in vitro [C-001].

**Alternatives.** Ripening would give 1/3 and is excluded by the slopes. Pinning or arrest would give a bending, run-dependent curve; MSDs show mobile droplets. Gravity drift accelerates the densest runs, which the paper states.

**Standard practice.** One run per condition and no tabulated exponents (P-2, P-11). The spread between ten conditions gives a usable empirical error bar.

**Strongest reading.** mu about 0.55 to 0.6 and nu about 0.17 to 0.2 for these sedimented systems between about 1 and 20 hours.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Direct slopes: mu mean 0.56, nu mean 0.17; all runs far from -1 and 1/3.

### B-02: all runs share nu = 0.2 for two decades

**Check.** From 100 min on nu is 0.14 to 0.20. The next sentence says this persisted for up to two decades, which after the stated settling time holds for the 30 um cells (10 to about 1000 min) but not the 127 um cells (less than 1.5 decades after 40 min). The text points to SI S3 for per-run estimates; SI S3 gives only plots of window fits, not a value per run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2A; Fig. S3
- **Would settle it:** A table of nu and mu per run with the fit window.
- **Summary:** Runs span nu 0.14 to 0.20; per-run values are not tabulated; two decades applies only to the 30 um cells.

### B-03: spacing grows with lambda 0.3 and coverage falls

**Check.** The vector data give l = N^-1/2 to 0.3% and lambda = 0.24 to 0.34 against nu = 0.14 to 0.20; area coverage computed from <R> and N falls in every run, as Fig. 1 labels show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Summary:** l = N^-1/2 reproduces Fig. 2C; lambda mean 0.28 and coverage falls.

### B-04: window-fit exponents agree with theory

**Claim (verbatim).** "the estimated exponents are broadly consistent with the predictions of our 2D–3D theory" (SI S3)

**Internal evidence.** Fig. S3 fits f(t) = [f(t0)^(1/k) + C(t-t0)]^k with f(t0) pinned to one data point and C, k free. That k is the exponent of a power law in a shifted time, not the log-log slope that the theory exponent describes. Fig. S3 reaches mu about 1.2 for run (0.053,127) near t0 = 200 min; the Fig. 2B curve over the same window has a log-log slope of 0.57. Refitting the Fig. 2B data with the stated three-parameter form gives mu = 1.28, reproducing the excursion. Fig. S3 nu spans about 0.07 to 0.37.

**Literature.** No outside source is needed.

**Alternatives.** The excursions could be drift at large radius, as the text suggests for large droplets; the direct slopes of the same data do not show them, so the fit form is the cause in the case tested.

**Standard practice.** Exponent stability is normally shown as a local log-log slope, or with the offset constrained (P-6).

**Strongest reading.** The typical window values cluster near the theory band; the scatter in Fig. S3 is largely a property of the estimator.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3; Fig. 2
- **Would settle it:** Fig. S3 recomputed as local log-log slopes.
- **Summary:** The three-parameter window fit returns exponents up to about twice the log-log slope.

### B-05: coacervates give the same exponents

**Claim (verbatim).** "All quantities follow power-law scaling with exponents nearly identical to those observed for the DNA droplets (≈ 0.2, −0.6 and 0.3, respectively)." (SI S4 (127 um cell))

**Internal evidence.** The sentence refers to the typical 127 um cell. Vector points of Fig. S4B for that run give a slope of -0.75 over 5 to 100 min and 10 to 100 min, and -0.80 over 30 to 100 min. The 200 um and 400 um runs give -0.61 and -0.57. <R> slopes are 0.19, 0.22 and 0.23; for the 127 um run <R> slows to 0.14 after 30 min, so <R> and N disagree with volume conservation in that run.

**Literature.** No outside source is needed.

**Alternatives.** Loss of material to interfaces or drift, both of which SI S4 mentions for times beyond 100 min, could steepen N within 100 min.

**Standard practice.** Exponents should be quoted per run (P-9).

**Strongest reading.** Coacervates also coarsen more slowly than the 3D law, with N slopes of -0.57 to -0.75 and <R> slopes of about 0.2. The conclusion that a second chemistry is slower than classical stands, so the finding is a correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4B
- **Would settle it:** Per-run coacervate exponents and phi_v(t) for the 127 um run.
- **Summary:** The 127 um run has N slope -0.75, not -0.6; the 200 and 400 um runs agree.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
