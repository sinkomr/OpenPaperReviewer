# Group A: Optical access and THz source

### A-01: efficient coupling of THz and optical pulses

**Claim (verbatim).** "we achieved efficient coupling of THz and optical pulses to the STM junction" (Abstract)

**Internal evidence.** Coupling is shown: a green-pulse photocurrent (Fig. 4a), THz modulation of it (Fig. 4b), a THz-THz signal (Fig. 5) and a THz current map (Fig. 7e). Efficiency is not quantified anywhere: no transmission, spot measurement, junction voltage or far-to-near-field factor. The geometry clips: a beam of about 76.2 mm meets a 63 mm viewport, 40 mm shield apertures and a 25.4 mm lens (p. 2). For a uniform beam of that size the lens accepts at most (25.4/76.2)^2 = 11 % of the power; a centre-peaked beam would pass more. Normal-incidence Fresnel loss of the uncoated optics (quartz n = 2.1, TPX n = 1.45) gives (1-0.126)^4 × (1-0.034)^2 = 0.54 before clipping.

**Literature.** Abdo et al. quote a conversion of 0.4 V per kV/cm for their junction [C-003], a figure of merit of the kind that is absent here.

**Alternatives.** Not applicable to the existence of coupling; "efficient" is the untested part.

**Standard practice.** A junction-voltage or field-conversion calibration (P-14).

**Strongest reading.** THz and 515 nm pulses reach the junction with enough strength for the measurements shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Figs. 4, 5, 7e; C-003
- **Would settle it:** peak junction voltage per unit far-field amplitude, or measured transmission to the focus.
- **Summary:** Coupling is demonstrated; its efficiency is never quantified and the stated apertures clip most of the beam area.

### A-02: repetition-rate and wavelength range

**Claim (verbatim).** "We demonstrate efficient coupling of THz pulses with variable repetition rate (1-40 MHz) as well as optical pulses (1030 nm and 515 nm) into the STM junction." (p. 2)

**Internal evidence.** Junction data are given at 1.25 MHz (Fig. 4) and 5 MHz (Fig. 5); Fig. 7e states no rate. Only 515 nm appears in junction data; no 1030 nm junction measurement is shown.

**Literature.** A LiNbO3 source with 0.5–41 MHz has been reported to work in an STM [C-003]; that is another instrument.

**Alternatives.** The source can likely deliver the full range; this is not shown here.

**Standard practice.** Data at the extremes of a claimed range (P-8).

**Strongest reading.** THz coupling at 1.25 and 5 MHz and coupling of 515 nm light.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** junction signal at 40 MHz and with 1030 nm light.
- **Summary:** Only 1.25 and 5 MHz and 515 nm are shown in junction data.

### A-03: spot size

**Check.** Airy diameter 2.44 λ f/D = 2.44 × 0.30 mm × 42/25.4 = 1.2 mm at 1 THz, matching "approximately 1 mm" for a filled lens. At 0.6 THz, the spectral centre, it is about 2 mm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The estimate agrees with diffraction for the stated lens.

### A-04: steering the focus by shifting the beam

**Claim (verbatim).** "By horizontally or vertically shifting the incident beam, the focal point at the sample can be moved" (p. 2)

**Internal evidence.** No data. Thin-lens ray optics: a ray parallel to the axis at any height h crosses the axis at distance f, so a parallel shift of a collimated beam leaves the focus where it was and changes only the arrival angle. A focal-plane displacement needs a change of beam angle θ, giving x = f tan θ (1° gives 0.73 mm for f = 42 mm).

**Literature.** Textbook optics, derived above.

**Alternatives.** Aberrations or a lens off the nominal geometry could give small shifts; "shifting" may be meant to include tilting by a steering mirror.

**Standard practice.** A measured signal against steering (P-8).

**Strongest reading.** Steering the angle of the incoming beam moves the focus.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1
- **Would settle it:** a measured focus position against beam translation and tilt.
- **Summary:** An ideal lens does not move its focus under a parallel beam shift; a tilt is needed.

### A-05: transferability

**Check.** Asserted; one instrument is shown. It is plausible for STMs with line of sight but is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** a second STM design, or a stated list of geometric requirements.
- **Summary:** A general statement with no evidence beyond one instrument.

### A-06: single-cycle far-field pulse

**Check.** Fig. 2b shows one negative and one positive half-cycle (about ∓2.7 kV/m) followed by oscillations near 10 % of the peak. The attribution of the tail to water is consistent with A-07.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The EOS trace shows a single-cycle pulse with a weak tail.

### A-07: water absorption

**Check.** Fig. 2c has a minimum near 0.57 THz at about 0.04 THz bin spacing, next to the known 0.557 THz water line; a further deep minimum lies near 1.1–1.15 THz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The dip sits at the water line within the frequency resolution.

### A-08: quoted THz fields

**Claim (verbatim).** "(E1 = 367 V/m, and E2 = 43.4 V/m)" (p. 6)

**Internal evidence.** No calibration is described. p. 7 gives 114 V/m = 0.41 Emax, so Emax = 278 V/m, below E1 = 367 V/m. The EOS peak (Fig. 2b) is about 2.7 kV/m, ten times that Emax. Different repetition rates or source settings could explain both; neither is stated. (The factor 0.41 equals cos^2 50°, as for two polarizers.)

**Literature.** Using the conversion reported for another instrument, 0.4 V per kV/cm [C-003], 3.67 V/cm would give only about 1.5 mV at the junction. The field-emission sampling of Li et al. used a gate of 463.7 V/cm [C-002], about 46 kV/m. Both are different instruments, so this shows only that the values need explanation, perhaps a unit slip.

**Alternatives.** A much larger tip enhancement; V/cm written as V/m; rate-dependent maxima.

**Standard practice.** State the calibration and where the field is defined (P-4, P-14).

**Strongest reading.** Relative amplitudes set by the polarizers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 6, 7, Fig. 2b; C-002, C-003
- **Would settle it:** the calibration chain from EOS to these numbers, with the repetition rate of each.
- **Summary:** Absolute fields lack a calibration and do not sit consistently with each other.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
