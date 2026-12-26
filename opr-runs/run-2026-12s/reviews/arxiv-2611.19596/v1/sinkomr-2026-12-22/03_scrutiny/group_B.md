# Phase 3: Group B: Optical measurement and processing

### B-01: particle size below 1 um

**Check.** Sec. 4.2 gives 0.5, 0.7, 0.6, 0.8 and 0.5 um. The stated dispersion masses also give 1.0 vol% for each pigment with handbook densities (recollection).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.2
- **Summary:** Listed diameters are 0.5 to 0.8 um.

### B-02: VIS probe sees only the coating

**Claim (verbatim).** "Employing a 15° incidence angle ensures that only reflection from the coating is detected by capturing diffuse reflection returning in the incident direction." (Sec. 4.4 (iii))

**Internal evidence.** The 15 degree tilt sends the specular beam from the Al film away from the coaxial probe. It does not stop light that is scattered in the coating, reflected by the Al and scattered again from reaching the probe. The 5th percentile of VIS "absorptivity" is about -0.09 +- 0.02 (Fig. 2b), that is, apparent reflectance above the BaSO4 standard.

**Literature.** None cited.

**Alternatives.** Negative values could come from specular or glossy films returning more light into the probe than a diffuse standard, or from height differences relative to the standard. Nothing in the paper excludes either (P-5).

**Standard practice.** A hemispherical measurement with an integrating sphere is the standard way to obtain absorptance, as used for example in [C-007].

**Strongest reading.** The 15 degree tilt removes the direct mirror reflection.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.4; Fig. 2b
- **Would settle it:** A measurement of bare Al and of thin and thick films, compared with an integrating sphere.
- **Summary:** The geometry rejects direct specular return, not light scattered back after reflecting off the Al film; the data go unphysical.

### B-03: DMAc peak assignment

**Claim (verbatim).** "Black open circles indicate DMAc peaks, whereas the purple asterisk at 5.75 μm (≈1740 cm⁻¹) indicates a background peak." (Fig. 2b caption)

**Internal evidence.** Fig. 2b marks nine bands from 3.4 to 10.7 um as DMAc. No neat DMAc, neat PVDF or bare-substrate spectrum is shown. The mean spectrum has no comparable band near 6.1 um (about 1640 cm-1).

**Literature.** DMAc is a tertiary amide whose carbonyl stretch near 1630 to 1660 cm-1 is normally its strongest band, and some marked wavelengths lie close to known PVDF bands (near 7.1 and 8.5 um). Both statements are from recollection: the reference pages could not be opened [C-012, C-013]. One opened study tracks residual DMAc in PVDF films by a peak at 1011 cm-1 [C-011], close to the mark near 9.8 um, so that one may well be solvent.

**Alternatives.** PVDF, the matrix of every coating, and the adhesive named for the 5.75 um band could produce the marked features.

**Standard practice.** Assignments need reference spectra of each component (P-22).

**Strongest reading.** Some bands may come from residual DMAc; the figure does not show which.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Sec. 4.2
- **Would settle it:** FTIR spectra of neat DMAc, a solvent-free PVDF film and the bare substrate, or a coating vacuum-dried to remove DMAc.
- **Summary:** No DMAc reference is shown, and the marked bands are not shown to be solvent rather than polymer.

### B-04: 5.75 um background from tape

**Claim (verbatim).** "it is likely associated with acrylic-based species leached from the adhesive tape used in substrate assembly" (Fig. 2b caption)

**Internal evidence.** The caption itself says the origin "cannot be conclusively assigned". The only support is that the band appears in all spectra.

**Literature.** None.

**Alternatives.** An ester or acid carbonyl from another labware source would look the same.

**Standard practice.** A blank well with tape and solvent only would test it.

**Strongest reading.** A common background band exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b caption
- **Would settle it:** FTIR of the tape adhesive and of DMAc exposed to it.
- **Summary:** Offered as likely, with no tape or blank measurement.

### B-05: baseline-corrected spectrum used as emissivity

**Claim (verbatim).** "the corrected spectrum was converted to absorptance and used for emissivity analysis" (Sec. 4.6)

**Internal evidence.** Specular light only is collected after two passes over an Al mirror. An AsLS baseline is subtracted below 6.5 um, and its value at 6.5 um is subtracted from everything longer. The smoothing and asymmetry parameters are not given, and no raw spectrum is shown (P-9, P-10). The band of Fig. 2b reaches negative values.

**Literature.** Kirchhoff's law equates emissivity with absorptivity, where absorptance is one minus all reflected and transmitted power. A radiative-cooling study opened here measured it with integrating spheres [C-007].

**Alternatives.** Scattering loss, interference and surface roughness all change specular return without emission. A constant offset cannot remove a wavelength-dependent scattering background above 6.5 um. The paper states that low-DMAc trends may partly be preprocessing artefacts, but does not test this.

**Standard practice.** Hemispherical reflectance, or at least a test of the result against baseline settings, is needed (P-11, P-21). Sec. 2.3 and 4.6 state that scattered light is not collected and correct for it; the correction is untested and the result is still used as emissivity.

**Strongest reading.** The corrected spectra rank how strongly coatings attenuate the specular beam, mainly through absorption bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.6; Sec. 2.3; C-007
- **Would settle it:** Hemispherical IR reflectance on a subset of coatings, on the intended substrate, compared with the processed spectra; learning curves and Fig. 5 recomputed without baseline correction.
- **Summary:** The quantity is a processed specular transflection over Al, not the emissivity of the coating.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
