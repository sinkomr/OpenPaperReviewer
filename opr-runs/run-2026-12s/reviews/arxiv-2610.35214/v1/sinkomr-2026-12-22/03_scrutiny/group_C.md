# Group C: Photoluminescence thermometry

### C-01: Continuous redshift

**Claim (verbatim).** "the neutral-exciton XA0 emission redshifts continuously with temperature" (Abstract)

**Internal evidence.** Fig. 3(b) falls monotonically from 2.052 eV at 5 K to 1.648 eV at 1273 K; flat within reading error below about 50 K.

**Literature.** Expected for a semiconductor gap.

**Alternatives.** None material.

**Standard practice.** Adequate. (P-14)

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Fitted E0 falls monotonically from 2.052 eV to 1.648 eV.

### C-02: Pässler description

**Claim (verbatim).** "The data are excellently described by the Pässler model [26, 27]" (Results, p. 7; Abstract)

**Internal evidence.** Evaluating Eq. (2) with the printed parameters at digitized points (reading ±2 meV): residuals −9 meV at 120–145 K, +12 to +13 meV at 298–373 K, −7 to −14 meV at 573–923 K, +22 meV at 1273 K. They change sign in long runs, so they are model or calibration error, not scatter. The fit is good to about 1% of the total shift.

**Literature.** Model forms [26, 27] not opened.

**Alternatives.** Temperature-scale error at the cryostat/heater join, peak-fit bias from the low-energy tail (arrows in Fig. 3a sit slightly above the apparent maxima at 1023–1273 K, ±10 meV), or self-heating.

**Standard practice.** A residual plot (P-16). (P-9, P-16)

**Strongest reading.** Eq. (2) reproduces the trend with 8 meV rms and local errors up to about 22 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Eq. (2)
- **Would settle it:** A residual plot, and an independent temperature check in the 300–900 K region.
- **Summary:** Residuals are systematic, from −14 to +13 meV over long runs and +22 meV at 1273 K.

### C-03: Pässler parameters

**Claim (verbatim).** "E0 (0) = 2.0491 ± 0.0036 eV, α = (3.741 ± 0.069) × 10−4 eV/K, Θ = 280.1 ± 28.8 K, p = 4.04 ± 2.23" (Results, p. 7)

**Internal evidence.** The printed values reproduce the plotted curve (e.g. 1.626 eV at 1273 K).

**Literature.** No outside test.

**Alternatives.** Correlation of Θ and p is acknowledged.

**Standard practice.** Formal errors assume random residuals (C-02) and no temperature uncertainty. (P-3, P-4)

**Strongest reading.** These are the best-fit values for this dataset; their errors are lower bounds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The printed parameters reproduce the plotted curve.

### C-04: Agreement with [7]

**Claim (verbatim).** "These are consistent with previously reported values for encapsulated WS2 [7]" (Results, p. 7)

**Internal evidence.** Differences: α by 3.9σ, Θ by 2.8σ, p within error.

**Literature.** [7] (C-001) did not fit them: it took parameters "previously reported for WS2", adjusted E0(0) = 2.047 eV and checked them up to ∼900 K.

**Alternatives.** Curves from the two sets differ by 14 meV at 300 K and 7 meV at 1000 K.

**Standard practice.** Compare curves, or parameters with covariance. (P-12, P-13)

**Strongest reading.** The two curves agree to within about 40 K equivalent; the parameters do not all agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p. 7
- **Would settle it:** Overlay both curves with the difference in kelvin.
- **Summary:** [7] used literature parameters (α 3.47e-4, Θ 200.89 K, p 2.35) that differ by up to about 4σ, though the curves lie within ~14 meV.

### C-05: Model comparison

**Check.** SI S3 was not available. Would settle it: the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; SI S3 not available
- **Summary:** Evidence is only in the missing supplement.

### C-06: PL thermometer

**Claim (verbatim).** "The inversion of Eq. (2) allows the temperature to be read directly from the measured E0 , providing a model-based, contact-free thermometer" (Results, p. 7)

**Internal evidence.** Inversion needs dE0/dT: from Eq. (2) it is 0.008 meV/K at 40 K and 0.001 at 20 K, against a 5 meV linewidth. The paper says sensitivity degrades below about 40 K (p. 9) and that calibrations are sample-specific (p. 7). No held-out data, second sample or cooling run tests it (P-19). The calibration temperature has no stated uncertainty (P-4).

**Literature.** [7] (C-001) reports that annealing changes the cryogenic spectra (redshifts, then defect lines near 1100 K).

**Alternatives.** Strain or disorder after annealing shifts E0(0); 1 meV is about 3 K.

**Standard practice.** Validation on an independent run. (P-4, P-18, P-19, P-20)

**Strongest reading.** A calibration curve for this flake that can be inverted above roughly 80 K to within tens of kelvin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** Blind temperature readings on a second run and a second flake against the heater or blackbody value.
- **Summary:** Calibrated on one sample and one thermal history, not validated, and without sensitivity below about 40 K.

### C-07: Lower limit by resolution

**Check.** No spectrometer resolution or resulting temperature limit is stated. By Eq. (2) the sensitivity itself vanishes at low T, which the Discussion says. Would settle it: repeated-fit scatter of E0 at 5–80 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Summary:** No resolution is given and no limit is derived.

### C-08: 21 K uncertainty

**Claim (verbatim).** "The root-mean-square deviation of the Pässler fit residuals is 7.9 meV, corresponding to a temperature uncertainty of ∼ 21 K in the high-temperature (linear) regime" (Results, p. 7; Conclusion)

**Internal evidence.** 7.9 meV / 0.374 meV/K = 21 K is correct. Residuals convert to −35 K near 350 K, +36 K near 620–820 K and −60 K at 1273 K (digitized ±2 meV, ±5 K).

**Literature.** None.

**Alternatives.** Heater calibration error is not included; no value is given.

**Standard practice.** Uncertainty from independent readings plus calibration (P-4). (P-4, P-16)

**Strongest reading.** The rms departure of this dataset from its own fit is 21 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Eq. (2)
- **Would settle it:** Prediction error on independent data, with the heater calibration uncertainty added.
- **Summary:** It is an in-sample rms; local errors reach ~35 K over hundreds of kelvin and ~60 K at 1273 K.

### C-09: Monotonic broadening

**Check.** Fig. 3(c) rises to about 143 meV at 1173 K and is flat above, with error bars up to ±35 meV; p. 7 says it "levels off". Would settle it: restrict "monotonically" to below 1100 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; p. 7
- **Summary:** Width is flat at about 143 meV from 1173 to 1273 K, as the paper says two sentences later.

### C-10: Linewidth indicator

**Claim (verbatim).** "the rms residual of 1.7 meV corresponds to a temperature uncertainty of ∼13 K, comparable to that obtained from the peak energy." (Results, p. 7; Conclusion)

**Internal evidence.** 1.7/0.129 = 13 K; slope reproduces the plotted line. But the plotted error bars near 973–1023 K are about ±12 to ±15 meV, i.e. roughly ±90 to ±120 K for a single spectrum. The residual rms is dominated by the many precise low-temperature points.

**Literature.** Phonon broadening [28, 29] not opened.

**Alternatives.** Disorder and strain change the width between samples.

**Standard practice.** Temperature-resolved uncertainty (P-3). (P-3, P-16, P-19)

**Strongest reading.** The width follows a line from 250 to 1000 K; a single reading is good to ~13 K only where the fit errors are small.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Uncertainty of a temperature read from one spectrum, as a function of T.
- **Summary:** Per-point error bars near 1000 K are about ±15 meV, over ±100 K; the 13 K is an in-sample residual.

### C-11: Linear slope

**Check.** Fig. 3(c) shows the points on the line from 250 to 1000 K within their error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The plotted line and points agree.

### C-12: Levelling off

**Check.** The fitting procedure is in SI S4. Would settle it: refits with wider windows.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; SI S4 not available
- **Summary:** The fit windows are not given.

### C-13: Phonon dephasing

**Check.** SI S5 was not available. Would settle it: the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; SI S5 not available
- **Summary:** The fit is in the missing supplement.

### C-14: Intensity activation

**Check.** Fig. S5 was not available. Would settle it: the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; Fig. S5 not available
- **Summary:** Only in the missing supplement.

### C-15: Sensitivity comparison

**Check.** 0.0121 cm−1 = 1.50 µeV; 0.374 meV/1.9 eV ≈ 2e-4 K−1 and 0.0121/415 ≈ 3e-5 K−1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9
- **Summary:** Unit conversion and relative sensitivities recompute.

### C-16: Sub-kelvin statistics

**Claim (verbatim).** "Between ∼80 K and room temperature, where the XA0 line is narrow, this yields a statistical temperature uncertainty below 1 K" (Discussion, p. 9)

**Internal evidence.** Below 1 K needs σ(E0) below 0.06 meV at 80 K (dE0/dT = 0.063 meV/K). Error bars in Fig. 3(b) are hidden by the markers and no values are given. The model residuals at 120 and 145 K (≈9 meV) correspond to about 40–50 K, and at 300 K to about 34 K.

**Literature.** None.

**Alternatives.** Laser-position or spectrometer drift limit repeatability.

**Standard practice.** Repeated spectra at fixed T (P-3). (P-3, P-4)

**Weight.** The paper calls the figure "statistical" (p. 9), and its quoted thermometer uncertainty is the 21 K of p. 7 and the Conclusion, which do not rest on it.

**Strongest reading.** Statistical fit precision may be high; it is not the temperature uncertainty and is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 3b
- **Would settle it:** Scatter of E0 from repeated spectra at fixed temperatures.
- **Summary:** No per-spectrum uncertainties or repeats are given, and the calibration misses the data by 35–50 K at places in this range.

### C-17: Above 900 K

**Claim (verbatim).** "gives, averaged over all points above 900 K, ∼12 K for PL and ∼13 K for Raman." (Discussion, p. 9)

**Internal evidence.** Encapsulated A1g points above 900 K scatter by rms 0.30 cm−1 about their own line (~25 K), with repeats at one temperature 0.85 cm−1 apart at 1073 K (~70 K). Pässler residuals above 900 K run from +24 K to −60 K.

**Literature.** None.

**Alternatives.** Fit errors omit repositioning, drift and heater reproducibility.

**Standard practice.** Compare fit errors with scatter (P-16). (P-4, P-16)

**Weight.** p. 9 says the figures convert each spectrum's fitted peak uncertainty; its point, that precision is not what separates the two indicators, stands once labelled fit-only. Neither Abstract nor Conclusion uses them.

**Strongest reading.** The fit-only precision of single spectra is about 12–13 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 3b
- **Would settle it:** Repeat measurements above 900 K.
- **Summary:** Actual scatter and model error are larger: encapsulated Raman rms ≈ 0.30 cm−1 (~25 K) above 900 K; PL residual up to 60 K.

## Group C summary

- Verdicts: 4 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06
- Registry changes made in this phase: none
