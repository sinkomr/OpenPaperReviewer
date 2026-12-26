# Phase 3: Group B, Emission measurements and polarization

### B-01: The pumped film gives more signal than the unpumped film at every setting

**Claim (verbatim).** "we report on observation of THz emission from carbon nanotube film excited by visible range laser irradiation at room temperature." (Abstract, p. 1)

**Internal evidence.** Fig. 1b shows a reference-subtracted signal with unpolarized peak ≈ 86 µV/Hz. The deposited data [C-007] give the same excess: summed over frequency, laser minus reference is 2147 µV/Hz against 9776 µV/Hz for the reference.

**Literature.** Thermal or photo-induced THz emission from a heated film is expected.

**Alternatives.** Scattered pump light or heating of the steel holder could add signal. The spectrum of the excess is close to that of the film heated from the holder to 80 °C (ratio 0.97 summed over frequency, computed from [C-007]), which points to warm-body emission from the film and holder region.

**Standard practice.** Room-temperature reference subtracted (P-3). No pump-on measurement with an empty aperture is shown; that is optional for this claim.

**Strongest reading.** Excess THz-band signal appears under 800 nm illumination. Its origin is a separate question (C-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-007
- **Summary:** The pumped film gives more signal than the unpumped film at every setting: 22 % without polarizer, 20–29 % with it.

### B-02: Angle labels in Figs. 1 and 2a are the reverse of those in the deposit

**Claim (verbatim).** "Emission spectra observed through the polarizer set at indicated angles in respect to polarization of 800 nm wavelength laser." (Fig. 1 caption, p. 3)

**Internal evidence.** In Figs. 1a and 1c the 90° trace is high and the 0° trace low. In the deposited file [C-007] column 00 is high and column 90 low. Matching the vector traces of the figures to the file, label 0° equals column 90, 15° equals 75, 30° equals 60, 45° equals 45, and so on, to 0.02–0.14 µV/Hz rms (other columns differ by 0.7 µV/Hz or more). Fig. 2a follows the figure labels. Fig. S2 follows the file: its 0° curve is highest (≈ 0.71 at 50 cm⁻¹), equal to file column 00 divided by the no-polarizer column (0.713 reference, 0.646 heated, at 1.6 THz).

**Literature.** No literature is needed.

**Alternatives.** Either the file columns and Fig. S2 are labelled backwards, or Figs. 1 and 2a are. The material does not say which.

**Standard practice.** A polarization result requires one stated zero of the polarizer, referred to the pump field (P-8).

**Strongest reading.** Seven polarizer settings were recorded; which of them is parallel to the pump is not fixed by the material.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2; C-007
- **Would settle it:** The lab record of the polarizer zero relative to the pump field, and corrected figures or data file.
- **Summary:** Angle labels in Figs. 1 and 2a are the reverse of those in the deposited data and in Fig. S2.

### B-03: Unpolarized peaks are 86 and 82 µV/Hz

**Check.** Peak values read from the figures (≈ 86 and ≈ 82 µV/Hz) agree within 5 %, and the frequency-summed excess agrees within 3 % [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Unpolarized peaks are 86 and 82 µV/Hz.

### B-04: The correction fails on the unpumped film

**Claim (verbatim).** "we exclude the spectral contribution of the polarizer and the polarization sensitivity of the detector used in our spectrometer." (Sec. 3.1, p. 3)

**Internal evidence.** S.2 and Fig. S2 take F = I_TH(φ)/I_TH(none) from the heated film, divide the pumped spectra by it and subtract the room-temperature no-polarizer spectrum. With the raw heated columns of [C-007] and the figure labelling, this recipe reproduces Fig. 2a to 0.008 µV/Hz rms. It treats the whole raw signal as unpolarized, so the same recipe applied to the unpumped film should give zero at every angle. It does not: in A + B cos²φ it gives B = −436 µV/Hz (summed over frequency; negative in 45 of 50 bins), against +305 for the pumped film. Equivalently, heating raises the summed raw signal by 22.6 % without polarizer but by 22.9–28.6 % with it (file angles 0–90°).

**Literature.** No source needed: this is a property of the reported data.

**Alternatives.** The mismatch may be drift between scans, or a polarized contribution to the raw signal that does not come from the film (instrument or surroundings). The data cannot separate these, and either one breaks the assumption of the correction. Taking F from the reference film instead (symbols in Fig. S2) changes B from 305 to 893 µV/Hz.

**Standard practice.** A polarizer calibration is checked with a source of known polarization and repeated (P-11). No repeat, noise level or uncertainty is given.

**Strongest reading.** A correction was applied that removes most of a factor-of-two polarization response. Its residual, shown by the unpumped film, is larger than the reported anisotropy. Comparing only background-subtracted spectra would avoid a constant background, but the paper does not do that.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S.2, Fig. S2; C-007
- **Would settle it:** Repeated scans at each angle, interleaved between pump-on, pump-off and heated states, with the scatter reported.
- **Summary:** The paper's own correction, applied to the unpumped film, gives an anisotropy larger than the one read as signal in the pumped film.

### B-05: The residual polarization is smaller than the anisotropy of the unpumped film

**Claim (verbatim).** "We observed partially polarized terahertz emission from a suspended carbon nanotube film under linearly polarized 800 nm excitation" (Conclusions, p. 3)

**Internal evidence.** Fig. 2a, reproduced exactly from [C-007] (B-04), gives B/A = 0.16 over the band (0.41 below 3 THz, 0.06 above 6 THz) in the figure labelling. The band sums do not fall monotonically with angle (2241, 2214, 1978, 2072, 1878, 1851, 1995 µV/Hz, 0° to 90°). A free-axis fit puts the maximum near −21° overall, moving from −4° below 3 THz to −36° above 6 THz. The same recipe applied to the unpumped film gives a larger anisotropy (B-04).

**Literature.** Ref. 14 reports polarized THz from aligned tubes under femtosecond excitation [C-004]; it does not concern this isotropic film.

**Alternatives.** The authors' best reply is that only background-subtracted spectra should be compared. The ratio (pumped − reference)/(heated − reference) does vary with angle (B/A = 0.16 ± 0.05 from the scatter of seven points, figure labelling). But it compares two single scans of two states, with no measure of drift, and the two sources differ in shape: the laser-heated film runs from 133 °C at its centre to room temperature at the edge (S.3), while the reference is heated through its steel holder. Film anisotropy (A-03) and hotter pump-aligned tubes are also untested.

**Standard practice.** No uncertainty, repeat or rotated-pump control (P-10, P-12).

**Strongest reading.** The processed spectra differ between polarizer settings by some per cent; that this is polarization of the pumped emission is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2a, S.2, S.3; C-007
- **Would settle it:** Rotate the pump polarization by 90° (or use circular polarization) with the detection unchanged and show that the axis follows.
- **Summary:** The residual polarization of the corrected spectra is smaller than the anisotropy the same correction gives for the unpumped film.

### B-06: No control varies the pump polarization, and with the deposited labell

**Claim (verbatim).** "the optically pumped film exhibited an emission component correlated with the pump polarization." (Conclusions, p. 3)

**Internal evidence.** The pump polarization is never changed, so correlation with it is inferred only from the polarizer angle labels. Those labels conflict (B-02). With the labels of the deposited file, the paper's recipe gives B/A = −0.14 over the band, B < 0 in 46 of 50 frequency bins: minimum parallel to the pump, the opposite of the interband model. With the figure labels B is positive.

**Literature.** Ref. 11 takes the interband dipole along the tube axis [C-001], which with pump absorption by aligned tubes predicts a parallel maximum.

**Alternatives.** Any fixed anisotropy of instrument or film produces an angle dependence unrelated to the pump.

**Standard practice.** Rotating the pump polarization is the standard control (P-12).

**Strongest reading.** An angle dependence remains after correction; its relation to the pump field is undetermined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Figs. 1, 2a, S2; C-007
- **Would settle it:** The pump-rotation control of B-05 and a corrected polarizer-angle record.
- **Summary:** No control varies the pump polarization, and with the deposited labelling the component is maximal perpendicular to the pump.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06
- Registry changes made in this phase: none
