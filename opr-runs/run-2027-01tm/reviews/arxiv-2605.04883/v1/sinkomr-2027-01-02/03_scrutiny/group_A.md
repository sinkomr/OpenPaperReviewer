# Group A: instrument, calibration and controls

### A-01: instrument

**Check.** The instrument (tapping AFM, 5 T split-pair cryostat, sub-2 K) is described in the cited instrument paper, which reports operation down to 1.8 K and up to 5 T [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** matches the published instrument description

### A-02: photon energy of the second wavelength

**Check.** E = hc/λ = 1239.84 eV nm / 11262 nm = 110.1 meV, not 106 meV. The other line, 10.652 µm, gives 116.4 meV, as stated. The two probe energies therefore differ by 6 meV (5 %), so Figs. 2f-h are a narrow test of energy dependence.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 2 caption (wavelength 11.262 µm)
- **Would settle it:** correct the energy (or the wavelength).
- **Summary:** 11.262 µm is 110.1 meV, not 106 meV

### A-03: "direct measurement" of AC current direction

**Claim (verbatim).** "projecting all phase-sensitive signals at n = 3 or 4 modulation, thereby enabling direct measurement of direction-dependent, polarized AC current flow from the tip-scattered complex near field." (p. 4-5)

**Internal evidence.** Asserted. No phase image, no polarisation study, no current reconstruction and no model linking S3 to a current direction is shown. All data are S3 maps in arbitrary units.

**Literature.** s-SNOM amplitude reports the local scattering response of the tip-sample system; topography and indirect illumination also shape it [C-009]. No source cited by the paper shows that harmonic demodulation yields current direction.

**Alternatives.** A bipolar line shape at a ridge (Fig. 3) can come from asymmetric tip-sample geometry, a real-part/imaginary-part mix in a phase projection, or topography; none is excluded.

**Standard practice.** Amplitude and phase, referenced to a known material, with a forward model (P-17).

**Strongest reading.** The instrument records a field-dependent, spatially varying near-field signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4-5; Figs. 2-4
- **Would settle it:** amplitude and phase maps with a stated model that maps them to a current direction, tested on a structure with known current.
- **Summary:** nothing shown converts the scattered signal into a current direction

### A-04: first magnetic near-field imaging below liquid-helium temperature

**Claim (verbatim).** "we demonstrate, for the first time, magnetic near-field imaging at sub–liquid-helium temperatures (down to 1.8 K) to probe nanoscale spin-polarized edge modes" (p. 3)

**Internal evidence.** Asserted.

**Literature.** Ref. [13], the instrument paper the manuscript cites, shows in its Fig. 7 a THz near-field image of ZrTe5 at 1.9 K and 5 T [C-008].

**Alternatives.** The sentence ties the priority to a purpose, probing spin-polarised edge modes. The THz image of ref. [13] is an instrument demonstration on ZrTe5 that does not analyse edge modes, so it does not contradict that narrower reading.

**Standard practice.** A priority claim states what is new relative to the group's own earlier demonstration.

**Strongest reading.** Near-field imaging under field at 1.8-1.9 K had already been shown [C-008]; what may be new is its use to study edge contrast (not checked exhaustively).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** narrow the wording to what is new over ref. [13].
- **Summary:** ref. [13] already imaged at 1.9 K and 5 T; only the edge-mode use may be new

### A-05: gold control

**Claim (verbatim).** "the magnetic brightening of edge modes observed in ZrTe5 is absent in the overlaid Au control film." (p. 9)

**Internal evidence.** Fig. 4b,c show AFM and S3 at 0 and 3 T for a 160 nm Au film. No new bright line appears at 3 T. The maps are noisy, have no line cuts, no normalisation comparable to Figs. 2-4 and no stated temperature; 4 T is missing. A bright/dark feature sits at the right-hand step already at 0 T, so the tip does see topography-related contrast.

**Literature.** Edge-related s-SNOM artefacts are documented on Au structures [C-009].

**Alternatives.** Gold is a good reflector with a large, uniform near-field signal; a field effect that scales with the sample's dielectric response, or with weaker edge contrast on a conformal 160 nm film, need not appear on it.

**Standard practice.** The same line-cut analysis and fields as the sample (P-5); a non-topological step of the same height with similar optical constants would be stronger.

**Strongest reading.** On Au, no large field-induced step contrast is visible by eye at 3 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** Au line cuts at 0, 3 and 4 T processed identically to Fig. 2i-k, with the noise level stated.
- **Summary:** qualitative control at one field, without line cuts or a noise floor

### A-06: consistent AFM operation

**Check.** The evidence (Sobel alignment, Fourier and RMS analysis) is in the Supplementary Information, which was not obtained. It concerns topography; it would not by itself report the optical tapping-amplitude dependence on field (P-15).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8-9
- **Would settle it:** the supplement, plus tapping amplitude and approach curves at each field.
- **Summary:** evidence is in supplementary material not obtained

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
