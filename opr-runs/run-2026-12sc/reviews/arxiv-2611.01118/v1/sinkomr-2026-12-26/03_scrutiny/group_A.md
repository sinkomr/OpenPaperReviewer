# Phase 3: Group A, Sample, geometry and assumptions

### A-01: Crystal and structure

**Check.** [7] (read as arXiv:2501.14584v3, C-011) reports P21/m and preferential Sm occupation of the La site between the bilayers. [29] reports a monoclinic superstructure distinct from the earlier one, which the paper does not mention; no conclusion depends on the exact monoclinic cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-011
- **Summary:** The preprint of [7] reports P21/m and Sm on the site between bilayers.

### A-02: Azimuthal alignment

**Check.** Recomputed: 1 − cos²(1.0°) = 3.0×10⁻⁴ < 10⁻³ (P-17). The 0.5° accuracy itself is as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** cos² 2φ at 0.5° differs from 1 by 3×10⁻⁴.

### A-03: Acceptance

**Check.** Recomputed: 1/(2 sin 77.5°) = 0.512, so ±10° maps to ±5.1°. |q| recomputed from 9.70 keV final and 9.81 keV incident energy at 155° is 9.65 Å⁻¹. Averaging over the acceptance leaves the ratio unchanged (Table S2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; SM 4
- **Summary:** δ/(2 sin 77.5°) = 0.51 δ reproduces ±5°.

### A-04: Twin cancellation

**Claim (verbatim).** "It therefore cancels for equal twin fractions, which is supported by x-ray diffraction on the crystal [30]." (p. 2)

**Internal evidence.** SM 1: 1017 of 1252 reflections index on a tetragonal cell, taken to show comparable twin populations. No refinement, twin fraction or monoclinic indexing is reported, and 235 reflections are not indexed. The diffraction spot (100 µm) covers most of the crystal, which helps.

**Literature.** No outside source is cited for the inference.

**Alternatives.** An unequal twin ratio would give the same average cell to within the reported detail. The cross term is even in θ and changes I(x) but not I(z), so the angular fit cannot reveal it.

**Standard practice.** A twin-fraction refinement (P-26).

**Strongest reading.** The crystal is not evidently a single monoclinic domain. In the pseudo-tetragonal axes the dz2–(x²−y²) mixing is also expected to be small when the tilt axis is a diagonal of the Ni–O bonds, so the effect on the ratio is probably small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM 1
- **Would settle it:** Twin fractions refined from the diffraction data.
- **Summary:** Tetragonal indexing is compatible with twinning but does not measure twin fractions.

### A-05: Complete data set

**Claim (verbatim).** "The complete data set is provided in the Supplemental Material [30]." (p. 2)

**Internal evidence.** SM 1 and SM 4 state 36 energy-loss scans, 13 discarded. Fig. S2 shows the Ni region of the 23 retained spectra after subtraction of the La edge and background. The raw spectra and the 13 discarded ones are not shown, and no data file accompanies the preprint.

**Literature.** None needed.

**Alternatives.** "Data set" could mean the retained set; even so, only background-subtracted windows are given.

**Standard practice.** Raw spectra or a repository (P-1, P-10).

**Strongest reading.** All retained Ni-region spectra are provided after processing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM 1, SM 4, Fig. S2
- **Would settle it:** Deposit the 36 raw spectra with their angles.
- **Summary:** The supplement shows 23 processed spectra of 36; raw and discarded spectra are absent.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
