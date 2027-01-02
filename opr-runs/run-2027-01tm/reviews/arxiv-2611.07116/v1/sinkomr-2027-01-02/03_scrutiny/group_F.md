# Scrutiny, group F: Model and mechanism

### F-01: disorder broadens ΔT in the model

**Check.** The direction (inhomogeneity broadening the BKT transition) is established qualitatively [C-010]. Eq. (3) itself cannot be checked. As printed it needs hbar^2 to have units of temperature (m* W / pi hbar^2 alpha), so natural units appear to be used without saying so.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, Eq. (3)
- **Would settle it:** Supply the derivation.
- **Summary:** The derivation is in the unsupplied supplement.

### F-02: clean limit matches prior theory

**Check.** Eq. (74) and the following text of [16] (arXiv:1805.05735v1) give that dependence near TKT [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** [16] gives γ proportional to the square root of (T0 − TKT) over (T − TKT)^1.5.

### F-03: interfacial disorder controls gamma

**Claim (verbatim).** "reduced interfacial disorder sharpens the superconducting transition and strongly enhances nonreciprocal transport in the Berezinskii-Kosterlitz-Thouless (BKT) transition regime" (Abstract, pp. 1-2)

**Internal evidence.** No film has an independent disorder measure (mobility, coherence length, interface roughness, local Tc map). STEM is shown for Sample #1 only.

**Literature.** Inhomogeneity does broaden BKT transitions [C-010], but that does not identify the disorder here as interfacial.

**Alternatives.** Carrier density and Te or Sn stoichiometry (flux ratios differ among #1-#3; p. 7 invokes Te annealing), bulk FeTe disorder, thickness inhomogeneity and contacts can each change ΔT and gamma.

**Standard practice.** Vary disorder deliberately and measure it (P-14).

**Strongest reading.** Disorder is a plausible hypothesis consistent with the trend; as a hypothesis within the model the statement stands, which is why the severity is Major, not Critical.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6-10
- **Would settle it:** Films with controlled, independently measured disorder (for example STS gap maps or irradiation), at fixed composition.
- **Summary:** Disorder is never measured or varied independently; ΔT is used as its proxy.

### F-04: model agrees with data

**Claim (verbatim).** "The agreement across the FeTe-based heterostructures supports a universal disorder-controlled relationship between γ and ΔT" (p. 10, Fig. 4b)

**Internal evidence.** Digitized Fig. 4b (27 points): Eq. (4) with the quoted parameters gives R^2 about 0.48 (rms 2.6e-3). A two-parameter power law gives 0.49 (exponent -1.1), a + b/ΔT 0.51. The parameters (Lambda sqrt(beta)/e*, alpha, L) have no independent source or uncertainty; ΔT_clean is set to the narrowest width observed. The quantity (T - TBKT)^1.5 gamma is assumed temperature independent, but Sample #3's gamma is flat at 5 to 6.5 K, so its product would change from 2.4 to about 9.4 (x 2.5^1.5 = 3.95) over that range.

**Alternatives.** Any decreasing function describes these data as well.

**Strongest reading.** The model can be tuned to follow the downward trend.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10, Eq. (4), Fig. 4b
- **Would settle it:** State which parameters were fitted, with uncertainties and goodness of fit, and test on films not used in the fit.
- **Summary:** A multi-parameter curve follows the overall fall but fits no better than a simple power law.

### F-05: curve drawn with quoted parameters

**Check.** Recomputed with x = 4 alpha m* L^2 ΔT / hbar^2 = 4(0.41)(125.44)ΔT = 205.7 ΔT, which requires alpha = 0.41 kB: Eq. (4) gives 9.23, 6.04, 3.63, 2.66, 1.31 (e-3) at ΔT = 1.38, 3, 5, 6, 7.55 K. The plotted curve reads about 9.2, 5.8, 3.2, 2.1, 0.64. With alpha = 0.41 J/K as printed, the logarithm would be near 58 and the curve could not be produced. The curve is also drawn below ΔT_clean (to 0.7 K), where Eq. (3) implies negative disorder strength, and Eq. (4) turns negative above about 9 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4b
- **Would settle it:** Give the code or parameters that generated the curve, with units.
- **Summary:** The curve matches Eq. (4) at low ΔT but is lower by half at 7.5 K, and α's stated unit is wrong.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03
- Registry changes made in this phase: none
