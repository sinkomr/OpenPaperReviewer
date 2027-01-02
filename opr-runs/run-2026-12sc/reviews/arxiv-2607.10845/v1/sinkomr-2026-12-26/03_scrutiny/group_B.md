# Group B: Jupiter-based PWV calibration

### B-01: First on-sky calibration model

**Claim (verbatim).** "We present the first on-sky responsivity calibration model for GroundBIRD" (Abstract)

**Internal evidence.** The paper says Ref. 28 measured Moon responsivities but found no single relation with PWV.

**Literature.** The commissioning paper shows Moon and Jupiter maps but no responsivity [C-006]; Ref. 16 models resonance frequency against PWV, not responsivity [C-001]. Ref. 28 was not found [C-008, unverified].

**Alternatives.** An internal or thesis-level model may exist; this cannot be excluded without Ref. 28.

**Standard practice.** Priority claims are checked against the collaboration’s earlier work.

**Strongest reading.** No earlier published GroundBIRD responsivity model was found.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-001
- **Summary:** No earlier GroundBIRD responsivity model was found; the thesis with earlier Moon data could not be opened.

### B-02: First characterization against PWV

**Claim (verbatim).** "the first empirical characterization of detector responsivity as a function of precipitable water vapor (PWV)." (Abstract)

**Internal evidence.** Sect. 4.1: the study in Ref. 28 "showed that the responsivity varies substantially with observing conditions and cannot be described by a single empirical relation to atmospheric PWV".

**Literature.** Ref. 28 not opened [C-008].

**Alternatives.** "Characterization" may mean a working relation, which the earlier study did not obtain.

**Standard practice.** State priority relative to the earlier thesis.

**Strongest reading.** The first Jupiter-based responsivity–PWV relation for GroundBIRD.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. 4.1
- **Would settle it:** Reword as the first relation from Jupiter observations.
- **Summary:** The paper itself says an earlier thesis examined Moon responsivity against PWV.

### B-03: 30% decrease with PWV

**Claim (verbatim).** "Over the PWV range sampled by the observations (∼1.8–4.4 mm), the array responsivity decreases by ∼ 30%." (Sect. 3.3; Abstract; Sect. 5)

**Internal evidence.** From the Fig. 3 raster: R = 34.65 at 1.81 mm and 24.85 at 4.40 mm, a 28% fall; the fitted line gives 26%. A fit to all eight points (to 6.85 mm) gives 34.1 → 24.2, also about 29%, with slope −1.95 ± 0.37 mrad/K/mm (5σ).

**Literature.** Ref. 16 finds resonance frequency shifting with PWV in the same instrument [C-001]; fixed-tone phase then loses linearity [C-004].

**Alternatives.** Opacity-correction error: the whole correction changes by only about 5% over this range (Fig. 5 to Fig. 6 ratio), far below 28%. Beam width: ~3% (A-12). Focal-plane temperature: more than 100 times smaller effect than PWV [C-001]. Date confounding with eight epochs is not tested but has no visible mechanism.

**Standard practice.** Eight epochs in one month, one array (P-8).

**Strongest reading.** Array responsivity of the 12 KIDs falls by roughly 30% from the driest to the wettest nights of February 2024. Note that the sampled range is in fact 1.8–6.85 mm; 4.4 mm is the fitted range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Data fall from 34.7 to 24.9 mrad/K (28%) and the trend is reproduced from the plotted points.

### B-04: Linear PWV model

**Claim (verbatim).** "is well described by a linear PWV-dependent model under typical observing conditions." (Abstract; Sect. 3.3)

**Internal evidence.** Weighted refit of the five points: 40.8 ± 2.4, −3.4 ± 1.0, χ²ν = 0.34, matching the paper.

**Literature.** None needed.

**Alternatives.** With five points and errors this large a line cannot be distinguished from an exponential or other smooth form.

**Standard practice.** No held-out epoch tests the model (P-6). The error bars are detector-to-detector scatter, not the uncertainty of the median, so χ² below 1 says little about goodness of fit.

**Strongest reading.** A linear relation is consistent with the data; it is a convenient description, not a tested functional form.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** A straight line fits the five points (reduced chi-square 0.34), and in fact all eight (0.69).

### B-05: Fit parameters and correlation

**Claim (verbatim).** "The linear fit yields an intercept of R0 = 40.8 ± 2.4 mrad/K and a slope of α = −3.4 ± 1.0 mrad/K/mm." (Sect. 3.3)

**Internal evidence.** Recomputed: 40.76 ± 2.38, −3.43 ± 0.96, r = −0.90, ρ = −0.90; an unweighted fit gives t = −3.6 on 3 degrees of freedom (p = 0.036). Removing the 4.4 mm point gives −2.6 ± 1.7, so significance within the five-point subset rests on that point.

**Literature.** None needed.

**Alternatives.** The values depend strongly on the cut: all eight points give 37.6 ± 1.5 and −1.95 ± 0.37 (B-06).

**Standard practice.** PWV uncertainties are not said to enter the fit.

**Strongest reading.** The quoted values are correct for the five-point subset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Intercept, slope, chi-square, r, rho and p reproduce from the plotted points.

### B-06: Break above 4.4 mm

**Claim (verbatim).** "Above this value, the responsivity shows systematic deviations from the low-PWV trend" (Sect. 3.3)

**Internal evidence.** Extrapolating the five-point fit, with its covariance, the points at 5.15, 5.33 and 6.85 mm deviate by 1.2, 1.2 and 1.8σ. All eight points fit one line with χ²ν = 0.69 (−1.95 ± 0.37). The test of whether the three extra points need a separate line gives F(3,3) = 3.1, p = 0.19 (independent of the error scale). The Jupiter fit of Fig. 6 is itself a single line through all eight (abscissa linear in PWV), reproduced here as −0.40 ± 0.07 mrad/K².

**Literature.** A nonlinear fixed-tone response at high loading is physically expected [C-004], so a break is plausible; these data do not show it.

**Alternatives.** Chance: three points on one side of an extrapolation whose own uncertainty is 2.9–4.4 mrad/K there. The cut was placed after seeing the data (the text calls 4.4 mm the highest point consistent with the trend).

**Standard practice.** A validity limit needs a pre-stated criterion or a model comparison (P-9).

**Strongest reading.** A flattening above 4.4 mm is possible but not established; a single shallower line describes 1.8–6.85 mm equally well. The text says the limit is not a precise transition, but the conclusions still use it as the validity range, and the slope changes from −3.4 to −1.95 with the choice (26.0 against 29.2 mrad/K at 4.3 mm, 12%).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 6
- **Would settle it:** More epochs above 4.4 mm, or a comparison of linear, broken and exponential models with stated criteria.
- **Summary:** The three high-PWV points lie 1.2–1.8 sigma from the extrapolated line, and one line fits all eight points.

### B-07: Precision better than 20%

**Claim (verbatim).** "The Jupiter-based calibration achieves a precision better than 20% under typical observing conditions" (Abstract; Sect. 3.3; Sect. 5)

**Internal evidence.** The five-point fit uncertainty at 4.3 mm is 8%; adding 0.7 mm of hourly PWV variation (×3.4 mrad/K/mm, about 9%) gives about 12%. Sect. 3.3 says "statistical uncertainty"; abstract and conclusions drop the word. Not included: choice of fit range (12% at 4.3 mm, B-06), uncorrected radiometer calibration, bandpass, map-fit systematics, per-KID F_k scatter (about 9%). "Typical" PWV, 4.3 mm, is at the edge of the adopted range, so a large share of nights would lie outside it.

**Literature.** Ref. 16 gives the 4.3 mm mean and 0.7 mm hourly fluctuation, and says the on-site radiometer is subject to calibration uncertainty and was corrected against an external station [C-001]. The present paper does not say whether its PWV values are corrected.

**Alternatives.** Agreement of five points with a line fitted to them does not measure accuracy on new data.

**Standard practice.** A calibration accuracy claim normally has a budget and a check on an independent source or held-out data (P-2, P-6).

**Strongest reading.** The fitted relation has a statistical precision of about 10% (about 15% with PWV and flat-field scatter added in quadrature) inside the fitted range. This is what "precision" claims, and Sect. 3.3 calls it a statistical uncertainty. Absolute accuracy is not established and is not claimed; the systematic terms are a caveat.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sect. 3.3, Fig. 3; C-001
- **Summary:** Holds as a statistical fit precision (Sect. 3.3, Fig. 3); it is not an accuracy, with no systematic budget or independent test.

### B-08: Campaign PWV

**Check.** Ref. 16 reports a mean PWV of 4.3 mm from July 2023 to August 2024 with a typical hourly fluctuation of 0.7 mm [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Matches the cited systematics paper.

### B-09: Methodology validated

**Claim (verbatim).** "The analysis focuses on developing and validating a calibration methodology on this restricted subset of detectors" (Abstract; Sect. 3.3)

**Internal evidence.** The argument offered is that the trend exceeds the detector scatter. All data used to test are those used to fit. Sect. 3.3 lists Venus, Saturn and skydips as future validation, and Sect. 5 speaks of further validation.

**Literature.** None needed.

**Alternatives.** A trend larger than the scatter shows detection of a dependence, not correctness of the calibration.

**Standard practice.** Validation needs data outside the fit (P-6).

**Strongest reading.** A calibration procedure was developed and shown to yield a consistent PWV dependence on 12 KIDs of one array.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sect. 3.3, Sect. 5
- **Would settle it:** Calibrate one or more held-out scans with the model and compare the recovered Jupiter temperature.
- **Summary:** A methodology is developed; no independent test validates it.

### B-10: Change of operating point

**Claim (verbatim).** "the responsivity is not constant but instead varies with atmospheric conditions through changes in the detector operating point." (Sect. 5)

**Internal evidence.** Trend in Fig. 3; no resonance-frequency or quality-factor data are shown for these scans.

**Literature.** Ref. 16 shows resonance frequency moving with PWV in this instrument [C-001]; fixed-tone phase response depends on detuning [C-004].

**Alternatives.** Opacity correction, beam and thermal drift are each too small (see B-03). Changes of quasiparticle lifetime and quality factor are part of "operating point".

**Standard practice.** Plotting R against measured detuning at each tuning would show the mechanism directly.

**Strongest reading.** The dependence on atmosphere is most plausibly an operating-point effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-004
- **Summary:** The ordinary mechanism for fixed-tone KIDs; the detuning itself is not shown here.

### B-11: Ten-minute loading variation

**Claim (verbatim).** "By extrapolating the measured one-hour PWV stability to the nominal 10-minute tuning cycle, we estimate an atmospheric-loading variation of ∼ 1.2 K." (Sect. 4.3)

**Internal evidence.** 3 K × sqrt(10/60) = 1.2 K; linear scaling would give 0.5 K. Fig. 6 implies about 4.9 K/mm for Jupiter abscissae, so 0.7 mm would be 3.4 K rather than 3 K.

**Literature.** Ref. 16 gives a one-hour standard deviation of 0.7 mm and no 10-minute value [C-001].

**Alternatives.** Atmospheric PWV spectra are often steeper than a random walk, giving smaller short-term variation.

**Standard practice.** Measure the 10-minute standard deviation from the 17 s radiometer data.

**Strongest reading.** The 10-minute variation is of order 0.5–1.2 K, still far above Jupiter’s 50 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sect. 4.3; C-001
- **Would settle it:** Compute it directly from the PWV record.
- **Summary:** The number follows only for square-root-of-time scaling, which is not stated or shown.

### B-12: Venus and Saturn predictions

**Check.** Venus’s angular diameter ranges from about 10 to 66 arcsec, a factor of about 40 in solid angle, so one percentage is not testable without a date. The claim would be testable with the epoch, angular diameter and brightness temperature assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sect. 3.3
- **Would settle it:** State epoch, diameters and brightness temperatures.
- **Summary:** No observing epoch is given, and the Venus signal varies by more than an order of magnitude with its distance.

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09
- Registry changes made in this phase: none
