# Phase 3: Group B, Optical emission spectroscopy

### B-01: The Cu window overlaps Sr I emission, the ratio is not

**Claim (verbatim).** "we demonstrate that in-situ OES functions as a cation-selective real-time sensor" (Introduction)

**Internal evidence.** The sensor is the ratio of a 496.6 nm feature to a 522.3 nm feature. Its specificity is asserted from a database assignment (B-02). Only per-condition averages are shown; no signal against time during a growth is given, so "real-time" operation is not demonstrated. No calibration against measured composition exists.

**Literature.** Sr I lines at 522.2 nm and 525.7 nm appear in an Sr ablation plume [C-001]. Line ratios depend on excitation temperature [C-014].

**Alternatives.** Changes in excitation temperature with fluence, self-absorption, and Sr I blend weight each change the ratio at fixed composition. None is excluded.

**Strongest reading.** A time-integrated ratio of two plume emission features differs between some spot settings.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2d, 2e; C-001; C-014
- **Would settle it:** Re-fit using Cu I lines free of Sr (510.55, 578.2 nm), a Boltzmann-plot temperature per setting, and calibration against RBS film composition.
- **Summary:** The Cu window overlaps Sr I emission, the ratio is not calibrated to composition, and no time series is shown.

### B-02: The 522 nm feature coincides with a tabulated Sr I line and

**Claim (verbatim).** "The peaks observed at 496.6 and 522.3 nm were assigned to Sr I and Cu I, respectively" (Methods; Sec. 2.2)

**Internal evidence.** In Fig. 2a the starred "Cu I" feature is a cluster of several components about 2 nm wide, not a single line. The axis of Fig. 2a reads about 1.2 nm high against known lines (the starred Sr I line near 497.4 for 496.2 nm). After that offset the neighbouring feature marked "Cu I" near 527 nm falls at about 525.7 nm, an Sr I line.

**Literature.** Cu I has lines at 521.82 and 522.01 nm [C-002], so part of the feature is plausibly Cu. An Sr ablation spectrum lists Sr I at 522.2 (4d5p 3P1 - 5s4d 3D1), 523.8 and 525.7 nm [C-001]. The NIST database could not be opened in this run, so relative line strengths are not compared.

**Reply for the authors.** Cu I 515.3 nm and other Cu lines appear in Fig. 2a, so some Cu I 521.8 nm emission is expected in the window. That makes the feature a blend; it does not give the Sr share.

**Alternatives.** The "Cu" integral may hold a large and condition-dependent Sr fraction. Nothing in the paper measures it.

**Standard practice.** Choose isolated lines, or deconvolve and show the components (P-24). Cu I 510.55 and 578.2 nm are visible in the same spectra.

**Strongest reading.** The 522 nm feature contains Cu I emission blended, to an unknown degree, with Sr I.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2d; C-001; C-002
- **Would settle it:** Spectrum of an Sr-only target (for example SrTiO3 or SrO) at the same settings, showing what appears in the 521-524 nm window; or re-analysis with Cu I 510.55/578.2 nm.
- **Summary:** The 522 nm feature coincides with a tabulated Sr I line and is visibly composite, so it is not shown to be a Cu signal.

### B-03: Fig. 2d is sampled every 0.27 nm with a line about 1.2 nm

**Claim (verbatim).** "The optical resolution, defined as the full width at half maximum (FWHM), was approximately 0.1 nm" (Methods; Section S1)

**Internal evidence.** The data points of Fig. 2d are spaced about 0.27 nm (15 points over 494.75-498.5 nm). A resolution of 0.1 nm FWHM needs a spacing of roughly 0.05 nm or less; with 0.27 nm sampling the effective resolution cannot be better than about 0.5 nm. The plotted line has FWHM about 1.2 nm (reading uncertainty 0.2 nm). Plasma broadening could widen a line, but cannot change the sampling.

**Alternatives.** The plotted data may have been rebinned; the paper says nothing of this.

**Effect on conclusions.** The emission ratio is formed from integrated Voigt areas (Sec. 2.2), which do not use the stated number; correcting it changes no result by itself. The blend it bears on is judged in B-02.

**Strongest reading.** The effective resolution of the analysed spectra is of order 0.5-1 nm, which is why blends (B-02) matter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Methods
- **Would settle it:** The measured width of a calibration-lamp line with this spectrometer and fibre, and the raw pixel data.
- **Summary:** Fig. 2d is sampled every 0.27 nm with a line about 1.2 nm wide, which a 0.1 nm resolution of this record cannot produce.

### B-04: The image-mode fall is clear; the focus-mode rise rests on

**Claim (verbatim).** "fSr/fCu shows an overall increase with spot area in the focus mode and decreases in the image mode" (Sec. 2.2; Abstract; Fig. 2e)

**Internal evidence.** Read from Fig. 2e: focus 1.90+/-0.12, 1.90+/-0.08, 1.84+/-0.05, 2.25+/-0.25; image 2.25+/-0.13, 1.61+/-0.18, 1.51+/-0.15, 1.34. The first three focus points are flat within 1 SD. The rise is carried by the 3.6e-2 point alone, about 1.3-1.6 SD(single run) above the others; with n >= 10 the standard error is smaller (about 0.08), so that point does differ. The image-mode drop, 2.25 to 1.34, is well outside the scatter. The values are of the ratio of two features whose identity is in question (B-02).

**Alternatives.** A single function of area (or fluence) rising to a maximum near 3.6-5.3e-2 cm2 fits all eight points (see B-07).

**Strongest reading.** The feature ratio is flat from 2.7 to 3.1, higher at 3.6 and 5.3, and falls from 5.3 to 21.3e-2 cm2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** Focus-mode points between 3.1 and 5.3e-2 cm2, and image-mode points below 5.3, to overlap the two area ranges.
- **Summary:** The image-mode fall is clear; the focus-mode rise rests on one of four points.

### B-05: Seven points carry bars; the 21.3 point shows none, and

**Claim (verbatim).** "The data are presented as mean ± standard deviation (SD) from at least ten independent deposition runs for each laser spot condition" (Fig. 2e caption; Methods)

**Internal evidence.** The 21.3e-2 point has no visible error bar (an SD below about 0.02, far below the 0.05-0.25 of the others, or omitted). Individual run values and exact n are not given.

**Strongest reading.** Replicated OES means for at least seven conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e caption; Methods
- **Would settle it:** A table of per-run ratios and n for each condition.
- **Summary:** Seven points carry bars; the 21.3 point shows none, and run-to-run values are not given.

### B-06: Both features come from one exposure, so exposure time

**Claim (verbatim).** "the common intensity scaling associated with integration time cancels in their ratio, provided that the detector response remains linear" (Section S1)

**Check.** Correct as stated, with its stated condition. It does not remove excitation or blend effects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Section S1
- **Summary:** Both features come from one exposure, so exposure time divides out.

### B-07: The two modes cover non-overlapping areas, so the data are

**Claim (verbatim).** "The opposite trends show that the plume composition is not set by spot area alone" (Sec. 2.2)

**Internal evidence.** Focus spans 2.7-3.6e-2 cm2, image 5.3-21.3e-2 cm2. No area is measured in both modes. The eight ratios (1.90, 1.90, 1.84, 2.25, 2.25, 1.61, 1.51, 1.34) rise then fall in area.

**Alternatives.** A maximum in fluence dependence (excitation temperature, ablation regime, plume screening); different intensity profiles of a focused beam and a projected aperture. Neither is tested. A two-mode comparison at equal area and different aspect ratio would separate shape from area.

**Strongest reading.** The data do not distinguish a shape effect from a non-monotonic area (fluence) effect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e, spot areas in Methods
- **Would settle it:** Spots of equal area and fluence but different aspect ratio.
- **Summary:** The two modes cover non-overlapping areas, so the data are also a single non-monotonic function of area.

### B-09: The two upper levels differ by about 1.8 eV, so modest

**Claim (verbatim).** "The ratio of the integrated peak intensities, fSr/fCu, serves as an emission-based descriptor of the cation balance in the plume" (Sec. 2.2)

**Internal evidence.** The paper itself says OES is a plume-state indicator, not a flux measurement (Sec. 2.1), but then reads the ratio as cation balance.

**Literature.** Intensity ratio of two lines: I ∝ N (gA/lambda) exp(-E_u/kT)/U(T) [C-014]. Cu I 521.8 nm: E_u = 3.817 eV + 2.375 eV = 6.19 eV [C-002]. Sr I 496.2 nm (5s5d): E_u about 4.35 eV (recalled level value, not verified here). Then, neglecting U(T), ln(fSr/fCu) = const + (E_Cu - E_Sr)/kT, and dln R/dln T = -(1.84 eV)/kT: -1.8 at kT = 1 eV, -3.7 at 0.5 eV. The observed 2.25 to 1.34 (ln = 0.52) corresponds to a temperature change of about 14 % (0.5 eV) to 30 % (1 eV), to first order. The fluence changes by a factor of 8.

**Alternatives.** Temperature, as above; ionization balance; self-absorption. None is measured.

**Strongest reading.** fSr/fCu describes plume emission; its relation to Sr/Cu number ratio is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 2e; C-014; C-002
- **Would settle it:** Excitation temperature from a multi-line Boltzmann plot at every setting, and correction of the ratio.
- **Summary:** The two upper levels differ by about 1.8 eV, so modest temperature changes reproduce the whole observed variation.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-09
- Registry changes made in this phase: none
