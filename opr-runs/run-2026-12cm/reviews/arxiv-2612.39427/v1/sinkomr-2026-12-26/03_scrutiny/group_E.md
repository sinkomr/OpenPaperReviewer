# Group E: General statements, software, significance

### E-01: open-source implementation

**Claim (verbatim).** "Our open-source MATLAB implementation reports it together with the physical locations of the force, diagnostic warnings and noise intervals, and makes this check routine." (p. 7)

**Internal evidence.** Code availability reads "at [repository and DOI to be added] under [licence]", and data availability is a placeholder too (p. 11). Pages 91-272 document the software and outputs but contain no source code.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Deposit code and data with an identifier and licence (P-1, P-2).

**Strongest reading.** An implementation is described; no reader can obtain it from this version.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** the repository link, DOI and licence.
- **Summary:** Availability statements are unfilled placeholders.

### E-02: 95% intervals

**Claim (verbatim).** "On request, it gives 95% intervals from noise replicas of the measurement" (p. 10)

**Internal evidence.** The paper's own calibration (repository R2.6, p. CR9) finds coverage of the true value of 88/88/93% for Fmin, 83/83/78% for Umin and 85/85/87% pointwise for F(d) (SJ/hybrid/matrix), with 100% for d*.

**Literature.** Not applicable.

**Alternatives.** 40 data sets give a binomial uncertainty of a few percent, not enough to explain 78-85%.

**Standard practice.** Quote the measured coverage with the interval (P-21).

**Strongest reading.** The software gives intervals of nominal 95% level whose measured coverage is 78-100%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: repository R2.6 and Fig. R4
- **Would settle it:** recalibrated intervals, or the label "nominal" with the coverage.
- **Summary:** The paper's own test shows under-coverage for several quantities.

### E-03: the loop converges whatever the formula

**Claim (verbatim).** "whatever approximations a formula makes, the loop converges to a force that reproduces the measured frequency shift" (p. 7)

**Internal evidence.** The paper reports failures: none of the three loops converged at kA = 2|Fmin| (residuals 193-257 Hz, SI Note 5.4); and on measured curves 11 of 145 SJ residuals stay above 3σ, up to 25.8σ (repository R3).

**Literature.** None needed.

**Alternatives.** The sentence can be read as saying only that the choice of formula does not matter, with the stability limit stated two paragraphs earlier (p. 7). The measured curves far above the noise are not covered by that statement.

**Standard practice.** State the domain of convergence (P-12).

**Strongest reading.** In the synthetic cases of Fig. 2 and for most measured curves the loop reaches a residual near the noise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Note 5.4; repository Figs. R130, R131
- **Would settle it:** a stated convergence domain and the fraction of measured curves that reach it.
- **Summary:** The paper's own cases include loops that do not converge or close.

### E-04: true force recovered in every case of Fig. 2

**Check.** SI Table 5: iterated r.m.s. errors 0.38-7.9 pN, the larger ones tied to noise or the 4 pm grid at the step; all data share the reconstruction's physics (P-26).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds for the listed synthetic cases.

### E-05: orders-of-magnitude improvement

**Claim (verbatim).** "Across emulated published work, experiments, and models, self-consistency improves by orders of magnitude" (Abstract)

**Internal evidence.** Noise-free emulations and models: yes, several orders. Measured curves: median closure 3.64 → 0.84σ (4.3 times) for SJ and 1.15 → 0.77σ (1.5 times) for matrix; spread 8.68 → 0.38 pN (22.5 times). Emulations with noise: median total error 9.15 → 3.64 pN (SJ), 3.94 → 3.55 pN (matrix). Some noisy model cases do reach two orders (soft cantilever, closure 333 → 0.627 Hz; SI Table 5).

**Literature.** None needed.

**Alternatives.** "Self-consistency" may mean the closure residual; it then improves by orders of magnitude where the direct misfit is far above the noise, but the median measured curve starts only 1.15-3.64 times above it.

**Standard practice.** Give the factor per data type and method (P-18).

**Strongest reading.** Orders of magnitude on synthetic data (noise-free and some noisy model cases); median factors of about 1.5 to 22.5 on measured curves.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Notes 5.2, 5.3
- **Would settle it:** reword with the measured factors.
- **Summary:** Orders of magnitude on synthetic tests; median factors of 1.5 to 22.5 on measured curves.

### E-06: converge to one force at the noise level

**Claim (verbatim).** "Used as correctors in an iteration closed by a virtual microscope, the Sader-Jarvis, hybrid, and matrix inversions converge to one force that reproduces the data to the noise level." (Abstract)

**Internal evidence.** Holds in the synthetic cases, the metal-tip and triangulene data and the benchmark medians. It fails for individual cases: non-convergence near the stability limit, SJ residuals above the noise in 51 of 145 curves, spreads up to 240 pN, and CO-tip retract at 1.07σ because the amplitude changes.

**Literature.** Ill-posed cases admit more than one force [C-002].

**Alternatives.** Not applicable.

**Standard practice.** State the conditions (P-9, P-12).

**Strongest reading.** For most data the three loops converge to nearly the same force with a residual near the noise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: repository R3; SI Notes 5.4, 14.6
- **Would settle it:** the fraction of cases meeting both criteria, and the conditions under which they fail.
- **Summary:** Typical behaviour stated as universal.

### E-07: advance in quantitative force measurement

**Claim (verbatim).** "advancing quantitative force measurements from chemistry to condensed matter physics." (Abstract)

**Internal evidence.** The method removes a demonstrated SJ/hybrid bias (B-01, D-02). With a known force and noise, the median total error fell from 9.15 to 3.64 pN (SJ), decreasing in 103 of 136 emulations (SI Note 5.3). On measured data accuracy is not checked against an independent force; the paper says calibration, background and tip relaxation are left unchanged (p. 7); the matrix method used directly is often already at the noise (D-01).

**Literature.** Iterative model fitting of the force is older [C-011, not opened], as summarised in [C-001].

**Alternatives.** Choosing the matrix method gets much of the benefit.

**Standard practice.** An independent accuracy check (P-11); its absence limits how large the advance can be said to be, but the sentence gives no size.

**Strongest reading.** A practical consistency check and formula-bias correction, most useful for SJ and hybrid, soft cantilevers and abrupt forces. That is an advance in quantitative force measurement, which is all the sentence says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Notes 5.3, 14; p. 7
- **Summary:** Formula-bias removal is shown with known-truth emulations; experimental accuracy is not independently checked.

### E-08: open problem

**Claim (verbatim).** "How large the resulting errors are in published measurements, and how they can be removed, has remained open8." (p. 1)

**Internal evidence.** The paper itself cites recursive model fitting [17] as a way to remove the inconsistency.

**Literature.** Formula errors have been quantified numerically [C-006] [C-008]; [C-001] describes recursive fitting [C-011, not opened] and its cost. A systematic re-evaluation of published curves was not found in two searches.

**Alternatives.** Not applicable.

**Standard practice.** Separate what is new (the survey of published curves and a cheap loop) from what existed.

**Strongest reading.** No broad re-evaluation of published curves, or cheap general removal, was in place.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001; C-006; C-008
- **Would settle it:** a specialist's literature check.
- **Summary:** Parts of both questions had earlier answers.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06
- Registry changes made in this phase: none
