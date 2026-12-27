# Group E: Mobility and its temperature dependence

### E-01: Mobility maximum of 71.44 cm2/Vs at 150 K

**Check.** Fig. 3e (read at 300 dpi): about 50 cm2/Vs at 295 K, 71 at 150 K, 60 at 90-120 K, 35 at 60 K, 10 at 50 K and 3 at 40 K, as in the text. Four significant figures (71.44, 3.19) are given without an uncertainty. The values come from the p. 7 formula with a capacitance that changes with temperature (calculated Cg rises from 0.1 pF at 300 K to about 2 pF at 40 K, Fig. 3c); which Cg(T) was used is not stated. A rough reconstruction at 40 K (slope of the 40 K transfer curve about 3 nA/V, Cg about 2.2 pF) gives about 1 cm2/Vs, the same order as the 3.19 quoted, which suggests that the Cg(T) of Fig. 3c was used. Because the mobility is two-terminal and Cg rises 20-fold, the values below 150 K are not independent of the capacitance model (B-11).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c, 3e, p. 7
- **Would settle it:** the Cg(T) used, uncertainties, and four-probe data.
- **Summary:** The plotted values match the text, but they depend on an unstated Cg(T), two-terminal contacts and carry no uncertainty.

### E-02: Exponent 0.53 against an expected 1.5

**Claim (verbatim).** "the damping exponent was found to be 0.53, which is lower than the commonly expected value of 1.5 for electron-phonon scattering dominant transport" (p. 11)

**Internal evidence.** The fit line in Fig. 3e covers about 200-250 K (half a decade in T) and no uncertainty is given.

**Literature.** The cited theory for single-layer MoS2 above 100 K gives gamma = 1.69 at room temperature, and 1.52 when the homopolar phonon mode is quenched (C-006, full text); the value "1.5" is the quenched case. Ref 63 (C-011, abstract) attributes the low-temperature limit of monolayer MoS2 to homopolar phonon scattering, which supports the explanation offered.

**Alternatives.** Contact resistance and the temperature dependence of Cg(T) both change the apparent exponent.

**Strongest reading.** Over about 200-250 K the extracted slope is about 0.5, lower than the 1.5-1.7 calculated for a single layer; the range is narrow and has no uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; C-006, C-011
- **Would settle it:** the fit range and uncertainty, and a four-probe mobility.
- **Summary:** The exponent is read over a narrow range without an uncertainty; the expected value is a single-layer calculation of 1.5-1.7.

### E-03: Impurity scattering below 150 K

**Claim (verbatim).** "In this regime, the damping exponent is found to be −1.73, close to -1.5, observed for impurity scattering limited mobility. The transport in this regime is mainly dominated by scattering from charged impurities present due to defects in the MoS2 channel." (p. 11)

**Internal evidence.** The fit in Fig. 3e spans about 90-120 K only. The mobility falls from 60 to 3.19 cm2/Vs between 120 and 40 K, in the range where the I-V becomes Schottky-like (Fig. 3a) and Cg(T) rises 20-fold (E-01); the paper itself adds hopping as an alternative and then concludes that phonons and Coulomb impurities dominate (E-04). The text writes the exponent with a negative sign while the Fig. 3e label is T^1.73.

**Alternatives.** Contact barriers, the Cg(T) in the denominator, variable-range hopping (ref 68), carrier freeze-out. None excluded.

**Strongest reading.** Below 150 K the extracted mobility falls steeply; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3e, p. 11
- **Would settle it:** four-probe mobility and Hall data versus temperature.
- **Summary:** A fit over 30 K in a Schottky-limited regime cannot identify charged-impurity scattering.

### E-04: Phonons and long-range Coulomb impurities

**Check.** The sentence follows a discussion that offers hopping, then states that, as 2D hopping fails in multilayers, mobility "is expected to be dominated by phonons and long-range Coulomb impurities". It gives no measurement, and it differs from the previous paragraph's "mainly dominated by scattering from charged impurities present due to defects". It also sits uneasily with the claim (F-03) that the interface is defect-free.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: p. 11
- **Would settle it:** the temperature and density dependence of Hall mobility.
- **Summary:** An expectation with no measurement behind it, at odds with the preceding paragraph.

### E-05: High mobility preserved over the whole temperature range

**Claim (verbatim).** "preserving high carrier mobility across the entire temperature range studied" (p. 3)

**Internal evidence.** The paper's own Fig. 3e and p. 11 give 71.44 cm2/Vs at 150 K, 35 at 60 K (±2), 10 at 50 K and 3.19 cm2/Vs at 40 K; a 22-fold fall from the maximum. At 20 K no mobility is shown. Only above about 90 K is the mobility 58 cm2/Vs or higher.

**Alternatives.** Part of the fall may come from the extraction (E-01), but the paper presents the values as mobilities and attributes them to impurity scattering (E-03).

**Strongest reading.** The mobility, as extracted, is 50-70 cm2/Vs between 300 and 90 K and falls below 40 K to 3 cm2/Vs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e, p. 11
- **Would settle it:** none needed for the contradiction; four-probe mobility would settle the true values.
- **Summary:** Fig. 3e and the text show the mobility falling to 3.19 cm2/Vs at 40 K, a 22-fold drop.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05
- Registry changes made in this phase: none
