# Group A: Optical design and modelling

### A-01: Doping and VO2 thickness

**Check.** Fig. 2A (upper left) marks 10^20 cm^-3 and 1050 nm in a low-reflectance region of the calculated map. A transfer-matrix design result with the model stated in Methods; the inputs (Drude parameters, fitted VO2 indices) are cited, not tabulated (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 4; Fig. 2A
- **Summary:** The calculated map in Fig. 2A shows the stated optimum.

### A-02: Choice of 400 nm Si spacer

**Check.** Fig. 2A places Si (n = 3.4, 400 nm) in the low-reflectance band, and the measured 400 nm Si on HDSi spectrum (Fig. 2B) has R close to 0 at 10.2 um.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 5; Fig. 2A
- **Summary:** Calculated map and measured Si/HDSi spectrum both show the dip near 10 um.

### A-03: Dip moves with spacer thickness

**Check.** Fig. 2B: minima near 6.8, 7.8, 9.0 and 10.2 um for 100 to 400 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 5; Fig. 2B
- **Summary:** The calculated curves for 100 to 400 nm show the shift.

### A-04: Measurement against model

**Claim (verbatim).** "This is further confirmed by the measured reflectance from bare HDSi wafer and that sputtered with 400-nm silicon spacer, which are in excellent agreement with modeling." (Sec. 2, p. 5; Fig. 2B)

**Internal evidence.** For 400 nm Si on HDSi the measured (green) and calculated curves agree well from about 8 to 13 um, including the dip at 10.2 um. Below 7 um they separate (measured maximum about 0.54 near 5.7 um). For the bare wafer Fig. 2B shows no calculated curve. The only one is the dashed bare-HDSi emissivity in Fig. 1B, whose maximum (about 0.84 at 6.1 um, so R about 0.16) lies at a longer wavelength than the measured reflectance minimum (0.165 at 4.8 um), read +/-0.2 um. Fig. 1B and Fig. 2B are separate panels with different axes.

**Alternatives.** A doping level different from the nominal 10^20 cm^-3 would move the plasma edge in this way (hypothesis). No carrier-concentration measurement is reported.

**Strongest reading.** The model predicts the position of the reflectance dip of the Si-coated wafer well; agreement for the bare wafer is only approximate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 5; Fig. 2B
- **Would settle it:** Overlay the calculated bare-HDSi reflectance on the measurement, and report a measured carrier concentration.
- **Summary:** Agreement is close for the coated dip; the bare-wafer minimum sits about 1.3 um from the modelled one.

### A-05: Phase-matching wavelength

**Claim (verbatim).** "With addition of 400-nm insulating VO2 and 50-nm SiO2, the π/2 phase shift occurs" (Sec. 2, p. 5; Fig. 2C)

**Internal evidence.** Fig. 2C, Fig. 2D, Fig. 1B and the fabrication (Fig. 3A) all use 300 nm VO2. The sentence says 400 nm. Fig. 2C labels its curve 300nmVO2-50nmSiO2-400nmSi-HDSi and crosses 0.5 at 11.2 um.

**Strongest reading.** With 300 nm VO2 the calculated phase condition is met at 11.2 um.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 5; Fig. 2C
- **Would settle it:** Correct the thickness in the text.
- **Summary:** The phase result holds for the 300 nm VO2 of Fig. 2C; the text says 400 nm.

### A-06: Reflectance with and without VO2

**Claim (verbatim).** "This is confirmed by the calculated reflectance (Figure 2D), which reaches zero" (Sec. 2, p. 5; Fig. 2D)

**Internal evidence.** Caption and text give Fig. 2D as calculation. Its green 400nmSi-HDSi curve was compared with the green curve labelled "measured" in Fig. 2B by reading both at 18 wavelengths from 2 to 20 um: the largest difference is about 0.01 in reflectance, within reading error, and the fine structure near 19 um is the same. It is not the grey calculated 400 nm curve of Fig. 2B, which differs visibly (for example near 5 to 6 um). So the panel shows measured data for the structure without VO2. Whether the orange curve (with VO2) is calculated or measured cannot be told from the figure.

**Alternatives.** A calculation would not reproduce a measured spectrum this closely while another calculation of the same structure differs from it.

**Strongest reading.** Near-zero reflectance at about 10.2 um is shown for Si/HDSi by measurement (Fig. 2B) and calculation (grey curve); with VO2 the minimum near 10.9 um rests on the orange curve. The design conclusion survives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 5; Fig. 2D
- **Would settle it:** State the origin of each curve in Fig. 2D, or replace it with the calculated spectra.
- **Summary:** The Si/HDSi curve shown as calculated in Fig. 2D is the measured curve of Fig. 2B.

### A-07: Field distribution

**Check.** Fig. 2E shows the calculated contrast; the measured emissivity at 11 um falls from about 1.0 to about 0.25 (Fig. 3C).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 5; Fig. 2E
- **Summary:** The simulated field maps and measured spectra agree in sense.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
