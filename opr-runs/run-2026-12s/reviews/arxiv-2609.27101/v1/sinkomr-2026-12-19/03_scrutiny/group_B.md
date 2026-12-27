# Group B: Independent FMR characterisation of the Co film

### B-01: Single resonance, homogeneous response

**Check.** Fig. 2a (p. 5) shows one absorption dip at 3.52 GHz, minimum at 218 ± 6 Oe; the trace is noisy (point-to-point scatter is a visible fraction of the dip depth) and it is a single spectrum at one frequency. A single dip is observed. The inference of "a homogeneous magnetic response with negligible evidence of secondary resonance modes" goes further: with a full width at half depth of about 120 ± 15 Oe (read from Fig. 2a, half-depth points near 160 and 280 Oe), a weak secondary mode within about 100 Oe of the main one would not be resolved, and no angle or frequency series is shown (P-3, P-23).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** FMR spectra at several frequencies and field angles with the fitted linewidths tabulated.
- **Summary:** One noisy dip at one frequency is shown; "homogeneous magnetic response" with "negligible evidence of secondary resonance modes" is not tested at that resolution.

### B-02: Kittel fit, γ and 4πMeff

**Claim (verbatim).** "the gyromagnetic ratio was fixed at γ = 2.8 GHz/kOe, yielding an effective magnetization of 4πM eff = 6900 G [27-30]" (p. 5)

**Internal evidence.** I recomputed f = γ sqrt(H (H + 4πMeff)) with γ = 2.8 GHz/kOe, 4πMeff = 6.9 kOe at the five fields of Fig. 2b (read to ±0.05 GHz on the y-axis, points at 3.5, 5, 6, 7, 8 for 220, 450, 630, 820, 1040 Oe): 3.504, 5.092, 6.099, 7.045, 8.046 GHz. They agree with the plotted points to within about 0.12 GHz (the markers at 5 and 6 GHz sit 0.10-0.12 GHz below the curve, up to about 24 Oe in field), so the curve describes the paper's own data; the plotted curve itself reproduces the formula to 0.01 GHz. The y-axis is labelled "FMR Signal (a. u.)" though the quantity is a frequency, and there are no uncertainties. Whether γ and 4πMeff were fitted or imported is unclear: γ is "fixed", yet 4πMeff is "yielded" and also cited to [27-30].

**Literature.** The sources cited for the value do not give it for this film. [28] (C-004, read in full) measures Ni80Fe20/normal-metal bilayers (permalloy), and contains no cobalt measurement; [29] = [23] (C-005, read in full) concerns IrMn3/Pt and IrMn3/Py bilayers; [27] (C-006) is, by its record, a 1967 paper on Pt-Co permanent magnets, and [30] (C-007) a review of spin Hall effects; the last two were not opened. The value 6900 G is below half of the saturation induction 4πMs of cobalt of order 17 kG that I recall (not verified in this run), which would call for a perpendicular anisotropy field of order 10 kOe in a 60 nm film; the paper does not comment. With 4πMeff = 17.6 kG and g = 2 the same 3.52 GHz resonance would sit near 89 Oe, not 218 Oe (calculated with the same equation). The measured resonance field (Fig. 2a, 218 ± 6 Oe) is the paper's own result and sets the 3.52 GHz point regardless.

**Alternatives.** The fit could have 4πMeff as a free parameter, which would make the citation decorative; a large perpendicular anisotropy is possible but undocumented.

**Standard practice.** Fit γ or g and 4πMeff with uncertainties from the data, give the data's own uncertainties, and compare with magnetometry (P-3, P-4, P-29).

**Strongest reading.** The Kittel curve with these two numbers passes through five measured resonance points between 3.5 and 8 GHz; the numbers' provenance and uncertainty are not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, p. 5; C-004; C-005
- **Would settle it:** fit results with uncertainties and the film's magnetometry (4πMs, anisotropy).
- **Summary:** The curve reproduces the five plotted points, but the parameter values have no uncertainties and cite sources that do not measure Co.

### B-03: Uniform mode confirmed

**Check.** The fit of five points between 3.5 and 8 GHz with two parameters either fixed or imported (B-02) is consistent with a Kittel mode, but a five-point frequency-field curve does not by itself identify the mode as the uniform precession; that assignment is conventional for a single dip with Kittel behaviour in a thin film, and no alternative was tested (angular dependence would be the usual check). The claim is the conventional reading and nothing downstream depends on its being more than that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** angular dependence of the resonance field and linewidth.
- **Summary:** Consistent with a Kittel mode, but "confirms that the measured resonance corresponds to the uniform precessional mode" is stronger than five points allow.

### B-04: Narrow linewidth and film quality

**Check.** No linewidth is quoted. Fig. 2a gives a full width at half depth of about 120 ± 15 Oe at 3.52 GHz (half-depth points at about 160 and 280 Oe on the axis with ticks every 180 Oe). No benchmark linewidth for sputtered Co, no structural data and no damping value is given; the paper says damping analysis is beyond its scope (p. 5). The same figure's width is relevant in D-03. "Narrow" has no reference, so the statement cannot be tested; it would be testable against FMR linewidths of comparable Co films at the same frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the linewidth value with a benchmark for similar Co films, plus XRD or magnetometry.
- **Summary:** "Narrow" and "good quality" are asserted with no number or comparison; Fig. 2a's width is about 120 Oe.

### B-05: Kittel dispersion as the reference for the SAW harmonics

**Check.** At 3.52 GHz the reference rests on data (the 3.5 GHz point of Fig. 2b and Fig. 2a). For the 7th and 9th harmonics (about 2.25 and 2.88 GHz, Fig. 1b) the fields 92 and 150 Oe come from the curve below the lowest measured frequency, 3.5 GHz, so those two values are extrapolations; no magnetometry shows the film saturated at 92-150 Oe in the SAW geometry (in-plane, angle θ unspecified). The curve is nevertheless drawn in Fig. 2b down to zero field, where it passes 2.25 GHz at 92 Oe and 2.89 GHz at 150 Oe, and the paper says (p. 8) that Fig. 2b "predicts distinct resonance conditions" for these harmonics. Within these limits the paper states its reference correctly for the 11th harmonic and not for the others.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** FMR at 2-3 GHz and an in-plane hysteresis loop.
- **Summary:** Kittel field is measured at 3.5 GHz but extrapolated below it to the 7th and 9th harmonics.

## Group B summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
