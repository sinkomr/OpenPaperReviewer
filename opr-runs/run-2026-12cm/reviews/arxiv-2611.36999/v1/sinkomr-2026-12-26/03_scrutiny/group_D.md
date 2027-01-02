# Group D: Pump lasers and timing

### D-01: multi-pass cell quality and stability

**Check.** No beam profile, spectrum-stability or pointing data are shown; Fig. 8 shows a spectrum only. Priority at LCLS cannot be judged from the material.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 8
- **Would settle it:** a beam image and a power or pulse-duration stability trace.
- **Summary:** Quality and stability are asserted without data.

### D-02: pulse duration at the interaction point

**Claim (verbatim).** "Pulse duration (fs) 30 30 30 300 300" (Table IV)

**Internal evidence.** The caption calls these estimates. No autocorrelation or FROG trace is shown. The harmonics are focused by a lens outside vacuum (Fig. 7 caption), so they cross glass.

**Literature.** None cited.

**Alternatives.** Dispersion in lens and viewport lengthens short UV pulses. Estimate (reviewer's): for a Gaussian pulse, τ_out = τ·[1 + (4 ln2·GDD/τ²)²]^½. With fused silica GVD ≈ 213 fs²/mm at 257 nm and ≈ 69 fs²/mm at 515 nm (from standard Sellmeier coefficients recalled, not checked in this run) and an assumed 6 mm of glass, τ = 30 fs gives ≈ 120 fs at 257 nm and ≈ 50 fs at 515 nm. With 3 mm: ≈ 65 and 36 fs. Pre-compensation would remove this; none is described.

**Standard practice.** State how durations were obtained (P-2).

**Strongest reading.** Values near the compressor output, not demonstrated at the interaction point for the UV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table IV, Fig. 7
- **Would settle it:** a cross-correlation at the interaction point for 257 nm.
- **Summary:** The 30 fs values are unmeasured estimates and doubtful for 257 nm through glass.

### D-03: peak fluences

**Check.** With w = FWHM/√(2 ln2) = 0.849·FWHM, F = 2E/(πw²) gives 424, 136, 22.5, 69 and 2.65 mJ/cm² for the five columns, as tabulated. They are normal-incidence values from estimated energies and measured spot sizes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The tabulated fluences follow from the tabulated energies and spot sizes.

### D-04: mid-infrared range 1.3–15 µm achieved

**Check.** Table IV documents 5 and 15 µm only, and calls them the two mid-IR wavelengths used in the first year (p. 9). The range elsewhere reads 1.3–17 µm (p. 9) and 1.4–17 µm (Fig. 7).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, Table IV, Fig. 7
- **Would settle it:** pulse energy against wavelength across the achieved range.
- **Summary:** Two wavelengths are documented; the full range is not.

### D-05: expected THz field

**Check.** A projection for a source not yet commissioned; no calculation or measurement is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** an electro-optic field measurement.
- **Summary:** A projection with no supporting calculation.

### D-06: ATM edge accuracy of about 2 fs

**Claim (verbatim).** "The resolution of the ATM is given by the 20° angle of incidence and the pixel size, giving a ≈2 fs accuracy in the edge location." (p. 10)

**Internal evidence.** Geometry: sin20°/c = 1.14 fs/µm, so 11 fs per pixel (Fig. 9 caption) is 9.6 µm at the target; 2 fs is 0.18 pixel. Sampling alone does not set the accuracy; noise does. In Fig. 9(a) the baseline scatter is σ ≈ 0.0032 (reviewer's reading of the image) on an amplitude A ≈ 0.022, with a 10–90% rise of ≈ 29 pixels (Gaussian σ_r ≈ 11 pixels). For white noise and a known edge shape, the least possible scatter is σ_t = (σ/A)·(2√π·σ_r)^½ ≈ 0.15 × 6.2 ≈ 0.9 pixel ≈ 10 fs per exposure; fitting more parameters only raises it.

**Literature.** The sentence carries no citation.

**Authors' reply.** The next sentence adds that further uncertainty comes from the signal-to-noise of the trace and from drift between laser paths, so 2 fs is offered as the geometric part only. Pixel size alone gives 11 fs (Fig. 9 caption); 2 fs still needs an unstated sub-pixel precision.

**Alternatives.** The 2 fs may refer to an average over many exposures or a higher-signal condition, which is not said.

**Standard practice.** Derive it from noise or from two independent monitors (P-2).

**Strongest reading.** A sampling scale of 11 fs per pixel; a single-exposure precision of order 10 fs or worse for the trace shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 9
- **Would settle it:** the scatter between two simultaneous arrival-time measurements, or a noise-propagated fit uncertainty.
- **Summary:** 2 fs is not derived; noise in the trace shown allows about 10 fs per exposure.

### D-07: jitter of about 150 fs

**Check.** Fig. 9(c) gives a Gaussian FWHM of 148 fs for the data of Fig. 9(b), which the text rounds to ≈150 fs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the histogram and its fit.

### D-08: drift up to 0.2 ps/min

**Check.** Fig. 9(b) spans about one minute with excursions of order ±0.1 ps; no longer record is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10, Fig. 9
- **Would settle it:** an hours-long arrival-time record.
- **Summary:** No shown record establishes the largest drift rate.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
