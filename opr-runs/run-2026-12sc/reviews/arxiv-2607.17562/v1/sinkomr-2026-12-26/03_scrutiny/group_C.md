# Group C: Analytical model

### C-01: Chebyshev expression

**Check.** Eqs. (A3)–(A10) were checked by hand: the propagator, the identity for powers of a 2×2 matrix and Eq. (3) are correct. This review's independent implementation reproduces the dashed piecewise-constant curve of Fig. 3c with rms 0.0001 (τ = 400 ns, N = 5, dτoff a whole number of cycles, vertical scale 0.93).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra is correct and reproducible.

### C-02: definition of the sideband detunings

**Claim (verbatim).** "δon/off = nωm − ωr − ωq,on/off are corresponding sideband detunings in the on/off segments" (Sec. III.A, p. 4)

**Internal evidence.** As printed, δ is about −8.5 GHz at the working point. Sec. III.B uses δon = nΔm and δoff − δon = ωq,off − ωq,on, which require δ = nωm − (ωr − ωq) = nωm − ωr + ωq.

**Literature.** Not applicable.

**Alternatives.** None: a sign misprint, repeated in Appendix A.

**Standard practice.** Correct the sign (P-4).

**Strongest reading.** δon/off = nωm − ωr + ωq,on/off.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III.A versus Sec. III.B, Eq. (4)
- **Would settle it:** Correcting the formula.
- **Summary:** Sign misprint; the calculations use the correct expression.

### C-03: spacing set by cycle time

**Check.** With Φ = nΔm tc + dτoff, adjacent fringes differ by δΔm = 2π/(n tc); for n = 2, 1/(2tc) in ordinary frequency. Correct. The data agree (B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Derivation correct and matched by data.

### C-04: factorisation

**Check.** Eq. (B1) follows because the identity term of Eq. (A8) has no off-diagonal part; (B3)–(B5) are correct. The factorised quantity is the transfer probability |⟨g,1|M^N|e,0⟩|², not the measured survival Pe; α is complex and |D| depends on parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct algebra for the transfer probability.

### C-05: correspondence to N-slit diffraction

**Claim (verbatim).** "reveals a close structural correspondence to N-slit Fraunhofer diffraction, with each on-window acting as a temporal aperture." (Abstract)

**Internal evidence.** Eq. (B5) has a sinc² single-window factor times |sin Nα / sin α|², with the weight |D|^(N−1). The data show fringes that sharpen with N (Fig. 3b) and an envelope that narrows with longer on-windows (Fig. 4).

**Literature.** Periodic gating of a coupling giving sinc²-weighted harmonics at multiples of 2π/tc is the known result for a switched coupling [C-004].

**Alternatives.** Not an empirical attribution; the question is whether the mathematical parallel holds. It holds for Pr. It is looser for the measured Pe, which is not 1 − Pr once the resonator has decayed.

**Standard practice.** Stating the weak-coupling conditions under which α reduces to half the block phase would help; optional (P-10).

**Strongest reading.** A structural correspondence in the transfer amplitude, as the paper says ("similar structure", App. B).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B; C-004
- **Summary:** The grating-like factorisation is correct for the transfer probability.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
