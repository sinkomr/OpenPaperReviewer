# Group A: Samples and measurement method

### A-01: Layer thicknesses by XRR

**Check.** The thicknesses 40 nm and 30 nm are stated as confirmed by XRR (App. A, p. 4). The XRR data are not shown, but nothing else in the paper conflicts: the model thicknesses dS = 6.3 ξc and dN = 4.8 ξc with ξc = 6.2 nm give 39 nm and 30 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** thicknesses are stated and consistent with the model inputs; the XRR data are not shown.

### A-02: Resistivities and ratio 50

**Check.** 230/4.6 = 50.0, so the ratio is right. The values are for "a single NbN layer" and aluminium at 20 K, with no R(T) data and no statement of whether they come from separate single-layer films or the bilayer. They are routine film properties and the ratio is only the first input to the model (DN/DS = 83 follows from 50/0.6 = 83, with NN/NS = 0.6 assumed).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** arithmetic checks; the film data behind the values are not shown.

### A-03: Geometric inductance Lg from two-coil and impedance comparison

**Claim (verbatim).** "The value Lg = 2.4 ± 0.1 nH for this sample was determined by comparing (i) the temperature dependence of Lk(T) obtained from mutual inductance measurements ... and (ii) the temperature-dependent impedance of the superconducting strip" (p. 2)

**Internal evidence.** Fig. 4 shows the normalised Lk(1 K)/Lk(T) of the strips on top of the two-coil curve with Lg the only fit parameter; the agreement is within the scatter, which is ±0.15 to 0.2 at T < 2 K, the region of the normalisation point (1 K). Lg is ±0.1 nH in the text and ±0.2 nH in Table I (p. 4). No fit uncertainty is derived. The two-coil method needs the film much thinner than λ and treats the film as continuous; here it is applied to an unpatterned film and the result is transferred to an etched 1.6 µm strip. Lg for Swide (ℓ = 3 mm) is 2.2 nH, almost equal to Smed (ℓ = 0.5 mm), so it is not set by the strip length, and its composition is not stated.

**Literature.** Method sources [29] to [31] were not opened (unverified judgement, P-26).

**Alternatives.** An Lg that differs from 2.4 nH would change the baseline Lk(0) = L(0) − Lg ≈ 0.6 nH by ±0.1 to ±0.2 nH, i.e. ±17 to ±33%; nothing else in the paper pins it independently.

**Standard practice.** An independent estimate (formula for the strip and leads, as in [18], where Lg ≈ 5 nH was computed from the strip geometry) or a geometry-resolved value would be normal. Both ±0.1 and ±0.2 appear (P-4, P-15).

**Strongest reading.** Lg ≈ 2.4 nH with an uncertainty of at least ±0.2 nH (the Table I value), fixed by agreement of two measurements of Lk(T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 (±0.1 nH) vs Table I (±0.2 nH), Fig. 4
- **Would settle it:** the fit uncertainty of Lg from Fig. 4 and an independent estimate of the wiring and strip inductance.
- **Summary:** Lg is fitted and its quoted uncertainty differs between text and table; it sets the denominator of the 50-fold ratio.

### A-04: Zim proportional to f and independent of excitation amplitude

**Claim (verbatim).** "We verified that, in the frequency and voltage range used, Zim is proportional to f and that it does not depend on the amplitude of the excitation signal." (App. A, p. 5)

**Internal evidence.** Asserted, with no data. The excitation is 20 to 100 mV through 2 kΩ, i.e. 10 to 50 µA; Fig. 3 uses Iac = 30 µA at 0.3 MHz. The full width at half maximum of the peak in Fig. 3a is ≈ 0.099 mA (half height 54 pH at ≈ 1.659 and ≈ 1.758 mA, read from the vector data of the figure in Phase 7; an earlier reading of 0.074 mA was wrong) against a peak-to-peak excitation of 60 µA (if Iac = 30 µA is the amplitude), a ratio of 0.6. Near the peak the measured inductance is then an average over a current excursion (±30 µA) that is a large fraction of the half-width (±50 µA), and a result independent of amplitude there would be surprising. The statement does not say at which bias or temperature it was tested; below the peak, where Lk is flat, independence is expected anyway. The real part of the impedance near the peak is not shown. The measured peak is, if anything, lowered and widened by the finite amplitude, so the 50-fold value is not inflated by this; the I(q) plateau shape and peak width are affected.

**Literature.** [C-004] defines Lk as the response to a small ac current at fixed dc bias and shows the full kinetic impedance has a resistive part near depairing.

**Alternatives.** Dissipation or vortex motion near the peak could contribute to Zim; nothing in the paper excludes it (Zre not shown).

**Standard practice.** Show Zim versus amplitude at the peak bias, and Zre(I) (P-9, P-23). The group's earlier work [C-002] monitored the real part.

**Strongest reading.** Zim ∝ f was probably checked; amplitude independence is asserted and untested in the regime that matters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A p. 5; Fig. 3a (peak width)
- **Would settle it:** Zim at the peak bias for ac amplitudes from 5 to 50 µA, with Zre(I).
- **Summary:** amplitude independence is asserted, not shown, and the excitation is a large fraction (0.6) of the peak width.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
