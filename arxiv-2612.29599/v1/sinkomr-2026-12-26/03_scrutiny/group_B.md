# Group B: Transport (TLM)

### B-01: TLM linearity

**Check.** Fig. 2b,c show points near straight lines at both temperatures. Intercepts and fit uncertainties are not reported, and the number of TLM sets is not stated (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2b,c show resistance increasing linearly with length for the overdrives plotted; fit uncertainties are not given.

### B-02: Mobility trends in the two device sets

**Check.** At 8 K the 1.2 nm set rises from about 10 to 48 cm2/Vs (to 2.3e13 cm-2) and the 2.4 nm set from about 7 to 10 cm2/Vs (to 1.2e13 cm-2), far outside reading uncertainty. The statement holds for the sets measured; whether EOT is the cause is B-03. No replicate TLM sets or error bars are shown (P-3, P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2d,e show clearly stronger density and temperature dependence in the 1.2 nm set than in the 2.4 nm set.

### B-03: Screening explanation

**Claim (verbatim).** "The combined effects of carrier and gate screening therefore provides a consistent explanation for the progressive increase in mobility with increasing ns and reduced EOT." (p. 4; conclusion p. 10)

**Internal evidence.** Mobility rising with n_s fits screening of charged impurities. For EOT, compare the sets in Fig. 2d,e: they are close at low n_s (about 7-10 cm2/Vs near 2e12 cm-2) and differ at 1.2e13 cm-2, the highest density both reach, by about 1.5 times at 300 K and 2.7 times at 8 K. Image-charge screening by a gate at distance t acts on momentum transfers q below about 1/(2t). With k_F = sqrt(pi n_s) (valley and spin degeneracy 4): at 2e12 cm-2, k_F = 2.5e8 m-1 and 2 k_F t = 2.5 (5 nm) or 5 (10 nm); at 1.2e13 cm-2, 2 k_F t = 6 or 12. Gate screening should therefore separate the sets most at low density, and the data show the opposite. This is an order-of-magnitude estimate using physical thickness, not a transport calculation.

**Literature.** Yu et al. [C-005] attribute density dependence to carrier and dielectric screening of charged impurities in MoS2; that study does not isolate screening by a metal gate at 5 versus 10 nm.

**Alternatives.** The two sets differ in HfO2 film and possibly transfer batch: different charged-impurity density, roughness or contact quality would give the same difference. Nothing excludes this.

**Standard practice.** Several TLM sets per thickness, or one film with a controlled gate distance, and a scattering calculation (P-6).

**Strongest reading.** Mobility rises with density, as expected for screened Coulomb scattering, and is higher in the 1.2 nm set measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e; C-005
- **Would settle it:** A Boltzmann-transport calculation with both gate distances, or replicate TLM sets at each thickness.
- **Summary:** Carrier screening accounts for the rise with density; the data do not show that gate screening causes the difference between the two EOT sets.

### B-04: Range of the mobility exponent

**Claim (verbatim).** "the EOT ≈ 1.2 nm devices exhibit an approximate μ ~ T–γ dependence, with γ increasing from approximately 0.43 to 0.86 with increasing ns (Fig. 2f)" (p. 4, Fig. 2f)

**Internal evidence.** Fig. 2g (400 dpi crop) shows gamma for 1.2 nm running from 0.24 to 0.83 (+/-0.02) over 0.17 to 2.3e13 cm-2. The text and Fig. 2f give 0.43 to 0.86. The fit temperature range is not stated; in Fig. 2f the curves are flat below about 30 K, so the exponent depends strongly on the range.

**Literature.** None needed.

**Alternatives.** The guide lines in Fig. 2f may be drawn for a different subset or range; the paper does not say.

**Standard practice.** State the fit range and give uncertainties (P-3, P-9).

**Strongest reading.** gamma rises with density, from about 0.2 to about 0.8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f vs Fig. 2g
- **Would settle it:** The fit range and the tabulated exponents.
- **Summary:** Fig. 2g plots the same exponent from about 0.24 to 0.83, not 0.43 to 0.86; the trend with density is unaffected.

### B-05: Trend of the exponent

**Check.** Fig. 2g shows both trends for the two sets measured, far larger than the point scatter. No uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2g shows the exponent rising with density and higher for the 1.2 nm set.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
