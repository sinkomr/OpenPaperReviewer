# Phase 3: Group B, XMCD-STXM imaging and analysis

### B-01: ZFC bubble domains 75-165 K

**Claim (verbatim).** "Under zero-field-cooled (ZFC) conditions, we observe robust bubble-domain phases from 75 – 165 K" (Abstract)

**Internal evidence.** The raw XMCD images at 75, 120 and 165 K show small dark patches on a lighter background, most clearly in the thicker parts of the field of view. The thresholded maps show irregular, often elongated minority regions covering 13-34 % of folds 1-3 (my pixel count of Fig. 3e). No shape measure (circularity, aspect ratio) or topological information is given. The same states carry a large net magnetisation (B-11), and the images are processed with undisclosed parameters (B-08).

**Literature.** Zero-field bubble or skyrmion states in FGT are known (C-001, C-002, C-003, C-008), so the observation is credible.

**Alternatives.** Cooling in a residual field (which favours isolated minority domains over stripes); pinning-dominated irregular domains in a defective film; threshold-generated blobs in noisy images. None is excluded.

**Standard practice.** Demagnetised reference state at a verified zero field, repeated cool-downs, shape statistics (P-4, P-6, P-10).

**Strongest reading.** After cooling at the instrument's nominal zero field, the film holds irregular sub-micrometre reversed domains in an otherwise magnetised background at 75, 120 and 165 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-e, Fig. 3a, 3c-e
- **Would settle it:** Repeat cool-downs after degaussing with a measured residual field, including small deliberate fields of both signs.
- **Summary:** Irregular minority domains are seen, in partly magnetised states; a robust zero-field bubble phase is not yet isolated.

### B-02: Same phase across n = 1 to 5

**Claim (verbatim).** "and across different number of folds of the multilayer [FGT/ Bi2 Te3 ]n heterostructure (n = 1 to 5)" (Abstract)

**Internal evidence.** Thresholded maps and size statistics are shown for n = 1-3 only, and n = 3 holds only 6-8 domains per map in my count. For n = 4 and 5 the support is the small raw images of Fig. 2, where I cannot tell bubbles from other textures, and hysteresis loops that contain no spatial information.

**Literature.** No external source bears on this.

**Alternatives.** Contrast grows with n while noise does not, so the visibility of a texture differs between regions.

**Standard practice.** The same analysis for every region claimed (P-5).

**Strongest reading.** Similar irregular domains in regions with n = 1-3; n = 4, 5 not analysed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 3d,e
- **Would settle it:** The Fig. 3d,e analysis for n = 4 and 5.
- **Summary:** Domain analysis is shown for n = 1-3, not 4-5.

### B-03: No change in size or density

**Claim (verbatim).** "these domain textures remain remarkably similar across all thicknesses measured, with no discernible changes in domain size or areal density" (p. 8)

**Internal evidence.** No areal density is reported, for any region. From Fig. 3e (600 dpi render), the area fraction of the zero-field minority domains is 0.13-0.18 for n = 1, 0.20-0.24 for n = 2 and 0.31-0.34 for n = 3: it roughly doubles from n = 1 to 3 at all three temperatures. Connected-component counts per unit area vary by about a factor of two with no monotonic trend. Median areas in Fig. 3d are 0.02-0.05 µm² with very wide spreads.

**Literature.** No external source bears on this.

**Alternatives.** Per-image thresholds could themselves set the area fraction.

**Standard practice.** Density and area fraction with uncertainties for each region (P-5, P-6).

**Strongest reading.** Domain areas in n = 1-3 overlap within their broad distributions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, 3e
- **Would settle it:** Tabulated number density, area fraction and median size for n = 1-5.
- **Summary:** Sizes overlap, but the minority area fraction in the paper's own maps rises about twofold from n = 1 to 3 and no density is reported.

### B-04: Amplitude linear in n

**Check.** The five points (about 0.48, 0.81, 1.21, 1.60, 1.92) lie on a straight line within their error bars; the meaning of the error bars is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The plotted amplitudes are linear in fold number.

### B-05: Columnar bubbles and interlayer coupling

**Claim (verbatim).** "This behavior indicates ferromagnetic coupling between FGT layers across the [FGT/Bi2 Te3 ]n superlattice, likely mediated by long-range dipolar interactions." (p. 8)

**Internal evidence.** Fig. 3b plots the saturated amplitude, in which every copy is magnetised by the applied field whether or not the copies are coupled. It carries no information about whether domains in different copies sit above one another.

**Literature.** No source is cited.

**Alternatives.** Independent domain patterns in each copy would also give a saturated amplitude proportional to n, and would give a larger projected area of dark features with n (as Fig. 3e shows, B-03).

**Standard practice.** Compare domain contrast with n times the single-sheet value, or compare patterns across a fold edge (P-7).

**Strongest reading.** Each copy contributes equally to the saturated XMCD signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 3b
- **Would settle it:** Domain contrast amplitude (as a fraction of the saturated step) against n, and pattern continuity across fold edges.
- **Summary:** A saturated-amplitude line cannot show columnar domains or interlayer coupling.

### B-06: Field-driven evolution

**Check.** The image sequence and the averaged loops show saturation and then reversal through non-uniform states between about 40 and 60 mT. The text calls these panels Fig. 2f-h, which do not exist.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. 3a
- **Summary:** The images show the reversal sequence described.

### B-07: No stripe domains

**Claim (verbatim).** "throughout the entire out-of-plane field hysteresis loop, no transition to stripe-domain phases is observed at any field value or temperatures studied" (p. 9)

**Internal evidence.** At 165 K no periodic stripe pattern is visible. Fields sampled are discrete, and the ±50 mT maps (Fig. 3e iv, v) show large elongated, connected regions that are not bubbles. The 75 and 120 K sweeps are only in the missing supplement.

**Literature.** No external source bears on this.

**Alternatives.** Stripes may not develop if coercivity exceeds the field range where they would be the equilibrium state.

**Standard practice.** Show all temperatures (P-5).

**Strongest reading.** No stripe array at the imaged fields at 165 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 3e
- **Would settle it:** The 75 and 120 K image sequences.
- **Summary:** True of the 165 K images; other temperatures not supplied.

### B-08: Reliable domain identification

**Claim (verbatim).** "This procedure enables reliable identification of individual domains, which are then used to construct domain-size distributions as a function of temperature and effective magnetic thickness." (p. 10; Methods p. 25)

**Internal evidence.** The original image in Fig. 3c is dominated by pixel noise; median blur and non-local-means denoising then shape what is thresholded, with thresholds 'selected individually by comparison' by eye. Kernel sizes, strengths and thresholds are not given in the main text, which refers to S.I.VII-IX (p. 10, p. 25); these were not available and could hold the validation. At 40 nm per pixel, the 5th-percentile areas (about 0.007-0.02 µm²) are roughly 4-12 pixels.

**Literature.** The cited OpenCV reference is the library, not a validation.

**Alternatives.** Smoothing plus thresholding of noise alone produces blobs of a characteristic size set by the filters.

**Standard practice.** Run the pipeline on a saturated-state image as a null, vary filters and thresholds, and report the change (P-6, P-10).

**Why not a verdict on the method.** The evidence for reliability is placed in the missing supplement.

**Strongest reading.** The pipeline outlines the larger dark patches visible in the raw data.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 25, Fig. 3c-e
- **Would settle it:** The same pipeline applied to saturated images, and size statistics over a range of filter and threshold settings.
- **Summary:** Reliability cannot be judged: no null or robustness test in the main text, and S.I.VII-IX were not available.

### B-09: No systematic dependence of sizes

**Claim (verbatim).** "we observe no systematic dependence of the domain-size distribution on either the number of heterostructure repeats or temperature" (p. 10; Fig. 3d)

**Internal evidence.** Boxes for n = 1-3 overlap widely and medians show no monotonic trend. The n = 3 box at 165 K is collapsed to one value, which indicates very few domains. Numbers of domains per box are not given; the caption says 160 K where the axis and text say 165 K.

**Literature.** No external source bears on this.

**Alternatives.** Wide distributions and a filter-set size scale can hide real trends.

**Standard practice.** Counts per box and a stated test (P-6).

**Strongest reading.** No trend is detectable within the present scatter for n = 1-3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Domain counts and the statistical analysis of SI.VIII.
- **Summary:** No trend is visible, with unknown counts and little power.

### B-10: Diameter of order 100 nm

**Check.** Median areas of 0.020-0.036 µm² correspond to equivalent-circle diameters d = 2·sqrt(A/π) = 160-214 nm, which is of order 100 nm. A number with its spread would be more useful.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Median equivalent diameters are about 0.2 µm, of the stated order.

### B-11: Zero-field cooling

**Claim (verbatim).** "At each temperature, the sample was cooled from 300 K without any external field (zero-field-cooled, ZFC)." (p. 7)

**Internal evidence.** The ZFC starting points in Fig. 3a lie well above the midpoint of each loop: about 0.78, 0.85, 0.80, 0.73 and 0.59 of the way from the lower to the upper remanent level for n = 1-5 (±0.05), i.e. M/Ms of roughly +0.2 to +0.7. Independently, the ZFC maps of Fig. 3e have minority area fractions of 0.13-0.34, i.e. M/Ms ≈ 1 - 2f = +0.3 to +0.7, at all three temperatures and with the same sign. A demagnetised state cooled through TC in zero field would be expected near M = 0 over a region many domains wide. The field source is four rotated permanent magnets, and no residual-field value is given.

**Literature.** Ref. 27 (C-003) shows that in FGT a field-cooling field of only 10-25 mT produces disordered skyrmion arrays, whereas zero-field cooling gives labyrinth stripes.

**Alternatives.** A residual field of a few mT or more near TC; or an intrinsic bias such as exchange bias from an oxide, which the Fig. 3a loops are too coarse to test.

**Standard practice.** Measure the field at the sample, degauss, and show that opposite residual signs give equivalent states (P-4).

**Strongest reading.** No field was intentionally applied during cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3e
- **Would settle it:** Hall-probe value of the residual field, and ZFC images after degaussing or with the magnets set to cancel it.
- **Summary:** All ZFC states are strongly net-magnetised with one sign, which points to a bias field during cooling.

### B-12: Resolution

**Claim (verbatim).** "The X-ray resolution limit was 20 nm, resulting from focusing from a Fresnel zone plate" (Methods p. 24)

**Internal evidence.** The focusing optic may give 20 nm, but the images were taken with a 40 nm step, so features with period below 80 nm are not sampled (Nyquist), and filtering reduces resolution further.

**Literature.** Sampling theorem; no paper-specific source.

**Alternatives.** Not applicable.

**Standard practice.** State the effective image resolution (P-6).

**Strongest reading.** Optics limit 20 nm; image resolution no better than about 80 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7 caption of Fig. 2, p. 24
- **Would settle it:** A statement of effective resolution after processing.
- **Summary:** The 40 nm step limits image resolution to about 80 nm or worse.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05, B-11
- Registry changes made in this phase: none
