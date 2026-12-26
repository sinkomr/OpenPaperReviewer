# Group D: Energy-gap analysis

### D-01: Arrhenius linearity

**Check.** FIG 15 data are close to straight lines over the plotted ranges, apart from scatter in the Nb 400 MHz points near 2 K. The fit ranges are not stated (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: FIG 15
- **Summary:** The plotted data are approximately linear.

### D-02: JN1 gap values

**Claim (verbatim).** "For the bulk-Nb sample JN1, the extracted Δ/kB values are 16.0, 18.5, and 16.4 K at 400, 806, and 1221 MHz … giving a three-frequency mean of 17.0 K." (p. 9)

**Internal evidence.** The mean is right. As a test I fitted Eq. 6 with R0 free to points read from FIG 12: Δ/kB = 15.8 K (14.5–17.5) at 400 MHz, 17.3 K (12.5–22) at 806 MHz and 17.5 K (16.4–18.4) at 1221 MHz, using the plotted relative bars and a Δχ² = 1 band. These agree with the paper's values. With R0 fixed by hand instead, Δ/kB moves from about 9 to 19 K, so the result depends strongly on R0, which the paper does not report.

**Literature.** Zarea et al. calculate Δ = 1.55 meV (18.0 K) and give 1.43 meV (16.6 K) for weak coupling [C-003].

**Alternatives.** Rs values biased by a parasitic offset are absorbed into R0; a temperature-dependent bias would change Δ.

**Standard practice.** R0, fit range and their covariance with Δ stated (P-6, P-14).

**Strongest reading.** The JN1 data give Δ/kB near 16–17.5 K, with a larger uncertainty at 806 MHz than quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: FIG 12, FIG 15a, Table III; C-003
- **Summary:** A free-R0 refit of the plotted data reproduces the values.

### D-03: Single-cell gap values

**Claim (verbatim).** "The corresponding values obtained from the single-cell cavities ML-02 and RDT-5 are 19.2 and 18.3 K, respectively" (p. 9)

**Internal evidence.** The values appear in FIG 15a and Table III; the single-cell measurements, fit ranges and R0 are not described. FIG 15a shows RDT-5 data from about 1.6 to 4 K.

**Literature.** The paper cites [32] for the two cavities. That paper reports RDT-5 (and RDT-13) vertical tests after bipolar electropolishing, with multi-temperature curves at 1.6–2 K. It does not mention ML-02 and reports no energy gap [C-002].

**Alternatives.** The values are presumably the authors' own unpublished analysis.

**Standard practice.** Data used as a benchmark need a source or a methods description.

**Strongest reading.** RDT-5 exists and was bipolar-electropolished as described; the two gap values are reported here for the first time without method.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: p. 8
- **Would settle it:** a source or description of the single-cell Rs(T) data and fits for both cavities.
- **Summary:** The cited paper does not report these gaps or the cavity ML-02.

### D-04: P1 gap values and mean

**Claim (verbatim).** "the extracted Δ/kB values are 39.9, 35.5, 34.2, and 39.3 K … The QPR mean is close to this expected range" (p. 9)

**Internal evidence.** The mean is 37.2 K, just under the 37.8–39.6 K range computed with an assumed Tc of 18 K. FIG 15b includes temperatures (for example 3.25 and 3.75 K at 1221 MHz) that FIG 14 does not show, so the fitted dataset is not the plotted one. A free-R0 fit of the FIG 14 points from 2.5 to 5 K gives 52 (41–60), 45 (39–52), 38 (30–48) and 36 (28–45) K. That does not contradict the values, but it shows they are far less certain than 4–8%.

**Literature.** Moore et al. report 2Δ/kBTc = 4.2–4.4 for stoichiometric Nb3Sn (abstract) [C-004].

**Alternatives.** The choice of R0, fit range and dataset can move the mean across the expected range.

**Standard practice.** State the data, R0 and range, and measure Tc of P1 (P-6, P-14).

**Strongest reading.** The P1 data are compatible with a Nb3Sn-like gap of roughly 35–45 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: FIG 14, FIG 15b, Table III; C-004
- **Would settle it:** the fitted Rs(T) points with R0 and fit range for each mode.
- **Summary:** Compatible with Nb3Sn, but the data fitted are not those shown and the precision is overstated.

### D-05: Nb3Sn QPR–single-cell difference "reasonable"

**Check.** The 2.6 K (7.6%) difference is computed correctly. "Reasonable" names no test: different films, substrates and methods would accommodate almost any difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** a stated criterion, such as agreement within combined uncertainties on the same film.
- **Summary:** The judgement is too loose to test.

### D-06: Consistency of gaps supports the f² law

**Claim (verbatim).** "The consistency of the QPR-extracted energy-gap values across frequencies for both Nb and Nb3Sn also supports the approximately f^2 dependence of RBCS" (p. 9)

**Internal evidence.** Each frequency is fitted separately with a free ln A, so the factor f² only shifts the intercept and cannot affect the slope Δ. Equal slopes therefore do not test f². The test is whether Y = ln[(Rs−R0)T/f²] coincides between frequencies. In FIG 15b, P1 at 400 MHz lies about 0.8–1 above the other three modes near 1/T = 0.25 (a factor of about 2–2.5). The Nb points do overlap closely.

**Alternatives.** An R0 error or a frequency-dependent bias could produce the P1 offset.

**Strongest reading.** The Nb data collapse under f² scaling within their large bars; this argument is not the one given, and P1 at 400 MHz does not collapse.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 6, FIG 15
- **Would settle it:** a global fit with a common A and Δ, or Rs−R0 against f at fixed T.
- **Summary:** Slopes are insensitive to the f² factor, and P1 at 400 MHz is offset from the other modes.

### D-07: Gap uncertainties in Table III

**Claim (verbatim).** "The fit uncertainty of each extracted energy-gap parameter was obtained from the standard error of the Arrhenius-fit slope. The experimental uncertainty was propagated from the measured Rs uncertainty" (p. 9)

**Internal evidence.** Quoted values are 2.8–5.1% (fit) and 4.4–8.0% (experimental) for QPR data. R0 is held fixed, so its uncertainty is absent, and near the low-temperature end Rs−R0 is a few nΩ, below the Rs uncertainty. A median of pointwise errors is not the uncertainty of a slope. The values at different frequencies spread by 15–17%, several times the quoted errors. A free-R0 refit of FIG 12 gives about ±30% at 806 MHz, where the table says 4.4%.

**Alternatives.** The spread could reflect real frequency dependence of the fitted gap; the paper argues instead that the values are consistent.

**Strongest reading.** The table gives slope scatter at fixed R0, not the uncertainty of Δ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III, FIG 12, FIG 15
- **Would settle it:** a three-parameter fit with the full covariance.
- **Summary:** R0 uncertainty is omitted and the quoted errors are smaller than the frequency-to-frequency spread.

### D-08: Gap fits validate the measured Rs

**Claim (verbatim).** "analyzed … to extract the effective superconducting energy gap and provide an additional validation of the measured surface resistance." (p. 8)

**Internal evidence.** Δ is a logarithmic slope. Any constant multiplicative error in Rs, c1, Qk or Bpk changes ln A and leaves Δ unchanged; a constant additive error is absorbed in R0. So agreement of Δ cannot check the calibration of Rs or Bpk. At equal 1/T = 0.25, the QPR Y values also lie about 1 unit (Nb) and about 3 units (Nb3Sn) above the single-cell ones; the samples differ, and the paper does not discuss the offset.

**Alternatives.** A gap near the literature value would appear for any correctly thermometered superconducting surface.

**Strongest reading.** The fits show that temperature dependence is measured sensibly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 6, FIG 15
- **Would settle it:** absolute Rs of a reference sample measured independently.
- **Summary:** A gap is blind to the absolute calibration of Rs.

### D-09: Gaps consistent with literature and single-cell results

**Claim (verbatim).** "The extracted superconducting energy-gap parameters are consistent with the reported values for Nb and Nb3Sn, as well as with those obtained from single-cell cavity measurements." (abstract)

**Internal evidence.** Nb: mean 17.0 K against 18.8 K for two single cells; Nb3Sn: 37.2 K against 34.6 K. A free-R0 refit reproduces the Nb values (D-02). The P1 values cannot be reproduced from FIG 14 (D-04), and Table III understates the errors (D-07). No agreement criterion is stated.

**Literature.** Nb theory 16.6–18.0 K [C-003]; Nb3Sn 2Δ/kBTc = 4.2–4.4 [C-004]. The single-cell values have no published source [C-002].

**Alternatives.** Wide literature ranges and a free choice of R0 make agreement easy to obtain.

**Strongest reading.** The gaps are of the expected size for Nb and Nb3Sn, to roughly 15–30%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III, FIG 14, FIG 15; C-002; C-003; C-004
- **Would settle it:** fits with R0 reported and propagated, on data shown in the paper, with sourced single-cell data.
- **Summary:** Gaps have the right size, but the comparison is coarse and its inputs are partly undocumented.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
