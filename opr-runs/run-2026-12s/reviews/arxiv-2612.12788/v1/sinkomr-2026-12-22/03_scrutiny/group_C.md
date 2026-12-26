# Group C: Knight-shift measurements

### C-01: Normal-state K decreases on cooling

**Check.** Fig. 2D-F show the As(1) shift decreasing on cooling; As(2) trends are within errors. Ref. 24 was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D-F
- **Summary:** As(1) shifts decrease on cooling above TSC at all three fields; As(2) is weaker and flatter.

### C-02: Reduction at 1.2 and 4.5 T

**Claim (verbatim).** "Below 𝑇SC , however, the Knight shift shows an additional reduction beyond the normal-state temperature dependence at 1.2 T and 4.5 T." (p. 8, Fig. 2D-E)

**Check.** Raw K(0.06)-K(0.6) is about -0.145% (1.2 T) and -0.10% (4.5 T) from Fig. 2D-E; after subtracting the normal trend about -0.08% and -0.07%, matching Fig. 3B (errors about ±0.025). At 4.5 T the As(1) line overlaps split As(2) intensity (see methods), so that value is model dependent; hence Medium confidence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Summary:** As(1) shift drops by about 0.14% and 0.10% between 0.6 and 0.06 K, leaving about 0.06-0.08% after the normal-state trend.

### C-03: No reduction at 8 T

**Claim (verbatim).** "In sharp contrast, no reduction was observed below 𝑇SC at 8.0 T." (p. 8, Fig. 2F, 3B)

**Internal evidence.** Fig. 2F: K(As1) is flat from TSC to the lowest temperature, 2.019-2.021% at 0.2, 0.15, 0.1 and 0.055 K. The fall from about 2.036-2.040% (0.4-0.6 K) to 2.019% happens at and above TSC (about 0.2 K). At 1.2 T the shift falls by about 0.11% below TSC.

**Normal-state subtraction.** Eq. (1) uses a slope that is not given. Weighted linear fits to values read from the panel, with lower bounds 0.2-0.4 K, give 0.029-0.037 %/K (±0.010-0.016), so Delta K = +0.001 to +0.005%. Zero slope would give -0.015%, a fifth of the 1.2 T value. Fig. 3B plots +0.012±0.005%; that bar appears not to include slope uncertainty.

**Literature.** Zero change is what ref. 2 [C-001] predicts for the odd-parity state.

**Alternatives.** Setup 2 (7.3 deg misalignment) is used only above 7 T; Delta K is a difference within that setup.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F; paper: Fig. 3B; C-001
- **Summary:** K(As1) is flat below TSC at 8 T in Fig. 2F, and reasonable normal-state slopes give Delta K near zero or slightly positive; the slopes used are not stated.

### C-04: No reduction at 10 T

**Check.** Only the Fig. 3B symbol documents 10 T. Fig. 1B-C show superconductivity at 10 T (TSC about 0.16 K), but not under NMR pulses (Fig. S3 and S4 stop at 8 T). The point is consistent with no reduction within about ±0.02%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; paper: Fig. S3
- **Would settle it:** Show 10 T spectra, K(T), ac susceptibility from the same run and a heating test.
- **Summary:** The 10 T value is one point (+0.009±0.012%) with no spectra, K(T) or heating test shown; 8 T results are in C-03.

### C-05: No anomaly across H*

**Check.** Fig. 3B: the 1.2 and 4.5 T values agree. Ref. 17 [C-002] states |Delta K| shows no anomaly at the boundary. With only one point below H*, a small step could be hidden.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3B; C-002
- **Summary:** Delta K is -0.078±0.027% at 1.2 T and -0.072±0.024% at 4.5 T, and ref. 17 also saw no anomaly.

### C-06: Progressive suppression above H*

**Check.** The difference between 4.5 and 6 T is 0.027±0.04%. The data show finite values to 6 T and near zero at 8 T, compatible with a gradual or an abrupt change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3B
- **Would settle it:** Measure 5, 6.5 and 7.5 T with smaller error bars in one setup.
- **Summary:** 4.5 T (-0.072±0.024) and 6 T (-0.045±0.031) do not differ significantly; only the step to 8 T is resolved.

### C-07: Differs from Volovik effect

**Check.** With Delta K0 = -0.078% and Hc2 = 13 T, the remaining value at 8 T is about -0.017% (square-root law) or -0.030% (linear), against +0.012% with an uncertainty near ±0.01% once the slope is included (C-03). The linear form is disfavoured, the square-root form only marginally. Ref. 17 [C-002] had interpreted its data up to 5 T as Volovik-like. The stronger point is that a uniform singlet with HP near 4 T cannot survive at 8 T. Refs. 27, 28 were not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; C-002
- **Would settle it:** Fit a Volovik form and a step form to Delta K(H) with slope uncertainty included.
- **Summary:** No model curve is fitted; a square-root law gives only about -0.017% at 8 T, close to the uncertainty once the normal-state slope is included.

### C-08: Diamagnetic shift negligible

**Check.** Recomputed with lambda_d = 44.6 nm at 1.2 T, xi = 4.85 nm, kappa = 319, Hc1 = 0.40 mT: Kdia = (0.40 mT/1.2 T) x ln(2.12)/ln(319) = 0.0043%. The difference from 0.003% does not matter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S1
- **Summary:** Eq. S1 with the stated parameters gives about 0.004% at 1.2 T, far below the 0.08% reduction.

### C-09: Internal field does not cause shift

**Check.** A transverse field b adds b^2/2H to the resonance field, which raises the frequency (at 25 mT and 1.2 T about +0.03%, not negative). The c-axis A-type field cancels at As(1) (ref. 19 [C-003]). This covers line position only; a change of the susceptibility itself on magnetic ordering is a separate question (C-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-003
- **Summary:** In-plane fields shift the line upward to second order and c-axis A-type fields cancel at As(1), so neither lowers the apparent As(1) shift.

### C-10: Separate onsets exclude AFM origin

**Claim (verbatim).** "Moreover, at 1.2 T the Knight shift begins to decrease at 𝑇SC , whereas the linewidth broadening associated with magnetism onsets at 𝑇0 . This clear separation of onsets further excludes the internal field of the AFM state as the origin of the Knight-shift reduction." (p. 9-10, Fig. 2D)

**Internal evidence.** Fig. 2D: As(1) FWHM starts rising near T0 (0.5 K) and the shift drops near TSC (0.35 K). But p. 3 says the internal field develops "nearly simultaneously with the onset of superconductivity" and that correlations become static at TN.

**Literature.** Ref. 19 [C-003], on the same higher-quality crystals, states that TN is almost identical to TSC.

**Alternatives.** A static AFM order onsetting at TSC can change the c-axis spin susceptibility (the moments lie along c) at the same temperature as superconductivity. The position argument of C-09 does not address this.

**Standard practice.** Separating two contributions needs a condition where one is absent (P-12). Ref. 17 [C-002] data at 4.5 T without static AFM in the early sample is such a condition and argues that a reduction occurs without AFM; the paper does not use it here.

**Strongest reading.** Fluctuations starting at T0 are not the cause of the drop. A contribution of static order at TN is not excluded by onsets. The paper's conclusion on the line position rests independently on p. 9 (C-09), so it stands without this argument.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2D; paper: p. 3; C-003
- **Would settle it:** Determine TN and TSC separately in this crystal, or compare K(T) in a sample or field where TN and TSC differ.
- **Summary:** Broadening from T0 reflects slow fluctuations; static order sets in at TN, which ref. 19 and the paper place at essentially TSC, so the onsets are not separated.

### C-11: RF power preserves superconductivity

**Check.** Superconductivity is preserved at the three tested fields. No test is shown for 6 and 10 T. At 4.5 T (Fig. S3D) the signal still varies with power below -32 dB, so the temperature is not established as 0.06 K. This would reduce, not enlarge, the 4.5 T Delta K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Would settle it:** Show heating tests at 6 and 10 T and give the electronic temperature at the operating power.
- **Summary:** Tests cover 1.2, 4.5 and 8 T only; at 4.5 T the operating point sits above the no-pulse line, so the electrons may be warmer than 0.06 K.

### C-12: Misalignment angles

**Check.** Fig. S2 simulations follow the data. No uncertainty is quoted on either angle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2
- **Summary:** Fig. S2 shows simulations following the measured peak positions; no uncertainty on the angles is given.

## Group C summary

- Verdicts: 7 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: none
