# Group C: Avalanche mechanism, field and temperature

### C-01: The regenerative feedback is triggered by avalanche at J2

**Claim (verbatim).** "The regenerative feedback underlying thyristor operation is triggered by an avalanche process localized at the high-field J2 junction, corroborated by spatially resolved photocurrent mapping (Fig. 1e)." (p. 5)

**Internal evidence.** (1) Fig. 1e: one photocurrent maximum near 6.2 µm, about 0.8 µm wide, at V_AK ≤ 3.5 V, which is far below V_BO (18–183 V in the devices shown); the map shows where the largest field-separated photocurrent is at low bias, not where multiplication or breakdown occurs. (2) Fig. 1g: at CG = 0 V, V_BO rises from about 29 V (21 °C) to about 72 V (120 °C), +0.43 V/K, about +1.5 %/K of the room-temperature value (calculation), for one device. (3) Fig. 1f: see C-02. The text's exponential photo-response (C-09) is not shown. No multiplication factor M(V) is measured on an isolated J2, no electroluminescence, no length scaling.

**Literature.** The paper's own ref. 36 (C-001) reports that in 2D TMD transistors breakdown is a competition of defect-assisted impact ionization, minority-carrier injection and Fowler–Nordheim tunnelling injection, and that V_Cr depends on slew rate; none of these alternatives is tested here. Sze and Gibbons (C-008, not opened) is the benchmark for avalanche breakdown voltages and their temperature coefficient.

**Alternatives.** A positive V_BO temperature coefficient excludes band-to-band tunnelling and simple thermal-carrier triggering at CG = 0 V (both give a falling V_BO with T; the paper itself reports a falling V_BO with T at CG = 2 V, Fig. 3e, and attributes it to thermal carriers), so it is real, if non-specific, evidence for an impact-ionization-type trigger. Not excluded: charge trapping at SiO2 or adsorbates under high field, injection at Schottky contacts, self-heating S-type switching (about 0.16 µW to 3 mW at breakover, calculation) and regenerative switching without multiplication.

**Standard practice.** Show multiplication directly on the junction (P-25), and separate heating by pulsed I–V and length scaling (P-24).

**Strongest reading.** J2, the reverse-biased junction, carries the largest photoresponse, and the CG = 0 V breakover voltage rises with temperature in the one device measured, which fits an impact-ionization-type trigger better than tunnelling or thermal runaway. That avalanche is the trigger is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, 1g, 3e; C-001
- **Would settle it:** Photocurrent gain M(V) on an isolated J2 junction up to its breakdown, repeated for several junction lengths, with pulsed I–V to bound heating.
- **Summary:** J2 is the high-field junction and the temperature trend fits impact ionization, but avalanche is not isolated from other triggers.

### C-02: Impact-ionization index n = 32

**Claim (verbatim).** "an impact-ionization index of n = 32" (Abstract, p. 1; Fig. 1f)

**Internal evidence.** Fig. 1f (300 dpi): ln V_AK runs from 2.845 to 3.18, so V_AK = 17–24 V; the line is fitted over ln V ≈ 2.845–2.935 (17–19 V, about 10 points), and the slope from the plotted points is (−0.4 − (−3.3))/0.09 ≈ 32. The points saturate at ln(1−1/M) ≈ 0 for V > 20 V. The caption says the fit is "for Fig. d", but Fig. 1d breaks over at 183 V (ln 183 = 5.2, off the axis). So the fitted curve is not the curve of Fig. 1d, or V_AK is a different variable; the paper does not say. With n = 32 the fit gives V_B = 19 V (calculation: ln V_B = 2.845 + 3.3/32), not 183 V. M is not defined; in ref. 36 (C-001) M = I_DS/I_sat with a saturation-current baseline, and Fig. 1d has no saturation. The fit window spans a 9 % voltage range, over which M goes from about 1.04 to 3 (calculation); n is set by a few points and no uncertainty is given.

**Literature.** Ref. 36 (C-001, full text): n = 6–16 for MoS2 FETs; the paper's 32 is double the largest value in its own cited source. Miller (C-005, not opened) is the benchmark for typical n in Ge, Si, GaAs; I recall values of a few units, unverified.

**Alternatives.** A steep onset of current at the start of regenerative switching gives a large slope in these coordinates whether or not multiplication is present.

**Standard practice.** Define M, give the fit window and its uncertainty, show the fit's sensitivity to the window (P-10, P-23).

**Strongest reading.** On the plotted points, a straight line in ln(1−1/M) against ln V_AK has slope about 32 over 17–19 V. That this is the impact-ionization index of the device in Fig. 1d is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f axis range vs Fig. 1d; C-001
- **Would settle it:** The extraction of M from the Fig. 1d data, with the fit window varied and the uncertainty on n.
- **Summary:** The slope of about 32 follows from the plotted points, but they cover 17–24 V, not the 183 V device, and M is undefined.

### C-03: High n means efficient multiplication that outperforms conventional semiconductors

**Claim (verbatim).** "demonstrating efficient avalanche multiplication which outperforms that of conventional semiconductors" (Conclusion, p. 10–11)

**Internal evidence.** No comparison is shown: the "comparison of different material-based thyristor's performance metrics" (p. 9) is not in the PDF, and refs. 39–45 are not cited in the text. In the empirical law, n sets how sharply M rises as V approaches V_B, while "efficiency" in the sense of a low breakdown voltage is set by V_B. The authors' strongest reply is that their own source reads a larger n as "more efficient avalanche multiplication" and "considerably higher than for silicon" (ref. 36, C-001, Results on Fig. 2b), so n = 32 would "outperform" silicon by that source's convention; that reply holds only if n = 32 is the index of the Fig. 1d device (C-02) and M is defined as in ref. 36, neither of which is shown, and the comparison itself (p. 9, refs. 39–45) is absent. Hence Unsupported, blocked by C-02. The explanation in the text rests on refs. 36 and 37: ref. 36 (C-001) gives n of 6–16 for MoS2 FETs and attributes it to screening and confinement in a FET channel; ref. 37 (C-004) does not discuss avalanche at all.

**Literature.** C-001, C-004.

**Alternatives.** See C-02.

**Standard practice.** A table of n and V_B or critical field for named materials, from opened sources (P-11, P-14).

**Strongest reading.** None beyond C-02's fit slope.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 9–11, reference list; C-001; C-004
- **Would settle it:** The omitted comparison, with sources and the same definition of M.
- **Summary:** The comparison with conventional semiconductors is not shown, and n is not an efficiency.

### C-04: Critical field of about 1 MV/cm

**Claim (verbatim).** "corresponding to a critical electric field of ~1 MV cm-1" (Abstract, p. 1; p. 5)

**Internal evidence.** The estimate is E = V_BO/W with W ≈ 1 µm from KPFM. With the paper's numbers, 183 V/1 µm = 1.8 MV/cm, and the typical devices (68 V, 45–86 V) give 0.7 MV/cm (0.45–0.86), so "~1" matches neither the headline device nor the median; it lies between them. Further, V_BO is the whole anode voltage, which is shared across three junctions and series resistance, not the voltage across J2; and V/W is a mean field, while the peak field in a one-sided abrupt junction is twice that (standard textbook result, unopened). The width is not shown (C-05). As an illustration with an assumption: if W were the zero-bias width in a simple abrupt-junction picture with the paper's own ~70 mV potential difference, W would scale as the square root of the bias and be about 50 µm at 183 V (calculation), larger than the whole device, so a width taken at zero bias cannot set the field at breakover. The abstract also says the voltage is "across an active-material thickness of ~1.2 nm"; the field is lateral over about 1 µm, so the abstract's phrase misdirects.

**Literature.** For orientation only: avalanche critical fields of about 0.3 MV/cm (Si) and 2–3 MV/cm (SiC) are textbook values (Sze, unopened), so ~1 MV/cm is not exceptional.

**Alternatives.** Not applicable; this is a derived number.

**Standard practice.** A field from a device simulation or a depletion model with the measured doping, and a statement of what V is dropped across J2 (P-4, P-26).

**Strongest reading.** V_BO divided by an assumed 1 µm gives 0.45–0.86 MV/cm for typical devices and 1.8 MV/cm for the 183 V device; an average field of order 1 MV/cm is a fair order of magnitude, a critical field is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: p. 5; Fig. 1d; Fig. 2d
- **Would settle it:** The field at breakover from a device model constrained by the measured junction widths, and the junction voltage from a three-terminal measurement.
- **Summary:** V_BO/1 µm gives 0.45–1.8 MV/cm; this is a mean field with an unshown width, not a critical field.

### C-05: Depletion width of about 1 µm from KPFM

**Check.** No KPFM image, line profile or model is given (see A-05). KPFM measures a surface potential distribution with a tip-limited resolution of tens of nm and a profile broadened by the tip and by surface charge (Melitz et al., C-009, not opened), at zero electrical bias; the width under 18–183 V bias is not measured by it. How a width of 1 µm follows from a 70 mV difference is not explained. This number carries the headline field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; no KPFM data
- **Would settle it:** The KPFM data and the model that gives the width.
- **Summary:** The 1 µm width is stated without data and cannot hold at breakover bias.

### C-06: V_BO rises with temperature at CG = 0 V

**Check.** Fig. 1g shows six curves (21–120 °C) from one device with breakover at about 29, 39, 54, 62, 67 and 72 V (± 2 V), a monotonic rise. Statistics at CG = 0 V against temperature are not shown (Fig. 3e is at CG = 2 V and falls). The observation as stated holds for the device shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g
- **Summary:** One device shows a rise from about 29 to about 72 V over 21–120 °C.

### C-07: A temperature-increasing breakdown indicates avalanche

**Check.** Positive temperature dependence of a breakdown voltage is the standard discriminator between avalanche (phonon scattering shortens the mean free path) and tunnelling (Sze and Gibbons, C-008, not opened); it is real evidence here. But +1.5 %/K is much steeper than the roughly 0.1 %/K I recall for silicon junctions (unverified), the data are from one device, and a thyristor trigger depends on the current gains, which also vary with temperature. "Indicates avalanche-dominated" is stronger than "is consistent with avalanche rather than tunnelling" (C-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; C-008
- **Would settle it:** The same trend over several devices, with the temperature coefficient compared to junction avalanche in a reference material.
- **Summary:** The positive trend excludes tunnelling but does not by itself identify avalanche.

### C-08: Maximum photocurrent at J2

**Check.** Fig. 1e shows one maximum at about 6.2 µm, with dotted lines marking the junctions, and weak signal elsewhere; the junction is reverse biased and the field is largest there. The map is taken at V_AK ≤ 3.5 V, and the width (about 0.8 µm) fits a ~1 µm spot in Methods. The claim as stated is an observation of where the photocurrent is largest, which the map supports; only one peak is seen for three junctions, so J1 and J3 are flat, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Summary:** The photocurrent map has one maximum at the junction taken as J2.

### C-09: Exponential photo-response evidences avalanche

**Check.** No figure shows I_AK against illumination for J2 in the blocking state; Fig. 4 shows the breakover voltage against power, not an exponential rise of current. "Negligible photocurrent at J1 and J3 confirms their forward-biased conduction state" is a different statement; a forward-biased junction gives little photocurrent for any mechanism. Neither supports multiplication.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; no data panel for it
- **Would settle it:** Photocurrent against bias and power at J2 below V_BO, with the multiplication factor.
- **Summary:** The exponential photo-response is asserted but not shown.

### C-10: Two-transistor regenerative picture

**Check.** The p-n-p-n two-transistor picture is the established account of thyristor switching (Moll et al., C-006, not opened). The paper's data are consistent with it in kind (S-shape, gate sensitivity of V_BO in Fig. 2a, hysteresis). It does not test it: no current gains, no dependence of the gains on current, no junction-by-junction measurement. Speculation: with micrometre-long, low-lifetime 2D bases the current gains may be well below unity, so triggering would need multiplication or a thermal contribution; this is an assumption, not a finding.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 2a; C-006
- **Would settle it:** Current gain of the pnp and npn segments from three-terminal measurements.
- **Summary:** The regenerative picture fits the I–V shape but its gains are not measured.

### C-11: Linear V_BO–current relation from space-charge-limited conduction

**Check.** Fig. 3c plots I_AK against "anode blocking voltage" and the data are straight lines up to 40 °C. A straight line in I against V is ohmic; trap-free space-charge-limited conduction gives I ∝ V² and trapped regimes steeper power laws (Lampert, C-010, not opened; standard result). The text says "V_BO ... linear relationship with anode current", which is a different pair of quantities, and cites ref. 38 (C-002), which could not be read. The attribution is not supported by the shown data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3c; C-002 (could not access)
- **Would settle it:** A log–log I–V plot showing the exponent, and the relevant passage of ref. 38.
- **Summary:** A linear I–V is ohmic, not space-charge-limited, and the cited source was not readable.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-02, G-06), C-02 (C-03), C-05 (C-04)
- Registry changes made in this phase: none
