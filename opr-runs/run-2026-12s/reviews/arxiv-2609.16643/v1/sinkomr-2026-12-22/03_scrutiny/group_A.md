# Phase 3: Group A, Framework: ensemble model

### A-01: Delta-filter inversion

**Check.** Re-derived from Eqs. S1-S3: the fundamental carries 8/pi^2 of the filter weight, giving chi = 4TS/pi^2. The odd harmonics that the review [C-005] describes are dropped. For a power law near exponent 0.5 their relative weight k^-(2+alpha) adds roughly 10 % (k = 3, 5, ...), an amplitude factor that does not change a fitted exponent. Worth stating (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1; C-005
- **Summary:** Standard inversion for pure dephasing; harmonics neglected.

### A-02: Ensemble coherence sum

**Check.** Eq. 2 is the population average of exp(-chi) with chi proportional to d^-3. It assumes equal contrast weight for every depth and a single depth law; the depth law is judged under D-12.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2, Eqs. S4-S5
- **Summary:** Follows from averaging single-sensor decay over P(d).

### A-03: Dual role of timing

**Claim (verbatim).** "sequence timing plays a dual role in ensemble noise spectroscopy, setting both the frequency selectivity and the weighted collection of signal across the ensemble" (abstract)

**Internal evidence.** Eq. 2 depends on T in both S'(pi/tau) and the weighting exp(-4TS'D/pi^2). Fig. 2a-d show the depth weighting moving with N and tau, and the spread of Sbar between N growing with distribution width. This is a consequence of averaging exponentials, derived and simulated, not measured separately.

**Literature.** Averaging a continuum of decay rates is known to give non-exponential decay [15] [C-009, abstract only].

**Alternatives.** None needed for a statement about the model.

**Standard practice.** Derivation and simulation suffice (P-8).

**Strongest reading.** Supported as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 2a-d
- **Summary:** Follows from Eq. 2 and shown in simulation.

### A-04: Short-time limit

**Check.** Re-derived: ln Cbar to first order in T gives Sbar = S' <D>. It assumes <d^-3> is finite, which holds with a shallow cut-off.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. S6-S9
- **Summary:** First-order expansion is correct.

### A-05: Coupling ambiguity

**Claim (verbatim).** "the amplitude of S′ and the true scale (i.e. width) of P cannot be disentangled from ensemble noise spectra without a priori knowledge of either" (SI I C)

**Internal evidence.** Scaling S' by lambda and every depth by lambda^(1/3) leaves S'(omega) d^-3 unchanged, so Cbar(T) is identical. Fig. S1c-e show five rectangles fitting equally with amplitude following lambda^3.

**Literature.** No outside source needed.

**Alternatives.** None.

**Standard practice.** The degeneracy is exact for the d^-3 form (for d^-4, lambda^(1/4)).

**Strongest reading.** Supported as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S10, Fig. S1
- **Summary:** Exact scaling degeneracy, correctly derived and shown.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
