# Group B: Optical reflection spectra

### B-01: Detection chain

**Claim (verbatim).** "The reflected signal is analyzed using a spectrometer coupled to a photodetector (mid-infrared photodiode)." (pp. 4-5, Fig. 2a)

**Internal evidence.** The only source described is a 532 nm, 5 mW laser (p. 4; Fig. 3 caption). Fig. 3a plots "relative reflectance" from 4 to 12 um. No mid-infrared source, grating, detector range, infrared-capable lenses or polarizers are described.

**Alternatives.** Light reflected from a 532 nm laser is at 532 nm. Raman-scattered light for shifts up to 2400 cm-1 lies below 610 nm (calculation: 1/(18797 - 2400) cm = 610 nm). A 4-12 um signal would need another source, such as thermal emission, which the paper neither mentions nor calls reflectance.

**Standard practice.** Source, spectrometer and detector must cover the plotted range and be calibrated (P-13, P-2).

**Strongest reading.** Some spectra are presented; how they were acquired is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 3a
- **Would settle it:** A description of the light source, optics, spectrometer and calibration behind Fig. 3a, with raw detector data.
- **Summary:** As described, the setup has no source of light in the plotted 4-12 um range.

### B-02: Field-induced spectral shift

**Claim (verbatim).** "The application of the magnetic field produces a measurable shift in the spectral features, indicating a pronounced magneto-optical response of the Py/NiO bilayer system." (p. 6, Fig. 3a)

**Internal evidence.** Fig. 3a shows one broad peak per trace, near 7.14 um at 0 and 7.55 um at 5.2 kOe. These positions equal 1/(1400 cm-1) = 7.14 um and 1/(1326 cm-1) = 7.54 um, the two-magnon Raman shifts of Fig. 4b. The Fig. 3a traces are not a plain replot of Fig. 4b: the band near 1000 cm-1 (10 um) is essentially absent. The paper does not say how the two are related.

**Alternatives.** Changes in alignment, focus, temperature or the response of optics in the magnet field could move a feature; none is tested (P-3, P-4). The acquisition itself is not established (B-01).

**Standard practice.** Repeat spectra, field off again after field on, a non-magnetic reference in the same geometry, and a wavelength calibration (P-2, P-3).

**Literature.** Nothing opened reports a mid-infrared reflection feature of this kind for NiO; no search result is offered as evidence against it.

**Strongest reading.** Two plotted traces differ in peak position. That they are reflectance spectra of the sample at those wavelengths is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: pp. 4, 6-7; Figs. 3a, 4b
- **Would settle it:** Raw spectra with the source and calibration stated, repeated at field on and off, plus a substrate reference.
- **Summary:** Acquisition is not established, the peaks sit at reciprocals of Raman shifts, and no control exists.

### B-03: 400 nm shift

**Claim (verbatim).** "A systematic and monotonic spectral shift of up to ~ 400 nm is observed as the applied magnetic field increases, saturating at higher fields." (Abstract; Fig. 3b)

**Internal evidence.** Fig. 3b runs from 7.14 to 7.54 um. The text ties this to the Raman shift: "approximately 74 cm-1, corresponding to a wavelength variation of about 400 nm" (p. 8). Calculation: 1e4/1326 - 1e4/1400 = 7.541 - 7.143 = 0.399 um. So 400 nm is the difference of the reciprocals of two Raman shifts. A Raman shift is an energy difference from the laser line, not the wavelength of any detected photon. The scattered wavelength is 1/(1/lambda_laser - shift):

532 nm: 574.8 nm at 1400 cm-1, 572.4 nm at 1326 cm-1, a change of 2.4 nm.

For 488, 633 and 785 nm excitation the change is 2.0, 3.6 and 5.7 nm.

The Raman excitation wavelength is not stated, but no visible or near-infrared laser gives 400 nm.

**Alternatives.** A unit-conversion artefact accounts for the number; nothing in the paper excludes it. The authors might reply that 400 nm is an equivalent infrared wavelength of the Raman energy, or that Fig. 3 is separate infrared data. The paper states neither: it calls Fig. 3 reflection spectra under 532 nm excitation (p. 7), and p. 8 derives 400 nm from the 74 cm-1.

**Standard practice.** Wavelength or wavenumber axes traceable to a calibration (P-2, P-7).

**Strongest reading.** Fig. 4b shows a band whose Raman shift differs by about 74 cm-1 between two spectra; in wavelength that is a few nanometres at 532 nm.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 4; p. 8; Fig. 3b; Fig. 4b
- **Would settle it:** The detected wavelengths of the spectra in Figs. 3 and 4 and the excitation wavelength used.
- **Summary:** The 400 nm is 1/shift arithmetic; the Raman data imply a few nanometres.

### B-04: Monotonic trend excludes artefacts

**Claim (verbatim).** "This monotonic behavior demonstrates a direct correlation between the applied magnetic field and the optical response of the system, ruling out random or thermally induced spectral variations." (Fig. 3 caption)

**Internal evidence.** Fig. 3b has about 28 points and no error bars. Measuring marker centres in the embedded image, the 20 points from 0 to 4.75 kOe lie within 0.001 um rms (under one image pixel) of a straight line; the saturated points are equally flat. The peaks they describe are about 1.2 um wide and show split, noisy tops (Fig. 3a: maxima near 7.14 and 7.3 um, and near 7.55 and 7.75 um). No peak-finding method or underlying spectra are given.

**Alternatives.** A slow drift (heating, alignment) during an ordered field sweep is also monotonic. No reverse sweep, randomized order or repeat is reported. Points this smooth could be fitted, interpolated or calculated values; the paper does not say which. The saturation above 5 kOe does argue against a steady drift, but not against a field-dependent apparatus response or the processing.

**Standard practice.** Spectra or fitted positions with uncertainties, both sweep directions (P-4, P-5, P-10).

**Strongest reading.** The plotted values rise linearly and then stay constant.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b caption
- **Would settle it:** All spectra, the peak-fit procedure with uncertainties, and an up-down field sweep.
- **Summary:** Monotonicity alone excludes neither drift nor processing.

## Group B summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
