# Phase 3: Group D

### D-01: f2,2 responsivity against f1,1

**Claim (verbatim).** "f−2,2 exhibits at least ≃ 32 % and ≃ 8 % enhanced responsivity relative to f−1,1 at 15 MHz and 17.2 MHz, respectively." (Sec. IV A, p. 15)

**Internal evidence.** Table I: 8.26/6.26 − 1 = 31.9 ± 2.3 % and 6.94/6.40 − 1 = 8.4 ± 2.5 %; both recomputed. Table II parameters reproduce R. 'At least' is reasonable for the numerator, whose best power is the largest used (7.50 at 25 dBm, 8.26 at 30 dBm). The denominator is sampled every 5 dB; a parabola through its three points raises it by about 0.6 %, which changes little.

**Literature.** Max-slope responsivity is the quantity used by Dréau et al. [C-008].

**Alternatives.** Scan-to-scan drift in laser power, alignment or field is not covered by the fit error; one scan per setting appears to have been taken.

**Standard practice.** P-2, P-14. Repeats would be needed to trust the 8 % value; the 32 % value is large compared with the fit errors.

**Strongest reading.** In these scans f2,2 has the larger maximum slope by about 32 % (15 MHz) and 8 % (17.2 MHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, Table II
- **Summary:** Table values recompute; errors are fit-only.

### D-02: 32 % DQ sensitivity enhancement

**Claim (verbatim).** "measuring ≥ 32% DQ sensitivity enhancement at room temperature." (abstract; Sec. V)

**Internal evidence.** The number is a ratio of maximum slopes, not of sensitivities. Eq. (106) converts it assuming equal count rate and equal noise. No noise level, lock-in record or field noise per √Hz is reported, although the two lines were taken at 30 dBm and 5 dBm, a factor of about 316 in RF power, with the RF switched on and off at the lock-in frequency. It is one line (f2,2) at one frequency out of three DQ lines at two frequencies; f2,1 gives −3 % and −29 %, B2,0 is consistent with zero, f2,2 at 17.2 MHz gives 8 %.

**Reply from the paper.** Sec. IV states that count rates are taken as similar (Eq. 106) and that at low contrast the operating-point rate does not depend on the line (App. B 1). A shot-noise-limited ratio of about 1.32 would then follow. The abstract says "measuring", and nothing shows that either line operates at the shot-noise limit.

**Literature.** A shot-noise-limited sensitivity needs slope and detected rate at the operating point [C-008]; equality of technical noise at very different RF powers is a further assumption.

**Alternatives.** RF pickup or heating can add noise or offset at 30 dBm; the SQ reference sits at 3.04 mT and f2,2 at 0.69 mT, so any field noise or inhomogeneity that grows with coil current widens the reference more. Neither is measured. The f2,2 position also moves with power (0.706 to 0.688 mT for 25 to 30 dBm) while f1,1 does not (within 0.3 µT over 10 dB, Table II): from that shift, a 1 % RF power fluctuation reads as about 0.26 µT of field, which adds to the noise of the DQ sensor.

**Standard practice.** P-8, P-13: noise measured at the operating point of both lines, and the RF-amplitude contribution.

**Strongest reading.** The maximum slope of f2,2 at 15 MHz and 30 dBm is at least about 32 % above that of f1,1 at its best power. A shot-noise-limited gain of that size would follow; a measured sensitivity gain would follow only if the noise were equal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Table II, Eq. (106); C-008
- **Would settle it:** Noise spectrum or Allan deviation in nT/√Hz at both operating points with the same integration time.
- **Summary:** A slope ratio is shown; noise, and so sensitivity, is not measured.

### D-03: f2,1 against f1,1

**Check.** 6.05/6.26 − 1 = −3.4 %; 4.52/6.40 − 1 = −29.4 %. Both recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Recomputation agrees.

### D-04: B2,0 against f1,1

**Check.** F* = 4.8 ± 13.5 % and −9.5 ± 9.0 % (Table I). Calling them not significantly different is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Both values are within about one standard error of zero.

### D-05: Identification of the intruding line at 15 MHz

**Claim (verbatim).** "These errors are likely due to the intruding spectral lines influencing the fit fidelity: f−1,2 of the D ≃ 33 MHz ensemble at 15 MHz" (Sec. IV A, p. 16)

**Internal evidence.** The line fitted as f1,2 of a D ≃ 33 MHz ensemble has Bres = 1.2567 ± 0.0003 and 1.2569 ± 0.0003 mT (Table II). The line called fN at 17.2 MHz has 1.2571 ± 0.0005 and 1.2573 ± 0.0005 mT (Table III). Both have negative amplitude and widths of a few µT, and both sit inside B2,0. An f1,2 line obeys 2hf = |2D − gµB B0|: for D = 33 MHz it would be at 1.28 mT at 15 MHz and 1.13 mT at 17.2 MHz, a 0.16 mT move. A feature at the same field for both frequencies does not move as that assignment requires.

**Literature.** Frequency-independent level-crossing dips are treated in [C-007].

**Reply from the paper.** The paper gives the two features different names, and at 15 MHz alone D = 32.6 MHz would place an f1,2 line at 1.257 mT. That needs two unrelated lines to coincide within 0.5 µT with like sign and width, which is possible but unlikely.

**Alternatives.** The simplest reading is a narrow frequency-independent dip at the B2,0 crossing, of the kind the paper itself describes for B2,0 and B1,0 (B-05).

**Standard practice.** P-15: two frequencies are enough to test it, and they disagree with the assignment.

**Strongest reading.** A narrow extra feature disturbs the B2,0 fit at 15 MHz; it is at the same field as the one at 17.2 MHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables II and III, Eq. (40)
- **Would settle it:** Fit the feature at three or more drive frequencies.
- **Summary:** The feature does not move with drive frequency.

### D-06: Identification of fN

**Claim (verbatim).** "fN is a weak multiphoton transition which becomes visible at high RF power, possibly ∆N = 6 and ∆ms = 1" (Sec. IV A, p. 16)

**Internal evidence.** fN is at 1.257 mT at 17.2 MHz. By Eq. (40), 6hf = |2D ± gµB B0|, a ∆N = 6, ∆ms = 1 line would be at 1.19 or 6.19 mT for D = 35 MHz (3.69 mT for the central transition). The nearest is 70 µT away, many times the fitted width of about 5 µT, and fN does not move between 25 and 30 dBm, so a power-dependent Stark shift does not explain the gap. fN also coincides with the 15 MHz feature of D-05. The paper says 'possibly' and that it cannot confidently ascribe it.

**Literature.** None needed.

**Alternatives.** A frequency-independent dip at the B2,0 crossing fits all four positions.

**Standard practice.** P-15.

**Strongest reading.** A weak unassigned feature exists.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III, Eq. (40)
- **Would settle it:** Drive-frequency dependence of fN.
- **Summary:** No six-photon position lies within 0.07 mT of the feature.

### D-07: Table III against the plotted fits

**Claim (verbatim).** "The best-fit parameters to the 15 and 17.2 MHz measurements at the RF drive powers shown in Fig. 12 are listed in Tables II and III" (App. B 2, p. 26)

**Internal evidence.** For 17.2 MHz at 20 dBm, Table III gives f2,1: γ = 7.2, σ = 4.6 µT, R = 4.29 %/mT, and B2,0: γ = 11.5, σ = 8.0 µT, R = 4.91 %/mT. The blue curves in Fig. 12b peak at about 0.027 and 0.024 mT^-1 (2.7 and 2.4 %/mT), and are far broader: peak to trough is about 22 µT (f2,1) and 65 µT (B2,0), where the table parameters give 14 and 24 µT. Curves recomputed from the table parameters give the table R, so table and figure disagree. The other 17.2 MHz curves and the 15 MHz f2,1 curve at 20 dBm (about 0.051 against 0.0516) agree.

**Literature.** None needed.

**Alternatives.** Either the table rows or the plotted curves come from a different fit. R* is taken at 25 dBm, so Table I does not change under either reading.

**Standard practice.** P-9, P-10.

**Strongest reading.** Tables II and III list fits for the plotted spectra except these two rows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12b, Table III
- **Would settle it:** Regenerate Fig. 12b and Table III from one script run.
- **Summary:** Two 20 dBm rows do not match their plotted curves.

### D-08: Check of the fitting method

**Claim (verbatim).** "we verify the fitting methodology by comparing the responsivities calculated from the fitted ODMR lineshape derivatives with negligible Gaussian character against the analytical formula" (App. B 2, p. 26)

**Internal evidence.** Eq. (B17) follows from the Lorentzian derivative and Table IV agrees with Table II (recomputed for several rows). The comparison uses the same fitted A and γ on both sides.

**Literature.** None needed.

**Alternatives.** A biased fit, a poor line-shape model or a baseline would give the same agreement.

**Standard practice.** P-10. A test of the method would use synthetic data with known slope, or compare with the slope taken directly from the data.

**Strongest reading.** The numerical maximization of the fitted curve is correct.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (B17), Table IV
- **Would settle it:** Recovery of a known responsivity from noisy synthetic spectra.
- **Summary:** Checks the maximization, not the fit.

### D-09: Field step size

**Check.** Point spacing measured on Figs. 8 and 12 is about 2.7 µT at 15 MHz and 5.5 µT at 17.2 MHz (reading uncertainty 0.2 µT), twice the stated 1.37 and 2.73 µT. Either the figures show every second point or the text is wrong; neither is said.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 12
- **Would settle it:** State the acquisition step and any binning.
- **Summary:** Plotted spacing is twice the stated step.

### D-10: Accuracy of responsivities and errors

**Claim (verbatim).** "This approach allows for an accurate estimate of the true responsivities and their standard errors" (App. B 2, p. 25)

**Internal evidence.** Derivative-of-Voigt fits with residual-scaled covariance; residuals are shown. Points are numerical derivatives, whose noise is correlated between neighbours, and the fit is unweighted and assumes independence. The 15 MHz f2,2 residuals at 30 dBm have a run of negative values at low field (to about −0.009 mT^-1). One scan per condition appears to have been used; no repeat is reported.

**Literature.** Standard uncertainty guidance asks for all components, not fit scatter alone [C-009].

**Alternatives.** Drift between scans, derivative scheme, window choice and missing baseline can each move R by more than 1 %.

**Standard practice.** P-2, P-6, P-11, P-12: the derivative scheme and window rule are not given.

**Strongest reading.** The errors are fit-precision estimates of the single scans taken.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B 2, Fig. 8
- **Would settle it:** Repeated scans, or fits to the undifferentiated data with the same result.
- **Summary:** Errors leave out repeatability and correlated derivative noise.

### D-11: First cw demonstration of DQ-enhanced sensing

**Claim (verbatim).** "To our knowledge, this is the first room-temperature demonstration of DQ-enhanced sensitivity in a continuous-wave ODMR setting." (Sec. IV A, p. 16; Sec. V)

**Internal evidence.** What is shown is a larger maximum slope for one DQ line (D-02); no field was sensed and no noise measured.

**Literature.** Simin et al. used the double-slope outer resonances of V2 in 4H-SiC, seen in room-temperature cw ODMR, for vector magnetometry in 2015 [C-003], and Simin et al. 2016 analyse ∆ms = ±2 transitions of V_Si [C-002]. Neither reports a DQ-over-SQ responsivity ratio. The paper does not cite [C-003] for this.

**Reply from the paper.** The sentence opens "To our knowledge" (Sec. IV A, p. 16), and the 2015 work shows no responsivity gain of a DQ line. What is left is a change of wording that follows from D-02, where the substance is counted.

**Alternatives.** The statement holds if it means the first reported responsivity gain over a single-quantum line; this review's searches found no earlier one, which cannot prove there is none.

**Standard practice.** P-8.

**Strongest reading.** Possibly the first reported cw responsivity comparison showing a DQ line above the SQ line in this system.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Table I; C-003
- **Would settle it:** State the priority claim as a responsivity comparison and cite the earlier DQ magnetometry.
- **Summary:** Sensing with cw DQ lines is earlier; only a slope gain may be new.

### D-12: Lorentzian limit

**Check.** Eq. (B11) is A times a unit-area Voigt function, so its σ → 0 limit is (A/π)γ/((B0 − Bres)² + γ²). Eq. (B16) lacks the 1/π. Eq. (B17) has it, so no number is affected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. (B11), (B17)
- **Would settle it:** Add 1/π.
- **Summary:** A factor 1/π is missing in Eq. (B16).

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
