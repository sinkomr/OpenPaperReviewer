# Scrutiny, group C: densification kinetics

### C-01: Porosity decays as t^-1/2

**Claim (verbatim).** "When the porosity becomes below 0.2, it approximately follows power law with exponent -1/2 shown by dashed lines in Fig. 5." (Abstract; Sec. 4.1; Sec. 6)

**Internal evidence.** Reading the Fig. 5 image: slopes below theta = 0.2 are about 0.40 (47 MPa, 1300 C), 0.44-0.46 (47 MPa, 1350 C), 0.49-0.55 (80 MPa, 1300 C), 0.46 (80 MPa, 1350 C), 0.49 (47 MPa, 1400 C), 0.57 (80 MPa, 1400 C), each about +/-0.05 from reading. The two 47 MPa low-temperature runs cover less than a factor 1.6 in porosity.

**Literature.** None needed.

**Alternatives.** The law is the time integral of the cubic rate law (C-02), so it is not independent support; the exponent also depends on the chosen time zero.

**Standard practice.** A fitted exponent with range and uncertainty per run would be normal (P-2).

**Strongest reading.** Below 0.2 the porosity follows roughly t^-0.4 to t^-0.6.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Digitized late-time slopes are 0.40-0.57, which fits "approximately -1/2" over a short porosity range.

### C-02: Rate proportional to porosity cubed

**Claim (verbatim).** "The densification rate is approximately proportional to the porosity cubed at the porosity below 0.2." (Abstract; Sec. 4.1; Sec. 6)

**Internal evidence.** Slopes fitted here to points picked from the Fig. 6 image, theta <= 0.25: 2.8 (80 MPa, 1300 C), 3.0 (80, 1350), 2.8 (80, 1400), 3.1 (47, 1300), 2.9 (47, 1350), 3.1 (47, 1400). Narrow windows for the 47 MPa runs scatter from 2.3 to 3.4. Printed w values are reproduced to within about 8 % for the 80 MPa series.

**Literature.** None needed.

**Alternatives.** The relation is a correlation along each run, where time, porosity and grain structure change together; see D-03.

**Standard practice.** Fit range, method and uncertainty are not stated (P-6).

**Strongest reading.** Along each densification path the rate varies close to theta cubed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Fitting digitized Fig. 6 points gives slopes of about 2.3-3.4, consistent with about 3.

### C-03: Units of the rate factor

**Claim (verbatim).** "Table 4. Factors w (s-1) of cubic fit by Eq. (4.2) for isothermal isobar processes" (Table 4; Figs. 6, 13, 14)

**Internal evidence.** With d(theta)/dt = -w theta^3 (1-theta), at low porosity theta^-2 grows by about 2w per unit time. From Fig. 5, 80 MPa, 1300 C, theta goes from 0.134 at 40 min to 0.074 at 118 min: theta^-2 rises 126.8 in 78 min, so w = 0.81 per minute, against the printed 0.82. For 80 MPa, 1400 C (3 to 45 min) w is about 12 per minute against 11. As a second check, Table 3 final porosities equal (2wt)^-1/2 to within about 10 % with t in minutes: 80 MPa, 1400 C gives (2 x 11 x 60)^-1/2 = 0.028 against 0.031; with t in seconds it gives 0.0036.

**Literature.** None needed.

**Alternatives.** No other reading reconciles Fig. 5 with Fig. 6.

**Standard practice.** Unit check between two plots of one dataset (P-10).

**Strongest reading.** The w values are correct in min^-1. Exponents n and Q use ratios and are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. 6; Table 3
- **Would settle it:** Relabel Table 4 and Figs. 6, 13, 14 as min^-1, or divide the values by 60.
- **Summary:** Fig. 5 shows the rates are per minute; labelled s^-1 they are 60 times too large.

### C-04: Stress exponent about 3

**Claim (verbatim).** "The stress exponent of densification is around 3 and independent of temperature." (Abstract; Sec. 5.1; Sec. 6)

**Internal evidence.** n = ln(w80/w47)/ln(80/47) gives 2.96, 2.96, 3.11. The paper's 10 % uncertainty on w gives +/-0.27.

**Literature.** Not needed.

**Alternatives.** Two stress levels define an exponent but cannot test the power-law form or reveal a threshold; grain structure at equal porosity could differ between the two loads.

**Standard practice.** Three or more loads and repeat runs would be usual (P-14, P-11). The paper calls these "power fits" although each line joins two points.

**Strongest reading.** Between 47 and 80 MPa the rate at equal porosity rises as about the third power of the axial stress, at all three temperatures.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 4; Fig. 13
- **Summary:** 2.96, 2.96, 3.11 recompute from Table 4; with 10 % on w each is +/-0.27.

### C-05: Non-Arrhenius rate

**Check.** 227 against 894-931 kJ/mol, with about +/-60 on each from 10 % on w. One run per temperature and load.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 14
- **Summary:** The two interval slopes differ about fourfold, well beyond the propagated uncertainty.

### C-06: Apparent activation energy

**Claim (verbatim).** "The apparent activation energy of densification is independent of pressure but increases with temperature from approximately 230 kJ/mol at 1300-1350 °C to 900 kJ/mol at 1350-1400 °C." (Abstract; Sec. 5.2; Sec. 6)

**Internal evidence.** Recomputed with Eq. (5.3) from Table 4: 227, 227, 894, 931 kJ/mol.

**Literature.** The high-interval values exceed the 600-800 kJ/mol the paper quotes for lattice diffusion (E-09).

**Alternatives.** A temperature reading error of 10 K on a 50 K interval changes Q by about 20 %; grain structure that differs between temperatures at equal porosity would also enter Q. Neither is large enough to remove a fourfold change, on the data shown.

**Standard practice.** Three temperatures, one run each, no pyrometer calibration (P-3, P-11).

**Strongest reading.** As an apparent, empirical quantity: about 230 then about 900 kJ/mol, the same at both loads.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 4; Fig. 14
- **Summary:** 227/227 and 894/931 kJ/mol recompute; the change between intervals exceeds the propagated uncertainty.

### C-07: Uncertainty of Q

**Check.** Q = R T1 T2 ln(w2/w1)/(T2-T1). The sensitivity to ln(w2/w1) is 424 kJ/mol (1300-1350 C) and 452 kJ/mol (1350-1400 C). Independent 10 % errors give 0.14 in the log ratio, so +/-60 and +/-64 kJ/mol. The relative error of w does not carry over to Q. The temperature increase of Q still stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5.2; Eq. (5.3)
- **Would settle it:** Propagate the uncertainty of ln w, and of temperature, into each Q.
- **Summary:** 10 % on w gives about +/-60 kJ/mol: 26 % on 227 and 7 % on 900.

### C-08: w rises with T and load

**Check.** All six values are ordered as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 4
- **Summary:** Table 4 rises monotonically in both directions.

### C-09: Fig. 6 caption

**Check.** The line labels read w theta^3 and the text says "cubic fits".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 6; Sec. 4.1
- **Would settle it:** Correct the caption.
- **Summary:** The lines are labelled and described as cubic.

## Group C summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-05, C-06
- Registry changes made in this phase: none
