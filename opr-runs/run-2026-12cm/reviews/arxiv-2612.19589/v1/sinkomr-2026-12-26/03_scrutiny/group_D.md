# Scrutiny, group D: Theory and simulation

### D-01: dimensional mismatch changes the dynamics

**Claim (verbatim).** "we demonstrate that this dimensional mismatch fundamentally alters growth dynamics" (Abstract)

**Internal evidence.** Theory: a 2D diffusion-to-capture kernel with 3D volume conservation. Check made for this review: integrate dN/dt = -2 pi D(R) N^2/ln[N^-1/2/(2R)] (times the paper's 1.08 polydispersity factor) from N(60 min), with R from volume conservation and D(R) a power law fitted to that run's own Fig. 5 points. No timescale is fitted. Predicted N at the end is within 11% of the measured value for eight of ten runs (measured/predicted 0.89 to 1.04) and 22 to 26% off for the two densest; predicted mu agrees to 0.02 for those eight. With the Eq. 10 wall-drag curve instead of the fitted D(R), agreement is looser: N at the end is within 15% for seven runs, and the worst is 36% off (run 0.082,127).

**Literature.** Three-dimensional droplets diffusing and coalescing on a two-dimensional substrate were treated before: Steyer et al. [C-009], and Meakin and Sholl and Skodje as the paper cites them.

**Alternatives.** Pinning: excluded by MSDs. Ripening: would not give mass-independent f. Drift: matters only in the densest runs. No 3D (non-sedimented) measurement of the same nanostars is shown (P-4), so the contrast with 3D rests on theory.

**Standard practice.** A density-matched or bulk control would make the demonstration direct; the quantitative closure makes it good to have rather than necessary.

**Strongest reading.** As claimed for these two sedimented systems.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3C, 5; C-009
- **Summary:** The 2D-3D rate equation with measured D(R) predicts N(t) without a fitted timescale.

### D-02: theory reproduces the trends quantitatively

**Claim (verbatim).** "These trends are quantitatively reproduced by a modified 2D-3D Smoluchowski theory" (Conclusion, p. 7)

**Internal evidence.** Fig. 4 and Fig. 3C, plus the parameter-free integration described under D-01. The formula printed for beta lacks a factor 1/2 (D-04); with it restored the agreement is better, not worse.

**Literature.** Consistent with the earlier scaling results the paper cites.

**Alternatives.** Fig. 4 alone fits one timescale per run; the integration with measured D(R) removes that freedom.

**Standard practice.** The densest runs reach 52% coverage, where r_cut/(2<R>) is about 1.3 and a dilute mean-field kernel is not expected to hold (P-15); the model misses those runs by about 25%.

**Strongest reading.** Quantitative agreement to roughly 10% in N for coverage below about 40% at 60 min.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3C, 4, 5
- **Summary:** Exponents, N(t) and width agree; details of beta and gamma need correction (D-04).

### D-03: Fig. 4 collapse

**Claim (verbatim).** "the experimental trajectories both collapse onto a single curve over three decades, and precisely match the 2D-3D theory" (Results, p. 6)

**Internal evidence.** With tau0 free, each run can be shifted along the time axis, so the test is that F23(N(t))-F23(N(t1)) has unit log-log slope. Recomputed from Fig. 2B: median slope 1.00 at gamma = 2 (0.90 at 1, 1.10 at 3), so the test does discriminate gamma within the printed formula. One run covers t-t1 from a few minutes to about 1100 min; the three decades on the axis include the spread of tau0. The dense runs lie visibly off the line in places.

**Literature.** No outside source is needed.

**Alternatives.** The unit slope depends on the logarithmic term, see D-04.

**Standard practice.** Report tau0 per run and compare with D(R) (P-2).

**Strongest reading.** Each run is consistent with the 2D-3D functional form to about 0.03 dex.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Fitted tau0 per run compared with the value implied by the measured D.
- **Summary:** A fitted tau0 per run shifts each curve; each run spans about 2.5 decades and the densest deviate.

### D-04: closed-form solution and beta

**Claim (verbatim).** "The 2D-3D version of Eq. 4 does not admit a simple solution for 𝑁(𝑡), but it is more tractable for the inverted form 𝑡(𝑁) ≡ 𝐹23 (𝑁); the explicit form of 𝐹23 is shown in SI Sect. 5" (Results p. 5; SI Eqs. S9-S11)

**Internal evidence.** S6 uses ln[r_cut/(R_i+R_j)] with R_i+R_j about 2<R> = 2(3 phi_v Lz/4 pi N)^(1/3) and r_cut = N^-1/2. So ln[r_cut/(2<R>)] = ln(beta N^-1/6) with beta = (4 pi/(3 phi_v Lz))^(1/3)/2. The SI omits the 1/2. The integration from S9 to S11 is otherwise correct, as are S4, S12 and S13. The term matters: for run (0.082,127) at N = 500 mm^-2 it is 0.96 as printed and 0.27 corrected; for run (0.018,30) at 1000 mm^-2, 1.83 and 1.14. Redoing the Fig. 4 slope test with the corrected beta puts unit slope at gamma about 1.5 (median slope 0.99; 1.04 at gamma = 2).

**Literature.** No outside source is needed.

**Alternatives.** The figures may have been computed with the right expression and only the text be wrong; the paper does not allow that to be decided.

**Standard practice.** Printed formulas should be the ones used.

**Strongest reading.** The structure of F23 is right. The value of gamma inferred through it is not settled: about 1.5 with the corrected term against 2 as printed (a small difference next to the run-to-run scatter), and the measured D(R) has median 1.6. Unit slope, and so the agreement the paper reports, survives either way, hence Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eqs. S6-S11
- **Would settle it:** Fig. 4 and tau0 recomputed with the corrected beta, with gamma left free.
- **Summary:** beta lacks a factor 1/2; with it, the N(t) data favour gamma about 1.5, not 2.

### D-05: log factor negligible

**Claim (verbatim).** "As the log factor is weak, it effectively follows 𝜈 = 1/(𝛾+ 3) and 𝜇= 3/(𝛾+ 3)." (Results, p. 5)

**Internal evidence.** Differentiating the paper's Eq. S11 gives a local mu = 1/[(3+gamma)/3 + 1/(6L)], L the logarithm. (This drops the small constant in S11.) With gamma = 2, 3/(gamma+3) = 0.60; keeping the constant, L = 1.0 to 2.1 (printed beta) gives 0.54 to 0.57, and L = 0.3 to 1.4 (corrected beta) about 0.40 to 0.56. The data have L in the lower range. Read backwards, using mu = 3/(gamma+3) on data with mu = 0.56 gives gamma about 2.4, whereas with the logarithm gamma about 1.5 to 2 suffices. As t goes to infinity L grows and Eq. 8 is recovered, but not in the measured window.

**Literature.** No outside source is needed.

**Alternatives.** None: this is the paper's own equation evaluated at its own N.

**Standard practice.** Compare exponents with the local slope of F23, not with the asymptote.

**Strongest reading.** The paper states the asymptote for "the long time limit", and there it holds; in the measured window the exponents are lower. Fig. 4 keeps the logarithm, so no conclusion falls.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. S11; Figs. 2, 5
- **Would settle it:** Local exponents of F23 over the measured window for each run.
- **Summary:** Holds in the long-time limit; at the measured N the logarithm lowers the local mu by about 0.03 to 0.2.

### D-06: simulations reproduce Fig. 2

**Check.** Fig. S6 shows late-time power laws near the dashed slopes (nu = 0.18). The gamma used is not stated, no experimental data are overlaid, and the initial area fractions (0.9 to 15%) stop well short of the experiments (up to 52%). The trends are reproduced qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6; SI S6
- **Would settle it:** Overlay of simulation at matched coverage and stated gamma on Fig. 2.
- **Summary:** Curves are in reduced units, gamma unstated, coverage 0.9 to 15% against 4 to 52%.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04, D-05
- Registry changes made in this phase: none
