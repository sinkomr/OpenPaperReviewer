# Group C: SAW transmission of the bilayer and the reference (Fig. 3)

### C-01: Agreement of the transmission maximum with the Kittel curve

**Check.** Fig. 3a is a 3D surface; the blue Kittel curve lies along the ridge crest, but a 3D perspective view cannot show how closely, and no field offsets are quoted. The convincing quantitative check is Fig. 4 (D-02): the 11th-harmonic peak is at 220 ± 2 Oe and the Kittel field at 3.52 GHz is 221.9 Oe (recomputed from the paper's parameters, B-03). So a magnetic-field-dependent feature coincides with the film's resonance at one frequency. "Directly associated with resonant magnetization dynamics" holds in that sense. It does not say whether the dynamics are driven acoustically or electromagnetically (see E-01, E-02), and the feature's width is far narrower than the FMR line (see E-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4, Fig. 2b
- **Would settle it:** the peak position vs frequency over several harmonics or a swept SAW frequency, with uncertainties.
- **Summary:** The feature sits at the Kittel field for one frequency; Fig. 3a cannot show the agreement quantitatively.

### C-02: No field dependence for the bare substrate

**Check.** Fig. 3b shows a flat ridge (≈10.4 dB) with no dependence on field over 120–320 Oe, 3.4–3.7 GHz. The top is notably smooth next to the edges in Fig. 3a; the paper gives no noise level and does not say whether the reference is a different die, so that baselines are comparable only by normalization (P-9, P-10, P-17). The observation as stated is supported by the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3b shows no field dependence; noise level and device identity not stated.

### C-03: The effect needs the Co layer

**Check.** A field-dependent feature is present with Co (Figs. 3a, 4) and absent without it (Fig. 3b), so the substrate alone does not give it, and the Co layer is needed. This is the narrow statement; it does not say that the effect is acoustic (E-02). Because the reference may be a separate device, other differences (aperture, metallization, mass loading) are not controlled, but none of them would produce a field-dependent peak at the Kittel field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The field-dependent peak appears only with Co present.

### C-04: Differential map definition

**Claim (verbatim).** "the differential transmission map shown in Fig. 3(c) was obtained by subtracting the linear transmission coefficients measured for the reference substrate from those measured for the Co/LiNbO₃ bilayer."

**Internal evidence.** The difference of two linear coefficients is zero where the two agree and negative where the bilayer transmits less. The text then says the result is "represented in logarithmic units". A logarithm of zero or of a negative number does not exist, yet Figs. 3c and 4 have a flat 0 dB floor and no negative excursions. So the plotted quantity is not the one described (it may be clipped, offset or normalized), and any absorption (negative difference) at resonance would be invisible. A check of magnitude: reading Fig. 3a at the peak as 12 ± 1 dB and Fig. 3b as 10.4 dB, the power difference 10^1.2 − 10^1.04 = 5.6 (dB reading 7.5 dB), vs the 3.8 dB of Fig. 4; agreement needs a bilayer peak near 11.2 dB (the low end of the reading range). The baselines of bilayer and reference are equal to within about 0.1 dB (10.5 vs 10.4), which two separate devices would not normally give without normalization, which is not described (P-2, P-16, P-18).

**Literature.** None needed.

**Alternatives.** The plotted quantity is a thresholded or offset version; the arithmetic is as stated but on amplitudes.

**Standard practice.** Show the raw S21 of each device vs field and state the normalization (P-17).

**Strongest reading.** A positive field-dependent feature exists near the Kittel field; its size in dB is not reproducible from the stated definition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6–7, Fig. 3a–c, Fig. 4
- **Would settle it:** raw S21 vs field for both devices and the exact formula for the plotted ΔS21.
- **Summary:** The 0 dB floor and positive-only values contradict a log of a linear difference.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
