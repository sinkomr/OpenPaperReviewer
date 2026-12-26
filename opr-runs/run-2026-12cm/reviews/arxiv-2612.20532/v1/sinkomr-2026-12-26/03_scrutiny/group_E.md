# Group E: Impedance and modulus

### E-01: ANC and trapped carriers

**Claim (verbatim).** "The average number of charges (ANC) falls as temperature rises. This points to fewer trapped charge carriers" (Abstract; Sec. 3.7, Fig. 6.1a)

**Internal.** Eq. 12 is printed as ΔZ′/Δf × Z0; only ΔZ′/(Δf Z0) gives values of the plotted size. That is (1 − Z′high/Z′low)/Δf when Z0 ≈ Z′low. With Δf = 999 kHz, 1/Δf = 1.001×10⁻⁶ s. The plotted values, about 1.004×10⁻⁶ to 0.984×10⁻⁶ (the axis labels are rounded), are 1/Δf times 1.003 to 0.983. The sample enters only through Z′(1 MHz)/Z′(1 kHz), at most about 2 %, and through how the extrapolated Z0 is taken (values above 1/Δf need Z0 slightly below Z′(1 kHz)). The unit is seconds, not a count.

**Alternatives.** The whole trend follows from the bulk relaxation moving toward 1 MHz on heating. No link to trap density is derived or measured. The cited sources were not opened.

**Strongest reading.** The high-to-low-frequency ratio of Z′ rises above about 600 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 12; paper: Fig. 6.1a; paper: Fig. 6a
- **Would settle it:** A trap-density measurement (for example thermally stimulated current), or dropping the inference.
- **Summary:** ANC is within 2 % of 1/Δf, set by the frequency window, and is not a number of charges.

### E-02: TANC as critical point

**Claim (verbatim).** "The average normalized change temperature (TANC) is 423 K (150 °C). This marks the critical point at which the dominant conduction mechanism switches" (Sec. 4; Fig. 6.1b)

In Fig. 6.1b the value marked at 423 K is about −1×10⁻¹¹, one twentieth of the excursion at 773 K (−2×10⁻¹⁰), with a sign change near 450–500 K. It is derived from a handful of points without uncertainties. It inherits E-01.

**Reply from the paper.** Fig. 5c also changes trend near 150 °C (n stops rising). That is the AC exponent, not ANC; its low-temperature range is not identified as a mechanism (D-05) and overlaps the loss that vanishes on heating (D-03). It is a reason to test for a change there, and does not show one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 6.1b; paper: Eq. 12
- **Would settle it:** Independent evidence of a transition at 423 K, such as DC conductivity or calorimetry, reproduced on cooling.
- **Summary:** 423 K is a very small dip in the derivative of a quantity fixed mainly by the frequency window.

### E-03: Equivalent circuit

**Claim (verbatim).** "The impedance data are well described by a parallel (CQR)(CR) equivalent circuit, which separates the contributions of grains and grain boundaries." (Sec. 4; Fig. 6e)

Fig. 6e overlays fit lines and an inset circuit, but no R, C or Q value appears, so the separation into grain and grain-boundary parts cannot be checked. The inset shows two parallel blocks in series although Sec. 4 says "parallel".

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6e; paper: Sec. 3.7
- **Would settle it:** A table of fitted elements with uncertainties and residuals against temperature.
- **Summary:** No element values, errors or goodness of fit are reported.

### E-04: Real modulus at low frequency

**Claim (verbatim).** "At low frequencies, the real modulus tends toward zero across temperatures, reflecting negligible electrode polarisation." (Sec. 3.7, Fig. 6.2a)

Fig. 6.2a shows M′ tending toward zero only at the highest temperatures and near room temperature it is small but finite; for about 100–250 °C it is 0.002–0.0028 at 1 kHz, more than half its high-frequency value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6.2a; paper: Sec. 3.7
- **Would settle it:** Restrict the statement to the temperatures where it holds.
- **Summary:** M′ stays near 0.002–0.003 at 1 kHz for intermediate temperatures.

### E-05: Z″ and M″ peaks

**Claim (verbatim).** "The close correspondence between the Z″ and M′′ peak positions suggests that the same charge carriers are responsible for both conductivity and dielectric relaxation." (Sec. 3.7, Fig. 6.3)

Z″ peaks near 16, 43 and 80 kHz and M″ near 32, 75 and 140 kHz at 400, 450 and 500 °C. Both move together with temperature, consistent with related processes; the offset indicates a non-ideal or partly localized response and is not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6.3
- **Would settle it:** Report both peak frequencies and their activation energies.
- **Summary:** Peaks differ by a factor of about 1.7–2.

### E-06: Thermally activated relaxation

**Claim (verbatim).** "relaxation peaks shift to higher frequencies, indicating shorter relaxation times and increased charge-carrier mobility" (Sec. 3.7, Fig. 6.3)

Figs. 6c and 6.3 show peaks moving up in frequency; the τ values of Fig. 6d follow 1/2πf (9.9, 3.5, 1.8 µs from 16, 45, 90 kHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6c,d; paper: Fig. 6.3
- **Summary:** Peaks move monotonically up in frequency from 400 to 500 °C.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
