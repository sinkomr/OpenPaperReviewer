# Group C: Optical switching

### C-01: threshold fluence

**Claim (verbatim).** "Toggle switching was observed for laser fluences above approximately 10 mJ cm−2" (p. 3)

**Internal evidence.** No fluence series, image or trace is shown, and no criterion for "toggle". The pulse used (10.8 at the tips) sits about 8 % above the value, within its own ±1.2.

**Literature.** Thresholds depend strongly on stack composition [C-003].

**Alternatives.** Partial or multidomain switching near threshold.

**Standard practice.** Show the response against fluence over successive pulses (P-9).

**Strongest reading.** A threshold was observed informally; it is not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 3
- **Would settle it:** Data of switching probability against fluence.
- **Summary:** No data are shown for the threshold.

### C-02: applied fluence

**Check.** A Gaussian with 12 µm FWHM and 15.0 mJ/cm² peak gives 15·exp(−4 ln2·16/144) = 11.0 mJ/cm² at r = 4 µm, consistent with 10.8 ± 1.2. The pulse energy implied is about 24 nJ, well below the 2 µJ source before attenuation. The calibration method is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the stated beam profile.

### C-03: flat response before the pulse

**Claim (verbatim).** "We see that there is indeed a flat response of ρxy in both cases, which agrees with the simulations in Fig. 3a and Fig. 3e." (p. 6)

**Internal evidence.** The review took the 41 plotted points of each panel from the PDF's vector data and fitted straight lines (10⁻³ %/mT): 4a +0.09, 4c −0.18. The naive standard errors are 0.02 and 0.015; neighbouring points are strongly correlated (lag-1 about 0.8), so a realistic error is about three times larger (0.06 and 0.04, an AR(1) estimate). 4c is then about 4 standard errors from zero and its size is 56 % of the post-pulse 4b slope and 44 % of 4d. Within ±0.5 mT it is −0.14 to −0.18 (endpoint choice), with a larger uncertainty. 4a is consistent with zero overall but depends on the fit window (about −0.1 within ±0.5 mT) and rises by 0.3×10⁻³ % between 0.3 and 0.85 mT.

**Literature.** None needed.

**Alternatives.** Drift (B-03), unbalanced arm contributions (A-07), incomplete initialisation.

**Standard practice.** A null shown to be zero within a stated uncertainty, from repeated sweeps (P-3).

**Strongest reading.** 4a has no clear overall slope; 4c has a slope about half the size of the signals.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Repeated up and down sweeps of both initial states with error bars.
- **Summary:** Fig. 4c, stated to be flat, has a slope of −0.18×10⁻³ %/mT, comparable with the signals.

### C-04: non-zero slopes after the pulse

**Claim (verbatim).** "Now, we observe a clear non-zero slope as seen in Figs. 4b and 4d. However, depending on the initial state, the sign of the slope is different" (p. 6)

**Internal evidence.** Fits give +0.32 (4b) and −0.40 (4d) ×10⁻³ %/mT, naive errors 0.02 and 0.03, correlated-noise errors about 0.07 and 0.13–0.18. Signs match Table I. The change from before to after is +0.23 (a→b) and −0.23 (c→d), about 2–3 standard errors for the first and under 2 for the second; within ±0.5 mT the c→d change is only about −0.1. One trace per condition.

**Literature.** Sense of response matches crossed-ellipse PHE sensing [C-011].

**Alternatives.** Drift (B-03); the sign pairing is what switching predicts and is less natural for drift, which the paper does not use as an argument.

**Standard practice.** Repeats (P-8).

**Strongest reading.** After one pulse each trace has a slope of the predicted sign, larger in size than before the pulse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both post-pulse traces have the predicted signs, though the changes from before are modest.

### C-05: switched percentages

**Claim (verbatim).** "Based on the fitted slopes, we estimate that the center of the ellipse is switched for 88 ± 7 % in Fig. 4b and for 94 ± 8 % in Fig. 4d." (p. 6)

**Internal evidence.** The dashed reference lines in the PDF have slopes 0.461 (4b) and 0.341 (4d) ×10⁻³ %/mT. Measured over reference: 4b 0.320/0.461 = 69 %; 4d 0.404/0.341 = 119 %. Dividing each by the other panel's reference gives 0.320/0.341 = 94 % and 0.404/0.461 = 88 %, the printed numbers, to within rounding (93.6 and 87.9 %), with the panels exchanged. That the references were crossed in the arithmetic is an inference from this match. The dashed line in 4b is not itself misplaced: it equals the slope of the manually set M↑ state in Fig. S3c (0.460). Subtracting the pre-pulse slopes gives 50 % (4b) and 66 % (4d). The quoted errors also omit the correlated noise (roughly ±15 % and ±40–55 %).

**Literature.** None needed.

**Alternatives.** Another fit range could change the measured slopes; none is stated, and the full-range fit reproduces both printed numbers only in the crossed assignment.

**Standard practice.** State the fit and reference for each value (P-7).

**Strongest reading.** The figure implies about 69 % and 119 % (50–66 % net of the pre-pulse slope), with large uncertainty.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b, 4d
- **Would settle it:** The fitted slopes, reference slopes and arithmetic used for both percentages.
- **Summary:** Fig. 4 gives 69 % (4b) and 119 % (4d); the printed 88 % and 94 % match the references exchanged.

### C-06: near-complete rotation

**Claim (verbatim).** "apart from some possible unreversed pinned domains, the center of the CE is almost completely rotated by 90◦ ." (p. 6)

**Internal evidence.** Rests on C-05. A value of 119 % is not physical for a switched fraction and shows that the reference slopes or the measurement carry errors of at least 19 %; M↑ and M↓ references, equal by symmetry, differ by 35 %.

**Literature.** None.

**Alternatives.** Partial switching, multidomain centre, drift.

**Standard practice.** Imaging of the centre after the pulse (P-10).

**Strongest reading.** Part of the centre changed its response in the expected sense.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4
- **Would settle it:** Kerr or PEEM imaging of the cross before and after pulses.
- **Summary:** The completeness of rotation is not determined by these data.

### C-07: single-pulse 90° toggle of the centre

**Claim (verbatim).** "By selectively addressing one diagonal of the cross, a single laser pulses toggle switches the magnetization direction in the center of the cross by 90◦ ." (Abstract)

**Internal evidence.** Fig. 4: one pulse from M→ and one from M← change the Hx PHE slope with the predicted signs (C-04). No second pulse on the same state is shown, so toggling is not demonstrated; the angle is inferred from a slope whose magnitude is uncertain (C-05); no imaging. Fig. S1 is a simulation of an idealised cross (A-03).

**Literature.** Single-pulse toggle switching is established in perpendicular Pt/Co/Gd [C-003], Co/Gd [C-002], in-plane GdCo [C-009] and an in-plane CoFeB/CoGd free layer [C-010], so it is plausible; none is this Py/Co/Gd stack.

**Alternatives.** Heating-driven multidomain relaxation, or both ellipses affected with partial reversal, could also change the slope; neither is excluded (C-10). Drift is not excluded (B-03).

**Standard practice.** Several successive pulses showing alternation, plus imaging (P-9, P-10).

**Strongest reading.** A single pulse changed the transverse response from two initial states in the way a 90° rotation of the centre would.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002, C-003, C-009, C-010
- **Would settle it:** Time series over many pulses with PHE read after each, and imaging of the cross.
- **Summary:** One pulse gives a response consistent with rotation; toggling and the angle are not established.

### C-08: sensitivity toggled between axes

**Claim (verbatim).** "the field sensitivity of the device is toggled between the x- and y-axes, which we detected electrically with the planar Hall effect." (Abstract)

**Internal evidence.** Only Hx sweeps are shown around the pulse. The gain of an Hx response is shown (C-04); the Hy sensitivity before the pulse and its loss afterwards are not measured, and no return from y to x. Fig. 2a shows Hx and Hy AMR loops but not as a function of laser pulses.

**Literature.** Crossed-ellipse PHE sensing in each remanent state [C-011].

**Alternatives.** A response that appears in x without leaving y (for example a multidomain centre) is not excluded.

**Standard practice.** Both field axes measured in both states (P-11).

**Strongest reading.** After one pulse the PHE channel acquires (or increases) an Hx response.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Hx and Hy sweeps before and after each of two or more pulses.
- **Summary:** Only the appearance of an x response is measured; the y response is never tested across a pulse.

### C-09: toggling with each successive pulse

**Claim (verbatim).** "the field sensitivity direction toggles between x and y with each successive laser pulse." (Sec. IV)

**Internal evidence.** Fig. 4 contains one pulse per initial state. No sequence of pulses is shown anywhere in the paper.

**Literature.** Repeated toggling over many pulses is shown for perpendicular Co/Gd [C-002], not for this device.

**Alternatives.** Pinning or laser damage could stop reversal after the first pulse.

**Standard practice.** Pulse-by-pulse record (P-9).

**Strongest reading.** A first pulse changes the response from a field-initialised state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** PHE response recorded after each of at least ten consecutive pulses.
- **Summary:** No successive pulses are shown.

### C-10: shield keeps one ellipse unswitched

**Claim (verbatim).** "Each laser pulse switches one ellipse by 180◦ , while a reflective shield fully prevents the other ellipse from switching" (Sec. IV)

**Internal evidence.** No measurement or calculation of the light reaching the shielded ellipse, and no image of either ellipse. 50 nm Au on Ti should transmit little, but diffraction at a shield only somewhat wider than the 0.5 µm ellipse is not assessed. The overlap centre lies under the shield too.

**Literature.** None cited.

**Alternatives.** Partial switching under the shield edge or none in the exposed arms.

**Standard practice.** A control with both ellipses shielded or imaging of both (P-3).

**Strongest reading.** The post-pulse slopes have opposite signs, each as predicted for the shielded geometry (Sec. III.B, Fig. 4b, 4d); equal switching of both ellipses would not give this. So the ellipses are switched unequally, as intended. "Fully" prevents, and 180° in the other, are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV; Fig. 1
- **Would settle it:** Magnetic imaging after a pulse, or an optical-field simulation of the shield.
- **Summary:** Selective switching is indicated by the slope signs; complete protection of one ellipse is not measured.

### C-11: AOS is field-free

**Check.** Field-free single-pulse toggling in Co/Gd is shown in [C-002]; Fig. 4 applies no field during the pulse as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established for Co/Gd.

### C-12: ultrafast and repeatable

**Check.** [C-002] reports robust toggle switching at 125 kHz over 4.5×10⁸ pulses in perpendicular Co/Gd, with damage at too high fluence. The picosecond time scale (ref. 13) was not re-read; it is established background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The repetition part is supported by ref. 21 for perpendicular Co/Gd.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07, C-08, C-10
- Registry changes made in this phase: none
