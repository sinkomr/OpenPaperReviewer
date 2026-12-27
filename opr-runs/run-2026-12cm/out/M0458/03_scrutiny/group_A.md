# Phase 3: Group A, Samples and preparation

### A-01: Grafting densities

**Check.** No TGA trace, mass loss, graft molar mass or uncertainty appears (P-1, P-2). For 10 nm radius, 0.018 nm^-2 is about 23 chains per particle.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Show the TGA data and graft molar mass.
- **Summary:** No TGA curves, graft molar mass or uncertainty are given.

### A-02: Dispersion by EDS

**Claim (verbatim).** "Homogeneous dispersion of nanoparticles within the PDMS matrix was confirmed through energy-dispersive X-ray spectroscopy mapping performed using a field-emission scanning electron microscope (JSM-7100F, JEOL, Japan) and reported in our previous study [40]." (Sample preparation, p. 2)

**Internal evidence.** No image is shown. The dispersion assumption enters Eq. 8 (p. 5), while Fig. 5d and the abstract invoke clustering at high loading.

**Literature.** [40] could not be read (publisher returned an error; no other open copy) [C-004].

**Alternatives.** Aggregation on a scale below EDS resolution, which would change the separation hn of Eq. 8.

**Standard practice.** A careful study shows TEM or a fitted particle structure factor at the loadings used (P-4, P-12).

**Strongest reading.** The authors report that dispersion was checked by EDS mapping in earlier work.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-004
- **Would settle it:** Show TEM or SAXS particle-scattering evidence for the samples of this study.
- **Summary:** The cited maps could not be opened in this run and none are shown here.

### A-03: Volume fractions

**Claim (verbatim).** "Weight fractions were converted to volume fractions using the mass densities of the cured PDMS (≈ 1.03 g/cm3), amorphous silica (≈ 2.41 g/cm3), and titania (≈ 4.26 g/cm3)." (Sample preparation, p. 2)

**Internal evidence.** φ = (w/ρs)/[w/ρs + (1-w)/ρP]. With ρP = 1.03, SiO2 2.41: 15 wt% gives 7.01% and 10 wt% 4.53%; plotted 6.54 and 4.22%. TiO2 4.26: 4.09 and 2.62%; plotted 4.17 and 2.66%. ρP = 1.05 with ρSiO2 = 2.65 reproduces 6.54, 4.22, 4.17 and 2.66%.

**Literature.** Not needed: arithmetic from stated values.

**Alternatives.** A rounding difference cannot produce a 7% relative shift for silica while titania shifts the other way.

**Standard practice.** Conversion constants should match those used (P-8).

**Strongest reading.** The plotted φn are consistent with slightly different densities (about 1.05 and 2.65 g/cm^3) than stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sample preparation, p. 2
- **Would settle it:** State the densities actually used and tabulate wt% and vol%.
- **Summary:** The stated densities give SiO2 15 wt% = 7.0 vol%, not the plotted 6.54%.

## Group A summary

- Verdicts: 0 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
