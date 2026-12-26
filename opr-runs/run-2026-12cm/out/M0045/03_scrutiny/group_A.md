# Phase 3: Group A, Films and measurement geometry

### A-01: Workflow

**Check.** Table 1, Sec. 2.3 and the Fig. 5 and S8c coordinates show XANES taken on pre-treated twins at selected positions. Electron microscopy was performed afterwards at temperatures chosen from the results (Sec. 3.6); read "triggered" in that sense.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3–2.4, Figs. 5, S8
- **Summary:** XANES followed selected coordinates on pre-treated twins; microscopy was chosen after analysis.

### A-02: Temperature calibration

**Check.** The preprint version of ref. [19] lists the salts used (up to KCl, 801 °C) [C-003]. No temperature uncertainty is stated, and maps extend to 850 °C, beyond the calibrated 817 °C. A caveat for Topic 2, not a failure of this statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; paper: Sec. 2.1
- **Summary:** The method is documented in the cited work; no uncertainty is given.

### A-03: Layer stoichiometry

**Claim (verbatim).** "Each Sc layer was 225 nm thick, resulting in an overall Mn to Sc atomic ratio of 2 to 1, rather than 1 to 1, to limit X-ray attenuation by the top Sc layer. Each Cr layer was 255 nm thick, resulting in an overall 1 to 1 atomic ratio of Ni to Cr." (Sec. 2.1, p. 5)

**Internal evidence.** Areal amounts with bulk densities (recalled textbook values: Cr 7.19, Sc 2.99, Cu 8.96, Ni 8.91, V 6.11, Mn 7.47 g/cm³) and 400 nm of A40B60. Ni: 0.6 × 400 nm / (6.82 cm³/mol) = 3.5 µmol/cm². Cr in two layers: 510 nm × 7.19 / 52.0 = 7.05 µmol/cm². Ni:Cr = 0.50. Mn: 3.1 µmol/cm²; Sc in two layers: 450 nm × 2.99 / 44.96 = 3.0 µmol/cm². Mn:Sc = 1.04. Each stated ratio is what one solvent layer alone would give. Film densities a few percent below bulk would not close a factor of two.

**Literature.** No citation is involved.

**Alternatives.** The stated thicknesses could be totals of both layers; the text says "Each", and Fig. 6a, d show two layers of roughly the stated thickness.

**Standard practice.** P-4: the numbers can be recomputed and do not agree.

**Strongest reading.** The films are solvent-rich by about a factor of two relative to the stated design.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1 thicknesses and compositions
- **Would settle it:** A statement of measured areal compositions (EDS, XRR or RBS), or corrected thicknesses.
- **Summary:** With two solvent layers the thicknesses give Mn:Sc ≈ 1:1 and Ni:Cr ≈ 1:2, not 2:1 and 1:1.

### A-04: Probe depth

**Claim (verbatim).** "This grazing-incidence geometry enhances surface sensitivity, enabling nanoscale structural and morphological features within the thin films to be detected." (Sec. 2.2, p. 7)

**Internal evidence.** Features are detected: Fig. S5b shows the Cu-Ni (200) reflection through 255 nm of Cr. The paper gives no depth. Estimate (reviewer's calculation): Cr critical angle sqrt(2δ) = 0.177°; with µ/ρ ≈ 32 cm²/g at 17 keV, interpolated from the NIST values 45.7 (15 keV) and 20.4 (20 keV) [C-006], the 1/e intensity depth is λ/(4π Im sqrt(α² − αc² + 2iβ)) ≈ 70 nm at 0.20°, 50 nm at 0.19°, 130 nm at 0.25°. The top Cr layer is 255 nm.

**Literature.** Uses tabulated attenuation [C-006] (unverified: seen only as a search excerpt; the NIST host was refused in Phase 7).

**Alternatives.** Surface roughness, porosity after reaction or a small alignment error would change the depth, in either direction.

**Standard practice.** P-18: not addressed.

**Strongest reading.** Features in the films are detected, but the Cr-system signals are weighted toward the oxidizing top surface and the upper Cr layer; the buried parent-alloy layer contributes weakly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: Sec. 2.2, Fig. S5b
- **Would settle it:** Data at two or three incidence angles, or a stated penetration-depth calculation for each stack.
- **Summary:** At 0.2° and 17 keV the Cr-terminated stack is sampled mostly in its top ~70 nm.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
