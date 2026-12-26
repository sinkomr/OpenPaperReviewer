# Phase 3: Group A, Instrument, imaging model and performance

### A-01: full-field ULEEM imaging

**Claim (verbatim).** "Here we demonstrate full-field imaging of laser-induced hypersound at surfaces using reflected electron wavefronts. We introduce ultrafast low-energy electron microscopy (ULEEM)" (Abstract)

**Internal evidence.** Fig. 3d and Videos fig3cd and fig4a show fronts that leave the flake edge and move monotonically with delay. A slant-stack of my own on the frames of fig4a.mp4 (width-averaged contrast, 50-500 nm from the panel bottom, t > 0) peaks at 1.3 km/s (1.15-1.45 km/s at 80 % of peak power), in line with the quoted 1.2-1.4 km/s.

**Literature.** Ref. [46] is cited for a planned aberration-corrected instrument, not opened here (C-009, unverified). An arXiv exact-phrase search found no earlier pump-probe real-space LEEM; this covers little of the literature.

**Alternatives.** Static topography or detector structure cannot move with pump-probe delay; thermal drift of the image would not give fronts with a single speed. A moving electronic or phase-change front is possible for a single mode but does not give several speeds that match guided elastic waves (C-03).

**Standard practice.** A pre-pump reference and repeated movies would be usual (P-3). The videos include negative delays.

**Strongest reading.** Claim holds as written: propagating laser-induced surface modulations are imaged full-field with reflected electrons.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Fig. 4a, Video fig4a
- **Summary:** Movies show laser-launched fronts; a frame-based speed measurement reproduces the slow wave.

### A-02: femtosecond coherent pulses

**Claim (verbatim).** "Coherent electron pulses down to femtosecond durations reflect from the topmost atomic layers, imprinting the evolving surface profile onto their wavefronts." (Abstract)

**Internal evidence.** Ext. Fig. 1f gives a response below 0.7(1) ps FWHM, from a diffraction measurement with 0.25 ps laser pulses at 57.9 eV. Every imaging data set used 5.03 or 6.40 ps laser pulses (Suppl. Table 1). Phase imprinting from height is the premise of the forward model and is consistent with Fig. 2.

**Literature.** Surface sensitivity of slow electrons is cited to [31] (C-006, not opened, unverified).

**Alternatives.** Contrast from reflectivity changes (Debye-Waller, CDW order) adds to height-phase contrast; frame-mean normalisation removes only the uniform part.

**Standard practice.** The pulse duration in the imaging configuration would normally be stated (P-10).

**Headline note.** Treated as a descriptive performance detail: no conclusion depends on femtosecond duration.

**Strongest reading.** Sub-picosecond electron response was shown in diffraction; the imaging here used picosecond-pulse settings and its response was not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 1f; Suppl. Table 1
- **Would settle it:** A cross-correlation in the imaging settings.
- **Summary:** Sub-ps response shown only in diffraction; movies used 5-6 ps laser pulses.

### A-03: height-to-phase relation

**Check.** λ0 = 12.264/√10 Å = 3.878 Å; 4π × 1 Å / 3.878 Å = 3.24 rad.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** Arithmetic reproduces.

### A-04: TIE image relation

**Check.** Suppl. Eq. (4) gives I ∝ 1 − 2Δz(λ/λ0)∇²h; my derivation from Suppl. Eqs. (2)-(3) agrees. Main Eq. (1) drops the constant 1, the factor 2 and the minus sign, so as printed it is wrong for the intensity itself, though right for the scaling of the contrast.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (1) against Suppl. Eq. (4)
- **Would settle it:** Print Suppl. Eq. (4) as Eq. (1).
- **Summary:** Eq. (1) omits the constant term and sign of the supplement's own result.

### A-05: 35 pm static ripple

**Claim (verbatim).** "the observed 4.3 % contrast corresponds to a peak surface corrugation amplitude of approximately 35 pm through using the modelled contrast-transfer function (Fig. 2e)" (p. 3, Fig. 2)

**Internal evidence.** Recomputed with the Methods formulae and supplement parameters (Δz = −45 µm, q = 8.1 µm⁻¹, σα = 0.6 mrad, E0 = 6 eV, λ0 = 5.01 Å): transfer value sin(πΔzλq²) × envelope = 0.093 × 0.39 = 0.036; phase amplitude 4π × 35/501 = 0.88 rad; RMS contrast 2 × 0.036 × 0.88/√2 = 4.5 %, matching 4.3 %.

**Literature.** Image model cited to [34] (not opened).

**Alternatives.** Reflectivity variation would add contrast; the growth with defocus and near-zero in-focus contrast (Fig. 2c) argues for phase contrast.

**Standard practice.** No uncertainty is given (P-2). Sensitivity, my calculation: σα = 0.54 mrad (the unrounded value, p. S3) raises the envelope to 0.47 and lowers h0 to about 29 pm; the 14 % defocus uncertainty moves the transfer value by about ±12 %. The weak-phase step is marginal at 0.9 rad (P-9).

**Strongest reading.** A ripple of a few tens of pm is seen and sized by a model that reproduces the number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Methods, p. S3
- **Summary:** Value reproduces from the stated model; read it as roughly 25-40 pm.

### A-06: contrast down to few nm

**Claim (verbatim).** "Importantly, a suitably chosen defocus can provide strong phase contrast down to wavelengths of few nanometres [30], corresponding to the particularly relevant regime of high-frequency nanoacoustics" (p. 3)

**Internal evidence.** Fig. 2d shows transfer of this instrument falling to near zero above about 40 µm⁻¹ at −18 µm and above about 25 µm⁻¹ at −45 µm (wavelengths of 25-40 nm). The measured resolution is 12.4 nm (CW).

**Literature.** [30] is, by its title, about an aberration-corrected LEEM (C-005; record only, not opened).

**Alternatives.** Not applicable.

**Standard practice.** The sentence should be tied to aberration-corrected optics (P-10).

**Strongest reading.** Aberration-corrected LEEM may reach this; the instrument used here is not shown to.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Ext. Data Fig. 1e
- **Would settle it:** State the transfer limit of this instrument.
- **Summary:** This instrument's own transfer function stops at tens of nm.

### A-07: spatial and temporal resolution in use

**Claim (verbatim).** "The demonstrated ability to image picometre-scale surface motion with nanometre spatial and picosecond temporal resolution provides direct access to nanoscale elastic-wave dynamics." (Sec. 3)

**Internal evidence.** Resolution of 12.4(9) nm comes from a continuous-wave dark-field image of Si(100) at 3.86 eV (Ext. Fig. 1c,e; data set 076D01). No resolution is given for pulsed, defocused bright-field imaging at 10-15 eV, where the measured 1.13 eV FWHM energy width, the larger angular spread and −50 µm defocus apply. With the paper's own envelope at −45 µm and 10 eV, transfer at q = 15 µm⁻¹ is a few times below that at 8 µm⁻¹. The smallest periods with visible weight in Fig. 4e are near 80-100 nm. 'Picometre-scale' motion is addressed in B-06.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Resolution is normally quoted for the operating mode used (P-10).

**Strongest reading.** Picosecond timing is plausible from Ext. Fig. 1f; features of order 100 nm are resolved in the movies. Nanometre resolution is shown for CW operation only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Ext. Data Fig. 1c,e; Suppl. Table 1; Fig. 4e
- **Would settle it:** A knife-edge or Fourier-ring resolution measurement on pulsed defocused images.
- **Summary:** Nanometre resolution measured only in CW dark field, not in the movie mode.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
