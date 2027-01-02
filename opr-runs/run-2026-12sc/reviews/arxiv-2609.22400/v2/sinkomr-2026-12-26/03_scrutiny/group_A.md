# Phase 3: Group A: Samples and measurement setup

### A-01: Doping and Tc from SQUID

**Check.** Tc = 13 K and 27 K are stated, but no curve, transition width or x(Tc) relation appears (P-3, P-14). The x = 0.06 sample is non-superconducting, so its x cannot come from Tc; its synthesis follows Ref. 4, with further details deferred to Ref. 25, in preparation, and how its x was set is not said. Transition widths would matter for reading the doping trends, but the trends use x only as an ordering.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. II.A; Sect. III.B
- **Would settle it:** Show the magnetization curves with onset criterion and the Tc-to-x relation used.
- **Summary:** No magnetization data or doping calibration is shown.

### A-02: Crystal quality and orientation

**Check.** Asserted only (P-1). The orientation accuracy matters here because the symmetry decomposition, and the leakage seen in Fig. 9 and Fig. 14a, depend on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. II.A
- **Would settle it:** Report mosaicity, refined lattice parameters and the in-plane orientation error.
- **Summary:** No diffraction data or orientation accuracy is shown.

### A-03: Green photon energy

**Check.** 1239.84 eV nm / 532 nm = 2.331 eV, as printed in Figs. 4–6 and elsewhere in the text. The same section names the second instrument 'Grenoble' and then says the first setup is labelled 'Grenoble-setup'; Fig. 3a and 14a are titled 633 nm although the listed red laser is 660 nm (P-3).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sect. II.B p. 3; Figs. 4, 6
- **Would settle it:** Correct the value.
- **Summary:** 1239.84/532 gives 2.33 eV, not 2.23 eV.

### A-04: Correction for comparing laser energies

**Claim (verbatim).** "To enable reliable comparison of Raman signals acquired at different excitation wavelengths, we corrected the data (used in this comparison) for the wavelength-dependent grating response" (Sect. II.B, p. 4; App. C)

**Internal evidence.** App. C divides spectra by a smoothed white-light response, limited to wavelengths below 875 nm. This is shown (Fig. 8) and is a sound instrument correction.

**Literature.** C-001 gives the Raman cross-section and its resonant behaviour; comparing intensities at different photon energies needs the light inside the sample.

**Alternatives.** Intensity differences between 1.88, 2.33 and 2.54 eV can come from absorption, penetration depth, reflectivity and the ω dependence across a charge-transfer edge near 2 eV, as well as from a resonance in the scattering vertex.

**Standard practice.** Resonance Raman studies normally correct for these sample factors (P-18). None is mentioned. The paper also does not say whether χ'' includes a Bose factor or which temperature it uses (P-2).

**Strongest reading.** Spectra are comparable for instrument throughput. Intensity ratios between different lines at one laser energy are meaningful; absolute comparisons between laser energies are not yet established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. C, Fig. 8; C-001
- **Would settle it:** Divide by the absorption and penetration-depth factors from ellipsometry at each laser line, or compare against an internal reference.
- **Summary:** Only the instrument response is corrected; sample optical constants are not.

## Group A summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
