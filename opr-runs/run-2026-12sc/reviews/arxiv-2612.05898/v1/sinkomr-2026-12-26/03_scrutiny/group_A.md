# Phase 3: Group A, Methods: pressure, angle and criteria

### A-01: Pressure calibration

**Claim (verbatim).** "At NHMFL, we calibrated the room-temperature pressure with an accuracy better than 0.1 kbar by tracking the fluorescence R1 peak of a small ruby chip" (Sec. II, p.2)

**Internal evidence.** The text gives two calibrations (ruby at room temperature; Pb Tc) and does not say which yields the quoted values. Figs. 1, 4, 6 and 11 use 1.35/1.45 GPa; Figs. 2, 3, 9 and 10 use 1.36/1.46 GPa.

**Literature.** The Pb coefficient is quoted from [32], not opened; it is not needed for the finding.

**Alternatives.** The pressure at 0.4 K can differ from the room-temperature value; nothing in the paper bounds the difference.

**Standard practice.** A low-temperature manometer value with uncertainty (P-18). Matters here because Hm changes by about 3 T per 0.1 GPa (7.52 to 4.60 T).

**Strongest reading.** Two pressures about 0.1 GPa apart were studied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; paper: Figs. 2, 6, 10
- **Would settle it:** State which manometer gives the quoted pressures, at what temperature, with its uncertainty.
- **Summary:** Room-temperature ruby accuracy is not the low-temperature pressure uncertainty, and quoted pressures vary between 1.35/1.45 and 1.36/1.46 GPa.

### A-02: Which resistance extremum marks b

**Claim (verbatim).** "we identified the b- and c-axes by locating the minimum and maximum resistance positions, respectively" (Sec. II, p.2)

**Internal evidence.** Sec. II assigns b to the minimum. Appendix D: "the resistance maximum is associated with the b-axis". Fig. 5 has R higher at 0 degrees than at 90 degrees. Fig. 12f has a local minimum at 0 degrees, flanked by a higher peak, in the superconducting-sample trace.

**Literature.** None needed.

**Alternatives.** The sentence may mean a local extremum in one particular regime; the text does not say so.

**Standard practice.** One stated rule for the angle zero (P-17).

**Strongest reading.** The figures follow the Appendix D convention, so this is an error of description.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; paper: App. D, p.11; paper: Fig. 5
- **Would settle it:** Correct the sentence, and state the rule actually applied to each data set.
- **Summary:** Appendix D says the resistance maximum marks b, and Fig. 5 shows higher resistance near b than near c.

### A-03: Criterion for Hm in the superconducting sample

**Claim (verbatim).** "Hm was defined as the angle at which the tangent line at the maximum slope of the transition extrapolates to zero resistance." (App. B, p.10)

**Internal evidence.** In Fig. 9b the trace is steepest near 35 degrees (about -1.8 mOhm per degree, read by eye), whose tangent reaches zero near 40 degrees; the drawn tangent touches near 41 degrees and reaches zero near 43 degrees. Sec. III defines Hm as "the broad transition spanning from the onset of the resistance drop down to the zero-resistance state". Fig. 6 says zero resistance was used.

**Literature.** None needed.

**Alternatives.** A foot-tangent and an R = 0 threshold give similar points; the steepest-tangent rule does not.

**Standard practice.** A single criterion applied uniformly (P-8).

**Strongest reading.** The plotted points are approximately where resistance reaches zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a,b; paper: Sec. III, p.2
- **Would settle it:** Apply one stated criterion to all traces and tabulate the resulting points with uncertainties.
- **Summary:** The tangents drawn in Fig. 9a,b sit at the foot of the transition, not at its steepest part, and Sec. III words the definition differently.

### A-04: Common field-angle axis

**Claim (verbatim).** "Finally, we redefine the angle such that the b-axis is at 0◦ and the c-axis at 90◦ ." (App. D (f), p.11)

**Internal evidence.** Fig. 9a and Fig. 12f carry the same curve, including isolated noise spikes. Digitised from the page renderings, the two coincide when Fig. 9a is shifted by +8.9 degrees (rms difference 2 percent of the peak, against 20 percent unshifted); isolated spikes at 83.9 and 89.1 degrees in Fig. 9a appear at 92.7 and 97.9 degrees in Fig. 12f. Fig. 8a and the Fig. 6 point (36 degrees, 13.15 T) agree with Fig. 12f, whereas Fig. 9a puts zero resistance near 28 degrees. Fig. 9b (15 T, 0.4 K) has its peak at about 26 degrees and its dip at about 14 degrees; the 15 T curve of Fig. 4a has them at about 36 and 25 degrees.

**Literature.** None needed.

**Alternatives.** Two different runs would not share individual noise spikes. A deliberate different zero in Fig. 9 is not stated.

**Standard practice.** One angle zero with its uncertainty, used everywhere (P-17).

**Strongest reading.** Figs. 3, 4, 6, 8 and 12 agree with one another; which zero is correct cannot be decided from the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9a; paper: Fig. 12f; paper: Fig. 9b; paper: Fig. 4a
- **Would settle it:** Release the raw motor-step and Hall-sensor data with the angle zero applied to each figure, and replot all figures with one zero.
- **Summary:** The same superconducting-sample trace is plotted at angles about 9 degrees apart in Fig. 9a and Fig. 12f; Fig. 9b is offset from Fig. 4a by about 10 degrees.

### A-05: Symmetry point from a quadratic fit

**Claim (verbatim).** "In this case, a quadratic function was fitted to the resistance data in a region where superconductivity did not dominate the angular dependence." (App. D, p.11)

**Internal evidence.** In Fig. 12d the data end near 76 degrees and the vertex is near 72 degrees, so the fit constrains one side far better than the other. The printed vertex formula b/2a lacks a minus sign.

**Literature.** None needed.

**Alternatives.** A linear background or hysteretic backlash would move the vertex.

**Standard practice.** An uncertainty on the zero (P-17); d ln(1/cos theta)/d theta = tan theta, so 3 degrees changes the 1/cos prediction by 6 percent at 50 degrees.

**Strongest reading.** The procedure is described and gives an approximate zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12d
- **Would settle it:** Quote the fit range and vertex uncertainty, and cross-check with the Hall-sensor zero or a second rotation axis.
- **Summary:** The fitted extremum at about 72 degrees lies only a few degrees inside the end of the data, and no uncertainty on the angle zero is given.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
