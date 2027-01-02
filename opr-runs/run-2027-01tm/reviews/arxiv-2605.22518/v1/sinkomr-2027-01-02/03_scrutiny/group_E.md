# Group E: Time and frequency dynamics

### E-01: Model time profiles

**Check.** Ji = η [Θ e^(−t/τ)] * Ip and Js = σ Ip follow from Eqs. S1–S4; the spectral ratio is (σ/η)(1/τ + iΩ).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The rate equation gives an instantaneous shift term and a lagging injection term.

### E-02: Frequency dependence confirms the assignment

**Claim (verbatim).** "Fig. 3c indeed shows a linear scaling of this quotient with frequency for high frequencies, further supporting the identification of shift vs injection photocurrents." (p. 4; abstract; Fig. 3c)

**Internal evidence.** My digitization of Fig. 2d, fitted as D = a·S + c·dS/dt (S, D the half-sum and half-difference), reproduces the trace with a = −0.092, c = −0.021 ps and c/a ⇒ τ = 0.226 ps, so the paper's numbers are recovered. The measured ratio has modulus near (a² + Ω²c²)^½. Only the modulus is shown; the phase is not compared.

**Literature.** Not a literature matter.

**Alternatives.** Derivation: if the two waveplate settings give E±(t) = (1 ± a)·S(t ∓ d/2), then to first order D = a·S − (d/2)·dS/dt. This is Eq. 4 term for term, with d/2 = 21 fs and |a| = 0.09, and Fig. 2b shows the RCP trace later and smaller, as this would. So the linear frequency dependence alone does not discriminate. The paper's null in Fig. S2b bounds the helicity difference at 75 K to about 5% (two standard errors), which argues against an artifact of the needed size, though on a signal of possibly different waveform (C-02).

**Standard practice.** The usual protection is the same helicity difference on a reference emitter; the null in Fig. S2b is a weaker version of it, and its absence on a stronger emitter is noted, not counted against the claim. Domain reversal would not remove a multiplicative artifact, since S also reverses. (P-5, P-9, P-26)

**Strongest reading.** The helicity-odd spectrum relative to the even spectrum is consistent with a shift current against an injection current with τ of about 0.22 ps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b,d, 3c, S2b; Eqs. 4, S7
- **Would settle it:** Record RCP and LCP from a reference emitter through the same optics, and compare the phase of the ratio with Eq. 4.
- **Summary:** The ratio follows Eq. 4 and the 75 K null argues against a pump artifact, though the fit alone would not exclude one.

### E-03: Injection relaxation time

**Claim (verbatim).** "the fitting gives rises to an injection current relaxation time of 223 (±48) fs" (p. 4; Fig. 3c)

**Internal evidence.** The intercept (about 0.093) and slope give τ ≈ 0.22 ps, which I recover from Fig. 2d (0.226 ps). The ±48 fs has no stated origin; fit range, FFT window and model dependence are not given. The lowest point is at 0.5 THz, where Ωτ ≈ 0.7, so the intercept is extrapolated.

**Literature.** Not a literature matter.

**Alternatives.** A delay and amplitude difference between helicities would give the same form (E-02); Fig. S2b argues against one of the full size, but a smaller one could still shift τ.

**Standard practice.** The uncertainty should include the model assumption. (P-2, P-12, P-21, P-22)

**Strongest reading.** c/a of the difference trace is about 0.22 ps, read as the injection lifetime under the shift-plus-injection model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** State the origin of ±48 fs and the fit range, and measure τ at a second pump duration or temperature.
- **Summary:** The fit is reproducible, but its uncertainty is unexplained and the lifetime reading rests on the model.

### E-04: Lifetime compared with topological semimetals

**Claim (verbatim).** "which is an order of magnitude larger than that of the topological semimetals24,25,50" (p. 4)

**Internal evidence.** 223 fs / 17 fs ≈ 13.

**Literature.** Preprint versions give an 8 fs transport value for RhSi [C-006], ≤ 13–23 fs for RhSi [C-007] and 17 fs for CoSi [C-008].

**Alternatives.** The comparison is only as good as the 223 fs (E-03).

**Standard practice.** Comparing semimetals with a gapped insulator is loose but stated plainly. (P-12)

**Strongest reading.** As written, given the value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited sources give about 8–23 fs, so 223 fs is more than ten times longer.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
