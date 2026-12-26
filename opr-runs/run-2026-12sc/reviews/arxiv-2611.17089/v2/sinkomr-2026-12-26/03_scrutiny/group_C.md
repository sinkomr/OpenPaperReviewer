# Group C: Small-crystal measurements

Digitization used below: the histogram bin heights were read from the images embedded in the PDF (Fig. 3) and refitted with per-bin weights proportional to 1/√y. The reading error is about 1 pixel (≈0.0002 counts/(mrad s)). The weights are an approximation, since the plots show no error bars.

### C-01: tests at about 10 mK

**Check.** Fridge, stage temperature, holders and spectra are given (Sec. IV, Figs. 2, 3). The 10 mK is the mixing-chamber stage; crystal temperature was not measured separately.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** shown by the spectra and setup description.

### C-02: BGO resolution 12.9 %

**Claim (verbatim).** See registry. (Sec. IV)

**Internal evidence.** Fig. 3 top. 2.355 × 6.863 / 124.98 = 12.93 %; the uncertainty 0.23 follows from the fit errors. Refitting the digitized histogram over 119–137 mrad returns σ = 6.86 mrad, the printed value. Over other ranges, and with a linear continuum added, FWHM/μ stays between 11.9 and 14.1 %.

**Literature.** Not needed.

**Alternatives.** Continuum under the peak: tested above; small effect.

**Standard practice.** Fit range and continuum model should be stated (P-5, P-11); optional here given the result.

**Strongest reading.** As written, with a systematic of about ±1 percentage point from the fit choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** reproduced from the figure and stable against fit choices.

### C-03: BGO nominal threshold 90 keV

**Check.** 5 × 3.4 = 17 mrad; 17 × 662/124.98 = 90.0 keV. It is a noise-based figure assuming linear response; no trigger-efficiency curve is shown, and the text says "nominal".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** arithmetic agrees; stated as nominal.

### C-04: GAGG resolution 49.5 %

**Claim (verbatim).** See registry. (Sec. IV)

**Internal evidence.** Fig. 3 bottom: the peak is a shoulder on a falling continuum. The drawn fit covers about 58–73 mrad, only 0.25σ below the fitted centroid and 0.9σ above it, with no continuum term. Refitting the digitized histogram:

| Model, range (mrad) | μ (mrad) | FWHM/μ |
|---|---|---|
| Gaussian, 52–73 | 59.9 | 60 % |
| Gaussian, 58–73 | 60.7 | 55 % |
| Gaussian, 58–76 | 62.4 | 39 % |
| Gaussian, 58–80 | 63.5 | 30 % |
| Gaussian + linear, 46–84 | 64.7 | 28 % |
| Gaussian + linear, 52–82 | 66.7 | 24 % |

The same procedure on BGO reproduces the printed value and is stable (C-02). The quoted ±4.7 is a fit error for one window and model; the choice of window and model moves the width over 24–60 %.

**Check added in verification.** The high-side fall-off of each peak (from 90 % to 10 % of its top, 1.69σ for a Gaussian) needs no low-side continuum model. It gives 13 % for BGO, matching the printed value, and 23–28 % for GAGG for a centroid anywhere in 61–74 mrad. A second check, a photopeak plus a resolution-smeared Compton spectrum, gives 13–32 % and centroids of 62–75 mrad, depending on the range and on how multiple scattering is treated (the lowest widths need a flat multiple-scattering term larger than physically expected, a judgement). Neither is a corrected value; both point below 49.5 %.

**Literature.** Not needed.

**Alternatives.** Compton continuum (edge at 477 keV, smeared into the peak at this resolution) inflates a Gaussian-only width, or distorts it in a window that omits the falling side. A linear continuum is also only an approximation, so the table bounds the sensitivity and does not give a better value.

**Standard practice.** A peak-plus-continuum model or a simulated response fitted over both sides of the peak (P-11).

**Strongest reading.** GAGG has a much broader peak than BGO (at least about 1.8 times); its width is not determined to better than a factor of about two.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Table III
- **Would settle it:** a fit with a modelled Compton continuum, shown over a range of windows.
- **Summary:** the quoted width depends on the fit window and continuum choice far beyond its error.

![Refit](../figures/gagg_fit_choice.png)

### C-05: GAGG light yield half that of BGO

**Claim (verbatim).** See registry. (Sec. IV, Sec. VI)

**Internal evidence.** Peak amplitudes 61.28 and 124.98 mrad, ratio 0.49. These are matched-filter phase amplitudes. Sec. IV says both crystals were coupled to the single-KID light detector of Fig. 2, the standard design; it does not say whether one cooldown or physical device served both. It says the detector was calibrated with LED pulses but gives no result, and leaves the scintillation light yield to future work.

**Literature.** Not needed. Phase responsivity of a KID depends on its quality factor (recalled); the Q of the test detector is not given.

**Alternatives.** (1) Different responsivity between cooldowns or copies of the design: not excluded, though the use of one design limits it. (2) Matched-filter amplitude depends on pulse shape, and Table II gives very different time constants for the two crystals: not addressed. (3) Different optical coupling (refractive index, emission spectrum, surface finish): this is part of "detected" yield and is allowed by the wording. (4) The GAGG centroid moves 61–67 mrad with the fit model (C-04), a ratio of 0.49–0.53 (up to about 0.6 in the response-model fits).

**Standard practice.** Convert each amplitude to absorbed light energy with that detector's calibration (P-3, P-10).

**Strongest reading.** The BGO assembly gave about twice the phase amplitude of the GAGG assembly at 662 keV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 3, Table II, Fig. 5
- **Would settle it:** LED-calibrated absorbed energy (eV per keV deposited) for both, with the effect of pulse shape on the matched-filter amplitude.
- **Summary:** an amplitude ratio is shown; a light-yield ratio needs calibration that is not reported.

### C-06: GAGG nominal threshold 162 keV

**Claim (verbatim).** See registry. (Sec. IV)

**Internal evidence.** 15 × 662/61.28 = 162.0 keV. The keV scale uses the GAGG centroid, which the refits of C-04 move to 62–67 mrad, giving about 148–160 keV (some response-model fits put it near 75 mrad, about 132 keV).

**Literature.** Not needed.

**Alternatives.** Continuum bias on the centroid: see above.

**Standard practice.** Carry the centroid systematic into the threshold (P-2).

**Strongest reading.** About 150–160 keV nominal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3, Table III
- **Would settle it:** the improved peak fit of C-04.
- **Summary:** arithmetic is right; the energy scale carries an unquoted systematic of up to about 9 %.

### C-07: Fig. 3 label for the 4σ threshold

**Claim (verbatim).** "Eth = 124.9 keV" (Fig. 3 bottom)

**Internal evidence.** The inset gives 12.00 mrad and μ = 61.280 mrad: 12 × 662/61.28 = 129.6 keV (also 4/5 of 162). The top axis of the panel puts 12 mrad near 130 keV.

**Literature.** Not needed.

**Alternatives.** A different calibration constant; none is stated, and 662/61.28 is what reproduces the 162 keV of the text.

**Standard practice.** Figure and text agree (P-8).

**Strongest reading.** The 4σ threshold is about 130 keV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3 bottom inset and axes
- **Would settle it:** correcting the label.
- **Summary:** 12 mrad is 130 keV on the paper's own calibration.

### C-08: what lower noise would give

**Check.** 3.4/1.5 = 2.27 and 3.0/1.5 = 2.0. The claim is conditional on equal responsivity, which it states; 1.5 mrad is taken from [11] [C-006], not opened. The resulting 40 and about 80 keV mean GAGG would still miss 50 keV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** correct conditional arithmetic.

### C-09: spikes attributed to pulse-tube vibration

**Claim (verbatim).** See registry. (Sec. IV)

**Internal evidence.** No trace, spectrum or test is shown.

**Literature.** None cited.

**Alternatives.** Electronic pickup, cosmic or radioactive events in the substrate, holder stress relaxation.

**Standard practice.** Noise spectrum with lines at pulse-tube harmonics, or a run with the pulse tube off (P-4).

**Strongest reading.** Spikes are seen and pulse-tube vibration is the working hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** correlation of the spikes with the pulse-tube cycle.
- **Summary:** an attribution with no evidence shown.

### C-10: two decay components, slow one above 1 ms

**Claim (verbatim).** See registry. (Sec. IV, Table II)

**Internal evidence.** Only the fitted numbers. No pulse, no fit, no χ², no description of how the impulse response was measured, and errors are statistical only. α is not defined as an amplitude or integral fraction. GAGG τ1 = 10.9 µs is short for a phonon-mediated KID: a resonator's ring time Q/(πf0) is 12–64 µs for the Q and f0 values of Fig. 5 (the small-crystal device's Q is not given), and CALDER quotes a 120 µs response [C-003].

**Literature.** For GAGG:Ce at 15 mK, an independent photomultiplier measurement finds a decay of about 60 ns in a fit over 2 µs [C-004]; it would not see millisecond light, and its crystals differ. For BGO, the same paper's introduction states decay times above 100 µs at 10 K, compatible with τ1 = 198 µs (secondary statement).

**Alternatives.** Slow phonon or quasiparticle response, thermal return of the substrate or holder, or afterglow folded into the "slow scintillation" term; an inexact impulse response shifting τ1. None is excluded in the paper.

**Standard practice.** Show the pulse, the impulse response from a fast source (the LED), residuals, and systematic errors (P-12).

**Strongest reading.** A two-exponential-source model was fitted to both pulse types and returned a millisecond component; that these are scintillation constants is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Table II; C-004
- **Would settle it:** LED and crystal pulses overlaid with the fit and residuals, and the fit repeated with the impulse response varied within its uncertainty.
- **Summary:** no data or impulse response shown for constants that depend on both; no conclusion uses them.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-05
- Registry changes made in this phase: none
