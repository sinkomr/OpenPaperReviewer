# Group B: Noise model, zero beam and methods

### B-01: For mean multiplicity 1.51 and clusters of 1–3 counts,

**Claim (verbatim).** "This is consistent with charge sharing in the 450 µm Si sensor: for clusters of M counts per electron the variance of a sum of counts exceeds its mean by the factor ⟨M 2 ⟩/⟨M ⟩" (Methods, p. 7)

**Internal evidence.** Recomputed: with sizes 1 and 2 only, p₂ = 0.51, ⟨M²⟩ = 2.53, ratio 1.68; with sizes 1 and 3 only, p₃ = 0.255, ⟨M²⟩ = 3.04, ratio 2.01. Measured α is 1.7–2.0 per band (Table 3, except the (100) filtered annealed case) and odd orders 5 and 7 agree (Table S8). Filtered counts per electron in Table 1 are consistent with 1.51.

**Literature.** The multiplicity 1.51 is from an application note that was not opened [C-006]; the argument's arithmetic stands with it as input.

**Alternatives.** ZB fluctuation also raises α near the beam; the paper says so for the filtered (100) band.

**Standard practice.** A direct measurement would use the flat-field cluster distribution; the deposited charge-sharing correlation (Note S1.3) is partial support.

**Strongest reading.** Charge sharing accounts for α of about 1.7–2.0 given the stated multiplicity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 3, Table S8
- **Summary:** For mean multiplicity 1.51 and clusters of 1–3 counts, ⟨M²⟩/⟨M⟩ is 1.68–2.01, matching the measured band α.

### B-02: False-alarm arithmetic

**Check.** Recomputed: z computed with α = 1 is inflated by √1.85, so the false-alarm rate is exp(−12.25/3.70) = 0.036; with α applied it is exp(−6.125) = 0.0022.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods, p. 7–8
- **Summary:** exp(−3.5²/(2×1.85)) = 3.6% and exp(−3.5²/2) = 0.22%.

### B-03: Uniform vector map

**Check.** Fig. 2D shows an even ring with few detections inside it, against static spikes in Fig. 2C. No azimuthal histogram is given, and subtracting the dataset-mean anisotropy removes any common two-fold direction by construction (the paper says it removes common texture).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C, 2D
- **Summary:** Fig. 2D shows a uniform ring; uniformity of the two-fold mean is partly imposed by the subtraction.

### B-04: Zero-beam false detections

**Check.** Fig. 2C shows bright localized spots inside the dotted circle. The 'almost half' cannot be read from a logarithmic map, and no number is tabulated; the qualitative statement is plainly visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C
- **Summary:** Fig. 2C shows strong spots inside the (100) radius along fixed directions; the fraction itself is not tabulated.

### B-05: A two-fold anisotropy recurring along one direction in

**Claim (verbatim).** "since it appears in different areas, it is instrumental (the anisotropic elastic tail of the ZB, no longer diluted by the isotropic inelastic background), not a texture of the film" (Results, p. 12)

**Internal evidence.** Fig. 2B shows the static anisotropy of one annealed F and U pair; the common direction in all four scans is asserted, not plotted. A common direction in separate areas of two films is not expected from film texture.

**Literature.** No outside source is needed.

**Alternatives.** A large-scale film texture from spin coating could give a common direction, but would appear in unfiltered data at a diluted level too and differ between grids mounted at different rotations; the mounting is not stated.

**Standard practice.** A rotated specimen would separate the two; optional.

**Strongest reading.** Instrumental origin is the ordinary reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B; Results p. 12
- **Summary:** A two-fold anisotropy recurring along one direction in areas of two films is very likely instrumental.

### B-06: Novelty of the GLRT use

**Check.** Asserted, hedged with 'to our knowledge'. The paper itself links equation (5) to harmonic orientation matching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-003
- **Summary:** No explicit GLRT use was found; template cross-correlation, its close relative, is established and the paper says so in part.

### B-07: The cited main text describes taking the maximum over

**Claim (verbatim).** "(i) vDF sectors, as in Wu et al. (2022): the band intensity in six Friedel-folded 30° sectors, as a fraction v of the band total, pooled over neighbors" (Reference methods, pp. 10–11)

**Internal evidence.** The paper goes on: 'As published, v is converted into a spatial z score by the median and the median absolute deviation (MAD) over the scan'. Every 'vDF, MAD' number rests on this.

**Literature.** The published main text of Wu et al. [C-003] describes virtual dark-field images from sector apertures and, at each pixel, the maximum intensity along the sequence; it contains no median or MAD normalization. It adds that for face-on or overlapping crystallites this algorithm fails, and uses rotation-invariant template matching by cross-correlation of polar patterns instead. The supplement was not reachable (publisher host blocked; Europe PMC returned HTTP 500 twice).

**Alternatives.** The normalization may be in the supplement or in the authors' unpublished code.

**Standard practice.** P-13: a comparator labelled 'as published' should be traceable to the publication, and the published method for this orientation case should be among the comparators.

**Strongest reading.** Sector dark field with a spatial MAD score was compared; that it is the published procedure is not shown here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Reference methods; C-003
- **Would settle it:** The location in Wu et al. (2022) that defines the MAD score, and a run of its template matching on the same data.
- **Summary:** The cited main text describes taking the maximum over sector images, with no median/MAD score; its supplement could not be opened.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
