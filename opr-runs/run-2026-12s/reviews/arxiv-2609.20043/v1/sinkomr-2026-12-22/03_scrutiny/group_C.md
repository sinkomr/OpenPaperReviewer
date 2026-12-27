# Group C: charge sensing and first electron

### C-01: SET/QD protocol

**Check.** Fig. 4 shows one configuration; the Fig. 5 caption says all possible detectors enter the histogram.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The configuration is shown and the histogram pools all detector choices.

### C-02: 91 dies mapped

**Claim (verbatim).** "Figure 5 left shows an example of wafermap of stability diagrams collected for 91 dies" (Sec. IV-B, p. 3)

**Internal evidence.** Counted on a 400 dpi render: rows of 5, 8, 10, 11, 10, 9, 8, 8, 7, 1 filled squares, 77 in all, with 4 blank squares inside the measured area. The PDF also contains exactly 77 small raster tiles of this map (pdfimages). The caption says only 4 dies were not measured. 77 + 4 = 81. The text's 546 = 91 x 6.

**Literature.** None needed.

**Alternatives.** The displayed pair may have fewer valid dies than others, or some tiles may have been left out of the plot, or one of the numbers is wrong. The paper gives no explanation.

**Standard practice.** Die counts that reconcile between text, caption and figure (P-9). Items: P-9, P-10.

**Strongest reading.** The example map shows diagrams for 77 dies. The yield in Sec. IV-B is stated over 546 = 91 x 6, the larger of the two counts, and the Fig. 5 histogram sums to 377; reconciling with the map would not lower the stated fraction. The finding calls for a correction of the count, caption or figure, after which the conclusions stand.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 left and caption; Sec. IV-B
- **Would settle it:** The die list per gate pair with measured, rejected and successful counts.
- **Summary:** The map holds 77 diagrams and 4 blank measured sites, 81 positions, not 91.

### C-03: 69% first-electron yield

**Claim (verbatim).** "69% yield for successful charge detection of the first electron" (Abstract)

**Internal evidence.** 377/546 = 69.0% (recomputed). 546 = 91 dies x 6 gates "per wafer". The Fig. 5 map shows 81 die positions (C-02); if 81 dies had been attempted the denominator would be 486 and the fraction 78%, so the true value cannot be fixed from the paper. Dies rejected by the SET-finding step are not in the map's diagrams and it is not said whether they are in the denominator. No rule or algorithm for calling a first electron 'detectable' is given. Numbers of wafers: the wording implies one.

**Literature.** [C-001] reports 91% success for observing clear transitions, gauged by eye, on 696 sites: a comparison, not a contradiction.

**Alternatives.** Yield can reflect detector coupling and tuning as much as dot formation, as the paper says.

**Standard practice.** Stated success criterion, counts per gate and per die, and exclusions (P-12). Items: P-4, P-9, P-12.

**Strongest reading.** Of the order of 70% of attempted dot/detector maps on the chosen wafer showed what the authors classed as a first electron.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. IV-B; Fig. 5; C-001
- **Would settle it:** Per-die, per-gate table of attempted, rejected and successful maps with the criterion.
- **Summary:** 377/546 is 69%, but the denominator conflicts with the map and success is not defined.

### C-04: High array yield

**Claim (verbatim).** "we can achieve a high yield for our qubit arrays" (Sec. IV-B, p. 4)

**Internal evidence.** The yield is per plunger-gate map. No count of dies with all six dots successful is given. If failures were independent, the six-dot success would be 0.69^6 = 0.11; correlated failures would raise it, up to 0.69.

**Literature.** [C-001] reports component and full-device yields separately (96% for 12-dot arrays).

**Alternatives.** Failures may be measurement-limited, as the paper suggests, in which case device yield is higher, but that is not shown.

**Standard practice.** Report full-array yield. Items: P-8.

**Strongest reading.** About two thirds of individual dot maps succeed; array-level yield is unknown. Sec. IV-B (p. 4) words this as a prospect, says there is still room for improvement and that further process optimisation could increase "the yield of fully functional devices"; neither the abstract nor Sec. V claims an array yield.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV-B; C-001
- **Would settle it:** Histogram of successful dots per die.
- **Summary:** A 69% per-dot rate does not give array yield, which is not reported.

### C-05: Few-electron dots

**Check.** Figs. 4 and 6 show regular series of charge transitions at small gate voltage, and Fig. 5 shows diagrams across the wafer. 'Few-electron' is established; exact absolute occupation is judged under C-06, and the success rate under C-03. The temperature wording is judged under A-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Periodic transition series are shown and reported across many dies.

### C-06: Last transition is first electron

**Claim (verbatim).** "The interruption of the regular pattern of vertical jumps indicates that the dot has been emptied." (Fig. 4 caption, p. 4)

**Internal evidence.** Fig. 4 shows no further jump from about -0.03 to 0.037 V, about three times the 16-22 mV spacing that follows. The scan extends to -0.25 V, and the histogram's lowest entry is about -0.105 V, so there is geometric room of at least 0.14 V below every reported position. The paper states no margin rule, no detection threshold and no test that transitions remain visible at low voltage (tunnel rate).

**Literature.** [C-001] requires a scan margin above twice the typical addition voltage and reports that 98% of points meet it.

**Alternatives.** Transitions below the last visible one may be missed because tunnelling into a nearly empty dot becomes slow compared with the sweep, especially with barriers not retuned, or because the detector loses sensitivity. Nothing shown rules this out for the ensemble.

**Standard practice.** Margin distribution and a tunnel-rate or sweep-rate check (P-13). Items: P-4, P-13.

**Strongest reading.** The reported positions are the last transitions seen on lowering the gate voltage, very plausibly the first electron in the clear examples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 6; C-001
- **Would settle it:** Margin histogram plus repeat scans at slower sweep and different barrier voltages.
- **Summary:** The inference is reasonable for the examples but no validation is given for the 377 dots.

### C-07: First-electron statistics

**Check.** From the bar heights (sum 377, bins about 23.6 mV wide): mean 19.7 mV, standard deviation 34.9 mV, or 34.3 mV with Sheppard's correction. So 21 ± 35 mV is the pooled standard deviation of the detected transitions. It is conditional on the 69% that succeeded, pools gate-to-gate and die-to-die variation, and the back-gate and barrier voltages during these maps are not stated (methods note). Whether each entry is the first electron is C-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The histogram reproduces mean 20 mV and standard deviation 35 mV over 377 entries.

### C-08: Lowest variability

**Claim (verbatim).** "To the best of our knowledge this the lowest variability ever observed for the first electron position at wafer-scale [7]." (Sec. IV-B, p. 4)

**Internal evidence.** 35 mV pooled. Spacings read from Fig. 4 (21, 22, 16 mV) and Fig. 6d (26, 15, 12; 20, 20, 18 mV): the three 1e-2e values are 21, 26, 20 mV, mean 22 mV. So σ/Vadd = 35/22 = 1.6 (1.35-1.75 over the three values; higher with later spacings). This is a calculation from three example dots, not an ensemble value.

**Literature.** [C-001] reports random (matched-pair/√2) first-electron variation of 61 and 63 mV, mean addition voltages 59 ± 7 and 79 ± 8 mV, ratios (1.0 ± 0.1)e and (0.80 ± 0.08)e. In raw volts this paper's 35 mV is lower; normalised it is about 1.6 e. The [7] ratios use the random component only and this work's is pooled, so the random part here could be smaller than 35 mV; it is not reported.

**Alternatives.** Smaller voltage spread can follow from stronger gate lever arm (which also shrinks addition voltage) rather than less disorder. Excluding the 31% of failed maps can also narrow the distribution.

**Standard practice.** Normalise by addition voltage or lever arm and report matched-pair variation before comparing platforms (P-14, P-15). Items: P-7, P-14, P-15.

**Strongest reading.** The pooled first-electron voltage spread is smaller in millivolts than the values reported in [7]. No search establishes a record against all work, and uniformity in electron units is not shown to be better.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5, Fig. 6d; C-001
- **Would settle it:** Ensemble addition voltages or lever arms and the matched-pair σ of the first-electron voltage.
- **Summary:** Lower in raw mV than [7], but not in units of addition voltage, which sets uniformity.

### C-09: 'Highly uniform' title claim

**Claim (verbatim).** "Highly uniform first-electron position in qubit arrays fabricated on dedicated QSOI® 300mm commercial platform" (Title)

**Internal evidence.** The distribution spans about -105 to +131 mV with σ = 35 mV, against addition voltages near 20 mV in the examples shown (C-08). A common voltage set one spacing wide around the mean, ±11 mV for 22 mV, would hold for only about 25% of dots if Gaussian (calculation: 2Φ(11/35) - 1 = 0.25; it ignores the spread of the second transition).

**Literature.** [C-001] measured the fraction of dots settable to one electron by one common voltage per device as 63% (median) and called that far from sufficient for shared control; the estimate above uses one wafer-wide voltage and is not like-for-like.

**Alternatives.** Variation between dies may dominate, in which case within-device uniformity would be better; not reported.

**Standard practice.** State what spread counts as uniform (P-14). Items: P-7, P-14.

**Strongest reading.** First-electron voltages fall within a narrow window compared with the 500 mV scan, useful for automated tuning.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Title; Fig. 4, Fig. 5, Fig. 6d; C-001
- **Would settle it:** Fraction of dots per die reachable at N = 1 with one common voltage.
- **Summary:** The spread is about 1.6 electron spacings, so it is not uniform on the scale that sets charge occupation.

### C-10: Scan range can shrink

**Check.** The histogram spans about -105 to 131 mV. A validation margin below the lowest position should be kept (see C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All detected positions fit in about 240 mV of the 500 mV window.

### C-11: Reproducible electrostatics

**Claim (verbatim).** "this indicates very low variability and reproducible electrostatics across the wafer, which will facilitate the development of gate voltage calibration routines [15] as well as the fabrication of large qubit arrays with reproducible qubit characteristics." (Sec. IV-B, p. 4)

**Internal evidence.** A bounded first-electron window helps calibration. No qubit property is measured here.

**Literature.** [15] is cited for calibration routines and was confirmed as a record only [C-005].

**Alternatives.** Tunnel couplings, valley splitting and charge noise can vary independently of the first-electron voltage.

**Standard practice.** Qubit statistics would be needed for the second half.

**Strongest reading.** The narrower window should ease automated tuning.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV-B; C-005
- **Would settle it:** Wafer statistics of coupling or qubit parameters.
- **Summary:** Helps automated tuning; reproducible qubit characteristics are not measured.

### C-12: Double-dot first electrons

**Claim (verbatim).** "charge detection showing the position of the first electrons for each of the quantum dots located underneath plunger gates G1B and G2B." (Fig. 6 caption, p. 4)

**Internal evidence.** Fig. 6a/b show transition lines down to about 0.016-0.026 V and none below to -0.025 V, about two spacings. The labels in 6d rest on drawn lines.

**Literature.** None.

**Alternatives.** Slow tunnelling below the first visible line.

**Standard practice.** Margin and rate check (P-13). Items: P-4.

**Strongest reading.** A double dot with charge transitions detected by one SET, occupations labelled from the lowest visible line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Extended scan to lower voltage at slower sweep.
- **Summary:** A DQD map with regular transitions is shown; absolute occupation shares the C-06 caveat.

### C-13: Weak interdot coupling

**Check.** The drawn lines are orthogonal and no anticrossing is visible, consistent with weak coupling; no coupling value is extracted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Near-straight, independent transition lines are consistent with weak coupling.

### C-14: Tunnel-coupling tunability

**Claim (verbatim).** "Dedicated experiments have been done to quantify the tunnel coupling tunability of similar devices in QSOI® , the result of which can be found in [16]." (Sec. IV-B, p. 4)

**Internal evidence.** Nothing on tunnel coupling is shown here.

**Literature.** [16] is a forthcoming IEDM 2026 paper with no identifier [C-003]; not read.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The authors report that such experiments exist.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: reference list; C-003
- **Would settle it:** The text of [16].
- **Summary:** [16] is listed as to be presented and was not available.

## Group C summary

- Verdicts: 5 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-07, C-08, C-09
- Registry changes made in this phase: none
