# Scrutiny, group E: Fits at 1704 Gy/s

### E-01: two processes

**Claim (verbatim).** "one observes the correlation functions to clearly consist of two processes, a persistent slow decay, as well as a fast decay (B) that gets more prominent with increasing measuring time." (Results, p7; Fig. 5A)

**Internal evidence.** Fig. 5A shows a small first step (about 0.003 in C) and a later fall (0.01 to 0.03). Amplitudes A1, A2 are not given (P-5).

**Literature.** None needed.

**Alternatives.** Oscillation minima can look like a fast step.

**Standard practice.** Report amplitudes and baseline.

**Strongest reading.** Two time scales describe the cuts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5A
- **Would settle it:** A table of all fit parameters.
- **Summary:** A two-step shape is visible, but the fast amplitude said to grow is not reported.

### E-02: fast time trend

**Claim (verbatim).** "A general increase is observed in the fast decay with an apparent step at around 600 s, with two outliers in the data point." (Results, p7; Fig. 5B)

**Internal evidence.** Read from Fig. 5B: 3.7, 9, then mostly 9-10.5 s with 14.6 and 15.5 s; a step of about 1 s near 600 s with no scatter estimate (P-9).

**Literature.** None needed.

**Alternatives.** Fit degeneracy with oscillations.

**Standard practice.** Uncertainties that include fit-window choice.

**Strongest reading.** The fast time rises early and then stays near 9-10 s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5B
- **Would settle it:** Repeat spots and fit-range tests.
- **Summary:** Apart from the first points and two high ones, the fast time is nearly constant at 9 to 10 s.

### E-03: slow time falls 4250 to 3300 s

**Claim (verbatim).** "Meanwhile the relaxation time of the slow decay decreases steadily from 4250 to about 3300 s." (Results, p7; Fig. 5C)

**Internal evidence.** Delays in Fig. 5A (vector) end at 701 s for t_w up to 350 s and at 350 s for t_w = 700 s; the trend of τ starts where the window shortens. The values are flat (4180-4390 s) to 350 s, then fall, so not "steadily". With the stated model C = 1 + β f², f = exp[-(Δt/τ)^γ], the fall from 40 s to Δt is about 2β[(Δt/τ)^γ - (40/τ)^γ]. At t_w = 100 s, τ = 4250 s, γ = 1.65 and Δt = 701 s give (701/4250)^1.65 = 0.051; the fit curve falls by 0.028, which needs β near 0.29 (baseline 0.87), while the plotted C - 1 is only about 0.16. So the fit uses a baseline or amplitude that is not reported (P-13).

**Literature.** None needed.

**Alternatives.** The apparent trend can come from the shrinking delay window, baseline drift or the intensity drift of the same data.

**Standard practice.** Do not quote τ far beyond the window, or give the τ-baseline covariance.

**Strongest reading.** The partial decay observed changes somewhat in shape with t_w.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5A, 5C, 5D
- **Would settle it:** Fits with stated baseline and contrast, truncated to a common delay window for all t_w.
- **Summary:** The times are 5 to 10 times the longest delay and depend on an unreported baseline and contrast.

### E-04: compressed exponent

**Check.** Fig. 5D values run from 1.60 to 1.74. The vector fit curves follow the points with rms residual about 3e-4. This supports the fitted exponent as reported; the missing baseline (E-03) still limits its physical reading (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5D
- **Summary:** The fitted exponents are all above 1.6, and the fit curves follow the data closely.

### E-05: stress relaxation

**Claim (verbatim).** "Fitting the slow decay at the highest dose rate revealed KWW -exponents γ > 1, indicating stress relaxation is present in the damaged polymer network." (Summary, p8-9)

**Internal evidence.** Only γ is offered. The q dependence of τ, which separates ballistic-like from other motion, is not shown.

**Literature.** Ref. 26 says glasses "usually show compressed exponentials (γ > 1)" through stress relaxation [C-002]; it concerns amorphous ice.

**Alternatives.** Uniform or shear flow, bubble-driven motion, beam-induced displacement, intensity drift (P-12).

**Standard practice.** τ(q) and controls.

**Strongest reading.** The result is consistent with stress-driven motion, as the Results section words it ("could potentially").

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5D; C-002
- **Would settle it:** τ against q, flux-interrupted runs, and bubble inspection.
- **Summary:** Compressed exponents are compatible with stress relaxation but also with flow and beam-driven motion.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
