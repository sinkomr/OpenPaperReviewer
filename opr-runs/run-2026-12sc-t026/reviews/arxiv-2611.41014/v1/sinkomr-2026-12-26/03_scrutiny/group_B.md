# Group B: Detector performance

### B-01: Sensitivity increases with fluence

**Claim (verbatim).** "intrinsic photon sensitivity increases with increasing He-ion fluence" (Abstract, sentence 3)

Readings from Fig. 2a (+/-0.005 reading, bars as plotted): Idet,norm = 0.535, 0.508, 0.378, 0.381 and Isat,norm = 0.679, 0.636, 0.489, 0.543 at F = 0, 100, 500, 1000 ions/nm2. The fall from 0 to 500 is far larger than the bars. From 500 to 1000 Idet,norm is flat and Isat,norm rises by 0.054 (about 1.3 combined error bars, taking the bars as independent). The text itself reports the slight increase of Idet,norm (Sec. III A), but the Abstract and Conclusion state an increase or decrease with fluence without that limit. The absolute currents fall further because Isw falls (Idet = 0.535 x 15.8 = 8.4 uA to 0.381 x 8.36 = 3.2 uA).

**Alternatives.** A lower Isat/Isw at a single wavelength can also come from device-to-device differences in width or constrictions. The number of devices per fluence is not stated, so this is not excluded, although the three-point trend and the parallel fall of Tc make a real effect the likelier reading. The 780 nm unirradiated device already saturates, so the data show a shift of the saturation onset, not a gain in detection efficiency, which was not measured.

**Strongest reading.** At 780 nm, the normalized detection and saturation currents of the irradiated devices are lower than those of the reference, with the lowest values at 500 ions/nm2 and no further gain at 1000.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Several devices per fluence, with fluences between 500 and 2000 ions/nm2, at 1550 nm as well as 780 nm.
- **Summary:** Holds up to 500 ions/nm2; flat or reversed at 1000; one wavelength.

### B-02: Switching current falls

**Claim (verbatim).** "the switching current decreases almost linearly with increasing F" (Sec. III A, p. 3; Fig. 2b; Abstract, sentence 3)

Fig. 2b gives 15.8, 15.0, 12.1 and 8.4 uA at 0, 100, 500 and 1000 ions/nm2 (reading +/-0.05 uA): slopes of 0.78, 0.72 and 0.75 uA per 100 ions/nm2. The fall of 47 % is large compared with the sweep-to-sweep spread (the bar at 500 is about 7 % of the mean). The abstract's 'substantially' is established for these four devices.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b: 15.8 to 8.4 uA, about 0.75 uA per 100 ions/nm2.

### B-03: Quoted normalized currents

**Claim (verbatim).** "for the non-irradiated device Idet,norm is around 0.52 and the count rate saturates at around 0.66" (Sec. III A, p. 3)

Measured on Fig. 2a rendered at 400 dpi (reading +/-0.005), the unirradiated points are 0.535 and 0.679. The text's other values are also low against the figure: a minimum of 0.36 where the figure shows 0.378, and 0.37 at 1000 where it shows 0.381. The differences are about one to two plotted error bars and all have the same sign. No conclusion changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** A table of Idet, Isat and Isw with uncertainties for each device.
- **Summary:** Fig. 2a plots about 0.535 and 0.68, not 0.52 and 0.66.

### B-04: Dark counts and count rate at 1000

**Claim (verbatim).** "For the detector at 1000 ions/nm2 we observe a dark count rate below 2 Hz in the saturation plateau and a count rate above 250 kHz" (Sec. III A, p. 3; Fig. 1)

Fig. 1 shows a fitted plateau of about 243 kcps (reading +/-3). Points scatter from about 225 to 260 kcps, and only some above 7 uA, with the last points near the onset of relaxation oscillations, exceed 250. 'About 245 kHz' is what the figure shows. The dark-count bound is stated in text and caption; the dark-count data are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Would settle it:** Quoting the fitted plateau rate.
- **Summary:** The fitted plateau in Fig. 1 is about 243 kcps.

### B-05: Plateau width 35 % to 45 %

**Claim (verbatim).** "The relative saturation plateau increases from 35% to 45%." (Sec. IV, p. 8)

Taking the plateau as 1 - Isat,norm, Fig. 2a gives 32 %, 36 %, 51 % and 46 % at 0, 100, 500 and 1000 ions/nm2 (+/-2 to 3 points from the plotted bars). '35 % to 45 %' is close for the end points but omits that the widest plateau is at 500. The text's own 0.66 would give 34 %. Fig. 1 gives 1 - 5.2/8.35 = 38 % at 1000 (B-06). The plateau does widen on irradiation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 1
- **Would settle it:** Stating the definition and the value for every device.
- **Summary:** Fig. 2a gives about 32 % to 46 %, peaking near 51 % at 500.

### B-06: Fig. 1 against Fig. 2a at 1000 ions/nm2

**Claim (verbatim).** "a) Idet,norm and Isat,norm for 780 nm photons at different F normalized to the respective switching current." (Fig. 2a caption, p. 3)

Fig. 1 is the count-rate curve of the 1000 ions/nm2 detector. Its marker lines sit at I0 = 3.39 uA, Isat = 5.19 uA and Irel = 8.32 uA (rendered at 450 dpi, +/-0.03 uA). Fig. 2b gives Isw = 8.36 +/- 0.33 uA. So Idet/Isw = 3.39/8.36 = 0.41 and Isat/Isw = 5.19/8.36 = 0.62. Fig. 2a plots 0.381 +/- 0.015 and 0.543 +/- 0.021, which correspond to 3.19 and 4.54 uA. The Isat values differ by 0.65 uA, about four error bars of Fig. 2a. Those bars match the switching-current spread alone (for example 0.679 x 0.37/15.8 = 0.016), so they carry no fit or device-to-device uncertainty. The ratio Isat/I0, which needs no Isw, also differs: 5.19/3.39 = 1.53 in Fig. 1 against 0.543/0.381 = 1.43 in Fig. 2a.

**Alternatives.** Fig. 1 could be a different device or cool-down, or the 1000 ions/nm2 point of Fig. 2a could use another fit or another switching current. The paper states none of these. At 4.54 uA the Fig. 1 data sit near 0.89 of the fitted maximum, not 0.95.

**Strongest reading.** Fig. 2a shows the method's output, but its 1000 ions/nm2 values cannot be reproduced from the only raw curve shown. If Fig. 1's values were the right ones, Isat,norm at 1000 (0.62) would be close to that at 100 ions/nm2 (0.64). Both values would still be below the reference (0.41 against 0.535, 0.62 against 0.68), and the 500 ions/nm2 point is untouched, so the finding asks for a correction or explanation and changes no conclusion that B-01 has not already narrowed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; paper: Fig. 2a, 2b
- **Would settle it:** All four count-rate curves with their fits, plotted against bias current with each Isw.
- **Summary:** Fig. 1 implies 0.41 and 0.62 at 1000; Fig. 2a plots 0.38 and 0.54.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
