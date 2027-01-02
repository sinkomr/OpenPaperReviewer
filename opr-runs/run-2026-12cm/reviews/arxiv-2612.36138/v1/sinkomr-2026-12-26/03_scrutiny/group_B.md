# Phase 3: Group B, Closure and waveform error

### B-01: Three predictions coincide at low Wi

**Check.** Fig. 2(a-c) curves overlap over ε ≤ 10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2(a-c) curves overlap over ε ≤ 10.

### B-02: MEOW-driven FENE-CR plateau at high Wi

**Claim (verbatim).** "This finite-extensibility plateau is clearest at higher Wi in this synthetic data." (Sec. II A)

**Internal evidence.** The sentences just before say the planar response approaches a plateau while the MEOW response continues to increase, and that the change of slope still indicates finite extensibility; the Fig. 2 caption says the same. At Wi = 5 the solid curve changes slope near ε ≈ 4 and then rises by a further two decades to ε = 10. Re-simulation confirms this.

**Literature.** Not needed.

**Alternatives.** "This plateau" may mean the change of slope or the planar-extension plateau; either is clearest at higher Wi. Neither is a plateau of the MEOW-driven response.

**Standard practice.** Complies for disclosure; the word "plateau" is loose.

**Strongest reading.** The onset of finite extensibility appears in the MEOW-driven curve as a change of slope, clearest at higher Wi.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A, Fig. 2(e,f) and caption
- **Would settle it:** Call it a change of slope, not a plateau.
- **Summary:** A change of slope is visible, clearest at higher Wi; the MEOW-driven response does not plateau, as the paper's preceding sentences and caption state.

### B-03: Closure error shown is worst case

**Claim (verbatim).** "This waveform error shown here is a conservative worst-case scenario, and could be avoided entirely by using a more sophisticated constitutive closure to construct the MEOW." (Sec. II A)

**Internal evidence.** FENE-CR differs from UCM only by finite extensibility. The test fluid has a five-mode spectrum (Table I) and departs from UCM by 3-5 times in viscosity at moderate strain (Fig. 4(d)). No constitutive model is shown to fit its nonlinear data.

**Literature.** Not needed.

**Alternatives.** Larger L² would lower the error, smaller L² or added modes would change it either way.

**Standard practice.** A robustness sweep would be the normal support for 'worst case'; 'avoided entirely' needs a closure that fits the fluid.

**Strongest reading.** Finite extensibility alone, at L² = 1000, produces the error shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 4(d), Table I
- **Would settle it:** Sweep the test fluid over multimode spectra, shear thinning and L², and compare with the measured departure.
- **Summary:** One single-mode case cannot bound the error; the measured fluid departs from the design far earlier.

### B-04: Approximate waveforms stay within 10 %

**Check.** Recomputed for Eq. (A34) on UCM over Wi 0.05-15, ε 0.05-10: maximum 9.4 % in effective rate, at Wi = 0.45.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed for Eq. (A34) on UCM over Wi 0.05-15, ε 0.05-10: maximum 9.4 % in effective rate, at Wi = 0.45.

### B-05: Waveform error kept under 5 %

**Claim (verbatim).** "to put the waveform practically into the rheometer for intermediate Weissenberg number, while keeping waveform error under 5%." (Contributions note)

**Internal evidence.** The 5 % contours of Fig. 6(b) enclose regions; recomputed maxima 9.4 % (Wi 0.45), 7.9 % (0.449, 0.55), 8.9 % (0.5501). No experiment was run at 0.45 or 0.55.

**Literature.** Not needed.

**Alternatives.** The note may refer to a different error measure; none is defined.

**Standard practice.** Recomputable quantity (P-9).

**Strongest reading.** Error is under 5 % away from the two switching values, and under 10 % everywhere.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(b)
- **Would settle it:** Correct the figure of 5 % or the switching limits.
- **Summary:** Fig. 6(b) shows errors above 5 % (up to about 9 %) near Wi = 0.45 and 0.55.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
