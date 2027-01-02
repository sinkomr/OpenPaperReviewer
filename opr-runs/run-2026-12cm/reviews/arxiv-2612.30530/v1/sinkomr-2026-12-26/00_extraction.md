# Phase 0: Extraction

## Bibliographic header

- Title: Magneto-optical diffraction as a reciprocal-space probe of skyrmion-lattice ordering
- Authors as printed: Jakub Zázvorka, Martin Veis
- Server: arXiv, cond-mat.mes-hall; secondary physics.ins-det
- Identifier: arXiv:2612.30530, version v1 (submitted 18 Dec 2026); 19 pages including Supplementary Information
- Public: yes
- Notices: the abstract page (https://arxiv.org/abs/2612.30530v1) showed no correction, withdrawal or retraction; no ancillary files listed.

## Abstract (verbatim, p. 1)

"Magnetic skyrmion lattices are a tuneable two-dimensional model system whose collective order governs their use in unconventional computing and their two-dimensional phase behaviour. Quantifying this order usually requires real-space imaging with individual skyrmion segmentation or large-scale scattering facilities. Here we introduce magneto-optical diffraction of visible light as a fast, contactless, and lensless reciprocal space probe of skyrmion lattice ordering. The method reads the lattice periodicity from the radius of the diffraction ring and the angular order from its harmonic content, from a single diffraction frame and without imaging optics or skyrmion-by-skyrmion analysis. It distinguishes an ordered skyrmion lattice from a periodic but non-topological domain state, separates the sixfold and twelvefold symmetries that mark a multigrain, poly-hexatic lattice. Its metrics can be calibrated against the real-space bond-orientational order parameter across the full order range using lithographic reference lattices. A validation against Kerr microscopy on a CoFeB multilayer confirms that the diffraction reproduces the field and temperature dependence of the ordering. The approach turns the order of a skyrmion ensemble into a direct, rapid reciprocal-space readout, opening magneto-optical diffraction for in-situ studies of two-dimensional ordering and phase transitions and for monitoring and screening skyrmion-hosting systems."

The arXiv listing abstract is the same.

## Figures, tables, equations

- Fig. 1 (p. 5): (a) Kerr image at 30 µT, 40 °C, 200 µm bar; (b) diffraction ring of "the same state". The beam-stop shadow is on the left of the panel; the caption says right. A Fourier transform of panel (a) by this review gives a dominant row period of about 7.8 µm (nearest-neighbour distance about 9 µm).
- Fig. 2 (p. 7): (a) ⟨|ψ6|⟩ map from Kerr, -60 to 60 µT, 25-50 °C, colour bar 0.35-0.65, hatched "stripe domain state" around zero field; lobes of about 0.57-0.60 at ±30 to ±45 µT, 40-48 °C. (b) F6 map, 28-50 °C, V-shaped domain, colour bar 0-0.35; patchy.
- Fig. 3 (p. 8): harmonic amplitudes n = 1-20 and autocorrelation. (a) -30 µT, 43 °C: C6 ≈ 0.54 ± 0.02, C10 ≈ 0.38, C12 ≈ 0.14, fit 0.02 cos2α + 0.20 cos6α + 0.01 cos12α. (b) near zero field: C1 ≈ 0.58, C2 ≈ 0.69, C9 ≈ 0.45, C10 ≈ 0.46, C6 ≈ 0.05, C12 ≈ 0.07, fit 0.21 cos2α + 0.01 cos6α.
- Fig. 4 (p. 9): (a) C6 map, colour bar 0-0.16; strongest spot near -35 µT, 43 °C. (b) C6+C12, colour bar 0-0.25; maxima near -35 µT and +38 µT.
- Calibration equations (p. 9, unnumbered): ⟨|ψ6|⟩_C6 = 0.9978 + 0.1763 ln(C6+C12); ⟨|ψ6|⟩_F6 = 0.1289 + 0.91 √F6.
- Fig. 5 (p. 10): order estimated from (a) C6+C12 (colour bar 0.35-0.80) and (b) F6 (0.35-0.65).
- Fig. S1 (p. 15): MOKE loops at 25, 32, 37, 42, 47 °C, -200 to 200 µT; saturation between about 40 and 120 µT.
- Fig. S2 (p. 16): images of lithographic lattices labelled 0.85 and 0.66, 100 µm bars.
- Fig. S3 (p. 19): diffraction of lithographic lattices labelled 0.90, 0.79, 0.66, 0.54; six clear maxima at 0.90 and 0.79, weak at 0.66, not evident by eye at 0.54. Beam-stop shadow at the top.
- S3 formula: C_n = |Σ (I(θ) - ⟨I⟩) e^{-inθ}| / Σ I(θ) over unmasked bins.
- S3: F6 = share of total angular power in multiples of six; random baseline "near 0.18". The range of orders is not stated.

## Methods

- Sample (p. 4): one film, Ta(5)/Co20Fe60B20(1.0)/Ta(0.08)/MgO(2)/Ta(5), sputtered on Si(100). The abstract says "a CoFeB multilayer"; the conclusion gives no list.
- Reference lattices (pp. 9, 17-18): MuMax3 states (1024×1024×1 cells of 1 nm; Ms 700 kA/m, A 10 pJ/m, Ku 300 kJ/m³, D 5 mJ/m², α 0.01) used as masks, etched into Pt/Co/Ta; dot radius about 2 µm; ⟨|ψ6|⟩ "from 0.54 to 0.97" (main text); S2 shows 0.85 and 0.66, S3 shows 0.90, 0.79, 0.66, 0.54.
- Diffraction (p. 3): laser through 1 mm pinhole, polarizer (LPVISC050), analyzer "about 5 mdeg from the crossing point", beam stop, Thorlabs Zelux CMOS, 30 dB gain, 100 or 200 ms; about 10° between illumination and detection; "A collection lens is optional".
- Field: coreless coil, Keithley 2461, calibrated to offset Earth's field. Temperature: TEC and thermocouple, "room temperature to about 45 °C".
- Preparation (p. 4, p. 6, p. 8): heat toward spin reorientation, apply field, cool; scanned through temperature at constant field; saturated at positive polarity before each sweep.
- Kerr (p. 4, S2): Olympus polarization microscope; blob detection, Delaunay neighbours, ⟨|ψ6|⟩ over interior skyrmions.
- Analysis (S3): saturated-state background subtraction; centre finding; Gaussian radial fit; annulus; masked harmonic projection; shadow mask from the median of a series; circular autocorrelation.
- Not stated: laser wavelength and power; sample-to-camera distance; whether a lens was used for the data shown; annulus width; number of angular bins; orders included in F6; number of skyrmions per Kerr image and images per point; number of frames per point; field and temperature uncertainties; number and field values of reference lattices; how their ⟨|ψ6|⟩ was determined (design or measured image); fit residuals; correlation coefficients.

## Supplementary material

The Supplementary Information (S1-S4, Figs. S1-S3) is part of the PDF. The main text (p. 11) says "The correlation coefficients and the absolute agreement are reported in the Supplementary Information". The Supplementary Information contains no correlation coefficient and no measure of agreement, and no calibration plot. No ancillary files on arXiv; no published version found.

## Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | contactless, lensless reciprocal-space probe | abstract | 2 |
| H2 | periodicity from ring radius | abstract | 1 |
| H3 | angular order from harmonic content | abstract | 2 |
| H4 | distinguishes ordered skyrmion lattice from non-topological domain state | abstract | 2 |
| H5 | separates sixfold and twelvefold symmetries of multigrain lattice | abstract | 2 |
| H6 | calibrated against ⟨\|ψ6\|⟩ across the full order range | abstract | 2 |
| H7 | validation: reproduces field and temperature dependence | abstract | 2 |
| H8 | single-frame estimate without imaging optics or segmentation | abstract, conclusion | 2 |

## Open questions

- Q-1 (p. 6): Can azimuthal harmonics of a multigrain ring measure a local order parameter?
- Q-2 (p. 11): Where are the correlation coefficients said to be in the Supplementary Information?
- Q-3 (p. 9): Where are the calibration data, and what are the fit uncertainties?
- Q-4 (pp. 9, 18): Do the lattices reach 0.97, given none above 0.90 is shown?
- Q-5 (p. 8, p. 9): Why are the Fig. 3 amplitudes (C6 ≈ 0.54) several times the Fig. 4 values at the same point?
- Q-6 (p. 8): Is Fig. 3b featureless when its bars show large C1, C2, C9, C10?
- Q-7 (p. 8): Which polarity has the larger C12?
- Q-8 (p. 3 vs. Figs. 2, 4, 5): Is the range to 45 °C or to 50 °C?
- Q-9 (p. 5): Is the beam-stop shadow on the right or the left?
- Q-10 (p. 3): Was a lens used for the data shown?
- Q-11 (p. 7): Is the -30 µT, 43 °C state in a high-F6 region of Fig. 2b?

No text addressed to a reviewer or an AI system was found. The paper carries a generative-AI disclosure (p. 12), which is not such text.
