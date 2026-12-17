# Group B: Identification of the 0.5 THz BLS peak

Sources used: C-001 [19] (full text), C-002 [25] (full text), C-007 [14] (abstract). Items: P-3, P-6, P-7, P-12, P-24, P-31, P-32.

### B-01: A pronounced peak around 0.5 THz

**Claim (verbatim).** "we find a pronounced peak around 0.5 THz, shown in Fig. 1d." (p. 2)

**Internal evidence.** Fig. 1d: Stokes (+H) fitted peak 127.7 ± 1 counts at −523 ± 2 GHz over a baseline of about 39, point-to-point noise about ±5, so a signal-to-noise ratio of about 17; the anti-Stokes (−H) peak is at about +520 GHz. Fig. 1e shows a peak at about ±500 GHz for k ∥ M. Single-sample, single-run data are shown; no repeat is stated (P-19).

**Literature.** The frequency is within the range reported by [19] (C-001), see B-10.

**Alternatives.** Instrumental artefacts are considered under B-09. The peak is far above the noise and shifts with field (B-04).

**Standard practice.** Raw points and fit are both plotted, which is good practice (P-8, P-9); wave vector, field and sample for the panel are not stated (Q-1), which affects reproducibility but not the existence of the peak.

**Strongest reading.** A peak of about 0.5 THz, well above noise, is observed in the BLS spectra for both k ⊥ M and k ∥ M.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d, 1e
- **Summary:** The 0.5 THz peak is clearly resolved in the plotted spectra.

### B-02: Intensity several orders of magnitude above precessional modes

**Check.** Fig. 1b is normalized (peaks 1, 0.45, 0.17, 0.03 for the DE mode and the next three standing waves) and Fig. 1d is in separate arbitrary units with a different spectral range and presumably different acquisition settings, so no common scale is shown. In Fig. 1d the peak is only about three times the baseline. "Several orders of magnitude" relative to "the floor of the BLS spectrum" is therefore not demonstrable from the figures. The statement matters for the physics: a thermally excited THz mode is expected to have a much smaller transverse amplitude than the GHz modes (its restoring field-equivalent is about 1/(γη) ≈ 18 T for 1/η = 2π·508 GHz), so a strong signal would need explaining (my order-of-magnitude estimate, not checked against a source).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1d
- **Would settle it:** spectra of both mode groups recorded with the same settings on one intensity scale, and a cross-section estimate.
- **Summary:** No common-scale comparison is shown; the claim is untested and the signal strength is unexplained.

### B-03: Not precessional dynamics

**Claim (verbatim).** "It cannot be attributed to precessional dynamics." (p. 2)

**Internal evidence.** 0.5 THz is above the uniform precession and Damon-Eshbach frequencies for fields up to 2 T (Fig. 1b shows modes below about 50 GHz). The one precessional candidate is a high-order exchange standing wave across the 50 nm film: with Dω = 3.5·10⁻⁶ m²/s, 2πf = Dω k² gives k ≈ 9.5·10⁸ rad/m, i.e. mode number n = kd/π ≈ 15 (about 11 if Dω is 3.6·10⁻¹⁷ γ, see D-04). Fig. 1b shows the intensity falling by a factor of roughly 3 to 5 per order, which extrapolates to far below detectability at n ≈ 11 to 15, while the 0.5 THz peak is the strongest feature of its spectrum. The in-plane k dependence of such a mode would be Dω k² ≈ 0.3 GHz, not 28 GHz. The field slope of an exchange-dominated precessional mode is about γ/2π = 28 GHz/T, against 21 ± 2 GHz/T measured (Fig. 1c); this is weak discrimination.

**Literature.** [19] reports a resonance near 0.6 THz in Py films driven by uniform THz fields, where standing waves are not excited (C-001).

**Alternatives.** Standing-wave modes (above), phonons (A-03, B-07), instrument artefacts (B-09).

**Standard practice.** A thickness-dependence test would settle it (B-08).

**Strongest reading.** The peak is not a uniform, DE or low-order standing precessional mode, and a high-order exchange standing wave is disfavoured by intensity, field slope and k dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Frequency, intensity and k dependence rule out the precessional candidates, with some reliance on my estimate for n ≈ 15 standing waves.

### B-04: The peak blue-shifts with field

**Check.** Fig. 1c shows eleven field values from 0.17 to 1.9 T with a monotonic rise from about 503.5 to 540.5 GHz (±1.5 GHz read), about 21 ± 2 GHz/T. No error bars; three series of markers overlap. The trend is large compared with any plausible reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear monotonic field dependence in Fig. 1c, error bars missing.

### B-05: Agreement with the secular equation

**Claim (verbatim).** "the observed blue shift agrees with the secular equation of inertial spin dynamics [14, 25]." (p. 2)

**Internal evidence.** The orange band in Fig. 1c runs from about 508 GHz (0 T) to about 532 GHz (2 T), slope about 12 GHz/T, thickness about ±3 GHz; the data run from 503.5 to 540.5 GHz (slope about 21 GHz/T) and the first and last points lie 4 to 8 GHz outside the band. No parameters (η, α, Ms, g, anisotropy) or fit procedure are given (P-31).

**Literature.** [25] (C-002, full text): blue shift with field, isotropic estimate ω̄n ≈ 1/η + |γ|µ0H0/2, about 14 GHz/T; the exact solution depends on anisotropy. [14] was reached as an abstract only (C-007). The sign and order of magnitude agree; the quantitative agreement is not shown.

**Alternatives.** Any mode whose frequency rises with field at about 10 to 30 GHz/T would give a similar plot (for example precessional modes with 28 GHz/T).

**Standard practice.** The fit with its parameters, and residuals, should be reported.

**Strongest reading.** The peak shifts to higher frequency with field, in the sense and at roughly the size predicted by the inertial secular equation; the slope of the fit band is about 60% of the data slope.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-002
- **Would settle it:** the fit parameters, with the fitted curve compared with the data points with error bars.
- **Summary:** Sign and order of magnitude agree; the fit band misses the end points and is unspecified.

### B-06: First direct measurement of the field dependence

**Check.** [19] (C-001, preprint) reports no measurable field dependence up to 100 mT and estimates about 200 GHz for 10 T, so it is not a measurement of the dependence; references [11] and [20] were not opened. "To our knowledge" is hedged. What can be said is that [19] does not contain it; no earlier measurement was found in the sources opened here, which is not a search of the literature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1c; C-001
- **Would settle it:** a literature check of [11], [20] and later work for field-dependent inertial resonances.
- **Summary:** Consistent with [19], which saw no field dependence; priority not established beyond the sources opened.

### B-07: Field dependence rules out acoustic waves

**Check.** Acoustic thickness resonances depend on thickness and sound velocity, not on a field of 0.2 to 2 T, and the measured shift is 21 ± 2 GHz/T (about 7% over the range). Permalloy has near-zero magnetostriction, so field-dependent magnetoelastic hybridization of that size is implausible. The statement is standard reasoning and holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A 7% field shift of a 0.5 THz line is not a property of acoustic resonances.

### B-08: Control sample shows the same peak

**Claim (verbatim).** "We further perform an experiment on a control sample, with a different film thickness and substrate. These changes substantially modify the phononic mode spectrum, yet the same peak is observed." (p. 3)

**Internal evidence.** No control-sample spectrum, frequency, field dependence or wave-vector dependence appears in the paper; Figs. 1 and 2 do not say which sample they show. "The same peak" can mean a same frequency within a few percent or within tens of GHz; this is not stated. A thickness change from 50 to 20 nm also changes the exchange standing-wave spectrum by (50/20)² ≈ 6 in frequency at fixed n, so this control is exactly the test that distinguishes inertial from standing-wave origins (B-03) and from acoustic ones (A-03).

**Literature.** The control resembles the epitaxial Py/MgO(100)/Al film studied in [19] (C-001), for which the resonance centre is 0.62 ± 0.12 THz.

**Alternatives.** The statement is evidence for the identification; its absence leaves the alternatives to rest on the other arguments.

**Standard practice.** A control that carries an argument is shown (P-6, P-9).

**Strongest reading.** The authors report a peak of similar frequency in a second film; the reader cannot see it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, no control data in Figs. 1, 2
- **Would settle it:** the control-sample spectra and field dependence (frequency and width) in the paper or a supplement.
- **Summary:** The key control is described but no data are shown.

### B-09: The peak is the inertial mode

**Claim (verbatim).** "Together with its magnetic-field dependence and frequency scale, these results strongly support the identification of the BLS peak with the inertial mode" (p. 3)

**Internal evidence.** For: a magnetic peak at about 0.5 THz (B-01, B-03, B-04), 21 ± 2 GHz/T field dependence of the predicted sign and size (B-05), magnetic-symmetry intensity asymmetry (C-04, C-09), frequency near [19]. Against or missing: (i) the control data are not shown (B-08); (ii) no fit parameters and no independent estimate of η (the paper's own 1/η ≈ 508 GHz gives η ≈ 0.31 ps); (iii) the linewidth: the BLS peak has FWHM 62 ± 3 GHz (Fig. 1d) against 0.52 to 0.58 THz FWHM in [19] (C-001), a factor of about 9 that the paper does not discuss, so the two are the same frequency but not obviously the same resonance; (iv) the free spectral range for the 0.20 mm mirror spacing is c/2d = 750 GHz and the peak sits at 0.7 of it; independence of the peak position from the mirror spacing is not shown (P-24); (v) the polarization and phonon arguments are asserted (A-03).

**Literature.** [19] (C-001): resonance centre 0.61 ± 0.12 THz in Py, uniform drive, FWHM about 0.57 THz, no field dependence to 100 mT, predicted about 200 GHz at 10 T. [25] (C-002): blue shift of the nutation frequency with field. Neither gives finite-k data.

**Alternatives.** High-order standing wave (disfavoured, B-03); acoustic resonance (disfavoured, B-07); instrument ghost or order overlap (not tested); another high-frequency magnetic mode (for example an exchange-split or optical mode, unlikely in Py but not discussed).

**Standard practice.** Identification of a new feature in a new probe normally includes a second sample with a different thickness, a quantitative fit with stated parameters, and a check of instrument settings.

**Strongest reading.** A magnetic, field-tunable 0.5 THz BLS line exists with a frequency and field shift consistent with the inertial nutation mode; the identification is plausible and probably right, but "strongly" rests on a control that is not shown and a fit that is not specified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1d, p. 3; C-001; C-002
- **Would settle it:** the control-sample data, the fit parameters of Fig. 1c, a measurement at two mirror spacings, and a discussion of the linewidth compared with [19].
- **Summary:** Consistent with the inertial mode in frequency and field shift; strong support needs the unshown control and a linewidth comparison.

### B-10: Frequency close to the mode seen in [19]

**Check.** [19] gives 0.62 ± 0.12 THz for epitaxial Py and 0.61 ± 0.12 THz for polycrystalline Py (C-001); the BLS peak is at about 0.51 to 0.54 THz, within the stated uncertainty of [19]. The paper quotes no value from [19]. The statement is accurate for the frequency; the difference in linewidth is noted at B-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The frequencies agree within [19]'s uncertainty.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C-02), B-09 (C-01, D-05, F-03)
- Registry changes made in this phase: none
