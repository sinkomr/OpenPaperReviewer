# Group B: Conventional FMR characterization

Kittel fields are computed from the paper's relation f = γ √(H(H + 4πMeff)) with its values γ = 2.8 GHz/kOe and 4πMeff = 6.9 kG, solved for the field: H = [−4πMeff + √((4πMeff)² + 4(f/γ)²)] ÷ 2.

### B-01: A single resonance

**Check.** Fig. 2(a) shows one dominant absorption dip with its minimum at 217 ± 5 Oe at 3.52 GHz. Two weak features are visible on the high-field side, a kink near 230 to 240 Oe and a small step near 375 Oe, each well under a fifth of the depth of the main line. One main resonance is what the figure shows; "negligible" is a fair description of the rest at this signal-to-noise ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2(a) shows one dominant dip at 217 ± 5 Oe with only weak side features.

### B-02: Narrow linewidth as evidence of film quality

**Claim (verbatim).** "The relatively narrow linewidth further confirms the good structural and magnetic quality of the sputtered Co film" (pp. 4-5; Fig. 2(a))

**Internal evidence.** No linewidth value is given anywhere in the paper. The caption of Fig. 2(a) says "The solid curve corresponds to a Lorentzian fit used to determine the resonance field and linewidth", but the panel shows only data symbols and no curve. Read from the panel, the full width at half depth is 120 ± 15 Oe at 3.52 GHz, with wings from about 30 Oe to about 390 Oe. With the slope of the paper's Kittel relation at 220 Oe, df/dH = γ²(2H + 4πMeff) ÷ (2f) = 7.84 × 7.34 ÷ 7.04 = 8.2 MHz/Oe, that width corresponds to about 1 GHz in frequency, more than a quarter of the resonance frequency. No structural data are shown.

**Literature.** None cited. For scale only: the paper's reference [12] reports waveguide-FMR linewidths of 185.3 and 290.6 Oe for a Ni film at 2.24 and 3.56 GHz [C-003]; that is a different material and does not make 120 Oe narrow or broad for Co.

**Alternatives.** Not applicable.

**Standard practice.** A linewidth with its uncertainty and fit, and a reference value to compare with (P-3, P-17, P-28). The paper itself says a damping analysis is outside its scope (p. 5).

**Strongest reading.** The film has a single FMR line about 120 Oe wide at 3.52 GHz. "Relatively narrow" has no stated comparison, so it cannot be tested as written; giving the linewidth and what it is narrow relative to would make it testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a) and its caption; pp. 4-5, no linewidth value
- **Would settle it:** The fitted linewidth with its uncertainty, the fit drawn on the data, and a comparison with a film of known quality.
- **Summary:** No linewidth is stated and no fit is drawn; the line read from Fig. 2(a) is about 120 Oe wide, and "relatively narrow" has no comparison.

### B-03: The Kittel equation describes the data

**Claim (verbatim).** "The experimental data are accurately described by the Kittel equation" (p. 5; Fig. 2(b))

**Internal evidence.** Fig. 2(b) has five points, read as (220, 3.50), (452, 4.99), (634, 5.99), (818, 6.99) and (1042, 7.99) in (Oe, GHz), each ± 6 Oe. The paper's relation gives resonance fields of 219.5, 434.7, 611.3, 810.6 and 1029.5 Oe at 3.5, 5, 6, 7 and 8 GHz. The points lie 0.5, 17, 23, 7 and 12 Oe above those; put the other way, the relation gives 3.50, 5.10, 6.12, 7.04 and 8.05 GHz at the measured fields, within 2.5% of the measured frequencies. Two of the five points deviate by about three times the reading uncertainty, which is small against the 120 Oe linewidth. The vertical axis is mislabelled "FMR Signal (a. u.)" (it carries frequency in GHz); no error bars are drawn.

**Literature.** The in-plane Kittel relation is the standard description; the paper's reference [12] uses it the same way for its Ni film [C-003]. The paper cites [16] for the equation; the abstract of [16] describes three-magnon splitting in yttrium iron garnet films, not this relation [C-009]. That is a matter of citation form.

**Alternatives.** None needed: this is a fit, and it fits.

**Standard practice.** Error bars on the points and the fit residuals would normally be shown (P-28); their absence does not change the reading. The data start at 3.5 GHz and 220 Oe: the relation is not tested below that, which matters for its later use at 2.24 and 2.88 GHz (D-04).

**Strongest reading.** The claim as written: between 3.5 and 8 GHz the five points follow the Kittel relation to within 2.5% in frequency.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); p. 5
- **Summary:** The five points in Fig. 2(b) follow the stated Kittel relation to within 2.5% in frequency between 3.5 and 8 GHz.

### B-04: γ fixed and 4πMeff = 6900 G

**Claim (verbatim).** "the gyromagnetic ratio was fixed at γ = 2.8 GHz/kOe, yielding an effective magnetization of 4πM eff = 6900 G [27-30]." (p. 5)

**Internal evidence.** Each point of Fig. 2(b) gives its own value through 4πMeff = (f/γ)² ÷ H − H: 6.88, 6.60, 6.61, 6.82 and 6.79 kG, mean 6.74 kG with a spread of ± 0.13 kG. The stated 6900 G is at the upper end of that range and agrees with it to about 3%. The paper gives no uncertainty and does not say how the value was fitted. γ was fixed, not fitted, as the paper states; 2.8 GHz/kOe is the free-electron value, and with one free parameter the fitted 4πMeff absorbs any difference in γ.

**Literature.** The value comes from the paper's own fit, so [27-30] cannot be its source. By their titles in the paper's reference list, [27] concerns platinum–cobalt permanent magnets, [29] a magnetic interfacial effect and [30] spin Hall effects in metals; the abstract of [28] describes spin Hall angles measured in permalloy/normal-metal bilayers [C-008]. None is a source for the magnetization of this film. This is a matter of citation form.

**Alternatives.** A different fixed γ would give a different 4πMeff from the same points.

**Standard practice.** A fitted parameter is given with its uncertainty, and γ is fitted or its choice justified (P-3, P-28). The later comparison with the SAW data uses the fitted curve only near 220 Oe, where a data point sits, so the conclusion drawn there does not depend on the precision.

**Strongest reading.** With γ fixed at 2.8 GHz/kOe, the five points give 4πMeff = 6.7 ± 0.2 kG, which includes 6900 G.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); p. 5; C-008
- **Would settle it:** The fit with γ free, with uncertainties on both parameters.
- **Summary:** The points give 6.7 ± 0.2 kG with γ fixed, consistent with 6900 G, but no uncertainty is stated and [27-30] are not sources for the value.

### B-05: The resonance is the uniform mode

**Check.** A single line whose frequency follows the in-plane Kittel relation over 3.5 to 8 GHz (B-03) is the standard identification of the uniform precession mode in a thin film, and the paper's reference [12] takes its Kittel curve from waveguide FMR on its Ni film in the same way [C-003]. Nothing in Fig. 2 suggests another assignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A single line following the Kittel relation over 3.5 to 8 GHz is the standard signature of the uniform mode.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
