# Group C: Mixed state and µSR field analysis

### C-01: Type-II with a flux-line lattice

**Claim (verbatim).** "we find that these mosaic PdTe2 crystals, are not type-I, but rather type-II superconductors." (Abstract; Sec. III.C; Conclusion)

**Internal evidence.** At 10 mT and 0.3 K the spectrum has a broad peak near 7.8 mT, a tail above 20 mT, a sharp peak at the applied field and no peak at B = 0. σsc is finite at 7.5–20 mT and falls with field. From λ = 130 nm and Hc2 = 22 mT, Bc = Φ0/(2√2πλξ) ≈ 14.6 mT, close to the 13.6 mT of the literature, so the numbers hang together.

**Literature.** A type-I intermediate state gives fields of zero and Hc above the applied field, which is what ref. 11 saw in a clean crystal [C-007]. Ref. 18 obtained type-II behaviour with Bc2 = 21.8 mT in a disordered, off-stoichiometric crystal [C-002].

**Alternatives.** Type-I intermediate state: excluded by the weight below the applied field. Mixed type-I/type-II volumes: not excluded, since no volume fractions are given. Background: accounts for the sharp peak.

**Standard practice.** Volume fractions of the three components, and the zero-field-centred weight, would show how much of the sample is in the mixed state (P-10). Their absence is a note.

**Strongest reading.** A large part of these samples is in a mixed (Shubnikov) state at 7.5–20 mT.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 2d; C-002; C-007
- **Summary:** Field distribution below the applied field with a high-field tail and no zero-field peak: a mixed state at these fields.

### C-02: Diamagnetic shift and broadening

**Check.** Fig. 2c shows a broad component peaking about 2 mT below the applied 10 mT. "Lattice" here means a mixed-state field distribution; lattice order is judged in C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Both are visible in Fig. 2c.

### C-03: Type-I intermediate-state signature

**Check.** This is the signature ref. 11 describes and observes for type-I PdTe2 [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** Standard intermediate-state signature, as in ref. 11.

### C-04: Time-reversal symmetry preserved

**Claim (verbatim).** "The absence of any additional ZF µSR relaxation in the superconducting state compare to its normal state value confirms that time reversal symmetry is preserved." (Conclusion; Sec. III.B)

**Internal evidence.** The 0.27 K and 10 K spectra and fits overlap. Neither σZF nor λ is quoted, so the size of field that would have been seen is unknown.

**Alternatives.** A small spontaneous field below the sensitivity.

**Standard practice.** λ and σZF at both temperatures with errors, giving a bound (P-11, P-2).

**Strongest reading.** No spontaneous field is detected within the (unstated) sensitivity of two spectra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** The fitted ZF rates with uncertainties.
- **Summary:** No change is visible, but no fit values or upper bound are given.

### C-05: ξ and κ

**Claim (verbatim).** "Ginzburg-Landau coherence length (ξ) is estimated around 115 nm using the formula ξ = ... The value of Ginzburg-Landau parameter κ = λ/ξ = 1.13, which is a signature of type II SC in PdTe2 ." (Sec. III.C, p. 6)

**Internal evidence.** ξ = [Φ0/(2πµ0Hc2)]^1/2 = [2.068×10⁻¹⁵ Wb / (2π × 0.022 T)]^1/2 = 122 nm; κ = 130/122 = 1.06. ξ = 115 nm would need 24.9 mT. The formula is printed with "H2" for Hc2. No uncertainty on ξ or κ.

**Alternatives.** A transcription slip or an unreported different Hc2.

**Standard practice.** Propagated uncertainty (P-2).

**Strongest reading.** κ ≈ 1.06 ± 0.06 (from λ and Hc2 errors), still above 0.71.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 3b
- **Would settle it:** Correct the two numbers.
- **Summary:** Hc2 = 22 mT gives ξ = 122 nm and κ = 1.06, not 115 nm and 1.13.

### C-06: Hc2 and λ at 0.27 K

**Claim (verbatim).** "From the fitting, the obtained value of upper critical field (µ0 Hc2 ) and effective penetration depth (λeff ) at lowest measured temperature (0.27 K) are 22(1) mT and 130(6) nm, respectively." (Sec. III.C, p. 6, Fig. 3b)

**Internal evidence.** Refitting the read points with Eq. 6 (7.5–20 mT) gives λ ≈ 130 nm, Hc2 ≈ 21.3 mT. Residuals at the quoted values are about +0.13, −0.10, −0.17, −0.23, −0.09, +0.07 µs⁻¹ against point errors near 0.05 µs⁻¹.

**Literature.** Ref. 26 states the formula is good to 5 % for κ ≥ 5 and b ≥ 0.25/κ^1.3 [C-001]; here κ ≈ 1. We solved the ideal Ginzburg-Landau vortex lattice numerically by the iteration of ref. 26: at κ = 1.06 it differs from Eq. 6 by −5 % to +7 % for b = 0.34–0.9, and a refit gives λ ≈ 129 nm, Hc2 ≈ 21.0 mT.

**Alternatives.** Vortex-lattice disorder, field-dependent background, demagnetization in mosaic pieces (B ≠ H).

**Standard practice.** State the κ range, and inflate errors for the misfit (P-8, P-2).

**Strongest reading.** λ ≈ 130 nm and Hc2 ≈ 21–22 mT, each to roughly 10 % (a judgement).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** A fit with the κ-dependent Ginzburg-Landau field variance and reported χ².
- **Summary:** Values are reproduced to a few percent, but the fit misses the points systematically and the errors understate that.

### C-07: σsc(H) as a single-gap, ideal-lattice signature

**Claim (verbatim).** "the field dependence of Gaussian relaxation σsc (H) shows the typical behavior observed in case of single gap s-wave superconductor with ideal triangular vortex lattice." (Conclusion, p. 6; Sec. III.C)

**Internal evidence.** The text says the data "could be fitted well"; the residuals are concave and up to about four point errors (C-06).

**Literature.** Ref. 26 computes the ideal vortex lattice within Ginzburg-Landau theory [C-001]; it is not a test of single-gap s-wave pairing or of lattice order in a given sample.

**Alternatives.** A disordered lattice, two gaps, or mixed volumes could all give a monotonic σ(H).

**Standard practice.** Lineshape analysis for lattice symmetry; comparison with alternative models (P-8).

**Strongest reading.** σsc falls with field roughly as expected for a mixed state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** Goodness of fit against stated errors and alternative models.
- **Summary:** The curve misses the data, and a Ginzburg-Landau formula carries no information on gap symmetry.

### C-08: Hc2(T)

**Claim (verbatim).** "Fig. 3(c) presents the temperature variation of upper critical field µ0 Hc2 (T ) obtained by fitting Eq. 6 to the σsc (T, H) data shown in Fig. 2(d)." (Sec. III.C, p. 6, Fig. 3c)

**Internal evidence.** At 1.1 K, σsc is about 0.55 µs⁻¹ at 7.5 mT and about 0.06 at 10 mT; Fig. 3c nevertheless gives 12.6 ± 1.4 mT. The comparison with ref. 18 is plotted without a statement; the two sets differ by a few mT above 1 K.

**Literature.** Ref. 18 data are for an off-stoichiometric crystal [C-002].

**Standard practice.** Show each σ(H) fit (P-4).

**Strongest reading.** Low-temperature Hc2 near 20 mT; values above about 0.9 K are weakly constrained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3c
- **Would settle it:** σ(H) fits at each temperature.
- **Summary:** Near 1.0–1.1 K the two-parameter fit rests on one or two points clearly above zero.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
