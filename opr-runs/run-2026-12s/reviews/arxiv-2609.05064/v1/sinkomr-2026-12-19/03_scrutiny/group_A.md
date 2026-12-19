# Group A: Samples, excitation and the efficiency metric

### A-01: Sample stack

**Check.** The stack and thicknesses agree between Sec. II, the Fig. 1a schematic and Table I (interlayer 5 nm, 10 nm for Al2O3; the schematic label "5-10 nm" covers both). The films are described but not characterised in this paper (Fe:Co ratio, magnetisation, coercivity are not given); that gap is treated in the methods review (P-16, P-20), not here, because the claim only states what was deposited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stack is stated consistently in text, figure and Table I; film properties are not shown.

### A-02: Definition of the switching efficiency

**Claim (verbatim).** "The switching efficiency is then determined by comparing the peak-to-valley contrast with the full contrast range defined by the red and blue horizontal lines." (Sec. II, p. 3)

**Internal evidence.** Fig. 1c shows the procedure at one wavelength pair: ROIs from two images with opposite starting magnetisation are cropped, concatenated and summed along the vertical axis, and the profile is compared with the lines for fully light and fully dark states. The example gives 96% (20.8 µm) and 10% (25.0 µm), both reproduced in Fig. 2a. A peak-to-valley estimator has a positive floor from noise and finite-size domains. Values where the substrate is transparent show its scale: ≈ 20 ± 5% for MgO at 12.8-13.4 µm (Fig. 2a), ≈ 13-33% for KTaO3 at 8-12 µm and 1-13% for α-SiO2 (Fig. 3). The paper states no floor, no rule for ROI placement and no number of extrema used.

**Literature.** Ref. [12] describes the same analysis, with outer extrema discarded and, for irregular images, only the two largest extrema deltas used, giving "artificially small error bars" [C-002].

**Alternatives.** Domain structure, image noise and ROI placement could each give non-zero contrast; no measurement excludes them.

**Standard practice.** A null value for the estimator and the dependence on ROI and extrema choice (P-9, P-11, P-25). Neither is shown. This matters for points near 20%, not for the ≥ 75% values behind the headline conclusions.

**Strongest reading.** The metric measures track contrast relative to the full-contrast limits; values above ≈ 30% are distinguishable from the floor seen in transparent regions, values near 20% are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 2a (12.8-13.4 µm), Fig. 3 (KTaO3 8-12 µm); C-002
- **Would settle it:** The same procedure applied to images of an unswitched sample, with ROI and extrema choices varied.
- **Summary:** The metric is defined and plausible, but its null level and processing choices are not shown.

### A-03: The 96% example

**Check.** Fig. 1c and Fig. 2a agree: Fig. 2a reads ≈ 96% at 20.8 µm and ≈ 10% (error bar 4-18%) at 25.0 µm, within the ±3 point reading uncertainty. The sample is not named in the Fig. 1 caption (it is MgO by comparison with Fig. 2a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted values match Fig. 1c and the MgO spectrum in Fig. 2a.

### A-04: Error bars

**Claim (verbatim).** "Error bars represent the standard deviation across the measured tracks." (Sec. III, p. 3)

**Internal evidence.** The supplementary images show a few tracks per wavelength (S5: three to five), so each standard deviation rests on a handful of values; the number is not stated. Tracks written in one sweep share the same alignment, polarisation and fluence, so their spread excludes run-to-run variation. The paper itself shows such variation: the same Al2O3 sample gave 100% at 17 µm in Ref. [12] and ≈ 52% here (A-06). LiNbO3 has no error bars. Some error bars at the plateau (e.g. ±1-2 points near 98% in MgO) are small because the estimator saturates at 100%.

**Literature.** Ref. [12] states that its error bars may be "artificially small" after discarding extrema [C-002].

**Alternatives.** Not applicable to a definition; the point is what the bars cover.

**Standard practice.** Number of independent runs and tracks, and run-to-run repeats (P-20, P-23). Not given.

**Strongest reading.** The bars show track-to-track scatter within one sweep.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3 captions, S5; p. 6; C-002
- **Would settle it:** The number of tracks per point and a repeat of a few wavelengths on different days.
- **Summary:** The bars show within-sweep scatter only; reproducibility of the spectra is not quantified.

### A-05: Constant exposure per unit area

**Claim (verbatim).** "A standard sweeping speed of 20 µm/s was therefore applied to maintain a constant number of incident micropulses per unit area, unless stated otherwise." (Sec. II, p. 2)

**Internal evidence.** A fixed sweep speed gives a constant number of micropulses per unit area only if the repetition rate and focal spot size are the same at every wavelength. The paper states the facility's 25 MHz micropulse rate (p. 2) but not that it was used for every sample and wavelength (Ref. [12] needed 50 MHz in part of its range), and gives no spot size; a diffraction-limited spot grows 3.75-fold in diameter between 8 and 30 µm. Pulse energy, fluence and sample temperature are not given for any sample. For LiNbO3 the fluence was "tuned for each wavelength measurement" (p. 4). The Al2O3 data were retaken after "reoptimizing the setup" (p. 6) and differ at 17 µm by about 45-50 points (A-06).

**Literature.** Ref. [12] reports that at 25 MHz "the laser power was insufficient to induce any observable magnetic response between λ = 17 µm and 20.75 µm", so 50 MHz was used there, giving "differing maximum switching efficiencies" [C-002]. Ref. [11] finds the efficiency "rather independent of the incident fluence when above a certain threshold" at one wavelength on sapphire [C-001].

**Alternatives.** Wavelength-dependent pulse energy, spot size or repetition rate could shape the spectra. Ref. [11]'s fluence independence limits this for plateau values, not for the sharp fall near each TO resonance, which the paper attributes to heating, a dose-dependent quantity.

**Standard practice.** Pulse energy, spot size and repetition rate per wavelength, and fluence series (P-24). None is shown.

**Strongest reading.** The sweep speed was fixed (20 µm/s; 10 µm/s for α-SiO2); constant exposure across wavelengths and samples cannot be checked from the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 2, p. 4, p. 6; C-001; C-002
- **Would settle it:** A table of pulse energy, spot size and repetition rate per point, and fluence series at three wavelengths per sample.
- **Summary:** Constant exposure is asserted; pulse energy and spot size are not reported, the 25 MHz rate is given only for the facility, and a prior paper shows that repetition rate and laser power were adjusted across a spectrum.

### A-06: Re-measured Al2O3 sample

**Check.** Ref. [12]'s Fig. 3 text states "λ = 17 µm switching peaks and 100% switching efficiency" [C-002]; Fig. 3 (Al2O3) here reads ≈ 52% at 17.0 µm (the local maximum, ≈ 61-63%, is at 16.0 µm), consistent with the paper's statement. It also means that the efficiency at 17 µm for the same sample changed by ≈ 45-50 points between datasets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The statement agrees with Ref. [12] and Fig. 3; it shows the scale shifted between runs.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (C-01, C-02, C-04, E-04, E-06), A-06 (E-06)
- Registry changes made in this phase: none
