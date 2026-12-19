# Group A: Foundations and the estimation method

### A-01: Kane's exponents

**Check.** The statement paraphrases Kane's theory as tabulated in Table S6; the exponents listed (1, 3/2, 2, 5/2) agree with my recollection of Kane's Table I. The source (C-001) could be reached only as a Crossref record (the publisher page refused the request), so this rests on recall and is a flag for an expert to check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Table S6; C-001
- **Summary:** exponents agree with recalled Kane theory; source not opened.

### A-02: Gobeli and Allen two-component analysis

**Check.** The paper describes a direct plus indirect analysis of cleaved Si with thresholds about 0.3 eV apart (5.15 and 5.45 eV in S4.2). This matches my recollection of the cited work; C-002 was reached only as a Crossref record, so it is recall.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. 1; S4.2; C-002
- **Summary:** matches recalled Gobeli–Allen analysis; source not opened.

### A-03: 1/n-Scan avoids the log transform

**Check.** The procedure is described (Eqs. 1–3, scan range 0.5–4.0, step 0.01–0.05) and Fig. 2 shows its output, including the AIC jumps where the fitted threshold changes between local minima. The statement is a description of what was done.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** a described procedure whose output is shown in Fig. 2.

### A-04: Error scale and the AIC constant

**Check.** If every model has the error scale as one extra parameter, adding 2 to every AIC changes no difference. Both the single power law and the two-component model use Eq. 3, so ΔAIC (434.0 − 378.4) is unchanged by the choice. Back-calculation from the reported AICs gives MAE = 14.5 (single) and 7.9 (two-component) for N = 49, giving ΔAIC = 98 ln(14.5/7.9) − 4 = 55.6, which matches the stated 56.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** a constant shift leaves ΔAIC unchanged; the reported ΔAIC reproduces.

### A-05: P × Δn independent of step width

**Check.** For weights that follow a smooth density with standard deviation σ, H = log2(σ√(2πe)/Δn), so P = σ√(2πe)/Δn and P × Δn = √(2πe)·σ = 4.13σ, independent of Δn. Fig. 2b agrees: σ² = 0.002 gives 0.185 (stated 0.194; σ² is printed to one digit, so 0.16–0.21 is the range), and H = 4.279 with Δn = 0.01 gives P × Δn = 0.194.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** P × Δn ≈ 4.13σ for a smooth peak, independent of step width; Fig. 2b agrees.

### A-06: P × Δn quantifies the uncertainty of the estimate

**Claim (verbatim).** "the spread of the resulting Akaike weights (P × ∆n) quantifies the uncertainty of the estimate" (Abstract, p. 1; also Introduction, p. 2, and Sec. 2.2, p. 3, where P × Δn is called "the effective width of the estimate")

**Internal evidence.** P × Δn is a statistical width of the AIC minimum, approximately 4.13σ of the weights (A-05). It is an estimate of the sampling uncertainty of n only if the likelihood behind the AIC is right. No test of this is shown: there is no simulation with known n in which the spread of n̂ is compared with P × Δn, and the shot-noise simulations in S6 fit at the true n and report no spread of n̂. The one place where repeat scatter can be compared is the Au series (Fig. S3, read at 300 dpi, ± 0.02): n = 1.90, 1.88, 1.76, 1.88, 2.02, 1.78, 1.86, 1.77, 1.65, 1.88, sample s.d. 0.10 (a 95 % interval for a s.d. from ten values is about 0.07–0.18). The mean P × Δn is 0.27, that is σ_weights = 0.27/4.13 = 0.066. The observed scatter is therefore about 1.5 times larger than the width the weights give (range about 1.1–2.8). For PL, Fig. 3 shows n scattering between about 1.8 and 2.3 (s.d. about 0.12 by eye) against 0.34/4.13 = 0.08 from the mean P × Δn. The scatter is not a drift: the s.d. about the linear trend of Fig. S3 is also 0.10. Part of it could still be real change of the surface, and the 95 % range of the ratio only just excludes 1, so the finding rests chiefly on the absence of any validation, with the Au series as the only available check. The paper's own wording in Sec. 2.2 and Sec. 2.4 (p. 5) is the narrower "effective width of the estimate" and "range of supported exponents"; the abstract, Introduction and Conclusions (p. 9: "evaluates the uncertainty of the effective exponent") go further, which is why the severity stays Major.

**Literature.** Akaike weights are a standard measure of relative support among models in [10] (C-006, reached as an abstract only, which does not state coverage properties). I recall that they measure model support and not a confidence interval; this is not verified.

**Alternatives.** The narrow weights could come from (a) iid Laplace errors assumed when residuals are serially correlated or heteroscedastic (the paper's own DW and shot-noise results), which makes ΔAIC too large and the weights too sharp; (b) the weights ignoring systematic bias of the "effective exponent" (n drifts from 1.5 to 1.75 with scattering, S4.3). Nothing in the paper excludes either.

**Standard practice.** An uncertainty measure is normally validated by repeat measurements or by simulation with a known answer (P-3, P-23, P-24). Neither is given.

**Strongest reading.** P × Δn is a step-independent summary of how sharply the AIC defines a minimum, about 4.13σ of the weights, and it identifies spectra with an ill-defined minimum. As an uncertainty of n it is not shown to be calibrated, and on the one reference series it is about 1.5 times too small.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. S3; Fig. 2b; Sec. 2.2; C-006
- **Would settle it:** a simulation of spectra with known n and the measured noise, comparing the distribution of n̂ − n with P × Δn; or the standard deviation of n over the ten Au spectra reported next to the mean P × Δn.
- **Summary:** P × Δn is a sharpness measure; unvalidated, it is about 1.5 times narrower than the repeat scatter of n on Au.

### A-07: Criterion P × Δn ≤ 0.3

**Claim (verbatim).** "An exponent can be assigned to a single process when this width is below half the spacing (0.25); allowing a margin for measurement error, we set the criterion to P × ∆n ≤ 0.3" (Sec. 2.2, p. 3)

**Internal evidence.** The step from a narrow width to "assigned to a single process" does not follow from the paper's own text. S7 says "The exponent alone therefore does not identify the emission mechanism" (the same n arises from several mechanisms) and Sec. 2.1 calls n an effective exponent. The Au mean (0.27) sits at the criterion; Fig. S3 (300 dpi, ± 0.01) shows 0.34, 0.36 and 0.38 in measurements 1, 8 and 10, so 3 of 10 single-component reference spectra exceed 0.3. The paper's text lists the NMAE and RMR exceedances for Au but not these.

**Literature.** Kane's exponent set (C-001, recall only) has 0.5 spacing for the listed processes; the paper takes the spacing from it.

**Alternatives.** A narrow width can coexist with a wrong mechanism if the exponent is effective (scattering, overlap).

**Standard practice.** A pass/fail criterion is normally tied to a stated error rate on a reference (P-6, P-11).

**Strongest reading.** P × Δn ≤ 0.3 means the AIC minimum is sharp compared with Kane's 0.5 spacing, so the estimate is statistically distinct from a neighbouring theoretical exponent. It does not by itself assign a process. The paper's own S7 states that limitation, so the severity is at most Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: S7; Fig. S3; Sec. 2.2
- **Would settle it:** the fraction of known single-process simulated spectra that pass P × Δn ≤ 0.3.
- **Summary:** a narrow weight width separates n from Kane's neighbours, but does not assign a single process.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07 (F-01), A-05 (A-06)
- Registry changes made in this phase: none
