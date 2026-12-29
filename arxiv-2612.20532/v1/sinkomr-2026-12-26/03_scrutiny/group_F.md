# Group F: Thermistor behaviour and applications

### F-01: NTC behaviour 300–500 °C

**Claim (verbatim).** "Across this range, the resistance steadily decreases with increasing temperature, indicating an NTC (negative temperature coefficient of resistance) behaviour" (Sec. 3.6, Fig. 7a; title)

**Internal.** The five values of Fig. 7a (525, 268, 72, 33, 19 kΩ) are the 1 kHz points of Fig. 6a at 300–500 °C; the paper does not say so. In Fig. 6a the same quantity is 63 kΩ at 200 °C, 363 kΩ at 250 °C and 525 kΩ at 300 °C, a positive coefficient over that interval. No DC resistance, cooling run or repeat is shown.

**Reply from the paper.** The claim is limited to 300–500 °C. There the fall does not depend on the 1 kHz choice: σdc rises about tenfold from 300 to 400 °C (Fig. 5b), the low-frequency σ keeps rising to 500 °C (Fig. 5a) and the Nyquist arcs shrink (Fig. 6e). The claim stands as written. The caveats (the plotted "resistance" is Z′ at 1 kHz, the trend does not extend down to 200 °C in Z′, and no cooling run or repeat is shown) change no conclusion.

**Strongest reading.** The pellet's resistance falls with temperature from 300 to 500 °C.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; paper: Fig. 5a,b; paper: Fig. 6e
- **Summary:** Fall over 300–500 °C is shown by 1 kHz Z′ and corroborated by σdc and low-frequency conductivity; Fig. 7a is not labelled as 1 kHz data.

### F-02: Peak TCR

**Claim (verbatim).** "a high temperature coefficient of resistance, reaching −3.329% K-1 at TNTCR = 673 K" (Sec. 4; Fig. 7c)

**Internal.** TCR and α are the same quantity, (1/R)dR/dT. Fig. 7b gives −1.65 %/K at 673 K; Fig. 7c gives −3.33 %/K. The latter is reproduced by (R723 − R623)/(100 K × R673) = (33 − 268)/(100 × 72) = −3.3 %/K. For a quasi-exponential R(T) this secant overestimates; the logarithmic difference ln(268/33)/100 K = 2.1 %/K, and the interval slopes are 1.3, 2.6, 1.6 and 1.1 %/K. The curve drawn through Fig. 7c has no data between points. The other four Fig. 7c values are also reproduced by finite differences of R (−1.69 and −1.61 %/K at 623 and 723 K, one-sided −0.98 and about −1.5 to −1.7 %/K at the ends).

**Reply from the paper.** α comes from one two-point β and TCR is local, so they may differ; but no 50 K interval of the paper's own R(T) has a logarithmic slope above 2.6 %/K.

**Strongest reading.** |TCR| of about 2 %/K near 673 K, at most about 2.6 %/K between 623 and 673 K.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 7a; paper: Fig. 7b; paper: Fig. 7c
- **Would settle it:** R(T) at fine temperature steps and a logarithmic derivative.
- **Summary:** −3.33 %/K is a coarse finite difference of R; the paper's own α at 673 K is −1.65 %/K.

### F-03: β and stability factor

**Claim (verbatim).** "The material also shows a thermistor constant of β = 7465.83 K, a stability factor of Sf = 1.464" (Sec. 4; Table 3)

ln(525/19)/(1/573 − 1/773) = 7.35×10³ K, consistent with 7465.83 K within the reading; Sf = log10(Rmax/Rmin) = 1.46 matches. Six digits are not supported: a 5 % change in R773 moves β by about 110 K. Sf as defined is the resistance ratio in decades and says nothing about stability in time or cycling. Table 3 compares β values from different temperature ranges, and its column mixes them with the value "673".

**Reply from the paper.** The DC activation energy of Fig. 5b, 0.644 eV over 473–673 K, corresponds to Ea/kB = 7.47×10³ K, in agreement with β = 7465.83 K. That is independent support inside the paper, so both numbers stand as written; the digits, the missing uncertainty and the name "stability factor" are caveats that change no conclusion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 14, 17; paper: Fig. 7a; paper: Fig. 5b
- **Summary:** β and Sf follow from Fig. 7a, and β agrees with Ea/kB from the DC data; no uncertainty or repeat is given.

### F-04: Strong NTC candidate

**Claim (verbatim).** "together show that Mn-KBFO is a strong candidate for negative temperature coefficient (NTC) thermistors" (Abstract; Sec. 4)

The fall of resistance (F-01) and β (F-03) stand. A thermistor also needs R(T) that is reproducible, with little drift; none of cycling, ageing, self-heating or a second pellet is reported, and the headline TCR is overstated (F-02). Narrower statement: the material is a possible NTC material in 300–500 °C, to be tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.6; paper: Fig. 7
- **Would settle it:** Cycling, ageing and multi-sample data.
- **Summary:** NTC behaviour and β are shown; stability and reproducibility are not, and the peak TCR is overstated.

### F-05: Optoelectronic sensors

**Claim (verbatim).** "which makes the material promising for next-generation optoelectronic sensors" (Abstract)

A visible absorption edge is a precondition only. The sentence is a forward-looking suggestion on which no other conclusion depends, so it is not treated as headline.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4; paper: Sec. 4
- **Would settle it:** Photocurrent or photoresponsivity measurement.
- **Summary:** No photoresponse or device measurement is reported.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
