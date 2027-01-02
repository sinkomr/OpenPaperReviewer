# Phase 3: Group D: Field-dependent mobility and Zeeman model

### D-01: Mobility must drop with field

**Claim (verbatim).** "To explain the magnetoresistance and the Hall effect in a wider range of magnetic fields (> 1 T), one must assume that the carrier mobility drops with the field." (Abstract)

**Internal evidence.** The evidence is that two carriers with constant parameters fail (B-02) and that fit values move with the window (B-05). Both follow from too few components as well as from a field-dependent mobility. The refits in C-06 show that a third constant-mobility carrier removes the need. The window dependence is also not one-sided: below 25 K the high-field window gives the higher mobility (Fig. 3b).

**Literature.** Stepina et al. had proposed a component whose mobility falls in a weak field to explain low-field anomalies in related films [C-009]; that is a hypothesis there too.

**Defence.** The paper says a three-liquid fit fails over the whole range and calls the drop of mobility with field one of two "firmly established" facts (p.5). The refits answer the first; the second rests on it. The narrower statement that a field-dependent mobility can describe the data is D-02, not a form of "must".

**Alternatives.** Three or more carriers or a mobility distribution (fits as well); linear magnetoresistance from inhomogeneity (named by the paper and neglected); interaction corrections.

**Standard practice.** Exclusion of the multi-carrier alternative by a shown comparison (P-8).

**Strongest reading.** A two-carrier constant-mobility model does not describe 0 to 5 T.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d-f; paper: Fig. 4a,b
- **Would settle it:** Raw-data model comparison including three carriers and a mobility spectrum, plus tilted-field data.
- **Summary:** Constant-mobility three-carrier fits of the paper's own 60 K data do better overall than its five-parameter curve, so the assumption is not required.

### D-02: Zeeman and anomalous Hall model fits much better

**Claim (verbatim).** "The influence of Zeeman splitting on mobility and the contribution of anomalous Hall conductivity provide a much better description of the magnetoresistance and the nonlinearity of the Hall coefficient." (Abstract; Fig. 4a,b)

**Internal evidence.** Against the red four-parameter curve, rms over 0.4-5 T falls from 109 to 69 Ohm and from 51 to 14 Ohm/T. The five-parameter rho_xx still saturates near 2.19 kOhm while the data rise to 2.35 at 5 T. The four-parameter comparison curve is not the best four-parameter fit of rho_xx: with other weights two carriers reach 16 Ohm and 28 Ohm/T over the same range. Refitted on equal terms over 0-4.9 T, the five-parameter form still beats the four-parameter one, mainly in rho_xy/B (33 against 56 Ohm/T).

**Literature.** Eqs. (3) and (4) reproduce Chiba et al. Eqs. (27) and (25), apart from the sign of sigma_xy [C-003]. Those were derived for an exchange field from a ferromagnet, weak short-range disorder, zero temperature and no orbital field; the paper adds the Lorentz factor by hand.

**Alternatives.** Extra carrier (C-06).

**Standard practice.** Compare models with the same weights and show residuals (P-8, P-12).

**Strongest reading.** The five-parameter curves follow the data better than the red four-parameter curves, mainly in rho_xy/B.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; paper: Fig. 2d-f
- **Would settle it:** Equal-footing fits with residuals.
- **Summary:** Better than the four-parameter fit, but the plotted curve still saturates below the data and does no better than a three-carrier fit.

### D-03: Field dependence attributed to the Zeeman term

**Claim (verbatim).** "The physics is related to a Zeeman term gµB σz Bz in the Hamiltonian" (p.4; Abstract; conclusion)

**Internal evidence.** alpha = g muB / E_F. At 60 K alpha = 0.58 per tesla (Fig. 4d). Calculation: g = alpha E_F / muB with muB = 5.79e-5 eV/T gives g about 1200 for E_F = 120 meV (the value for this material [C-001]), about 620 for the 62 meV that the model's own n1 = 1.9e11 cm^-2 implies in one cone, and about 200 even for 20 meV. With the usual half-g Zeeman term these double. At 2 K (alpha 0.16) the figures are 330 and 55. alpha also changes by 3.6 times between 2 and 60 K, which a Zeeman energy over E_F should not do at temperatures far below E_F.

**Literature.** Measured surface g-factors are 18 in Bi2Se3 and -6 in Sb2Te2Se [C-004], and not significantly above 2 in Bi2Te2Se [C-005], which also notes that values up to 76 had been inferred from low-field oscillations.

**Alternatives.** A third carrier (C-06); inhomogeneity; the added term simply acting as a fifth fit freedom. Refits that keep the field dependence on the high-mobility carrier give alpha about 2200 to 7700 cm2/Vs over two field ranges and a wide spread of weights. Putting it on the low-mobility carrier instead fits as well or better, with alpha about 350 to 560, so the data do not show which carrier, if either, has it.

**Standard practice.** Independent g-factor, tilted or in-plane field test, gate dependence (P-3, P-11).

**Defence.** The paper offers this as a suggestion: "One could explain the observed effects by taking into account Zeeman splitting" (p.5, conclusion), and does not count it among the "two facts ... firmly established". The hedge is noted, but p.4 states "The physics is related to a Zeeman term", and nothing offered establishes any narrower form of that attribution, so by the rubric a headline claim judged Unsupported stays Critical.

**Strongest reading.** A Zeeman-gap term is one possible extra ingredient.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-003; C-004; C-005; C-001
- **Would settle it:** Measure alpha against tilt and Fermi level, with g determined independently.
- **Summary:** The fitted alpha needs g-factors well above any value cited for related compounds, and no independent test of the Zeeman origin is offered.

### D-04: High g-factors make it possible

**Claim (verbatim).** "This is indeed possible because the g-factors are very high in 3D TI materials." (p.5)

**Internal evidence.** No reference or number is given. The requirement is computed in D-03.

**Literature.** Fu et al.: 18 (Bi2Se3) and -6 (Sb2Te2Se), strongly material dependent [C-004]. Xiong et al.: not significantly above 2 (Bi2Te2Se), while noting that values as large as 76 had been inferred from low-field oscillations [C-005]. No value for Sn-BSTS was found or searched exhaustively.

**Strongest reading.** g-factors of tens have been reported for some topological insulators; the fits need hundreds (D-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Would settle it:** A measured g for this material.
- **Summary:** No value or source is given; reported surface g-factors range from about 2 to 76 and are disputed, below what the fits need.

### D-05: Range of alpha

**Claim (verbatim).** "The values of α are in the range from 2000 to 5000 cm2 /Vs" (p.5)

**Internal evidence.** alpha is about 1.6e3 below 25 K and 5.8e3 at 60 K.

**Strongest reading.** alpha is of order 1e3 to 6e3 cm2/Vs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Correct the range.
- **Summary:** Fig. 4d shows about 1600 to 5800.

### D-06: Five-parameter values are more physical

**Claim (verbatim).** "The fit parameters (shown in Figs. 4c and d) become more physical compared to the two-liquid four-parameter fit. The temperature dependencies of both the density n2 and mobility µ2 are significantly suppressed." (p.5; Fig. 4c,d; Fig. S7)

**Internal evidence.** In Fig. S7, n2 stays at 3.3e12 to 4.0e12 and mu2 at 650 to 870, against 3e12 to 9e12 and 340 to 870 for four parameters. Refits of the 60 K data with the paper's assignment and weights within 3:1 give mu1 4800 to 8100 and alpha 2800 to 6200 cm2/Vs across two field ranges.

**Alternatives.** Flattening can follow from the chosen functional form.

**Standard practice.** Uncertainties and correlation matrix (P-2, P-8).

**Defence.** The flattening is visible in Fig. S7c,d. What is missing is an uncertainty, which leaves the conclusions as written, so the severity is Minor.

**Strongest reading.** With the authors' weighting the low-mobility parameters vary less with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7c,d; paper: Fig. 4c
- **Would settle it:** Report covariance and weight sensitivity.
- **Summary:** n2 and mu2 do flatten, but "more physical" is not quantified and no uncertainties are given.

### D-07: Peak mobility in the five-parameter model

**Claim (verbatim).** "The peak mobility of the “high-µ” group becomes smaller, about 6500 cm2 /Vs." (p.5; Fig. 4d)

**Internal evidence.** Fig. 4c,d and Fig. S7a,b also differ in n1 (at 2 K 7.4e11 against 10.3e11; at 60 K 1.9e11 against 2.4e11). The Fig. 4 set reproduces the red curve of Fig. 4a,b.

**Strongest reading.** The peak five-parameter mobility is about 5e3 to 6.5e3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d; paper: Fig. S7b
- **Would settle it:** Reconcile the two figures.
- **Summary:** Fig. 4d gives about 6400; Fig. S7b, for the same model and sample, gives about 4800.

### D-08: Weaker density variation

**Claim (verbatim).** "The unphysical n1 (T ) dependence becomes weaker (about a factor of 4 variation) compared to a factor of 10 in Fig. 3." (p.5)

**Internal evidence.** Ratios 4.3 and 10. Fig. S7a gives 4.6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; paper: Fig. 3a
- **Summary:** Fig. 4c spans 1.9e11 to 8.2e11 and Fig. 3a (0-5 T) 6.4e10 to 6.5e11.

### D-09: Quantum anomalous Hall effect

**Claim (verbatim).** "Physically, this would mean the observation of the quantized anomalous Hall effect (QAHE) in a field of a few T." (p.5)

**Internal evidence.** Calculation: Eqs. (3),(4) are Chiba's constant-density case, with xi = alpha B / sqrt(1+(alpha B)^2) below 1 at every finite B, so E_F stays just outside the gap. At alpha B = 1, sigma_xy from Eq. (4) is about 0.68 e^2/h; it tends to e^2/2h only for alpha B much above 1. No plateau or vanishing rho_xx is in the data.

**Literature.** Chiba et al. treat a metallic state [C-003].

**Defence.** The paper notes that fixed chemical potential gives different results (p.5), where E_F could enter the gap, and that the second carrier group hides any quantization. So the statement is a conditional possibility: not shown, but not contradicted.

**Strongest reading.** The fitted alpha corresponds to Zeeman energy comparable to E_F at a few tesla, if the model is right.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (4); C-003
- **Would settle it:** A quantized rho_xy with vanishing rho_xx.
- **Summary:** No quantization is observed, and the equations used keep the Fermi level outside the gap; the paper's conclusions do not rest on this remark.

### D-10: QAHE explains the density anomaly

**Claim (verbatim).** "it is possible that the QAHE physics is responsible for the puzzling temperature dependence of n1" (p.5)

**Internal evidence.** Offered as a possibility with no estimate.

**Alternatives.** Too few fit components; correlated parameters.

**Strongest reading.** The n1(T) dependence is unexplained, as the paper says.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Would settle it:** A model predicting n1(T).
- **Summary:** No calculation or data connect the two.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
