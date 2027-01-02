# Phase 3: Group B, Reset dynamics and extracted parameters

### B-01: 48 ns reset time constant

**Claim (verbatim).** "We achieve a median reset time constant of approximately 48 ns for the |g⟩ − |e⟩ transition" (Abstract; conclusion)

**Internal evidence.** The 20 '+0 MHz' lifetimes of Fig. S7 have median 48.15 ns, matching Fig. 2c. I read the '+0 MHz' points from the vector graphics of Fig. S7: 19 log-spaced times from 8 ns to 32 us; refitting them reproduces the panel titles to about 2 ns for 19 qubits. The traces are not exponential: they stay near the start, then fall steeply, and many show a secondary bump. Without any fit, Pe falls below 1/e at a median of about 55 ns and first below 0.1 at about 75 ns (interpolated; samples at 50 and 79 ns). So 48 ns is a fair scale for the reset. It does not give the residual at later times: on 7 of 20 qubits a point of 0.1 or more still occurs at 0.3 us or later. Two entries (7.5 ns, L8Q3; 15.8 ns, L7Q0) are below the fastest envelope time 2/kappa_r of their own fits (24 and 49 ns). No uncertainties are given.

**Literature.** Eq. (2) (C-001) gives an envelope rate, not an exponential decay of Pe. Kim et al. (C-004) define reset time by when a residual-error threshold is reached.

**Alternatives.** Dephasing or pulse distortion could shape the trace (SM IV B, SM VI); neither is measured.

**Standard practice.** Quote the time to reach a stated residual, or fit the coupled-mode form, with uncertainties (P-8, P-2).

**Strongest reading.** As written, with 'approximately': the paper states that it uses an exponential fit instead of Eq. (S16) and that the traces are approximately described by it (SM IV B, SM VI), and the raw points agree with the time scale.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7 (+0 MHz), Fig. 2c, SM IV B, SM VI
- **Summary:** The fit median recomputes and the raw traces reach 1/e near 55 ns; the decay is not exponential, so 48 ns does not predict later residuals.

### B-02: Frequency dependence of T1

**Check.** Fig. S8 shows the dip at wr for every qubit; additional narrow features appear on several.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. S8
- **Summary:** Seen for all 20 qubits, with extra defect-like features.

### B-03: Strong coupling

**Check.** Smallest fitted g/2pi is 4.5 MHz, largest kappa_r/2pi 13.6 MHz (kappa_r/4 = 3.4). The secondary bump seen on many qubits in Fig. S7 independently indicates exchange.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8, Fig. S7
- **Summary:** All 20 fitted pairs satisfy it, and many resonant traces show revival.

### B-04: Fitted g and kappa_r

**Claim (verbatim).** "have medians of g/2π = 5.5 MHz and κr /2π = 11.0 MHz" (p. 4; SM VI)

**Internal evidence.** Medians of the 20 panel titles in Fig. S8 are 5.5 and 11.05 MHz. Far from resonance the model depends only on kappa_r g^2, so the split rests on the near-resonant region, where Fig. S9 shows model and data differ. The pair for L7Q0 (9.5, 6.5) is an outlier from noisy data. No uncertainties or residuals are given.

**Literature.** Eq. (2) is the standard two-mode result (C-001).

**Alternatives.** Flux-pulse distortion or dephasing can bias the near-resonant points, as the paper says.

**Standard practice.** Fit uncertainties, or an independent measurement of kappa_r (line spectroscopy) or g (swap oscillation period) (P-2).

**Strongest reading.** These are effective parameters that describe the wings of T1(w); their product kappa_r g^2 is the better constrained quantity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8, Fig. S9
- **Would settle it:** Fit the time-domain swap oscillations for g and kappa_r and compare.
- **Summary:** Medians recompute, but the fits fail at resonance and separate g from kappa_r weakly.

### B-05: Model-measurement lifetime gap

**Claim (verbatim).** "The measured median reset lifetime is 48.1 ns, compared with the model prediction of 28.9 ns" (SM VI, Fig. S9)

**Internal evidence.** 1/(kappa_r/2 + 1/24.6 us) at kappa_r/2pi 11.0 MHz = 28.9 ns. The measured number is an exponential fit to an oscillating trace; the same fit applied to each qubit's model trace (Eq. (S16), c = 0, on the 19 time points of Fig. S7) gives a median of about 22 ns (my calculation), so the like-for-like gap is about a factor 2.1 rather than 1.7. At 32 ns the model at the median parameters gives Pe = 0.37, while the median measured point is about 0.8.

**Literature.** Not applicable.

**Alternatives.** Dephasing, pulse distortion, wrong g and kappa_r.

**Standard practice.** Fit model and data identically (P-8).

**Strongest reading.** The coupled-mode fit does not reproduce the resonant dynamics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9, Eq. (S21)
- **Would settle it:** Report the coupled-mode prediction and the data fitted identically, on a dense time grid, with uncertainties.
- **Summary:** Numbers recompute but compare a fitted exponential time with an envelope time.

### B-06: Possible causes of the gap

**Check.** Stated as "may" and "potentially". SM IV B says the dephasing rate was not measured. My Lindblad check, on the Fig. S7 time points, needs a pure-dephasing rate near 6e7 s^-1 (about 17 ns) to move an exponential fit from about 23 to 48 ns, so dephasing alone would have to be large. Ref. [30] (C-005) concerns dephasing from a defect, a related but different situation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 4, SM IV B; C-005
- **Summary:** A hedged possibility; neither distortion nor dephasing was measured.

### B-07: Selectivity design route

**Check.** 10/4 = 2.5 MHz. D = g sqrt(kappa_r x 1 ms) gives 2.13 GHz at 8.5 MHz and 0.63 GHz at 2.5 MHz, as stated. It is a model statement; at critical damping the population (not amplitude) envelope still carries a polynomial prefactor, so the time to a given residual is somewhat longer than 2/kappa_r suggests.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Summary:** Follows from Eq. (2); the quoted detuning ranges recompute.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
