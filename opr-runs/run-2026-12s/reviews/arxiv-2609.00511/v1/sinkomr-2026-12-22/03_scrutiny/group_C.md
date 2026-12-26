# Group C

### C-01: Membrane attenuates

**Check.** Fig. 3a: every harmonic is lower with the membrane; peak-height ratios agree with the Fig. 3b points within about 10% from 30 to 49 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3a.

### C-02: Effective thickness 41.1 nm

**Claim (verbatim).** "Fitting the transmittance spectrum yielded an effective film thickness of deff = 41.1 ± 0.9 nm, where the uncertainty represents one standard deviation estimated from the fitting residuals." (p. 4)

**Internal evidence.** The fit itself is reproducible: the 14 plotted points with Henke constants and density 3.44 g/cm3 give 41.2 nm, RMSE 0.026 [C-001]. But the residuals are structured, not random: data minus curve is +0.038 at 27.6 eV, -0.030 at 51.6 eV and +0.056 at 58.8 eV. Thickness solved point by point runs from 33.1 nm through 44.7 nm to 35.2 nm. A sigma computed from such residuals assumes a model that the data reject. Table S1 lists 15 points from 25.2 eV; Fig. 3b shows 14 from 27.6 eV.

**Literature.** The calculation uses the tabulated constants [C-001]; measured Al film constants improve on earlier tables [C-006], and constants of sputtered Mg films have been measured separately [C-005].

**Alternatives.** (i) Additive background or leakage: adding a constant c to the calculated transmittance gives d = 49.7 nm (the nominal value), c = 0.059, RMSE 0.021, a better fit than 41.1 nm (RMSE 0.026); holding d at 50 nm and fitting only c (one parameter, a constant leak fraction) already gives 0.021. (ii) Aperture clipping: a 340 um FWHM Gaussian centred on a 500 um square window puts 84% of its power inside; this would lower measured T, so correcting it would move d down to about 35 nm. Other fit windows give 37.6-43.2 nm. (iii) Flux drift between reference and sample: not measured. (iv) Density: only the product of density and thickness is constrained, as the supplement says. None of (i)-(iii) is tested.

**Standard practice.** A thickness from transmission needs a measured zero and 100% level, repeats, and an independent thickness (P-4, P-10, P-12, P-14). The supplement states that CXRO and density systematics are excluded; it does not state normalization or background systematics.

**Strongest reading.** A one-parameter fit of the plotted points returns about 41 nm. That is a fit parameter; neither its 0.9 nm error nor the 18% departure from nominal is established as a property of the membrane.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Table S1; C-001
- **Would settle it:** Repeated reference-sample-reference cycles with a blocked-beam (opaque frame) measurement, and an ellipsometry or reflectometry thickness of the same membrane.
- **Summary:** Fit reproducible, but residuals are structured and an offset at nominal thickness fits better.

### C-03: Si3N4 well reproduced

**Claim (verbatim).** "The measured transmittance of the Si3 N4 membrane was well reproduced by a model based on the CXRO optical constants." (conclusion)

**Internal evidence.** Fig. 3b: curve and points both rise with energy and lie within 0.02-0.06 of each other. In relative terms the measured/calculated ratio goes 1.84 (27.6 eV), 1.00 (37.2), 0.92 (51.6), 1.13 (58.8). The curve has one free parameter.

**Literature.** No outside comparison offered.

**Alternatives.** A monotonic rise is expected of almost any thin dielectric film over this range, so trend agreement discriminates little.

**Standard practice.** Agreement is normally judged against stated measurement uncertainties (P-2, P-11); none are given per point.

**Strongest reading.** With one fitted thickness the CXRO model follows the rise to within about 0.06 absolute, but not the shape, with 80% excess at the low-energy end.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Per-point uncertainties from repeats, showing whether the residuals exceed them.
- **Summary:** Trend agrees; shape differs systematically, by up to a factor 1.8.

### C-04: Causes of thickness difference

**Check.** A hedged list; it includes experimental uncertainty. It does not name background offset, the most direct candidate here (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged list that the evidence does not exclude.

### C-05: Fit-range robustness

**Claim (verbatim).** "This agreement supports the robustness of the fitted effective thickness against the choice of fitting range." (supp. IV)

**Internal evidence.** Dropping the high-energy points gives 40.3 nm (reproduced: 40.4 nm on 8 plotted points). The two ranges are nested and both keep the low-energy points; point-wise thickness spans 33-45 nm. Refits in this review: dropping points below 36 or 39 eV gives 42.0-42.1 nm (within 1 nm), while 27-38 eV alone gives 37.6 nm.

**Literature.** Nothing cited.

**Alternatives.** A low-energy-excluded range would test the dependence that the residuals show; it was not reported.

**Standard practice.** Vary both ends of the range (P-11).

**Strongest reading.** Removing data above 44.4 eV changes the result by under 1 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 3b
- **Would settle it:** Fits over several windows including ones starting at 37 eV.
- **Summary:** Only the high end of the range was varied.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
