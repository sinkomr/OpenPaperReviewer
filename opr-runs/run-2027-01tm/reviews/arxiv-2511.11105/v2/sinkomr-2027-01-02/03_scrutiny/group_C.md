# Group C: Reflectivity, optical conductivity and Drude analysis

### C-01: Deposited reflectivity exceeds 0.97 at the lowest frequencies for both polarizations.

**Check.** Deposited R at the lowest measured frequency is 0.974-0.997 and stays below 1 [C-016]. Metallic response along both axes is clear. No 300 K c-axis file is deposited, although Fig. 2(b) shows a 300 K curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Deposited reflectivity exceeds 0.97 at the lowest frequencies for both polarizations.

### C-02: Curves nearly merge by 15 000 cm⁻¹, but behaviour above it was assumed, not measured, as the text itself says.

**Claim (verbatim).** "up to 15 000 cm−1, above which the temperature dependence is insignificant." (Fig. 2 caption, p. 3)

**Internal evidence.** The text says the dependence above 15 000 cm⁻¹ 'is assumed' to be small; the caption states it as fact. In the deposit R above 15 000 cm⁻¹ is the same for all temperatures of a given axis, and at 15 000 cm⁻¹ the a-axis values are 0.585 (10 K) and 0.579 (50-250 K) [C-016].

**Literature.** Common practice in optical work.

**Alternatives.** A weak temperature dependence above the cut would shift low-temperature spectral weight slightly.

**Standard practice.** Say that the room-temperature data were appended (P-3).

**Strongest reading.** The dependence is small at 15 000 cm⁻¹; above it, room-temperature data are used by assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 2; C-016
- **Would settle it:** Temperature-dependent data above 15 000 cm⁻¹, or a caption that says the values were appended.
- **Summary:** Curves nearly merge by 15 000 cm⁻¹, but behaviour above it was assumed, not measured, as the text itself says.

### C-03: The paper’s own Hagen-Rubens form implies σ1 ∝ ω/(1−R)², not 1/(1−R).

**Claim (verbatim).** "Since σ1(ω) ∝ 1/[1−R(ω)], a small uncertainty in reflectance in this region significantly affects optical conductivity." (Sec. III, p. 3)

**Internal evidence.** Sec. II uses R = 1 − A√ω. Hagen-Rubens gives 1 − R = (2ω/πσ)^1/2 (Gaussian units), so σ = 2ω/[π(1−R)²] and δσ/σ = 2 δR/(1−R).

**Literature.** Textbook relation; derivation above.

**Alternatives.** None.

**Standard practice.** Propagate δR into 1/τ (P-2).

**Strongest reading.** The conclusion that small reflectance errors strongly affect σ1 holds, more strongly than stated; the proportionality is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Hagen-Rubens form
- **Would settle it:** Correct the exponent and quote the assumed reflectance uncertainty.
- **Summary:** The paper’s own Hagen-Rubens form implies σ1 ∝ ω/(1−R)², not 1/(1−R).

### C-04: The stated values reproduce the deposited low-frequency conductivity roughly; no uncertainty or per-temperature values are given.

**Claim (verbatim).** "The plasma frequency calculated from the Drude-Lorentz fit is roughly temperature independent and amounts to ωp,a ≈ 32 000 cm−1 in a direction and ωp,c ≈ 21 000 cm−1 in c direction." (Sec. III, p. 3)

**Internal evidence.** σ1 = ωp²γ/[60(ω²+γ²)] (cm⁻¹, Ω⁻¹cm⁻¹). a axis, 250 K, ħ/τ = 39 meV: 38 600 at 200 cm⁻¹ against 39 760 deposited. c axis, 10 K, 12 meV: 14 400 at 200 cm⁻¹ against 12 260, within the ±5 meV bar [C-016].

**Literature.** None needed.

**Alternatives.** Drude weight and width trade off against the broad Lorentzians under the Drude tail; with multiple bands one Drude term is an average.

**Standard practice.** Tabulate all fit parameters with uncertainties (P-6).

**Strongest reading.** ωp is of order 3×10⁴ and 2×10⁴ cm⁻¹ along a and c within the single-Drude model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 3; C-016
- **Summary:** The stated values reproduce the deposited low-frequency conductivity roughly; no uncertainty or per-temperature values are given.

### C-05: Eq. (2) applied to the paper’s own ωp and 1/τ gives c-axis resistivity about four times below the measured one at 100-250 K.

**Claim (verbatim).** "The results are therefore consistent with the resistivity data." (Sec. III, p. 3)

**Internal evidence.** ρ = 60 Ω × (1/τ)/ωp² (cm units). c axis, 250 K: 1/τ = 44 meV = 355 cm⁻¹, ωp = 21 000: ρ = 48 µΩ cm against 199 measured. At 10, 50, 100, 150, 200 K measured/optical = 1.7, 2.6, 3.8, 4.1, 4.2. a axis: 0.87, 1.3, 1.9, 2.1, 2.3, then 1.8 (250 K) and 1.2 (300 K). The error bars (±5 meV) do not close the c-axis gap: 49 meV gives 54 µΩ cm.

Model-independent check on the deposited σ1 [C-016]: at 60 cm⁻¹ the c-axis optical σ1 is 37 400 Ω⁻¹cm⁻¹ at 100 K against a dc value of 12 200, and at 80 cm⁻¹ and 250 K 19 100 against 5 000. A Drude response cannot exceed its dc value. The reflectance deficit 1−R at 200-300 cm⁻¹ is 2.6-4.3 times smaller (c) than Hagen-Rubens predicts from the measured ρ at 100 K and 250 K.

**Literature.** Other optical work imposes or checks the dc value in the analysis [C-012]. Xu et al.'s c-axis resistivity is less than half the present one, which would reduce but not remove the gap near room temperature [C-001].

**Alternatives.** The sentence can be read as qualitative (c more resistive, 1/τ rising with T), and the paper notes just before it that 1/τ is uncertain (p. 3). The qualitative trends do agree. The caveat does not cover a factor of four: it would need ħ/τ near 180 meV at 250 K against 44 ± 5 meV plotted, and the deposited σ1 exceeds the dc value independently of any fit. Possible causes: c-axis contact geometry or b-axis admixture in the transport; a different crystal for optics and transport; reflectance referencing error; strong frequency dependence of scattering below the measured range. The paper rules out none and does not say whether the same crystals were used.

**Standard practice.** Overlay σ1(ω→0) with 1/ρdc at each temperature (P-7).

**Strongest reading.** Both probes show a metal, more conducting along a than c, with scattering that grows with temperature. Quantitative agreement is not shown and, for c, fails.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Fig. 3 insets, Eq. (2); C-016; C-012
- **Would settle it:** Transport and reflectivity on the same crystal, c-axis resistivity by a Montgomery or microstructured geometry, and σ1(ω→0) plotted against 1/ρdc.
- **Summary:** Eq. (2) applied to the paper’s own ωp and 1/τ gives c-axis resistivity about four times below the measured one at 100-250 K.

### C-06: The points are compatible with a line only within their error bars up to 200 K, and are flattest at low temperature.

**Claim (verbatim).** "The temperature dependence of the scattering rate seems to be linear, especially at lower temperatures." (Sec. III, p. 3; Fig. 3(b),(d) insets)

**Internal evidence.** Read from the insets (±1 meV): a: 4.5, 7.5, 13, 18.5, 24, 39, 73 meV at 10-300 K; c: 12, 15, 20, 27, 35, 44 meV at 10-250 K. Slopes are smallest below 100 K, and a turns sharply upward above 200 K. Error bars are a uniform ±5 meV with no stated origin.

**Literature.** None needed.

**Alternatives.** A residual plus Bloch-Grüneisen term flattens at low temperature and would fit as well or better.

**Standard practice.** Show the fitted line and define the error bars (P-6).

**Strongest reading.** 1/τ rises with temperature, roughly linearly over 50-200 K within large errors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d insets
- **Would settle it:** A stated fit and uncertainty analysis for 1/τ(T).
- **Summary:** The points are compatible with a line only within their error bars up to 200 K, and are flattest at low temperature.

### C-07: The plotted rates differ at low temperature and converge by 250 K.

**Claim (verbatim).** "the anisotropy can be seen between a and c directions; however, it becomes less apparent as the temperature increases." (Sec. III, p. 3; Fig. 3(b),(d) insets)

**Internal evidence.** 12 against 4.5 meV at 10 K and 44 against 39 meV at 250 K (ratios 2.7 and 1.1). The 10 K difference, 7.5 ± 7 meV if the ±5 meV bars are independent, is marginal. There is no c-axis fit at 300 K.

**Literature.** None needed.

**Alternatives.** The absolute values are subject to the problem in C-05.

**Standard practice.** Define the error bars (P-6).

**Strongest reading.** As plotted, the anisotropy of 1/τ is larger at low temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d insets
- **Summary:** The plotted rates differ at low temperature and converge by 250 K.

### C-08: A Drude peak plus interband structure, anisotropic between a and c, is evident in the data.

**Claim (verbatim).** "Optical conductivity reveals an anisotropic but conventional metallic response with low scattering rates" (Abstract)

**Internal evidence.** Both polarizations show R near 1, a narrow Drude-like rise and interband structure [C-016]. Fitted ħ/τ is 4.5 and 12 meV at 10 K; even the dc-implied values (about 4 and 20 meV, from ρ and ωp) are small.

**Literature.** Consistent with the reported high mobilities [C-008].

**Alternatives.** The precise scattering rates are uncertain (C-05); 'low' survives either estimate.

**Standard practice.** Compare with dc values (P-7).

**Strongest reading.** As written: an anisotropic metal with narrow Drude response at low temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-016
- **Summary:** A Drude peak plus interband structure, anisotropic between a and c, is evident in the data.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-08
- Registry changes made in this phase: splits or merges, or none: none
