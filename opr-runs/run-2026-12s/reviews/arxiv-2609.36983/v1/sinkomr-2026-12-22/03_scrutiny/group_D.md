# Group D: Nighttime power

### D-01: Night temperature differences

**Check.** Fig. 4D (printed as the second panel C): top about 10-11 C, base 18 C for both samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 7; Fig. 4D
- **Summary:** Both panels show about 8 K.

### D-02: Night peak power 26 mW/m2

**Claim (verbatim).** "the 35-mm VO2TRC turns out to produce peak power density of 26 mW/m2 from the TEG stack" (Sec. 2, p. 7; Abstract; Fig. 4E)

**Internal evidence.** The highest curve in the cited figure (5 am, 31 Oct, printed as panel D) peaks at 23.0 mW/m^2 (read from the embedded raster figure, 236 ppi, +/-0.3). Its own I-V line gives the same: V about 20.5 mV at 1.4 mA = 28.7 uW; / 12.25 cm^2 = 23 mW/m^2. The 3 am and 1 am curves are lower (20 and 11).

**Alternatives.** A higher value at an hour not plotted is possible; the text points to this figure and names no other time.

**Strongest reading.** About 23 mW/m^2 peak on the night shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4E (printed panel D)
- **Would settle it:** The logged I-V data for the night, or a corrected value.
- **Summary:** The figure cited for it peaks at 23 mW/m2, not 26.

### D-03: Gain over black in vacuum, night

**Claim (verbatim).** "with 63% improvement compared to 16 mW/m2 from the 35-mm Black sample" (Sec. 2, p. 7; Abstract; Fig. 4E)

**Internal evidence.** The plotted peaks are 23.0 and 13.4 mW/m^2 (about 72%), neither equal to 26 and 16. The coating had the higher voltage (42 against 30-32 mV at 3 and 5 am), yet the reported temperature differences are the same or smaller for the coating (about 7 against 8 K, D-01). One TEG stack should give Voc nearly proportional to Delta T. At 1 am both give about 5 mV/K; at 3 and 5 am the coating gives about 6 and black about 4 mV/K.

**Alternatives.** (i) The top temperatures, taken at night by infrared camera (Methods), carry sample-dependent errors of a few kelvin; (ii) stack contact or wiring differed between the two nights; (iii) sky conditions differed, which would appear in Delta T and does not. Nothing in the paper decides between them.

**Standard practice.** Simultaneous or repeated runs, temperature uncertainty (P-2, P-3, P-4).

**Strongest reading.** On 31 October the coating stack produced more voltage and power than the black one did on 30 October. The margin as a coating property is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4D, 4E
- **Would settle it:** Same-night side-by-side runs on two stacks, then swapped, with contact thermometry on both TEG faces.
- **Summary:** Plotted black is 13.4 not 16, and the equal measured temperature differences do not explain any gain.

### D-04: Selectivity as the cause at night

**Claim (verbatim).** "with less radiative heating from the atmosphere outside the transparency window, the 35-mm VO2TRC turns out to produce peak power" (Sec. 2, p. 7)

**Internal evidence.** Less parasitic absorption should show as a colder top surface; Fig. 4D shows none. The insulating coating is not strongly selective: Fig. 3C shows emissivity of about 0.5 to 0.9 over much of 2-20 um outside 8-14 um. Vacuum tests with LiF, a far more selective emitter, gave only 45% more than black (29 against 20 mW/m^2, D-05; other sample size and season), less than the 63-72% claimed for this coating.

**Alternatives.** Temperature-reading error, night-to-night differences or stack differences (D-03).

**Standard practice.** A thermal balance model with a measured or fitted atmosphere, and same-night comparison (P-3, P-12).

**Strongest reading.** The coating absorbs less sky radiation outside the window than a black surface; that this produced the observed gain is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C, 4D
- **Would settle it:** A radiative balance calculation with the measured spectra and local atmosphere that predicts both temperatures and powers, checked in same-night runs.
- **Summary:** The measured temperatures show no extra cooling, and no model or control isolates selectivity.

### D-05: LiF reference at night

**Claim (verbatim).** "could further generate more power of 29 mW/m2, compared to 20 mW/m2 with the 2-inch Black sample" (Sec. 2, p. 7-8; Fig. S5)

**Internal evidence.** Fig. S5 was not supplied and not found. The LiF sample here (500 um, Al backed) differs from the one in [18] [C-013].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 2, p. 7-8; Fig. S5
- **Would settle it:** Fig. S5.
- **Summary:** The data are in Fig. S5, which was not available.

### D-06: Same cooling in vacuum and ambient

**Check.** Fig. 5C: about 10-11 K in both, on 1 and 2 July.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 8; Fig. 5C
- **Summary:** Both panels show about 10 K.

### D-07: Vacuum gain at night

**Claim (verbatim).** "generates 20 mW/m2 in vacuum with 43% better performance than that (14 mW/m2) in ambient condition" (Sec. 2, p. 8; Fig. 5D)

**Internal evidence.** Fig. 5D peaks: vacuum 20.3, ambient 12.1 mW/m^2 (read +/-0.3): about 68% better, not 43%. The vacuum value agrees with the text; the ambient value does not reach 14 at any plotted hour. The same 10 K gives 55 mV in vacuum and about 42 mV in ambient.

**Strongest reading.** Vacuum gave substantially more night power than ambient.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5C, 5D
- **Would settle it:** Correct the ambient value or the panel.
- **Summary:** The figure shows about 12 mW/m2 in ambient, not 14, and 20 in vacuum, a gain near 70%.

### D-08: Why the larger sample gives less

**Claim (verbatim).** "which is attributed to more radiative heating from the atmosphere and vacuum chamber wall at higher ambient temperature by about 10°C" (Sec. 2, p. 8)

**Internal evidence.** July, 2-inch, vacuum: about 10-11 K, Voc 55 mV, about 41 uW. October, 35 mm: about 7 K, Voc 42 mV, about 28 uW (Figs. 4D-E, 5C-D). The base was about 10 K warmer in July (Figs. 4D, 5C). The larger sample had the larger temperature difference, voltage and total power; only its power per area is lower (about 20 against 23 mW/m^2 plotted), with 1.65 times the area.

**Alternatives.** Sub-linear gain in cooling with added area (lateral temperature drop in the wafer is a hypothesis); a different month, humidity and sky; stack remounting. Warmer surroundings are a possible contributor: they are not excluded by the larger temperature difference, which the larger area can also explain.

**Strongest reading.** Total power rose with sample size, by less than the area; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4D, 4E, 5C, 5D
- **Would settle it:** Both sizes on one night, or a heat balance with the measured ambient and wall temperatures.
- **Summary:** No test separates extra heating from the change of sample size and season.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
