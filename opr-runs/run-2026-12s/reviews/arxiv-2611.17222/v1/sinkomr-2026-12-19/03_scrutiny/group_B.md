# Group B: Polarization rotation inside 6H-SiC

### B-01: Helicity-odd rotation of about 3 urad

**Claim (verbatim).** "Upon photo-excitation a time-dependent polarization rotation signal was observed, peaking at ~3 µrad." (p. 5)

**Internal evidence.** Fig. 3b: the cropped panel gives a peak of 3.0 +/- 0.1 urad (the fitted curve peaks at 3.3), FWHM about 0.8 +/- 0.1 ps, baseline scatter about 0.1 urad. The signal is well resolved. Three displays of what S5 calls the same quantity disagree. Fig. S5.1c shows a peak of about 4.7 urad at -0.2 ps with a longer tail, not 3.0 urad at 0 ps. Fig. S9.1 gives about 1.3 urad at 9 mJ/cm2 and 2.6 at 18, so at the 10 mJ/cm2 of Fig. 3b about 1.5 to 2 urad (the fit curve 1.6). The fluence of S5.1 is not stated, and no reason is given for the differences (P-16, P-19).

**Literature.** Not applicable.

**Alternatives.** Helicity-even or instrumental contributions (see B-02); different data sets or fluence calibration between figures.

**Standard practice.** Consistent display of one dataset; error bars defined (P-3).

**Strongest reading.** A helicity-odd rotation of a few urad, with a peak between about 2 and 5 urad depending on the figure, is observed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b p. 6; Fig. S5.1c p. 25; Fig. S9.1 p. 31
- **Would settle it:** A statement of the dataset, fluence and time sampling behind each of Figs. 3b, S5.1 and S9.1.
- **Summary:** A few-urad odd signal is clear; its peak differs by up to a factor of two between three figures.

### B-02: Probe-angle averaging and half-difference

**Claim (verbatim).** "averaged the measured rotation over these angles to extract the polarization independent component, suppressing contributions from pump-induced linear birefringence and dichroism" (p. 5)

**Internal evidence.** S1.3 and Fig. S1.1 (p. 17) show by calculation that linear birefringence gives a sin 4-theta dependence and that circular birefringence does not depend on probe angle; averaging over 72 angles (0 to 355 deg, 5 deg steps; S5) removes the first exactly. Fig. S5.1a,b shows, however, that each helicity trace has a large helicity-even part: from my readings of the 300 dpi crop (uncertainty 0.5 urad) the half-sum reaches about -7.7 urad at -0.2 ps and +4.5 urad at +0.2 ps, larger than the odd part (4.7 urad). A probe-polarization-independent, helicity-even rotation is not expected in this symmetry (S1.2), and the paper does not discuss it. The half-difference removes it only if it is exactly even in helicity; a different residual polarization state for CP1 and CP2 (S4) would leave a remainder.

**Literature.** Refs 14-16 (C-005, C-003) treat the odd rotation, not the even part.

**Alternatives.** Imperfect averaging (detector balance), residual linear pump components with different orientation for the two helicities, pump-induced circular dichroism.

**Standard practice.** Show the even and odd parts and explain the even part (P-8, P-9, P-10).

**Strongest reading.** The averaging removes linear birefringence as calculated; the odd part of about 3 to 5 urad is extracted with an unexplained helicity-even background of comparable or larger size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5.1a,b p. 25; S1.3 p. 17
- **Would settle it:** The helicity-even component against pump polarization purity and against a linear-pump control, shown with the odd part.
- **Summary:** Averaging removes linear birefringence as calculated; a large unexplained helicity-even part remains.

### B-03: The equivalent field of 0.3 T

**Check.** Using the measured Verdet constant of 19 rad/T/m (Fig. S2.2: 48 urad at 11 mT in 240 um gives 18 rad/T/m) and 3.0 urad, B x L_eff = 3.0e-6/19 = 1.6e-7 T m. For 0.3 T the double-pass length is 0.53 um, i.e. 0.26 um per pass, the intensity penetration depth (0.25 um, S8). A field depth of 0.5 um per pass gives 0.16 T. The paper does not state the length it used; the value is a factor of two uncertain in the unstated depth and in the Fig. 3b to S9.1 amplitude difference (B-01), within "about 0.3 T" for the purpose of the argument (P-4, P-17).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 3 urad and 19 rad/T/m give 0.16 to 0.3 T depending on the unstated depth.

### B-04: The magnetization of 4 microtesla

**Check.** mu0 M = |chi| B_eq = 1.3e-5 x 0.3 T = 3.9 microtesla, as stated (S2, Fig. S2.1); with 0.16 T it is 2 microtesla. The assumption (the driven state as an externally applied field, Refs 2, 5, 21) is the paper's account of a published procedure, which I did not open (P-17).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The product of the stated susceptibility and equivalent field is 4 microtesla.

### B-05: "colossal" rotation, "similar to what was reported in previous work"

**Claim (verbatim).** "we observe a colossal polarization rotation inside a driven SiC crystal, similar to what was reported in previous work." (Abstract)

**Internal evidence.** The only number is 3 urad (Fig. 3b); no value from earlier work is given, and the paper compares neither the amplitude nor the equivalent field with Refs 4 or 5. "Colossal" is relative to what the equivalent-field reading predicts (0.3 T), which is stated, not to a rotation scale. The abstract's "5 MV/cm" is not in the body; from the fluences (10 and 40 mJ/cm2, 500 fs, Gaussian pulse) I compute peak vacuum fields of about 3.8 and 7.5 MV/cm (I = 0.94 F/tau; E = sqrt(2I/c eps0)); 5 MV/cm corresponds to about 18 mJ/cm2. Neither measured fluence maps onto it, and the definition (vacuum or in-crystal, circular or linear amplitude) is not given.

**Literature.** Ref. 4 (C-002) reports a Kerr rotation in SrTiO3; not compared quantitatively.

**Alternatives.** Not applicable.

**Standard practice.** A numerical comparison with the cited rotation and equivalent field (P-14, P-16).

**Strongest reading.** A helicity-odd rotation of about 3 urad is observed whose equivalent-field reading is about 0.3 T; "colossal" and "similar to what was reported in previous work" are not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; Fig. 3b p. 6
- **Would settle it:** A table of rotation, field and equivalent field for the cited experiments and this one, and the definition of "5 MV/cm".
- **Summary:** The 3 urad is shown; "colossal" and "similar" are not quantified and the pump field is not defined.

### B-06: "Above the saturation fluence threshold" at 10 mJ/cm2

**Claim (verbatim).** "with a fluence of 10 mJ/cm2, above the saturation fluence threshold" (Fig. 3 caption, p. 6)

**Internal evidence.** S9 (p. 31-32) gives F_sat = 6.17 mJ/cm2 from a fit with "Eq. XX" (an unnumbered equation). I digitized the 11 points of Fig. S9.1 (300 dpi, +/-0.1 urad, +/-1 mJ/cm2) and fitted A F/(F+F_sat): the best fit gives F_sat of about 23 mJ/cm2 (rms 0.24 urad); Phase 7 redigitized the points and found 26 mJ/cm2 (A = 5.3 urad, rms 0.29 urad), with F_sat between 16 and 43 mJ/cm2 within 20 % of the best rms. With F_sat = 6.17 the best amplitude is 3.7 urad and the rms 0.55 to 0.65 urad; the model exceeds the data by about 1.0 urad at 3 to 10 mJ/cm2 (1.3, 1.7, 2.3 urad against 0.2, 0.6, 1.3), far above the reading uncertainty. The grey curve itself, extracted pixel by pixel in Phase 7, is a saturation law with F_sat of about 24 mJ/cm2 and A of about 5.2 urad (rms 0.03 urad about the law); it passes through about 0.9 urad at 5 mJ/cm2, 1.5 at 10 and 2.2 at 18 (the 2.6 urad at 18 mJ/cm2 is a data point above the curve, which the first reading took for the curve), and F_sat = 6.17 would not reproduce it (rms 0.47 urad). At 10 mJ/cm2 the data (1.3 to 1.5 urad) are at about a third of the high-fluence value (4 to 5 urad), so the signal had not saturated. The amplitude at 10 mJ/cm2 in Fig. S9.1 (1.5 to 2 urad) also differs from Fig. 3b (3.0 urad).

**Literature.** Not applicable.

**Alternatives.** A different functional form from the one printed; a fluence calibration offset between data sets; or "saturation fluence threshold" meaning the onset of sublinear growth, which is not the F_sat of S9 (at 10 mJ/cm2 the curve is already about 30 % below its initial slope, so the caption would hold in that reading; the text of S9 defines F_sat as the parameter of the law).

**Standard practice.** A reported fit parameter should reproduce the plotted curve, with an uncertainty (P-3, P-18, P-23).

**Strongest reading.** The signal rises sublinearly with fluence and has a half-saturation scale of about 25 mJ/cm2 (16 to 43); 10 mJ/cm2 is below it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9.1 and S9 text, p. 31-32
- **Would settle it:** The fit function, F_sat with its uncertainty and the fitted curve overlaid on the data.
- **Summary:** The plotted data and curve imply F_sat of about 25 mJ/cm2 (16 to 43), not 6.17, so 10 mJ/cm2 is not above it.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04
- Registry changes made in this phase: none
