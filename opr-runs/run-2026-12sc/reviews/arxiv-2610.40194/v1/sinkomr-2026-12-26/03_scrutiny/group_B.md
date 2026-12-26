# Group B: Photon-number spectra

### B-01: Comb spaced by one photon

**Check.** Figs. 5 and 8 show regularly spaced peaks; in the µ = 1.06 panel they sit near 0, 3.1, 6.1 and 9.2 eV. The eV value of the spacing is how the axis is defined; that the peaks are photon numbers follows from their regularity and from the peak weights (B-02), and the technique is established [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Regular comb visible from 1 to about 130 photons.

### B-02: Poisson residuals below 0.002

**Claim (verbatim).** "In all cases, the extracted photon-number probabilities follow the expected Poissonian statistics of an attenuated coherent optical source, with residuals from the Poisson fit remaining < 0.002 in absolute probability over the full range" (p. 8)

**Internal evidence.** All residual points visible in the six panels of Fig. 5 lie inside ±0.002; the largest are about −0.0019. The axes end at ±0.002, so a point outside would be clipped; none is evident at an edge. The absolute bound is loose at high µ: 0.0015 is about 4 % of the peak probability 0.04. Poisson variance equals mean also holds by eye: at µ = 101.8 the expected FWHM is 2.355 × √101.8 × 3.06 eV = 73 eV, and the envelope in Fig. 5 is about that wide.

**Literature.** Poisson statistics of attenuated coherent light are established.

**Alternatives.** Not needed for the narrow statement.

**Standard practice.** A χ² on the photon-number probabilities would be a sharper test (P-14); optional.

**Strongest reading.** As written, for the datasets shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted residuals of the six shown datasets lie within the bound.

### B-03: Resolved Poissonian peaks to about 400 eV

**Claim (verbatim).** "The reconstructed spectra show resolved photon-number peaks consistent with the Poissonian statistics expected from an attenuated coherent source, reaching equivalent energies above 400 eV with a mean photon number exceeding 100 per pulse." (Abstract)

**Internal evidence.** Fig. 5 reaches µ = 101.80 (101.96 in Fig. 7). Its last panel shows peaks across 250-375 eV, and residual points run to n ≈ 131, that is 401 eV. The body says "approximately 400 eV" and "more than 130" photons (p. 8). "Above 400 eV" holds only marginally, in the far tail where counts per peak are few.

**Literature.** Jaeckel et al. reported photon-number resolution to about 400 eV with a similar setup [C-001]; Roy et al.'s abstract reports combs to at least 1500 eV [C-003]. The result is consistent with both.

**Alternatives.** Pickup or ripple would not give a Poisson envelope that moves with pulse width.

**Standard practice.** Sufficient.

**Strongest reading.** As written, reading "above 400 eV" as the upper tail of the µ ≈ 102 distribution.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Comb and Poisson envelope are visible to about 400 eV at µ near 102.

### B-04: Upper bound is set by the optical setup

**Check.** The array is designed for keV X-rays (p. 3), and Roy et al.'s abstract reports optical-pulse combs to 1500 eV on comparable devices [C-003], so 400 eV is not a detector limit in any expected sense. The specific setup limit is not identified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Detector design range is far above 400 eV.

### B-05: Crosstalk and background would show as off-spacing peaks

**Claim (verbatim).** "Both cross-talk between channels and background events would appear as excess counts or off-spacing peaks inconsistent with Poisson statistics, neither of which is observed." (p. 8)

**Internal evidence.** No excess is visible in Fig. 5.

**Literature.** See B-06, B-07.

**Alternatives.** Thermal crosstalk from a neighbour lit by the same pulse is coincident with the trigger and proportional to the neighbour's photon number. At a ratio of 10⁻⁴ and about 1 keV or less it adds under 0.1 eV: it would shift or broaden peaks slightly, not make a second comb. So absence of off-spacing peaks does not test it. Background at the estimated rate is negligible whatever the spectrum shows.

**Standard practice.** Measure the response of an unlit or off-target pixel, or a dark triggered record (P-5, P-17).

**Strongest reading.** No artefact large enough to make separate peaks is present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, p. 8
- **Would settle it:** Spectra of an unilluminated biased pixel, triggered by the same pulses.
- **Summary:** Excludes large artefacts, not coincident crosstalk that only shifts or broadens peaks.

### B-06: First-neighbour crosstalk below 10⁻⁴

**Claim (verbatim).** "prior measurements on arrays from the same fabrication process, which showed a first-neighbour thermal crosstalk below 10−4 for a 6 keV pulse [20,21]" (p. 8)

**Internal evidence.** None beyond the citation.

**Literature.** Vaccaro et al. (read as arXiv:2111.12445v1) [C-004] report a nearest-neighbour ratio "at a level of 10−4", with highest values 4 × 10⁻⁴ (kilo-pixel array) and 1 × 10⁻⁴ for the 8×8 array in the abstract; the body gives 1.4 × 10⁻⁴ (8×8 setup) and 1.6 × 10⁻⁴ to 4.3 × 10⁻⁴ (kilo-pixel). Its conclusion says the ratios are below 10⁻⁴ along the direction with copper on the muntin. D'Andrea et al. (arXiv:2102.08103v1) [C-005] defers the crosstalk measurement to another paper and gives no value.

**Alternatives.** The journal version of [21] may differ from the preprint.

**Standard practice.** Quote the worst-case value.

**Strongest reading.** First-neighbour crosstalk on arrays of this family is of order 10⁻⁴, up to about 4 × 10⁻⁴.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** The published text of [21], or a crosstalk measurement on this array.
- **Summary:** The cited preprint reports maxima of 1.4 to 4.3 × 10⁻⁴, not below 10⁻⁴.

### B-07: Background upper limit

**Claim (verbatim).** "scaling the rate measured on an array with smaller absorbers [22] to our absorber area gives an upper limit of ≲5 ×10−7 counts s−1 over 0–400 eV" (p. 8)

**Internal evidence.** 1/(5 × 10⁻⁷ s⁻¹) = 2 × 10⁶ s = 23 days, as stated.

**Literature.** The abstract of [22] gives 2.2(2) × 10⁻⁴ cm⁻² s⁻¹ keV⁻¹ [C-006]. With a 312 µm absorber (9.7 × 10⁻⁴ cm²) and 0.4 keV this is 9 × 10⁻⁸ s⁻¹, inside the quoted limit. The full text was not reached, so the energy band of the measurement is unknown to this review.

**Alternatives.** Below a few hundred eV, backgrounds (stray infrared or optical light, substrate events) need not follow a keV-band rate.

**Standard practice.** Measure dark records on this array (P-5).

**Strongest reading.** If the keV-band rate applies below 400 eV, background is negligible; the arithmetic is consistent.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** The energy band in [22], or a dark-count spectrum from this array.
- **Summary:** Whether the cited rate applies at 0-400 eV could not be checked.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
