# Group B: Gated Hall

### B-01: Four-probe Hall with voltage probes is standard

**Check.** Fig. S1 shows separate voltage and Hall probes. This applies to the Hall data only, not to the two-terminal MR (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Four-probe Hall with voltage probes is standard.

### B-02: The standard was not opened and probe spacings are not given

**Claim (verbatim).** "The Hall bar geometry satisfies the requirements of the ASTM F76 standard" (p. 5)

**Internal evidence.** Only overall length and width are given; arm widths and probe spacing are not.

**Literature.** ASTM F76 was not opened in this run.

**Alternatives.** Not applicable.

**Standard practice.** Give a dimensioned layout.

**Strongest reading.** The bar has a length-to-width ratio of 6.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Would settle it:** A dimensioned Hall-bar drawing checked against F76.
- **Summary:** The standard was not opened and probe spacings are not given.

### B-03: True at 2 K only

**Claim (verbatim).** "All 𝑛𝑛Hall and 𝜇𝜇Hall data reported here are taken above these values" (p. 5-6)

**Internal evidence.** The stated limits are -0.8 V (In2O3) and -1.2 V (IZO), found at 2 K. In Fig. 3c,d the 100-300 K points extend to about -1.0 V, and in Fig. 3e,f the IZO points extend to about -1.9 V.

**Literature.** Not needed.

**Alternatives.** The limits may have been set separately at each temperature; the text does not say so.

**Standard practice.** State the cut-off for each temperature.

**Strongest reading.** 2 K data respect the stated limits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,e; p. 5
- **Would settle it:** State the cut-off used at 100-300 K.
- **Summary:** True at 2 K only; higher-temperature points lie below the stated gate voltages.

### B-04: Matches Fig. 3c

**Check.** Matches the peaks in Fig. 3c within reading error. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Matches Fig. 3c.

### B-05: Matches Fig. 3e

**Check.** Matches Fig. 3e within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Matches Fig. 3e.

### B-06: Fig. 3d is close to linear with slope near 1.0e13 cm-2/V

**Check.** Fig. 3d is nearly linear. The slope, about 1.0e13 cm-2/V, implies Cox near 1.6 uF/cm2; Cox and VTH are not quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Fig. 3d is close to linear with slope near 1.0e13 cm-2/V.

### B-07: Follows from eq. 1 for two same-sign carriers at low field

**Check.** For same-sign carriers eq. 1 gives nHall <= nFree + nLoc by the Cauchy-Schwarz inequality, with equality only for equal mobilities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: eq. 1
- **Summary:** Follows from eq. 1 for two same-sign carriers at low field.

### B-08: Eq. 1 gives the largest error at a small ratio

**Claim (verbatim).** "The error magnifies with increasing mobility ratio 𝜇𝜇Loc /𝜇𝜇Free" (p. 7)

**Internal evidence.** With r = muLoc/muFree, eq. 1 gives nHall/(nF+nL) = (nF + r nL)^2 / [(nF + r^2 nL)(nF + nL)]. At r = 1 this is 1 (no error); as r goes to 0 it falls to nF/(nF+nL). For r below 1, the physical case for hopping, the error grows as r decreases.

**Literature.** Not needed.

**Alternatives.** The authors may have meant muFree/muLoc.

**Standard practice.** Not applicable.

**Strongest reading.** The error grows with the disparity of the two mobilities.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eq. 1, p. 7
- **Would settle it:** Invert the ratio in the sentence.
- **Summary:** Eq. 1 gives the largest error at a small ratio; the direction is reversed.

### B-09: The kink is visible

**Claim (verbatim).** "the 𝑛𝑛Hall of the IZO device exhibits an obvious non-linearity at 2 K, which indicates that the measured 𝑛𝑛Hall is governed by the mobility of two distinct carriers" (p. 6, Fig. 3f)

**Internal evidence.** Fig. 3f shows a mild change of slope at 2 K.

**Literature.** Two-carrier analysis of Hall data is established [C-008].

**Alternatives.** Incomplete charging or threshold hysteresis, non-equilibrated traps at 2 K, percolative inhomogeneity, or Hall anomalies in the hopping regime; none is excluded.

**Standard practice.** Field-dependent Hall fits (nonlinear VXY(B)) would test for two carriers; VXY at many field values exists (Fig. 3b for In2O3, S2 for IZO), but the test is not shown.

**Strongest reading.** The IZO data are compatible with a two-population description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-008
- **Would settle it:** Fit VXY(B) and resistivity(B) at fixed VGS with two carriers.
- **Summary:** The kink is visible; a two-carrier origin is one possible reading.

### B-10: The plotted populations require a localized-to-free mobility ratio near 0.4, which is not hopping-like

**Claim (verbatim).** "The resulting numerical 𝑛𝑛Hall –VGS reproduces the experimental data of the IZO device at 2 K, indicating a high density of localized states in the amorphous channel" (p. 8, Fig. 3f, S3)

**Internal evidence.** The fit has a free mobility ratio, a multi-parameter DOS and n0, none reported. Reading Fig. 3f at VGS = 3 V gives nFree = 2.6, nLoc = 0.92, nHall = 3.2 (1e13 cm-2). Solving eq. 1, (2.6+0.92r)^2/(2.6+0.92r^2) = 3.2, gives r = 0.39 (0.31 to 0.49 for nHall 3.1 to 3.3). The text argues the two mobilities 'differ greatly' at low temperature; localized carriers with 30-50% of the free mobility at 2 K do not fit that picture.

**Literature.** Not needed.

**Alternatives.** A flexible DOS plus two free scalars can reproduce a smooth curve for many parameter sets.

**Standard practice.** Report parameters, correlations and residuals (P-14, P-17).

**Strongest reading.** A two-population curve can be made to follow the data; this does not measure a localized density. The paper itself calls the DOS approximate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, eq. 1, SI section 3
- **Would settle it:** Report the fitted r, n0 and DOS parameters and show that alternatives fail.
- **Summary:** The plotted populations require a localized-to-free mobility ratio near 0.4, which is not hopping-like; the fitted ratio is not reported.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
