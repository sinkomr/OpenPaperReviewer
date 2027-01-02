# Group C: Resistance noise spectrum

### C-01: Fluctuations larger near T*

**Claim (verbatim).** "Fluctuations increase in magnitude near the T ∗ ∼100 K" (Sec. II.B, after Fig. 2(a))

**Internal evidence.** In Fig. 2(a) the 100 K and 115 K traces have about the same peak-to-peak range (about 0.3 %); the 115 K trace has more fast noise, and the 100 K trace has larger slow, step-like excursions, which is what the 1 mHz-1 Hz analysis concerns. Fig. 2(b), (d), 3(d) and S2 all put the low-frequency noise near 100 K above that at 80 and 115 K.

**Alternatives.** The caption does not say whether the traces are filtered.

**Standard practice.** Traces shown should be the data that give the spectra (P-4, P-6).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 2(b), Fig. 2(d), Fig. S2
- **Summary:** Slow excursions and low-frequency power are larger near 100 K; the raw traces alone show it less clearly.

### C-02: 1/f^α spectra

**Check.** Fig. 2(b) shows straight log-log spectra over three decades at the three temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Power-law spectra are shown directly.

### C-03: Noise exponent peaks near 100 K

**Claim (verbatim).** "The temperature-dependent plot of α in Fig. 2(c) shows an increase upon approaching T ∗ from α ∼ 1.05 at T = 85 K to α ∼ 1.45 near 100 K" (Sec. II.B)

**Internal evidence.** Fig. 2(c) shows a smooth peak, 1.43 at 100 K, over a baseline of 1.03-1.10. The value at 85 K reads 1.10, not 1.05 (1.05 is at 77 K). Sample II peaks at 1.40 near 97 K (Fig. S2c). The 2(b) slopes agree.

**Literature.** The earlier study found α = 1.00 ± 0.05 in the CDW state down to 150 K [C-005], consistent with the baseline here. The same technique on nanoribbons was reported near the Peierls transition only (200-235 K) [C-006].

**Alternatives.** Temperature drift of the bath adds low-frequency weight and raises α; it scales with dR/dT, which itself peaks near 99 K (see C-06). It is not excluded.

**Standard practice.** Background and current-scaling checks (P-8) are not shown; they bear on the origin, not on the observation.

**Strongest reading.** The measured spectra steepen near 100 K in two crystals.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), Fig. S2(c)
- **Summary:** The exponent peak is shown and reproduced; the quoted 85 K value is slightly off.

### C-04: Variance grows by an order of magnitude

**Claim (verbatim).** "shows a rapid growth in the vicinity of T ∗ by an order of magnitude compared to far temperature values" (Sec. II.B, Fig. 2(d))

**Internal evidence.** Fig. 2(d) has 2.3e-8 at 100 K over 1.1e-9, a factor of about 20. But integrating the plotted spectra of Fig. 2(b), S = S1 (f/1 mHz)^-α from 1 mHz to 1 Hz, gives: 80 K (S1 = 3e-7, α = 1.08) 1.6e-9; 100 K (4.5e-6, 1.43) 9.9e-9; 115 K (6e-7, 1.10) 3.0e-9. Taking instead the end points of the red fit lines gives 1.8e-9, 9.5e-9 and 2.4e-9. The formula is ∫ = S1 × 1e-3 Hz × (1 - 1000^(1-α))/(α - 1). The 100 K/115 K ratio is then 3 to 4 (100 K/80 K: 5 to 6), against about 20 in Fig. 2(d). Both points differ: at 100 K the integral is below the plotted 2.3e-8, at 115 K above the plotted 1.0e-9. Reading errors of 20 % in S1 and 0.03 in α change each integral by about 30 %, far less than the discrepancy. Sample II shows about 9 times (Fig. S2b), and its spectra integrate consistently (1.9e-9 against 1.8e-9 at 97 K).

**Literature.** The 150 K end of the earlier data (about 1e-9) [C-005] agrees with the baseline of Fig. 2(d).

**Alternatives.** As C-06: temperature fluctuations through dR/dT.

**Standard practice.** P-10: the integral of the shown spectra should equal the plotted variance.

**Strongest reading.** The noise variance is enhanced near 100 K, by a factor that the paper's own panels put anywhere from about 3 to 20 in sample I and about 9 in sample II.

**Authors' best reply.** Fig. 2(d) and sample II both show about an order of magnitude, and Fig. 2(b) may show different records. The paper does not say so, and sample I is the main evidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. 2(d), Fig. S2(b)
- **Would settle it:** release of the sample I spectra and the variance computed from them with Eq. 2.
- **Summary:** An enhancement is reproduced, but Fig. 2(b) integrates to a several-fold smaller rise than Fig. 2(d) plots.

### C-05: Reproduced in a second crystal

**Check.** Fig. S2 shows peaks in variance, α and κ near 95-102 K in sample II, with smaller amplitude. The claim is hedged ("reasonably") and holds for the noise; it does not extend to thermopower (E-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** All three noise signatures reappear in sample II.

### C-06: Temperature fluctuations ruled out

**Claim (verbatim).** "stabilizing the temperature fluctuations to the best possible state of ±2 milli-Kelvins to rule out and minimize the contribution of temperature fluctuations to resistance noise" (Sec. II.B)

**Internal evidence.** No bound on the resulting noise is computed. From Fig. 1(d), |dlnR/dT| = slope × ln10 × 1000/T². At 100 K: 0.5 × 2303/1e4 = 0.115 K⁻¹, so δT = 2 mK gives δR/R = 2.3e-4 and (δR/R)² = 5.3e-8, above the measured 2.3e-8. At 115 K: 0.27 × 2303/13225 = 0.047 K⁻¹, giving 8.8e-9 against 1.0e-9. At 85 K the derivative is about 0.09, so 0.029 K⁻¹. Only the part of δT inside 1 mHz-1 Hz counts, and ±2 mK is a bound rather than an rms, so this is an upper limit; it shows the stated stability cannot by itself exclude the artefact. To keep temperature noise below 10 % of the measured variance needs δT below about 0.4 mK rms at 100 K and 0.2 mK at 115 K.

**Alternatives.** That is the claim's subject. (dlnR/dT)² is about 6 times larger at 100 K than at 115 K and about 16 times larger than at 85 K, so a drift of constant size would itself give a sharp maximum near 99 K. A drift of about 0.9 mK rms in band would reproduce the 100 K integral of Fig. 2(b).

**Authors' best reply.** The steps in the 100 K trace of Fig. 2(a), up to about 0.2 %, exceed the 0.05 % that a 4 mK swing can give, and the 20-fold peak of Fig. 2(d) is steeper than (dlnR/dT)² on the 115 K side. The trace amplitudes, however, are much larger than the plotted variances would allow if the 50 s windows are typical, and the Fig. 2(b) integrals give only a 3 to 6 fold rise. The reply weakens the artefact explanation but does not measure it.

**Standard practice.** P-9: a measured temperature spectrum, a reference resistor or a bound at the measured sensitivity.

**Strongest reading.** The bath was stabilized to ±2 mK, which limits but is not shown to remove the contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B, Fig. 1(d), Fig. 2(d)
- **Would settle it:** the temperature noise spectrum at the sample in 1 mHz-1 Hz, propagated with the measured dR/dT.
- **Summary:** At the stated ±2 mK, drift through dR/dT could be as large as the whole measured signal.

### C-07: Order parameter fully gapped, long-range order

**Check.** Neither the gap of a new order parameter nor any correlation length is measured; a low temperature relative to T_CDW does not imply either.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.B
- **Would settle it:** a spectroscopic gap and a correlation length measured across 100 K.
- **Summary:** No measurement of an order parameter or its range is offered.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
