# Group B: room-temperature transistor results and TCAD

### B-01: Room-temperature improvement

**Check.** Fig. 2a shows directly, on a log scale, much steeper QSOI curves; Fig. 2d gives median swings of about 104 against 193 mV/dec at zero back gate. This holds without any threshold-extraction criterion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a and 2d show steeper, far better grouped QSOI transfer curves.

### B-02: Reduced wafer-level variability

**Check.** The raw Id-Vg curves (Fig. 2a) and the box heights in Fig. 2b-d show a much narrower QSOI spread. The exact ratio depends on an unstated extraction criterion (B-04, B-05), but the qualitative reduction does not.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The narrower QSOI spread is visible in raw curves and in all box plots.

### B-03: FD-SOI threshold sign

**Claim (verbatim).** "the bilinear arrays built with 28nm FD-SOI technology show a very negative threshold voltage (VTH )" (Sec. IV-A, p. 2)

**Internal evidence.** Fig. 2a (BG = 0 V): FD-SOI curves conduct at lower gate voltage than QSOI; at 1e-8 A they cross at about -0.8 to -0.2 V against about 0.0 to 0.3 V. But Fig. 2b at BG = 0 V and Fig. 2c at 0 V barriers show a FD-SOI median VTH of about +0.73 V (read ±0.05 V), with QSOI at about +0.02 V. The box plots therefore give FD-SOI a strongly positive threshold, about 0.7 V above QSOI, the opposite ordering to Fig. 2a.

**Literature.** No outside source is involved.

**Alternatives.** A different extraction criterion (for example a high constant current near 3e-7 A or a linear extrapolation on stretched curves) might give positive values; the paper states no criterion. A labelling or sign error in Fig. 2b/c is another possibility. Nothing in the paper distinguishes them.

**Standard practice.** One stated criterion, applied alike to both technologies (P-16). Items: P-10, P-16.

**Strongest reading.** At low drain current FD-SOI arrays turn on at much more negative gate voltage than QSOI: Fig. 2a shows them still conducting at -1 V, where the QSOI arrays are off. That narrower statement is established. The sentence does not hold as a statement about the extracted VTH: Fig. 2b/c give FD-SOI a positive median of about +0.73 V, and the paper states no criterion that would reconcile the two. The headline comparison (B-01, B-02) rests on Fig. 2a and 2d and is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, 2c, p. 3
- **Would settle it:** The threshold criterion and the FD-SOI curves with extracted VTH marked on each.
- **Summary:** Fig. 2a shows the negative turn-on, but Fig. 2b and 2c put the FD-SOI median threshold at about +0.7 V.

### B-04: QSOI array threshold spread

**Check.** QSOI curves in Fig. 2a are tightly grouped and the BG = 0 V box in Fig. 2b spans about -0.04 to 0.13 V, compatible with 41 mV. The criterion is unstated (note only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Curves and box plots agree with a spread of a few tens of mV.

### B-05: FD-SOI threshold spread

**Claim (verbatim).** "with a large dispersion of σVTH = 385mV." (Sec. IV-A, p. 2)

**Internal evidence.** Fig. 2a shows a wide FD-SOI spread; about 13 curves are distinguishable although 28 dies are described. The number follows from the same VTH extraction that conflicts with Fig. 2a in sign (B-03), and Fig. 2b includes a single value near -1.07 V that would inflate a standard deviation.

**Literature.** None needed.

**Alternatives.** Extraction failures on shallow curves could inflate the spread.

**Standard practice.** Stated criterion, number of devices entering, and a robust width (P-16, P-11). Items: P-16.

**Strongest reading.** FD-SOI threshold spread is several times the QSOI spread; 385 mV is not independently checkable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** Criterion, number of devices and outlier treatment.
- **Summary:** The spread is clearly large, but its value rests on an unexplained extraction.

### B-06: Cause of FD-SOI degradation

**Claim (verbatim).** "Whereas the 28nm FD-SOI technology performance is on par with state-of-the-art for standard transistors [14], the degradation we observe here is due to the specific design of our qubit devices" (Sec. IV-A, p. 2)

**Internal evidence.** The comparison is between two processes on what is described as the same array, so the data show that the design in the standard process is degraded; they do not isolate design as the cause, since changing the process removes much of it.

**Literature.** [14] (2014) was confirmed as a record only [C-002]; its values and whether they concern the same 28nm process were not checked.

**Alternatives.** Intergate-stack or process-integration effects specific to the added vias.

**Standard practice.** Standard transistors from the same wafers as a control; Sec. III says test transistors were measured but none is shown.

**Strongest reading.** The standard process gives poor characteristics for this qubit layout.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, III, IV-A; C-002
- **Would settle it:** Standard-transistor curves from the same FD-SOI wafers.
- **Summary:** The same design works in QSOI, so design and process jointly matter; [14] was not readable.

### B-07: QSOI tuning factors

**Check.** Recomputed from medians: back gate (-0.67 - 0.02)/2 V = -345 mV/V; vias (-0.10 - 0.16)/4 V = -65 mV/V. No uncertainty is given (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Slopes of the plotted medians reproduce both values.

### B-08: FD-SOI tuning factors

**Claim (verbatim).** "the standard 28nm FD-SOI technology tuning factor is −1013mV/V for the back gate and −491mV/V for the barrier vias for our devices." (Sec. IV-A, p. 2)

**Internal evidence.** Back-gate medians are about +0.73, -0.72, -0.93 V at 0, 1, 2 V: the steps are -1.45 and -0.21 V/V, so one slope of -1.01 V/V does not describe them. At BG = 2 V the lower box edge coincides with the lower whisker near -1.31 V, which looks like a measurement floor, and the Fig. 2d caption says the FD-SOI data at this bias are shifted outside the measuring range. Barrier medians exist only at 0, 1, 2 V; the line is extended to -2 V. Slopes through the plotted medians are about -0.83 V/V (back gate) and -0.59 V/V (vias), not -1.01 and -0.49, so the quoted factors are not slopes of the medians; what was fitted is not stated. All values inherit the B-03 conflict.

**Literature.** None needed.

**Alternatives.** The non-linearity may come from extraction failures or censoring at the sweep limit.

**Standard practice.** Fit range, censored points and criterion stated (P-5). Items: P-5, P-16.

**Strongest reading.** The back gate and vias act more strongly on FD-SOI than on QSOI devices; the two numbers are not established as coupling factors. No statement in the abstract or Sec. V uses them, and the poor FD-SOI plunger control they are used to explain is visible independently in the swing and curves of Fig. 2a and 2d.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c, 2d caption
- **Would settle it:** Extraction criterion and censoring fraction; slopes refitted without floor-limited data.
- **Summary:** The FD-SOI factors are not slopes of the medians and rest on unexplained, partly floor-limited VTH data.

### B-09: Why vias couple weakly

**Claim (verbatim).** "The barrier vias have a lower tuning factor comparing to the back gate because they have a lower capacitive coupling with the channel due to screening from the plunger gates." (Sec. IV-A, p. 2)

**Internal evidence.** A smaller tuning factor is a smaller capacitance ratio. Screening is plausible from the geometry in Fig. 1, but no simulation or layout variation isolates it.

**Literature.** None cited.

**Alternatives.** Via distance, area and dielectric thickness.

**Standard practice.** A TCAD field map would test it.

**Strongest reading.** The vias couple more weakly to the channel than the back gate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c
- **Would settle it:** TCAD coupling with and without the plunger gates.
- **Summary:** Weaker coupling is what the factor measures; screening as its cause is not tested.

### B-10: 300 K as predictor of 2 K

**Claim (verbatim).** "We have found that each of these functionalities at 300K is a strong indicator of their behavior and utility at 2K and below." (Sec. IV-A, p. 2)

**Internal evidence.** No scatter plot, correlation coefficient or yield by split links room-temperature metrics to dot behaviour. Fig. 3 right shows median VTH trends at two temperatures, not device-by-device correspondence.

**Literature.** None cited.

**Alternatives.** Room-temperature metrics could miss cryogenic disorder.

**Standard practice.** Die-matched correlation between 300 K metrics and cryogenic outcome. Items: P-8.

**Strongest reading.** The authors used 300 K data to choose wafers for cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, IV-A
- **Would settle it:** Die-matched 300 K metric against first-electron success and position.
- **Summary:** No 300 K versus cryogenic correlation is shown.

### B-11: Subthreshold swing

**Claim (verbatim).** "reducing them from 193 ± 155mV/dec for 28nm FD-SOI to 104 ± 10mV/dec for QSOI® ." (Sec. IV-A, p. 2)

**Internal evidence.** The medians at BG = 0 V in Fig. 2d are about 193 and 104 mV/dec, so the central values match. The text calls them average values. The ± is not defined; the FD-SOI box is about 172-261 mV/dec, so 155 is neither the half-width of the box nor obviously a standard deviation, although outliers to 478 raise any standard deviation.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Define the statistic and N (P-2). Items: P-2.

**Strongest reading.** Median swing falls from about 193 to about 104 mV/dec and its spread narrows strongly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Definition of the ± values and the number of devices.
- **Summary:** Medians match the figure; the ± values are undefined and 'average' is in fact the median.

### B-12: Internal plunger matching

**Check.** Medians of G1B-G3T in Fig. 2e lie between about -0.16 and -0.09 V, consistent with 68.5 mV. The distributions also have tails to +0.6 V, which the sentence about medians does not address.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plunger medians in Fig. 2e lie within about 70 mV.

### B-13: Matched-pair comparison

**Check.** [C-001] reports 59 mV. The paper's 101 mV (about 1.7 times larger) has no figure. As written the sentence only states both numbers; it shows that random threshold variation here is larger than in [7], which the surrounding praise of matching should be read against.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The [7] value is confirmed; this work's value is larger and its distribution is not shown.

### B-14: Access-gate threshold

**Check.** AG1 and AG2 medians are about -0.4 V against about -0.1 V for plungers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2e shows it directly.

### B-15: Doping explanation

**Claim (verbatim).** "this can be explained by the proximity of the gate to the doped source and drain. This doping can diffuse sufficiently close to the outermost gate, thereby affecting its threshold voltage significantly." (Sec. IV-A, p. 2-3)

**Internal evidence.** No doping profile, simulation or spacer variation is shown.

**Literature.** The paper cites [7] for the common occurrence of lower outer-gate thresholds. [C-001] does report a shift of the two outermost gates and attributes it to electrostatics from the neighbouring reservoir gates, not to dopant diffusion.

**Alternatives.** Reservoir-gate electrostatics or a different effective gate geometry at the array end.

**Standard practice.** TCAD with and without the diffused profile.

**Strongest reading.** The end gates differ because of their position next to source and drain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-001
- **Would settle it:** TCAD or a split with a different spacer length.
- **Summary:** Proximity to the reservoirs is plausible; dopant diffusion specifically is not tested.

### B-16: TCAD reproduces transistor metrics

**Claim (verbatim).** "Transistor metrics are reproduced by TCAD simulations showing that the electrostatics of the devices behave as expected for QSOI® technology." (Abstract)

**Internal evidence.** Fig. 3 compares Id-Vg (300 K, three back-gate voltages) and VTH (300 K and 10 K) for a linear array. Trends and the low-temperature non-linearity are followed. At 300 K and BG = 1, 2 V the lines sit about 40 mV above the measured medians (-0.30 vs -0.34 V; -0.55 vs -0.59 V), outside the boxes. The bilinear arrays, barrier-via factors and swing values are not compared numerically. Calibration parameters are not given.

**Literature.** None.

**Alternatives.** Fitted parameters could absorb differences.

**Standard practice.** Show calibration and the residuals (P-17). Items: P-17.

**Strongest reading.** Calibrated TCAD reproduces Id-Vg and threshold trends of a 3-gate linear array to within about 50 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** The same comparison for the 2x3 array, with calibration parameters.
- **Summary:** Id-Vg and threshold of one 3-gate linear array are compared; other metrics are not.

### B-17: Body-effect non-linearity

**Check.** 10 K TCAD values of about 0.59, 0.03, -0.23 V match medians of 0.60, 0.06, -0.23 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 10 K curve follows the measured medians closely.

### B-18: Arrays work as MOSFETs

**Check.** Shown directly by Fig. 2a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a shows gate-controlled transfer curves.

## Group B summary

- Verdicts: 9 Supported, 8 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
