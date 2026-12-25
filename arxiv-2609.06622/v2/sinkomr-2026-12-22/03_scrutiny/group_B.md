# Scrutiny, group B: scanning tunnelling microscopy

### B-01: Terrace assignment

**Check.** |Q| = 3.3 nm⁻¹ for a hexagonal net gives a = 2/(√3·3.3) = 0.35 nm, 5 % above 0.332 nm and within ordinary piezo calibration error; the six-fold pattern fits TaS2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3c
- **Summary:** The atomic peaks match a hexagonal TaS2 lattice within about 5 %.

### B-02: Long-wavelength modulation observed

**Claim (verbatim).** "The low-𝑞 peaks correspond to a characteristic real-space wavelength of approximately 1.4 nm" (p. 7)

**Internal evidence.** Six low-q spots appear in the FFT of I(r) and at the same positions in Z(r) (SI Fig. 4b, which has a scan-line artefact). 1/0.68 nm⁻¹ = 1.47 nm (fringe spacing); the lattice constant of a hexagonal superlattice with that q is 2/(√3 q) = 1.70 nm. The paper's 1.4 nm is the former.

**Literature.** Not needed.

**Alternatives.** Set-point or tip effects; the Fig. 3b image from a separate field of view argues against a single-scan artefact.

**Standard practice.** Show dispersion with bias and calibration of the scanner.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-d, SI Fig. 4b
- **Summary:** A modulation with |q| ≈ 0.68 nm⁻¹ is visible in images and FFT.

### B-03: Modulation due to incommensuration

**Claim (verbatim).** "scanning tunnelling microscopy reveals a long-wavelength surface modulation due to the incommensurate structure" (Abstract; conclusion)

**Internal evidence.** The paper compares STM q with no diffraction q from the same material. 'Consistent with the incommensurate structural environment' (p. 7) is asserted. The inverse FFT of hand-selected peaks must show a periodic pattern, so Fig. 3d and SI Fig. 5 do not test origin.

**Literature.** The source work finds, for all five structure families, moiré wavelengths of 3-4.2 nm (q ≈ 0.24-0.33 nm⁻¹) along directions near the a-axis, one q per structure, and leaves open whether an approximate 2D moiré applies [C-001]. The STM pattern is 1.4 nm with three directions. It could be a harmonic or a surface-specific state, but that is not argued.

**Alternatives.** A charge-density wave of strained or doped TaS2 at 77 K; a surface reconstruction or interference pattern; a harmonic of a longer moiré. None is tested.

**Standard practice.** Measure q of the same batch by XRD and compare vectors; vary bias to separate charge order or interference from structure.

**Strongest reading.** A 1.4 nm modulation exists on the cleaved surface.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** Index the XRD q and overlay it, projected on the surface, on the STM FFT.
- **Summary:** A modulation is seen; nothing ties its wavevector to the lattice mismatch, and its period and symmetry differ from the moiré reported for this family.

### B-04: Distinct from 2H-TaS2 CDW

**Claim (verbatim).** "The observed modulation is distinct from the conventional CDW of 2H-TaS2" (p. 7)

**Internal evidence.** 3×3 on a = 0.332 nm has fringe spacing 0.86 nm and lattice constant 1.0 nm, versus 1.47 and 1.70 nm here. The orientation difference is stated, not quantified.

**Literature.** Ref. 35 states bulk 2H-TaS2 has a quasi-(3×3) CDW below 78 K [C-004]. STM here was at 77 K, essentially at that onset.

**Alternatives.** Charge order modified by charge transfer from the spacer layer.

**Standard practice.** Temperature and bias dependence.

**Strongest reading.** The modulation is not the unmodified 2H 3×3 order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-004
- **Would settle it:** Quote the angle between q and Q and repeat below 50 K.
- **Summary:** It differs from the bulk 3×3 CDW in period and direction, but no angle is quoted and other charge orders are not excluded.

### B-05: Modulation spatially widespread

**Claim (verbatim).** "Additional line profiles taken from spatially separated regions of the STM images are presented as Supplementary Information and show the same characteristic long-wavelength modulation" (p. 7)

**Internal evidence.** SI Fig. 5a shows five parallel cuts within one field of view, inside the window of the reconstruction. The dashed curves have 1-3 pA amplitude against solid-trace excursions of about ±5 pA.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Cuts or FFTs from separate fields of view; Methods say distinct regions were scanned but they are not shown.

**Strongest reading.** The modulation appears across one image and in the second image of Fig. 3b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. 5
- **Would settle it:** FFTs from several separate areas.
- **Summary:** The five cuts lie within a few nanometres of one another in one image and the reconstructions follow them loosely.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
