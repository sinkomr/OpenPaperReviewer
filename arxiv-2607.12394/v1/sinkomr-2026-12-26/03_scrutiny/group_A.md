# Phase 3: Group A

### A-01: Target phase

**Claim (verbatim).** "all diffraction peaks of the BNT bulk target are well indexed to the rhombohedral phase of BNT" (Sec. 2.2, p. 7, Fig. 1a)

**Internal evidence.** Fig. 1a shows nine indexed reflections from the target, including a strong (110)/(012) doublet near 32.7°. No wavelength, refinement or lattice parameters are given.

**Literature.** No outside source was opened for the JCPDS card.

**Alternatives.** A pseudocubic or mixed-phase BNT gives a very similar powder pattern at this resolution.

**Standard practice.** A refinement or card overlay would be normal (P-18).

**Strongest reading.** The target is a BNT perovskite with no obvious second phase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** A Rietveld refinement with stated wavelength.
- **Summary:** Peaks are sharp and indexed, but no refinement or lattice parameters are given, and the pattern alone does not separate rhombohedral from pseudocubic.

### A-02: Film orientation

**Claim (verbatim).** "This alignment suggests a pseudo-epitaxial or oriented growth" (Sec. 2.2, p. 8, Fig. 1b)

**Internal evidence.** Fig. 1b labels BNT(110) near 38.5°, but Fig. 1a puts BNT (110) near 32.7°. It labels STO(111) near 39.5° although the substrate is STO(100) (p. 44), and shows no STO (100)-family peak near 22.8° or 46.5° (Cu Kα assumed; the wavelength is not stated).

**Literature.** None cited.

**Alternatives.** A different substrate, a different wavelength or mislabelled peaks would each explain the pattern; none is stated.

**Standard practice.** Orientation needs θ-2θ with indexed substrate peaks and a φ scan (P-18).

**Strongest reading.** The pattern does not establish oriented BNT growth.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Fig. 1b, p. 44
- **Would settle it:** A raw θ-2θ scan with wavelength and a φ scan of an off-axis reflection.
- **Summary:** The labels disagree with the target pattern and show STO(111) on an STO(100) substrate, so the scan does not establish oriented growth.

### A-03: Trilayer c-axis epitaxy

**Claim (verbatim).** "all diffraction peaks measured in the 𝜔 = 2𝜃 geometry are c-axis oriented, indicating epitaxial growth" (Sec. 2.2, p. 8, Fig. 1c)

**Internal evidence.** Fig. 1c labels "YBCO(003)/BNT(101)/STO(001)" at about 18°, 44° and 74°. One plane spacing gives one first-order angle. For c = 11.72 Å and Cu Kα, (003), (004), (005), (007) fall at 22.7°, 30.5°, 38.4°, 54.8°; the labelled peaks are at about 18°, 26°, 35°, 53°. Independent of wavelength, sin θ / l should be constant, but is 0.052, 0.056, 0.060, 0.064, 0.067 for l = 3, 4, 5, 7, 10. A BNT(110) peak also contradicts "all ... c-axis oriented".

**Literature.** None cited.

**Alternatives.** A large zero-offset or height error would shift peaks but no such correction is stated, and it would not make one index appear at three angles.

**Standard practice.** Bragg indexing (P-18).

**Strongest reading.** The trilayer scan shows several reflections; it does not show single-orientation epitaxy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Re-indexed data with stated wavelength, plus φ scans.
- **Summary:** The labels include a BNT(110) reflection, reuse one index at three angles, and do not index to a single YBCO c parameter.

### A-04: Thickness from fringes

**Claim (verbatim).** "parameters N = 100 and c = 11.72 Å were determined" (Sec. 2.2, p. 8, Fig. 1c inset)

**Internal evidence.** 100 × 1.172 nm = 117 nm, against ~101 nm from XRR and 100 nm nominal. The inset fringes are spaced about 0.6° in 2θ; t ≈ λ/(Δ2θ cos θ) = 0.154 nm / (0.0105 rad × 0.998) ≈ 15 nm if Cu Kα. The fitted curve drops to zero between maxima while the data do not.

**Literature.** None.

**Alternatives.** Another wavelength changes the 15 nm in proportion only.

**Standard practice.** Laue-fringe analysis normally reports thickness with uncertainty (P-3).

**Strongest reading.** The fit does not give a reliable thickness.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c inset; p. 8
- **Would settle it:** The fit function, wavelength and residuals.
- **Summary:** N = 100 cells of 11.72 Å is 117 nm, not the XRR value of 101 nm, and the drawn fringe spacing suggests a thinner layer (Cu Kα assumed).

### A-05: Sign of substrate strain

**Claim (verbatim).** "indicating an in-plane compressive strain imposed on YBCO by the STO substrate" (Sec. 2.2, p. 8)

**Internal evidence.** The text reads a c-axis elongation as in-plane compression.

**Literature.** a(STO) = 3.905 Å; bulk YBCO a = 3.8227 Å, b = 3.8872 Å [C-007]. The mismatch is +2.2% (a) and +0.5% (b): tensile.

**Alternatives.** A longer c axis also arises from oxygen deficiency, which the paper does not exclude.

**Standard practice.** Reciprocal-space map (optional).

**Strongest reading.** The c axis is slightly long; its cause is not identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; C-007
- **Would settle it:** A reciprocal-space map and oxygen-content check.
- **Summary:** SrTiO3 has a larger lattice constant than either in-plane YBCO axis, so it puts YBCO under tension.

### A-06: XRR thicknesses

**Claim (verbatim).** "revealing a BNT barrier thickness of ~41 nm and YBCO thickness of ~101 nm" (Sec. 2.2, p. 9, Fig. 1d)

**Internal evidence.** Fig. 1d and its SLD inset show STO/YBCO ≈100/BNT ≈41/YBCO ≈105 nm. No parameter table. Interface roughness "<1 nm" sits uneasily with the 1.5 nm RMS of the BNT surface (SI AFM).

**Literature.** None.

**Alternatives.** Non-unique reflectivity fits.

**Standard practice.** Parameter table with uncertainties (P-3).

**Strongest reading.** A model with these thicknesses fits the reflectivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; SI p. 51
- **Would settle it:** Fit parameters, uncertainties and alternative models.
- **Summary:** The XRR model reproduces the data with ~41 nm BNT, but fit parameters, roughness values and uncertainties are absent and other images disagree.

### A-07: TEM/EDS uniformity

**Claim (verbatim).** "confirmed a continuous, uniform, and chemically distinct layer from the YBCO electrodes, with no detectable pinholes or interdiffusion" (Sec. 2.2, p. 9, SI p. 50)

**Internal evidence.** In the SI image the Ti, Bi, O, Y and Cu maps each show a single band at the same height; a YBCO/BNT/YBCO stack should give Y, Ba and Cu signal above and below a band free of them. The line scan has Y, Ba and Bi peaks overlapping, oxygen peaking where the cations have fallen off, and no Na or Ti curve although both are in the legend. No lattice is resolved, although the text reports HR-TEM. The bright band looks wider than 40 nm, but the scale bar is partly cut off, so this is not used.

**Literature.** None.

**Alternatives.** Mislabelled map panels, or maps from another region, could explain it; neither is stated.

**Standard practice.** Calibrated maps and line profiles with all elements (P-9).

**Strongest reading.** There is a bright intermediate layer in a cross-section image.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI figure on p. 50
- **Would settle it:** Full-stack HAADF-STEM with registered EDS maps of all elements.
- **Summary:** The EDS maps show Y and Cu, electrode elements, in one band at the barrier position and not in two electrode layers; Na and Ti traces are absent from the line scan.

### A-08: AFM roughness

**Claim (verbatim).** "AFM imaging of the BNT surface before top YBCO deposition (Figure S3) shows an RMS roughness below 1.5 nm over 5×5 μm²" (Sec. 2.2, p. 9, SI p. 51)

**Internal evidence.** The SI AFM image is featureless on a 7 nm colour scale and the profile stays within about ±1.5 nm (one excursion to −2.3 nm), consistent with RMS below 1.5 nm.

**Literature.** None.

**Alternatives.** Pinholes smaller than the pixel size (about 10 nm) would not show.

**Standard practice.** Adequate for a roughness statement.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p. 51
- **Summary:** The AFM image and line profile are consistent with sub-2 nm RMS roughness.

### A-09: SEM layers

**Claim (verbatim).** "SEM micrograph (Figure 1(e)) of the YBCO|BNT|YBCO trilayer reveals a high-quality microstructure with distinct, well-defined layers" (Sec. 2.2, p. 9, Fig. 1e)

**Internal evidence.** In Fig. 1e the arrowed gap between the "YBCO" regions is about as long as the 1 µm scale bar (≈100 px against ≈102 px in a twofold enlargement). The "YBCO layers" extend several micrometres, against 100 nm.

**Literature.** None.

**Alternatives.** A wrong scale bar, or an image of a different specimen; neither is stated.

**Standard practice.** Scale-checked cross-section (P-7, P-9).

**Strongest reading.** The image shows a dark band between textured regions; it does not show the described trilayer.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** The original SEM file with instrument metadata.
- **Summary:** By the image scale bar the dark layer labelled BNT is about 1 µm thick, some 25 times the stated 40 nm.

### A-10: Device reproducibility

**Claim (verbatim).** "The variation in Ic among devices remained within ±10%" (SI 2.5, p. 47)

**Internal evidence.** No per-device table, distribution or figure.

**Literature.** None.

**Alternatives.** Selection of working devices.

**Standard practice.** Number of devices, yield and spread (P-12).

**Strongest reading.** Several devices were reportedly made.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI 2.5, p. 47
- **Would settle it:** A table of Ic, Rn and Tc for every junction, with yield.
- **Summary:** Ic reproducibility within ±10% over more than ten junctions is asserted with no data.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06, A-08
- Registry changes made in this phase: none
