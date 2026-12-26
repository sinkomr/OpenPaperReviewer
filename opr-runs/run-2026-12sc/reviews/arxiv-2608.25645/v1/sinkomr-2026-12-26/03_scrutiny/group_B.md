# Group B

### B-01: Device and configuration

**Check.** Fig. 1 shows the flux-pumped SQUID resonator, circulator and dilution stages described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Shown in Fig. 1 and Table 1.

### B-02: ±1 dB calibration uncertainty

**Claim (verbatim).** See registry B-02.

**Internal evidence.** ±1 dB is a factor 0.79-1.26. The quoted errors are ±15% (351 ± 53) and ±13% (94 ± 12), so they cannot contain it. The footnote's loads, 0.5 K and 1 K with T_sys ≈ 10 K, give Y = (1+10)/(0.5+10) = 1.048 (0.20 dB). A 1 K error in T_sys corresponds to δY of about 0.0045 (0.02 dB), so Y must be known very well.

**Literature.** Ref. 27 notes broadband noise sources also illuminate the idler [C-006]; this matters for a parametric first stage, while here the amplifiers were off.

**Alternatives.** Drifting cable losses and temperature gradients, which the paper names; no data bound them.

**Standard practice.** P-3 to P-5: no budget, raw Y data or independent check (e.g. shot-noise source).

**Strongest reading.** The absolute scale is approximate, at the level of about 25% if ±1 dB is right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5 and footnote 1; C-006
- **Would settle it:** Publish the Y-factor data and an uncertainty budget, and propagate it into every temperature.
- **Summary:** No budget is given, and quoted error bars are smaller than ±1 dB implies.

### B-03: Definition of T_S in Eq. 12

**Claim (verbatim).** See registry B-03.

**Internal evidence.** With T_S including the input quantum noise (as Eq. 11 defines it), ΔSNR = T_S/(T_Q + T_N + (T_S − T_Q)/G), which gives T_N = T_S(1/ΔSNR − 1/G) − T_Q(1 − 1/G). Eq. 12 has (1 − 1/ΔSNR), which follows if T_S means chain added noise, T_S − T_Q. For PP with T_S about 1.06 K (from 351 mK × 3.02), using added noise 0.91 K gives 202 mK, matching 200 mK; using 1.06 K gives about 250 mK.

**Literature.** None needed.

**Related gap.** Eq. 11 and p. 5 give T_Q = 144 mK and do not say that the phase-sensitive budget uses ħω/4 = 72 mK (p. 4, Fig. 3c) in its place.

**Alternatives.** None: algebra.

**Standard practice.** P-2, P-15.

**Strongest reading.** The PP numbers are consistent with the correct use; the text misdefines T_S.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 11-12, pp. 5-8
- **Would settle it:** Define each T_S symbol and T_Q for each mode, and give the inputs to Eq. 12.
- **Summary:** Eq. 12 holds only if T_S excludes the quantum term, contrary to usage elsewhere; T_Q for phase-sensitive mode is not restated.

### B-04: Eq. 12 attributed to Ref. 7

**Claim (verbatim).** See registry B-04.

**Internal evidence.** The equation is given without derivation.

**Literature.** Ref. 7 treats quantum limits of phase-preserving amplifiers; no expression in ΔSNR and gain was found in arXiv:1208.5174v1 [C-002]. The published version was not opened.

**Alternatives.** The published version could differ.

**Standard practice.** P-2.

**Strongest reading.** The relation can be derived from the Friis formula (B-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Cite the source that contains Eq. 12, or derive it.
- **Summary:** The preprint of Ref. 7 contains no such gain and ΔSNR expression.

### B-05: HEMT calibration value

**Check.** Only the number is given; the consistency with specifications and earlier runs is asserted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5 footnote
- **Would settle it:** Show the Y-factor data.
- **Summary:** No Y-factor data, specification or earlier measurement is shown.

### B-06: Phase stability

**Check.** Asserted; Fig. 2c,d show smooth phase dependence but cannot confirm 3 mrad over 5 h.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Show the phase versus time record.
- **Summary:** No measurement or specification is shown.

### B-07: Loss rate γ = 0.22κ

**Check.** No trace or fit is shown (a reflection device would give S11; the text says S21). The value predicts PP added noise of (1/4 + γ/2κ) × 576 mK = 207 mK, consistent with 200 ± 54 mK.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Show the trace, fit and uncertainties of κ and γ.
- **Summary:** The fit and data are not shown.

### B-08: JPA gain-bandwidth product

**Claim (verbatim).** See registry B-08.

**Internal evidence.** Fig. 2a: JPA peak gain 35.7 − 20.6 = 15 dB with a 3 dB width of 1.0 ± 0.3 MHz. √G × B = 5.7 MHz; G × B = 32 MHz.

**Literature.** None.

**Alternatives.** Table 1 may refer to a different bias point or definition, neither of which is stated.

**Standard practice.** P-16.

**Strongest reading.** At the plotted bias point the product is far below 400 MHz under either definition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Table 1
- **Would settle it:** State the definition and show gain-bandwidth data.
- **Summary:** Fig. 2a implies a few MHz to tens of MHz, not 400 MHz.

### B-09: TWPA gain and noise values

**Claim (verbatim).** See registry B-09.

**Internal evidence.** Fig. 2a gives 20.6 dB gain and ΔSNR 11.5 ± 0.3 dB. With 10 K HEMT scale, Eq. 12 gives about 490 mK and T_S about 720 mK. 700 mK and 900 mK correspond to ΔSNR about 10.4-10.5 dB.

**Literature.** None.

**Alternatives.** The difference is about 1 dB, the stated calibration uncertainty, or a different operating point.

**Standard practice.** P-14.

**Strongest reading.** TWPA gain of about 20 dB and added noise of several hundred mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p. 7
- **Would settle it:** Give the ΔSNR used for the 700 mK.
- **Summary:** Gain agrees with Fig. 2a; its ΔSNR suggests about 500 mK rather than 700 mK.

### B-10: T_S,TWPA of 0.75 K

**Check.** Fig. 2b off resonance is 0.8-1.0 K; Fig. 3c at 0 dB is 0.88-0.92 K; 351 mK × ΔSNR (4.8 dB) and 94 mK × ΔSNR (10.5 dB) both give about 1.05 K. A 0.75 K base would put PP below 288 mK, so it was not the value used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3a, 3c, p. 7
- **Would settle it:** One stated value of T_S,TWPA with its uncertainty.
- **Summary:** Fig. 2b and 3c show 0.8-1.0 K, and the text says 900 mK.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
