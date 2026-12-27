# Group A: Samples, excitation and technique

### A-01: Crystal growth

**Check.** The recipe (CVT, 1100 °C, 270 h gradient hold) is a standard route for this compound, described with masses and temperatures, and a photograph of a mm-size crystal is shown (Fig. S1). The sentence says single crystals of 1–3 mm were obtained; no diffraction, composition or orientation data are shown, although the main text (p. 11) says details of "sample preparation and characterization" are in the SI. That is a note (P-6, P-19), not a reason to doubt a routine growth result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard growth recipe given; crystal quality is asserted by a photograph only.

### A-02: Fluence and carrier density

**Claim (verbatim).** "The excitation fluence used in transient XUV experiments was ~9 mJ/cm2, resulting in an excited carrier density of ~4.1 × 1021 cm-3." (p. 4)

**Internal evidence.** Asserted; the conversion is not shown, and the pump angle, reflectivity, absorbed fraction and spot size are not given (SI Note 2). Recomputed: photon energy 3.1 eV × 1.602 × 10^-19 J/eV = 4.97 × 10^-19 J; photon fluence 9 × 10^-3 J/cm² ÷ 4.97 × 10^-19 J = 1.8 × 10^16 cm^-2. Dividing by the quoted density gives 1.8 × 10^16 ÷ 4.1 × 10^21 = 4.4 × 10^-6 cm = 44 nm: the number is reached if essentially all photons are absorbed within about 44 nm, i.e. an absorption coefficient near 2 × 10^5 cm^-1 (assumption; not stated in the paper). This is plausible for 400 nm in a 1.2–1.6 eV gap semiconductor but depends on reflection losses and on whether the fluence is incident or absorbed. In units of the paper's own cell, 4.1 × 10^21 cm^-3 × (6.67 × 10^-8 cm)^3 = 4.1 × 10^21 × 2.97 × 10^-22 cm^3 = 1.2 electron–hole pairs per 16-atom Re6Se8Cl2 cell (at most 1.2 for a non-cubic cell). Because the BSE model "does not account for carrier density" (SI p. 19), this density matters to every later interpretation.

**Literature.** Reference [17] saturates polaron formation at exciton densities of 0.45–1.8 × 10^18 cm^-3 [C-001]; the density here is roughly 2,000–9,000 times larger (4.1 × 10^21 ÷ 1.8 × 10^18 = 2.3 × 10^3; ÷ 0.45 × 10^18 = 9.1 × 10^3).

**Alternatives.** Not applicable to the number itself; the issue is uncertainty and regime.

**Standard practice.** An uncertainty on fluence (spot size, pulse energy, pump angle) and an explicit absorption calculation (P-3, P-4, P-5). The paper gives none.

**Strongest reading.** The fluence is 9 mJ/cm² (uncertainty not given) and the corresponding density is of order 10^21 cm^-3, about one pair per unit cell, under stated absorption assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, SI Note 2 (p. 16)
- **Would settle it:** the absorption coefficient and reflectivity at 400 nm and 80°/pump incidence used, spot size and an uncertainty.
- **Summary:** Order of magnitude is consistent with the fluence, but no calculation or uncertainty is given.

### A-03: Both edges measured together

**Check.** Figs. 2a and 3a show both edges from the 40–60 eV continuum; the delay windows differ (to ≈1.85 ps and ≈2.7 ps), which could mean separate scans, but "simultaneously" in the sense of one broadband probe is credible and the SI describes a 40–60 eV probe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One 40–60 eV XUV continuum covers both edges; Figs. 2a and 3a show them.

### A-04: Technique can separate electrons and holes

**Check.** Established in the field: state filling of valence states by holes increases core-to-valence absorption, and electrons in the conduction band block transitions; both full-text sources opened here use this picture ([39] for Te, [34] for Si) [C-002, C-004]. The review of [27] itself was not opened (metadata only, C-011). The claim is generic ("can separate"), not a statement that every contribution was separated in this paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established technique; the specific separation in Re6Se8Cl2 is judged under later claims.

### A-05: Sign convention and reflectivity versus absorption

**Claim (verbatim).** "a positive signal (Fig. 2a, yellow) represents a transient decrease in XUV reflectivity, which corresponds to an increase in XUV absorption" (p. 5)

**Internal evidence.** ΔOD = −log10(I_on/I_off) is a reflectivity-based quantity at 80° incidence. Near an absorption edge, reflectivity depends on both the real and imaginary parts of the refractive index, so a positive ΔOD is not strictly equivalent to an absorption increase and lineshapes can be dispersive. The paper compares ΔOD with BSE "differential absorption" (SI p. 19) and with a static BSE "reflectivity" (Fig. S3) without saying how or whether one is converted to the other, or how the theory curves in Figs. 2b/3b are scaled and offset ("Normalized Intensity (a.u.)").

**Literature.** [27] (not opened) is cited for the technique generally. The two opened XUV sources interpret their spectra as absorption changes ([39], [34]) [C-002, C-004]; the sign convention is common practice.

**Alternatives.** Dispersive (n-driven) contributions to ΔR/R at 80° would shift apparent peak positions and could mimic or hide the "blueshift" discussed in C-01 and C-05.

**Standard practice.** State the conversion between reflectivity and absorption, or compute reflectivity from the BSE dielectric function (P-8, P-24).

**Strongest reading.** Positive ΔOD marks reduced reflectivity, which at these edges is usually dominated by increased absorption; the exact lineshape relation is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, SI p. 18–19
- **Would settle it:** BSE reflectivity (not absorption) at 80° incidence compared with the measured ΔR/R, or a Kramers–Kronig check.
- **Summary:** Standard assumption, not demonstrated for lineshapes.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
