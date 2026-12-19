# Group D: Effective model compared with experiment

### D-01: Quadratic near P–Q, linear far from it

**Claim (verbatim).** "On a first (qualitative) glance at the transitions in region II in Fig. 4(c), we observe quadratic behavior for small and linear behavior for large u, consistent with the limits of small and large βj in Eq. (6), respectively." (p. 7)

**Internal evidence.** In Fig. 4(c) the transitions bounding the eyes are rounded at u = 0 and straight at |u| ≳ 0.5 × 10¹¹ cm⁻². The statement is qualitative, as the paper says.

**Literature.** Not applicable.

**Alternatives.** Any smooth avoided crossing (for example a constant tunnelling coupling between the two surfaces) has the same quadratic-to-linear shape, so the shape does not single out a field-induced splitting. Electrostatic coupling between independent surfaces [C-004] distorts the slopes of transition lines but does not by itself open a quantized region at the crossing.

**Standard practice.** P-28: qualitative consistency is what is claimed.

**Strongest reading.** As written: the shape is consistent with an avoided crossing of the form of Eq. (6).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); C-004

### D-02: A single s = 0.47 fits all transitions

**Claim (verbatim).** "For the experimental data, we find that the single value s = 0.47 fits well for all transitions." (p. 8)

**Internal evidence.** The fitted curves in Fig. 4(c) overlay the bright transition lines in region II by eye. How transition positions were extracted from the gradient map, how many points were used, and how s was determined (slopes "far from P–Q") are not described; no uncertainty is given for s and no residuals or goodness of fit are shown (P-16, P-18). In the independent-surface limit the slope would be set by the electrostatics (how ntg − nbg maps onto the surface densities), so s ≠ 1 is expected and not itself diagnostic.

**Literature.** Not applicable.

**Alternatives.** None needed for a fitted value.

**Standard practice.** T-MODEL-FITTING 4 and 7: residuals and a parameter uncertainty are standard.

**Strongest reading.** A single s near 0.47 gives curves that visually follow the transitions in Fig. 4(c); its uncertainty and the quality of fit are not reported.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 4(c)
- **Would settle it:** the extracted transition positions with residuals of the Eq. (9) fit and an uncertainty on s.

### D-03: nj and α̃j agree with eB/h predictions

**Claim (verbatim).** "For the highlighted set of transitions, we find nj = (2.15 ± 0.05) × 10¹¹ cm⁻² and α̃j = (0.10 ± 0.02) × 10¹¹ cm⁻². (The theoretical predictions are 12 eB/h = 2.18 × 10¹¹ cm⁻² and ½ eB/h = 0.091 × 10¹¹ cm⁻², respectively." (p. 8)

**Internal evidence.** The density axis was calibrated (SI C) by assigning n = (j + ½)eB/h to every σxy = j + ½ transition along P–Q and fitting a straight line (Fig. S6). The two transitions bracketing ν = 12 were thus placed at 11.5 and 12.5 eB/h by construction, which gives a centre of 12 eB/h and a half-separation of ½ eB/h; the reported values differ from these only by the calibration residuals. The agreement therefore checks the linearity of the calibration, not the model. It does carry one real piece of information: the even plateau on P–Q is as wide in density as the odd ones, so the splitting is complete.

**Literature.** Not applicable.

**Alternatives.** Any mechanism that fully resolves all integers along P–Q gives the same numbers.

**Standard practice.** P-19: the calibration is described; its circularity for this comparison is not noted.

**Strongest reading.** The transitions along P–Q are evenly spaced in calibrated density; the comparison with "theoretical predictions" is not an independent test.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI C; Fig. S6; p. 8
- **Would settle it:** a density calibration independent of the P–Q transitions (e.g. low-field Hall slope or B-dependence of the transitions) before comparing.

### D-04: α ≈ 1.0 meV under a constant-DOS assumption

**Check.** 0.10/0.104 = 0.96 meV, as stated, with ±0.2 from ±0.02. The paper itself says this "cannot be directly compared" with the k·p 0.38 meV because the density of states in the quantum Hall regime is far from constant; the statement is a conditional estimate and is correctly hedged.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: u× = (0.23 ± 0.03) × 10¹¹ cm⁻²

**Claim (verbatim).** "Averaging over all fitted transitions, we find u× = (0.23 ± 0.03) × 10¹¹ cm⁻²." (p. 8)

**Internal evidence.** u× = α̃/s; for the highlighted pair 0.10/0.47 = 0.21, consistent with the average 0.23. Because α̃ is fixed near ½ eB/h by the calibration (D-03) and s is one value for all transitions, u× is in effect ½ eB/h divided by s, so it is determined by the asymptotic slope s. With α̃ uncertain by 20 % and s given without uncertainty, the quoted ±0.03 (13 %) cannot include the uncertainty of s (P-18). The value itself follows from the stated parameters.

**Literature.** Not applicable.

**Alternatives.** As a parameter of the fitted hyperbola, u× is well defined whatever the microscopic origin of the avoided crossing.

**Standard practice.** C-UNCERTAINTY 2: propagate s.

**Strongest reading.** The avoided crossings have a half-width in u of about 0.2 × 10¹¹ cm⁻² at 0.75 T; the uncertainty is understated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 4(c)

### D-06: Gate-voltage equivalents

**Check.** With Atg = (nQ − nP)/2/(VtgQ − VtgP) = 0.93/0.173 = 5.38 × 10¹¹ cm⁻²/V and Abg = 0.93/6.6 = 0.141 × 10¹¹ cm⁻²/V, u× = 0.23 gives ΔVtg = 43 mV and ΔVbg = 1.63 V, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: Isoparity extracted from the experiment

**Claim (verbatim).** "Near the equal-density line, we have isoparity eigenstates with ⟨P̃z⟩ = ±1. In the limit of large density imbalance, we obtain ⟨P̃z⟩ → 0, where the natural eigenstates have pure top or bottom surface-state character." (p. 8)

**Internal evidence.** The colour code of Fig. 4(c) is computed from the fitted α̃ and s through ⟨P̃z⟩ = ±1/√(1 + β̃²/α̃²), an identity of the two-level model checked against k·p in Fig. 4(b). It is not a measurement of isoparity: once Eq. (9) is assumed, ⟨P̃z⟩ = ±1 at u = 0 and → 0 at large |u| follows for any α̃ and s. The experimental input is the hyperbolic shape of the transitions (D-01), which a B-independent tunnelling coupling would also give. The text says "we have isoparity eigenstates", which states a model inference as an observation.

**Literature.** Not applicable.

**Alternatives.** Any avoided crossing between top- and bottom-localised levels gives symmetric and antisymmetric combinations at the crossing; the label "isoparity" is then correct by symmetry, but the measurement does not distinguish the mechanism of the coupling.

**Standard practice.** P-8: a model-derived quantity should be presented as such.

**Strongest reading.** Within the two-level model fitted to the transition positions, the inferred ⟨P̃z⟩ goes from ±1 at P–Q to 0 at large imbalance.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (8); Fig. 4(b,c); p. 8
- **Would settle it:** a measurement sensitive to the layer character of the states (e.g. separately contacted or capacitance-resolved surfaces), or a test of a prediction specific to the model such as the B dependence of α̃ and u×.

### D-08: The model fits the conductance map accurately

**Claim (verbatim).** "The perturbative model fits accurately to the experimental conductance map, establishing the following physical picture" (p. 2; also p. 8: "can be accurately predicted with our simple perturbative model")

**Internal evidence.** Fig. 4(c) overlays Eq. (9) curves on the region-II transitions and they follow them by eye (D-01, D-02). Against "accurately":
- No residuals, goodness of fit or description of how transitions were located (D-02).
- Of the three parameters, nj and α̃j are fixed by the density calibration (D-03); only s is fitted to the shape.
- Nothing is predicted from k·p and compared: s from k·p (0.35, energy per potential) and from experiment (0.47, density per density) are in different units; the experimental energy scale (1.0 ± 0.2 meV) differs from k·p (0.38 meV) by a factor of about 2.6, which the paper attributes to the density of states (D-04); no mapping from ΔV to u is given (P-30).
- The k·p gaps predict stronger odd than even plateaus, while the data show the reverse (B-09).
- The model predicts α ∝ B (Zeeman-like, p. 2), but the 1 T and 2 T maps (Fig. S4) are not analysed, and at 2 T the eye pattern along P–Q is not evident (B-06) (P-32).
- "Conductance map" overstates scope: the fit is to transition positions in region II only.
"Predicted" (p. 8) is stronger still, since the curves are fitted.

**Literature.** No outside comparison.

**Alternatives.** A constant inter-surface tunnelling coupling, independent of B, gives the same functional form (Eq. 9) at a single field; only the field dependence separates it from a field-induced splitting.

**Standard practice.** T-MODEL-FITTING 4, 5 (P-16, P-28): residuals and comparison with an alternative model.

**Strongest reading.** At 0.75 T, hyperbolae of the form of Eq. (9) with one common slope parameter describe the positions of the region-II transitions near P–Q; quantitative agreement with the k·p model is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); p. 8; Fig. 4(a); Fig. 2(b); Fig. S4
- **Would settle it:** the B dependence of α̃ (or of the eye width) and u× from the 0.75, 1 and 2 T data, compared with the k·p prediction for the same pairs.

### D-09: Crossover at ∼ 1 meV, or ∼ 0.2 × 10¹¹ cm⁻²

**Claim (verbatim).** "The crossover between the regimes is gradual and lies at an energy scale of ∼ 1 meV, or equivalently, at a density imbalance of ∼ 0.2×10¹¹ cm⁻²." (p. 8)

**Internal evidence.** The density figure follows from D-05. The energy figure has two possible sources in the paper: the k·p crossover ΔV = 1.1 meV (a potential difference, C-08) and the experimental α = 1.0 meV obtained with a constant DOS that the paper says "cannot be directly compared" (D-04). "Equivalently" equates a calculated potential difference with a density imbalance through no stated conversion. The energy scale is therefore not established from the experiment.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** C-CONSISTENCY 2.

**Strongest reading.** The crossover is at a density imbalance of about 0.2 × 10¹¹ cm⁻² at 0.75 T (experiment) and at ΔV ≈ 1.1 meV in the k·p model; the two are not shown to be equivalent.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; Sec. II.C
- **Would settle it:** a self-consistent electrostatic calculation mapping u to ΔV for this device.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07, D-08
- Registry changes made in this phase: none
