# Phase 3: Group A, Films, extraction and uncertainty

### A-01: Thickness and its uncertainty

**Claim (verbatim).** "Based on these results, we adopted δd = 20 µm for all films (Table 1), which is an order of magnitude larger than the micrometer resolution." (Sec. 2.1, p.4, Table 1)

**Internal evidence.** Spatial variation (up to 25 µm, rms 17 µm) is reported, so 20 µm is a fair description of that variation. It is not a test that the centre micrometer value is the dielectric thickness at the 3 mm aperture. Two checks from the paper's own numbers raise doubt. (i) 0.300 g of solid over 25 cm² at PMMA's handbook density of about 1.19 g/cm³ (recalled, not verified) gives a mean thickness of 0.300/(25 × 1.19) = 0.0101 cm = 101 µm; Table 1 gives 236, 205 and 124 µm. (ii) The optical path (n−1)d, fixed by the pulse delay and independent of the micrometer, is 0.53 × 236 = 125 µm, 0.34 × 205 = 70 µm and 0.28 × 124 = 35 µm: a factor 3.6 between films cast with the same solid mass. For a given material, (n−1)d scales with mass per area, whether or not the film is porous. So the amount of material in the beam differs strongly between films (non-uniform or different covered area), or material was lost.

**Literature.** The same research topic reports acetone drop-cast PMMA:Eu films of 0.22–0.24 mm independent of dopant level, for a different Eu complex and recipe [C-001].

**Alternatives.** Films covering different areas; thick rims or thin centres; a flat-anvil micrometer resting on high spots; bubbles. The paper excludes none.

**Standard practice.** n from transmission needs an independent, local thickness (P-15); weighing, profilometry or echo-spacing analysis would test it. None reported.

**Authors' reply considered.** The reading was taken at the probed centre with a 1 µm micrometer, and the pristine index matches bulk PMMA. That supports the pristine thickness, not those of the doped films.

**Strongest reading.** Thickness readings at five positions agreed with the centre value to about 20 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Table 1; C-001
- **Would settle it:** Weigh each free-standing film and measure its area, and map thickness across the beam spot; or extract d independently from the echo delay.
- **Summary:** The 20 µm covers variation between thickness readings, not whether the reading equals the thickness the beam crossed; the films' optical paths differ far more than their equal solid mass suggests.

### A-02: Single-pass extraction

**Claim (verbatim).** "multiple internal reflections were neglected owing to the relatively low refractive indices of polymers in the THz range [15, 37]" (Sec. 2.2, p.6)

**Internal evidence.** Round-trip echo delay 2nd/c is 2.4 ps (pristine) and 1.1 ps (10 wt%), the latter comparable with the pulse width in Fig. 3(a). The reflectance product r² = ((n−1)/(n+1))² is 0.045 and 0.016. The largest single-pass error in κ, about r² c/(2πνd), is 0.018 at 0.5 THz for the pristine film (κ = 0.037) and 0.012 for 10 wt% (κ ≈ 0.10), if the echo is not removed by windowing. The paper states that residues remain.

**Literature.** [15] was read only as an abstract [C-006] and [37] not opened.

**Alternatives.** Not applicable.

**Standard practice.** Either a full Fabry–Pérot transfer function or a stated window that excludes the echo (P-16) [C-010].

**Strongest reading.** n is insensitive to this; κ carries an unquantified ripple.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Sec. 3.1; C-010
- **Would settle it:** Re-extract with the multiple-reflection transfer function and report the change in κ.
- **Summary:** Adequate for n; for κ the neglected echo can matter at the percent-to-tens-of-percent level at 0.5 THz and is not in the error bars.

### A-03: Uncertainty propagation

**Claim (verbatim).** "the thickness uncertainty was propagated as δn = (n − 1) δd/d and δκ = κ δd/d, and from these to derived quantities." (Sec. 2.2, p.6)

**Internal evidence.** δn and δκ follow from n−1, κ ∝ 1/d. Both move together with d, so ln tan δ ≈ ln κ + ln n − ln ε1 changes by about (δd/d)(1 − (n−1)/n). For pristine 0.5 THz this is 8.5% × 0.65 = 5.5%, i.e. ±0.0026, against 0.047(8) in Table 2. For 10 wt% it is 16% × 0.77 = 12%, ±0.019, against 0.16(5). Table 2 therefore overstates tan δ errors by about 2.5–3 times.

**Literature.** GUM treatment of correlated inputs (recalled, not cited).

**Alternatives.** Not applicable.

**Standard practice.** Reference drift and repeatability set the floor for low-loss films (αd is only about 0.2 for the pristine film at 0.5 THz); no repeats are reported (P-2).

**Strongest reading.** The bands show the effect of thickness alone on n and κ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.2, Table 2
- **Would settle it:** Propagate d as a single correlated variable and add a repeatability term from remounted samples and references.
- **Summary:** δn and δκ are right to first order, but derived errors (tan δ) ignore correlation and no amplitude-noise or repeatability term is included.

### A-04: Signal-to-noise over the band

**Claim (verbatim).** "all films exhibited sufficient signal-to-noise ratios for reliable extraction of their optical coefficients." (Sec. 2.2, p.5)

**Internal evidence.** No reference spectrum or noise floor is shown; the transmittance is 0.2–0.8, so attenuation is modest and the claim is plausible. The turn-up of α near 5 THz in the 10 wt% film (64 cm−1) cannot be judged.

**Alternatives.** Falling dynamic range at high frequency.

**Standard practice.** A dynamic-range plot (P-17).

**Strongest reading.** Plausible but not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2
- **Would settle it:** Show reference and sample amplitude spectra with the noise floor.
- **Summary:** No amplitude spectra, noise floor or repeat traces are shown.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
