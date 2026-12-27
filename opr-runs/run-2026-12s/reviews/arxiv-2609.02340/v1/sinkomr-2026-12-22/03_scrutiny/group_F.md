# Group F: strain tuning

### F-01: reversible evolution

**Check.** Fig. 4a shows a shift down on pressing to 0.54 % and back on release, with matching shapes at equal strain by eye.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** One loading and unloading series shows recovery.

### F-02: non-monotonic first moment

**Check.** Fig. 4b: 0.9733 eV at 0.02 %, 0.9769 eV near 0.3 %, 0.9560 eV at 0.53 %. A first moment of the Fig. 4e Gaussians reproduces the end points (0.974 and 0.956 eV). Press direction only; no error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b, 4e
- **Summary:** The measured trend is shown and consistent with Fig. 4e.

### F-03: initial blueshift from compression

**Claim (verbatim).** "The initial blueshift can be attributed to compression of the heterobilayer in the out-of-plane direction [38–40] caused by tip pressing at the early stages of indentation" (p. 6)

**Internal evidence.** No interlayer distance is measured. The calculation (Fig. 4c) gives +40 meV for 0.22 Å, and the combined curve needs compression to cancel about 30 meV of tensile redshift below 0.3 % and then stop.

**Literature.** The indentation study the paper cites for tensile strain (ref. 35, MoSe2 monolayer on gel film) finds by finite-element modelling that lateral tensile strain and normal compression occur together, the tensile part about four times larger, at indentation depths up to 300 nm [C-004]. It gives no stage in which compression dominates and then saturates. Refs. 38 and 40 involve high-pressure photoluminescence and GPa-scale tip pressure, different loading conditions [C-014] [C-015].

**Alternatives.** Changes in the sampled area and component weights (the first moment depends on weights), and local heating or dielectric changes with the tip.

**Standard practice.** A contact-mechanics model for both strain components (P-25).

**Strongest reading.** Compression is a possible cause of a few-meV blueshift.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c, 4d; C-004
- **Would settle it:** a mechanical simulation of this geometry giving both strain components against piezo displacement.
- **Summary:** No mechanical evidence shows compression acting first and then saturating.

### F-04: calculated tensile rate

**Check.** Fig. 4d falls from 0.974 to 0.925 eV over 0.5 %, 9.8 meV per 0.1 %. The calculation details are in Supplementary Section IX. The statement is about the model; the measured slope is taken up in F-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** The plotted model result matches the quoted rate.

### F-05: tuning to the second telecom window

**Claim (verbatim).** "controlled local strain enables continuous tuning of their emission wavelength to the center of the second telecom window." (Abstract)

**Internal evidence.** The quantity tuned is the first moment of a broad band. 1239.84/0.9733 = 1273.8 nm unstrained and 1239.84/0.9560 = 1296.9 nm at 0.53 %: a shift of 23 nm, starting inside the 1260–1360 nm O band. The emission is tens of meV wide (about 27 meV for the narrowest component alone, more than 60 nm for the band). It holds for the Fig. 4 R-type series; the H-type band stays near 1.00 eV (1240 nm) through the whole indentation series of Fig. 1c, and the R-type spectrum of Fig. 1e peaks near 1247 nm. Beyond 0.41 % the measured slope falls to about 2 meV per 0.1 %.

**Literature.** MoS2/WSe2 moiré emission in the O band at room temperature without strain tuning is reported in ref. 33 [C-011].

**Alternatives.** Weight redistribution among components contributes to the first-moment shift.

**Standard practice.** State the window definition, tuning range and linewidth, and show more than one device (P-16, P-19).

**Strongest reading.** In one R-type spot the mean emission wavelength can be moved reversibly from about 1.274 to 1.297 µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, 1e, 4a, 4b; C-011
- **Would settle it:** tuning curves on several devices, both stackings, with linewidths.
- **Summary:** A 23 nm shift of a broad band in one series, already in the O band before strain.

### F-06: combined model against experiment

**Claim (verbatim).** "By combining the two calculated contributions, we model the overall tip-strain-dependent spectral behavior observed in our experiment" (p. 7)

**Internal evidence.** The model has a kink at 0.3 %, where the text says compression saturates; the value of that point and the compression–strain mapping are not derived in the main text. After the kink the model is a straight line near 10 meV per 0.1 %. The data fall by about 19 meV per 0.1 % between 0.31 and 0.41 % and about 2 meV per 0.1 % from 0.41 to 0.53 %. In Fig. 4e the X3 component moves only about 14 meV between 0 and 0.54 %, where tensile strain alone would give about 54 meV.

**Literature.** As F-03 [C-004].

**Alternatives.** A discrete event (slip or a change of emitting region) near 0.3–0.4 % would explain the step; this is a hypothesis.

**Standard practice.** Fit parameters declared and uncertainties shown (P-25, P-27).

**Strongest reading.** A two-term description with adjusted switching point reproduces the sign changes and end value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4d, 4e; Supplementary Section X not supplied; C-004
- **Would settle it:** Supplementary Section X and an independent strain and compression calibration.
- **Summary:** The curve matches the overall trend by construction and not the measured slopes.

### F-07: application candidates

**Claim (verbatim).** "This result establishes strain-engineered moiré excitons as promising candidates for practical applications in data transfer and processing." (p. 7)

**Internal evidence.** No quantum yield, lifetime, speed or coherence is measured.

**Literature.** Ref. 33 demonstrates a room-temperature O-band MoS2/WSe2 cavity source without strain tuning [C-011].

**Alternatives.** Not applicable.

**Standard practice.** A figure of merit for the application.

**Strongest reading.** The emission lies in a fiber-compatible band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-011
- **Would settle it:** device-relevant measurements.
- **Summary:** Wavelength compatibility is shown; application performance is not.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05, F-06
- Registry changes made in this phase: none
