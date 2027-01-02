# Review of "Fresnel diffraction imaging of surface nanostructure using coherent resonant X-ray scattering"

| | |
|---|---|
| Paper | arXiv:2608.17377v1 (listing gives J. Appl. Phys. 138, 013902 (2025); published PDF not opened) |
| Notices on the paper | none found (arXiv listing; Crossref record of the published version) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images Cr stripes on MnBi2Te4 with zone-plate-focused coherent soft x-rays in Bragg reflection and compares the patterns with the Fresnel integral for an opaque strip. The images show dark bands with parallel fringes, and an opaque-strip Fresnel pattern with adjusted widths follows their main features. The quantitative account does not hold. The most important reason is the geometry: the stated magnification of about 41 cannot be reconciled with the quoted 900 µm fringe spacing and 5 µm field of view. Fringe spacing grows as the square root of magnification, which points to a magnification of order 10³. In addition, the fit of "m and D" is degenerate, and the Table II widths do not correspond to the curves drawn in Fig. 2. The printed change of variables is also wrong.

**In plain language.** The researchers shone focused x-rays on thin metal lines and saw shadows with ripples around them, as light does at a sharp edge. That general explanation looks right. The numbers used to turn the pictures into sizes are not consistent, so the method cannot yet measure sizes reliably, and it has not been shown to recover phase.

## 2. What the paper establishes

- Cr stripes appear as straight dark bands with side fringes, clearest for the wide ones (B-01, B-05), in images taken directly on the detector (A-02, A-05). Wavy lines appear only at the magnetic peak, as expected for antiphase domain walls (B-02, B-07).
- The apparent line width stops shrinking below about 500 nm (B-03), and near-field diffraction by a narrow strip explains this (D-02).
- Eq. (1) is the correct intensity for an opaque strip (C-01).
- The stripe widths were measured by SEM with stated uncertainties (A-04), and comparing a magnetic with a structural reflection on the same stripes is a sound design.
- Also standing: prior results of the technique (A-01), the transition temperature (A-03), fringes at domain walls (E-03) and the outlook (E-04).

## 3. Main problems

### 3.1 Critical

None. Each headline statement survives in a narrower form.

### 3.2 Major

#### I-1: Magnification and imaging geometry (A-06, A-08, D-01)

The paper obtains 41 from the zone plate-to-sample distance, but cone-beam magnification is set by the distance from the focus [C-001]. It also divides the observed fringe spacing by the parallel-beam spacing. By the Fresnel scaling theorem the cone-beam pattern is a parallel-beam pattern at z_eff = D/M, enlarged by M, so the spacing scales as sqrt(M) [C-001, C-002]. Calculation: (900 µm / 22 µm)² ≈ 1.7×10³; with the first-to-second maximum spacing of 20 µm, 2.0×10³. Two further estimates agree. Assuming the 30 µm detector pixels reported for the same beamline in 2018 [C-003], the scale bars give 1.2×10³ (Fig. 2) and 1.5×10³ (Fig. 4). With no pixel size at all, the drawn Fig. 2 curves and the 25 nm per pixel of the scale bar give z_eff = 0.30 mm, so M = D/z_eff ≈ 1.1×10³. At M = 41, 900 µm would be 22 µm on the sample, more than the whole "approximately 5 µm" field.

The stated crossover of about 500 nm (D-01) uses (m a)²/(λD) with m = 48. It gives roughly the right length only if m is sqrt(M) (corrected: about 0.6-0.8 µm), and a Fresnel number near 1 is not a lower limit of the Fresnel description.

*Resolve with:* the focus-to-sample distance, pixel size, and a magnification calibrated on the stripe pitch.

#### I-2: Fit and tabulated widths (C-04, C-05)

One pixel-to-u scale fixes the shape of a line cut, so magnification and distance cannot both be fitted from it; D is also a measured distance, and no fitted D is reported.

The blue curves are vector paths, and all are reproduced to rms 0.0004 or better by 2 × Eq. (1). For Fig. 2 the plotted widths are 60, 34, 16 and 12 pixels on one common scale; divided into the Table II widths these give 21.8, 17.3, 13.7 and 15.1 nm per pixel. The Fig. 4 curves give 24.9, 25.7, 22.0 and 25.1. Table II therefore matches Fig. 4 approximately and not Fig. 2, although the text says it holds the Fig. 2 fits. At the scale bar's 25 nm per pixel, the Fig. 2 curves are strips of 1.50, 0.85, 0.40 and 0.30 µm.

*Resolve with:* the code, the parameter values for all eight curves, and a corrected Table II.

#### I-3: Strength of the model-data agreement (C-06, C-08, D-03)

The 100 nm calculation predicts two minima of 0.55 that the data (about 1.0-1.3 there) do not show. The right side of the 1 µm cut and much of Fig. 4(g, h) also disagree. Table II widths exceed SEM widths by 16-46%, and the curves drawn in Fig. 2 correspond to 1.5-2.4 times the SEM widths. Illumination, blur, film transmission and phase are not modelled. The established statement is that wide opaque stripes produce qualitatively Fresnel-like patterns.

![Line cuts of Fig. 2 with calculated curves](figures/fig2eh.png)

*What to look at: panel (g), the two blue minima near ±12 pixels, and panel (e), the right side. From Fig. 2(e)-(h) of Burgard et al., arXiv:2608.17377v1; CC BY 4.0; cropped.*

*Resolve with:* a forward calculation using SEM widths and calibrated geometry, against flat-fielded data, with residuals.

#### I-4: Both imaging conditions "revealed the same essential features" (B-06)

This holds for 1 µm and 500 nm. At the structural peak the 100 and 50 nm stripes cannot be picked out with confidence, and the calculated right-hand bright fringe at +35 pixels is not in the data of Fig. 4(g, h).

*Resolve with:* flat-fielded images with expected stripe positions marked.

#### I-5: Phase information (D-04)

Fringes show coherent propagation, which can in principle encode phase. No phase is retrieved or tested, and the model is amplitude-only.

*Resolve with:* recovery of a known phase step.

## 4. Minor and cosmetic points

- A-07: sqrt(3λD/4) is the first-maximum position, not the spacing of the first two maxima.
- B-04: the centre is "nearly zero" only for the wide stripes.
- C-02: Cr opacity is assumed; no film height is given.
- C-03: the printed relation gives ν = sqrt(2π/(λD)) x/m, whereas the Fresnel variable is sqrt(2/(λz)) x [C-002] and magnification multiplies the object coordinate. As printed, a 1 µm stripe would give Δν = 0.002 against the 2.78 of the plotted curve. The curves themselves follow Eq. (1), so the formula needs correcting.
- C-07: ripple period agrees for wide stripes, weakly for narrow ones.
- C-09: Fig. 3 is a by-eye likeness, with noise added to the calculation.
- C-10: the magnification ratio is 1.17, not a range; Table II prints "1.19(3) nm" for what must be µm.
- E-01: the paper says MFM showed the domain wall is about 500 nm thick. The cited work says this width "is probably limited by spatial resolution" and estimates at most 10 nm [C-007] (accepted manuscript read). The equal widths of the 500 nm stripe and the wall should not be presented as a matched comparison.
- E-02: Fig. 5(c) and (d) differ in the central dip but are alike overall.

![Line cuts across a stripe and a domain wall](figures/fig5cd.png)

*What to look at: both have two maxima near 300 around a central dip. From Fig. 5(c, d) of Burgard et al., arXiv:2608.17377v1; CC BY 4.0; cropped.*

- Also: widths are called "thicknesses"; both upper panels of Fig. 5 are labelled (b); the Fig. 2 and 4 scale bars imply calibrations differing by about 20%; no data are shown for the 200 nm stripe.

## 6. References

[38], [39], [40] and [42] support their use [C-003, C-009, C-005, C-004]. [47] contradicts the use made of it [C-007]. The abstract of [41] does not address the transition temperature [C-006, unverified]. [43]-[45] and [46] were not opened [C-010 to C-012, C-008, unverified]; Eq. (1) was checked by derivation.

## 7. Methods

- Sound: Eq. (1); SEM width metrology; magnetic versus structural comparison on the same stripes.
- Gaps: focus distance, pixel size and magnification calibration; variable mapping; film transmission, coherence and illumination; fit parameters, normalisation and residuals; film height, a stripe-free reference and a rule for choosing cuts; no data or code statement.

## 8. What would settle the open questions

1. Calibrate the magnification on the stripe pitch and report focus-to-sample distance and pixel size (smallest set, with item 2, that addresses I-1 and I-2).
2. Release the fitting code and all parameters; regenerate Table II.
3. Predict the patterns from SEM widths with no free width, including film transmission and blur, and show residuals.
4. Flat-field with a bare-crystal image; state how cuts were chosen.
5. Image a known phase step to test the phase claim.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Cr stripes imaged | established |
| B-06: both conditions show the same features | established in part |
| C-08: calculations reproduce the images | established in part |
| D-01: Fresnel limit above ≈500 nm | established in part |
| D-03: imaging principle elucidated | established in part |
| D-04: images contain phase information | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | earlier uses of the technique | 1 | Supported | none | High |
| A-02 | real-space images without Fourier inversion | 1 | Supported | none | High |
| A-03 | structure and Néel temperature | 1 | Supported | none | High |
| A-04 | actual stripe widths | 1 | Supported | none | High |
| A-05 | divergence from the zone plate magnifies | 1 | Supported | none | High |
| A-06 | magnification of 41 from two distances | 2 | Contradicted | Major | High |
| A-07 | fringe spacing for parallel illumination | 1 | Partially Supported | Minor | High |
| A-08 | magnification from the observed fringe spacing | 2 | Contradicted | Major | High |
| B-01 | the stripes were imaged | 1 | Supported | none | High |
| B-02 | wavy lines are antiphase domain boundaries | 2 | Supported | none | Medium |
| B-03 | dark-line width saturates below 500 nm | 1 | Supported | none | Medium |
| B-04 | central intensity and its structure | 1 | Partially Supported | Minor | High |
| B-05 | side ripples | 1 | Supported | none | High |
| B-06 | both conditions show the same features | 2 | Partially Supported | Major | Medium |
| B-07 | no domain lines at the structural condition | 1 | Supported | none | High |
| C-01 | Eq. (1) | 1 | Supported | none | High |
| C-02 | opaque stripes parallel to the beam | 2 | Partially Supported | Minor | Medium |
| C-03 | mapping between ν and x | 1 | Contradicted | Minor | High |
| C-04 | fitting m and D | 2 | Unsupported | Major | High |
| C-05 | Table II holds the values of the Fig. 2 fits | 1 | Contradicted | Major | High |
| C-06 | central shapes reproduced with high accuracy | 2 | Contradicted | Major | High |
| C-07 | ripple period | 2 | Partially Supported | Minor | Medium |
| C-08 | calculations reproduce the observed images | 2 | Partially Supported | Major | High |
| C-09 | two-dimensional calculations match | 2 | Partially Supported | Minor | Medium |
| C-10 | overestimate of widths and magnification | 1 | Partially Supported | Minor | High |
| D-01 | Fresnel limit above about 500 nm | 2 | Partially Supported | Major | Medium |
| D-02 | why the line width saturates | 2 | Supported | none | Medium |
| D-03 | the imaging principle is elucidated | 2 | Partially Supported | Major | High |
| D-04 | the images contain phase information | 2 | Partially Supported | Major | Medium |
| E-01 | the cited wall thickness | 2 | Contradicted | Minor | High |
| E-02 | wall and stripe profiles differ strongly | 2 | Partially Supported | Minor | High |
| E-03 | fringes around walls | 1 | Supported | none | Medium |
| E-04 | expected use for domains and walls | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. John, G. Breitenhuber, S. Wirtensohn, F. Hinterdobler, L. Gaetani, S. Savatović, J. Lucht, M. Osterhoff, M. Eckermann, T. Salditt, J. Herzen, Near-perfect efficiency in X-ray phase microtomography, arXiv:2510.27282 (2025) | full_text | confirmed |
| C-002 | C. Finot and S. Boscolo, Exploring Fresnel diffraction at a straight edge with a neural network, arXiv:2201.03431 (2022) | full_text | confirmed |
| C-003 | M. G. Kim et al., Imaging antiferromagnetic antiphase domain boundaries using magnetic Bragg diffraction phase contrast, Nature Communications 9, 5013 (2018) | full_text | confirmed |
| C-004 | A. Zeugner et al., Chemical aspects of the candidate antiferromagnetic topological insulator MnBi2Te4, Chemistry of Materials 31, 2795 (2019) | full_text | confirmed |
| C-005 | J.-Q. Yan et al., Crystal growth and magnetic structure of MnBi2Te4, Physical Review Materials 3, 064202 (2019) | full_text | confirmed |
| C-006 | D. S. Lee et al., Crystal structure, properties and nanostructuring of a new layered chalcogenide semiconductor, Bi2MnTe4, CrystEngComm 15, 5532 (2013) | abstract | unverified |
| C-007 | P. M. Sass et al., Magnetic imaging of domain walls in the antiferromagnetic topological insulator MnBi2Te4, Nano Letters 20, 2609 (2020) | full_text | confirmed |
| C-008 | J. W. Goodman, Introduction to Fourier Optics, 2nd ed., McGraw-Hill (1996) | none | unverified |
| C-009 | M. G. Kim et al., Real-space observation of fluctuating antiferromagnetic domains, Science Advances 8, eabj9493 (2022) | abstract | confirmed |
| C-010 | J. Komrska, Intensity and phase in Fresnel diffraction by a plane screen consisting of parallel strips, Optica Acta 14, 127 (1967) | metadata | unverified |
| C-011 | P. Šmíd and P. Horváth, Fresnel diffraction at an opaque strip expressed by means of asymptotic representations of Fresnel integrals, J. Opt. Soc. Am. A 29, 1071 (2012) | metadata | unverified |
| C-012 | M. Amiri and M. T. Tavassoly, Fresnel diffraction from 1D and 2D phase steps in reflection and transmission modes, Optics Communications 272, 349 (2007) | metadata | unverified |

## Appendix C: Limits of this review

- The published version (J. Appl. Phys.) was not opened (HTTP 403); findings apply to arXiv v1.
- No raw images, code or supplementary material. Pixel values come from the vector paths and page renders of the PDF.
- The detector pixel size is taken from the 2018 work on the same beamline [C-003]; it is an assumption for this experiment. The conflict at M = 41 does not depend on it, nor does the estimate from the drawn curves, which instead assumes that the line-cut pixels are the image pixels of the scale bar.
- The identification of Eq. (1) curves assumes nothing about how the authors computed them beyond their shape.
- [41], [43]-[46] were not verified for content. [38], [40], [42] were read as preprints, [47] as an accepted manuscript.
