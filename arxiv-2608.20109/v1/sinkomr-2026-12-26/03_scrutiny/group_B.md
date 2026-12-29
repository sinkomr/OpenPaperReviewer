# Phase 3: Group B, Temperature and dose dependences

### B-01: Ic(T) monotonic and saturating

**Check.** 268 ions/nm: 1.63 mA at 11.4 K, 1.68 mA at 3.2 K. The 382 ions/nm device dips by about 2% between 4.5 and 3.2 K, which is within plausible scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows saturation below about 10 K.

### B-02: Weak Rn(T)

**Check.** Vector data: 0.95-1.11, 2.31-3.08 and 3.22-4.31 ohm, within the stated "approximately 40 %".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Rn varies by 17%, 33% and 34% in the three devices.

### B-03: Weak link remains metallic

**Check.** Rn tends to a constant by 3 K, which excludes a strongly insulating barrier. For 382 and 421 ions/nm Rn rises by about a third on cooling, which is not metallic temperature dependence. Rn here is an RSJ fit parameter at finite bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b),(c)
- **Would settle it:** R(T) above the electrode transition and dV/dI at bias above the gap.
- **Summary:** Rn stays finite, but it rises on cooling in two devices, so "non-insulating" is what is shown.

### B-04: Effective length of 15 nm

**Claim (verbatim).** "This yields an effective length of approximately 15 nm." (Sec. III B, p. 4)

**Internal evidence.** Units: A = 4e-6 m x 25e-9 m = 1.0e-13 m2; rho = 800 uohm cm = 8.0e-6 ohm m. L = Rn A/rho = 1.03 ohm x 1.0e-13 m2 / 8.0e-6 ohm m = 12.9 nm (11.9 to 13.9 nm over the measured Rn of 0.95 to 1.11 ohm). 15 nm needs Rn = 1.2 ohm or rho = 690 uohm cm.

**Literature.** The resistivity is attributed to [25] [C-004]; see B-05.

**Alternatives.** The cross-section may differ from 4 um x 25 nm (Ar milling of the Au may thin the film), and interface resistance may contribute to Rn (D-02). Either changes L.

**Standard practice.** An independent length estimate or a stated range (P-3).

**Strongest reading.** L is of order 10 nm if the weak link has the assumed resistivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B, p. 4; Fig. 3(a); C-004
- **Would settle it:** A consistent recalculation with a resistivity range, or a length from microscopy.
- **Summary:** The stated inputs give about 13 nm, and the assumed resistivity is uncertain.

### B-05: Crossover resistivity from ref. [25]

**Claim (verbatim).** "the resistivity at the metal-insulator crossover is approximately 800 µΩ cm [25]." (Sec. III B, p. 4)

**Internal evidence.** Used only for the length estimate B-04.

**Literature.** In the preprint of [25] [C-004], Fig. 5 shows sample A (75 keV He+, broad beam) at about 6 to 8 uohm m, nearly flat in temperature, and sample B insulating. The text searched states neither "800" nor a metal-insulator crossover resistivity. The published version on PubMed Central, read in part, gave the same result.

**Alternatives.** The authors may have read the value from that figure.

**Standard practice.** Say that the value is read from a figure, with a range.

**Strongest reading.** A broad-beam irradiated film near the point where dR/dT changes sign has rho of several hundred uohm cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** The sentence or figure in [25] that the authors used.
- **Summary:** The cited paper plots a nearly temperature-independent irradiated film near 600-800 uohm cm, but does not name a crossover resistivity.

### B-06: Exponential Ic(dose)

**Check.** Ic(3.2 K), with dose steps 114 and 39 ions/nm, gives local decay doses 114/ln(1.684/0.198) = 53 and 39/ln(0.198/0.0676) = 36 ions/nm; the single fit gives 49. The monotonic strong decrease is established; the functional form is not tested by three points. Exponential decay is reported in [18] [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); C-001
- **Would settle it:** More doses between 268 and 421 ions/nm.
- **Summary:** Three doses give local decay doses of 53 and 36 ions/nm, so an exponential is a rough description.

### B-07: Temperature dependence of the Ic decay dose

**Check.** A log-linear fit of the vector Ic data at 3.2 K gives 48.8 ions/nm. These are three-point fit parameters (B-06), and at 63 K the smallest Ic is affected by thermal noise (Topic 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Refitting the plotted data reproduces the values.

### B-08: Ic decay dose against ref. [18]

**Check.** [18] [C-001] reports D0 = 38 ions/nm (LSAT-1) and 130 ions/nm (other chips). The statement is correct; the present films are on MgO, where the reported value is 2.7 times larger, which the paper does not remark on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two numbers are as reported in the source.

### B-09: Dose-control tolerance

**Check.** The fractional change of Ic with dose is 1/lambda0, which rises from 1/49 to 1/34 per ion/nm. The direction holds with three doses; magnitudes are uncertain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** It follows from a temperature-dependent logarithmic sensitivity to dose.

### B-10: Exponential IcRn(dose)

**Check.** IcRn(3.2 K) = 1.72, 0.601, 0.287 mV: 114/ln(2.86) = 108 and 39/ln(2.09) = 53 ions/nm. The strong decrease is established; a single exponential is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** More doses.
- **Summary:** The local decay doses are 108 and 53 ions/nm, so the data do not show an exponential form.

### B-11: IcRn decay dose agrees with ref. [18]

**Claim (verbatim).** "The value obtained in the present study at 3.6 K, namely 90 ions/nm, is again in reasonable agreement with these earlier results. [18]" (Sec. III B, p. 5)

**Internal evidence.** Fitting the vector data gives 90 ions/nm.

**Literature.** [18] [C-001] reports Vc = Vc0 exp(-D/2D0) with D0 = 38 (LSAT) and 130 ions/nm (other chips), so the IcRn decay dose is 76 ions/nm on LSAT and 260 ions/nm on STO and MgO.

**Alternatives.** Differences in film thickness, beam and dose range can change D0.

**Standard practice.** Compare like substrate with like (P-16).

**Strongest reading.** The value is close to the LSAT result of [18] and 2.9 times below the MgO/STO result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 4(d)
- **Would settle it:** A statement of which substrate result is meant and why the MgO value differs.
- **Summary:** Ref. [18] implies 76 ions/nm on LSAT and 260 ions/nm on MgO, the substrate used here.

### B-12: Exponential Rn(dose)

**Claim (verbatim).** "The normal-state resistance Rn increased exponentially with irradiation dose (see Fig. 4(e))." (Sec. III B, p. 5; abstract)

**Internal evidence.** Rn(3.2 K) = 1.03, 3.07, 4.30 ohm: 114/ln(2.98) = 105 and 39/ln(1.40) = 116 ions/nm; fit 107 ions/nm.

**Literature.** [18] [C-001] reports resistance-area product rising as exp(D/2D0); 2 x 49 = 98 ions/nm from the present Ic data is consistent.

**Alternatives.** With three doses other monotonic forms also fit.

**Standard practice.** More doses would test the form; this is optional for the strength of the statement.

**Strongest reading.** Rn rises about fourfold from 268 to 421 ions/nm, consistently with an exponential.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e); C-001
- **Summary:** The two local slopes agree (105 and 116 ions/nm) and match the trend reported in ref. [18].

## Group B summary

- Verdicts: 6 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
