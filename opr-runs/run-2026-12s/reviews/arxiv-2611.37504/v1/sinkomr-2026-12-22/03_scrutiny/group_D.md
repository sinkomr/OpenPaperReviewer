# Group D: Kinetic model and fits

### D-01: Kinetic model describes the data

**Claim (verbatim).** "A physicochemical kinetic model describes the observed power dependence in terms of photocarrier generation, recombination, trapping, interfacial electron transfer, and competing oxidative pathways." (arXiv abstract, sentence 8)

**Internal evidence.** The fitted curve follows the overall trend of Fig. S1a, with large departures at 6 and 14 mW. The equations are blank, but the S3 axis and text are consistent with η = η0 + ηmax·s/(β+s), s = sqrt(1+αP)−1; this form reproduces the plotted curves and S3 fits. With αP ≤ 6e-4 it reduces to a three-parameter hyperbola, so none of the named processes is separately tested.

**Literature.** The square-root-in-irradiance form is an existing result of disrupted-Langmuir photocatalysis kinetics [C-003].

**Alternatives.** Any saturating light-driven process, including direct heme photoreduction with back reaction [C-006], gives the same curve.

**Standard practice.** Measurements that vary what the model names: substrate, oxygen, hole scavenger, time (P-7).

**Strongest reading.** A saturating curve with three parameters follows the trend of one power series; a model in these terms can be written for it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Note 1; paper: Figs. S1-S3; C-003
- **Would settle it:** A measurement whose outcome depends on the semiconductor, e.g. the same series on an inert porous silica cavity.
- **Summary:** The curve follows the trend, but the data do not test the mechanistic terms.

### D-02: Physically meaningful parameters

**Claim (verbatim).** "the fitting procedure yielded physically meaningful parameter values, supporting the applicability of the model under less favorable experimental conditions" (SI pp. 6–7)

**Internal evidence.** The data fix only 2β/α (6.7 mW free η0; 8.6 mW with η0 = 0); α and β separately, quoted to seven digits with no uncertainty, are not determined when αP ≤ 6e-4. The free fit implies η0 ≈ −1.3 (refit: −1.3 ± 6), which is compatible with zero and comes from the 14 mW point (+0.1 ± 1.6 without it). The paper also fits with η0 = 0 "to ensure physical consistency" (p. 7); that removes the sign problem, not the degeneracy. Dropping the 14 mW point changes 2β/α to about 11 mW.

**Literature.** No outside source bears on this claim.

**Alternatives.** None; this follows from the functional form.

**Standard practice.** Identifiability analysis and uncertainties (P-18).

**Strongest reading.** A half-saturation power of order 10 mW, very uncertain, is all that is determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; paper: Fig. S3a
- **Would settle it:** Reparametrised fit reporting η0, ηmax and P1/2 with uncertainties.
- **Summary:** α and β cannot be determined separately from these data, and no uncertainties are given.

### D-03: Model difference below 1e-4

**Claim (verbatim).** "The difference between the predictions of the two models remains below 10⁻⁴" (SI p. 7)

**Internal evidence.** Fig. S1b runs from about −3.5e-4 to +3.3e-4, more than three times the stated bound.

**Literature.** No outside source bears on this claim.

**Alternatives.** None.

**Standard practice.** Text should match the figure.

**Strongest reading.** The difference stays below about 4e-4, still negligible against the data scatter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1b
- **Would settle it:** Corrected bound.
- **Summary:** The paper's own figure exceeds the bound by a factor above 3.

### D-04: Difference below 1e-5

**Claim (verbatim).** "Under this constraint, the discrepancy between their predictions is even smaller than that shown in Figure S1, remaining below 10⁻⁵." (SI p. 8)

**Internal evidence.** Fig. S2b reaches −1.0e-4 at 24 mW and +4.8e-5 near 3 mW, ten times the stated bound. It is smaller than in Fig. S1b, as the first half of the sentence says.

**Literature.** No outside source bears on this claim.

**Alternatives.** None.

**Standard practice.** Text should match the figure.

**Strongest reading.** The difference is below about 1e-4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2b
- **Would settle it:** Corrected bound.
- **Summary:** The paper's own figure exceeds the bound tenfold.

### D-05: Forms indistinguishable

**Claim (verbatim).** "within the experimentally accessible power range, the two functional forms are essentially indistinguishable" (SI p. 8)

**Internal evidence.** With αP ≤ 6e-4, sqrt(1+αP)−1 ≈ αP/2 to better than 0.02 %, so the model is a Michaelis–Menten hyperbola with half-saturation 2β/α.

**Literature.** [1] gives the background form [C-001].

**Alternatives.** None.

**Standard practice.** Analytical.

**Strongest reading.** The two forms coincide to within the data precision many times over.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S1b, S2b
- **Summary:** Follows analytically from the fitted values.

### D-06: Linearised data as support

**Claim (verbatim).** "The linear behavior of the transformed experimental data provides additional support for the proposed model." (SI p. 9)

**Internal evidence.** The abscissa uses α from the nonlinear fit to the same points, so this is a re-plot, not new evidence. Since sqrt(1+αP)−1 ≈ αP/2, it is the double-reciprocal plot of an ordinary hyperbola and cannot separate the two. The linear fits give β = 5.0e-5 and 1.7e-4 (slope/intercept) against 8.7e-5 and 8.5e-5 from the nonlinear fits; the intercepts are poorly determined (0.030 ± 0.028 in S3b), so this gap is not itself significant. The high R² is carried by the few low-power points. The text's "internal consistency" is met, but that does not test the model.

**Literature.** No outside source bears on this claim.

**Alternatives.** A plain saturation law gives the same linearity.

**Standard practice.** A test that could fail for a rival model (P-18).

**Strongest reading.** The transformed data are roughly linear, as any hyperbolic trend would be.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Would settle it:** Residual comparison against a rival model with a different shape over a range where they differ.
- **Summary:** Re-plotting the same data with a fitted constant is not independent support.

### D-07: Distinct physical origin

**Claim (verbatim).** "its parameters acquire physical meanings associated with photocarrier generation, recombination, trapping, and electron transfer in the pSi–Cytc system" (SI p. 5)

**Internal evidence.** No parameter is related numerically to any rate constant, and only the ratio 2β/α is determined by the data (D-02).

**Literature.** The same square-root form arises from reaction schemes in photocatalysis [C-003]; a form alone does not fix its origin.

**Alternatives.** A two-state photochemical steady state of the heme gives the same hyperbola with different meanings.

**Standard practice.** Independent measurement of at least one rate or a dependence that separates them.

**Strongest reading.** The parameters have assigned meanings within the model; no measurement supports the assignment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; paper: p. 8; C-003
- **Would settle it:** Vary hole scavenger, oxygen or surface termination and show the predicted change in α or β.
- **Summary:** Meanings are assigned by the model, not established by the data.

### D-08: Square-root approach to saturation

**Claim (verbatim).** "the approach to saturation follows a P –1/2 dependence rather than P–1 dependence that would result from extrapolating the intermediate-regime approximation" (SI p. 6)

**Internal evidence.** For the reconstructed form the asymptote is indeed P^−1/2, but only for αP ≫ 1, that is P ≫ 40–50 W at the fitted α, over 1000 times the largest power used. In the measured range the approach is P^−1.

**Literature.** No outside source bears on this claim.

**Alternatives.** None.

**Standard practice.** State the range of validity.

**Strongest reading.** A mathematical property of the form at unreachable powers; it has no observable content here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; paper: p. 8
- **Would settle it:** State αP ≫ 1 and the corresponding power.
- **Summary:** Correct mathematically, irrelevant to the sampled range.

### D-09: Linearisation figure

**Claim (verbatim).** "Figure S3 shows the experimental data transformed according to Eqs. (27) and (28), using the fitting parameters obtained from Eqs. (29) and (31)." (SI p. 9)

**Internal evidence.** The abscissa is labelled ((1+αP)−1)^−1/2 = (αP)^−1/2, which at 0.6 mW is about 250; the points lie at 128 000, which equals 1/(sqrt(1+αP)−1). The intended quantity is plotted; the label is wrong. Refits reproduce the printed slopes and intercepts to within a few per cent.

**Literature.** No outside source bears on this claim.

**Alternatives.** None.

**Standard practice.** Labels should match the quantity.

**Strongest reading.** The data are transformed as intended, under a wrong axis label.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Would settle it:** Corrected axis label.
- **Summary:** Axis label does not match the plotted numbers.

### D-10: Derivation from photophysics

**Claim (verbatim).** "we derive the experimentally observed saturation behavior from the underlying photophysical and photochemical processes in the porous silicon (pSi)–Cytc system" (SI p. 2)

**Internal evidence.** Every displayed equation and most symbols are blank in the posted PDF, so the steps, assumptions and definitions of α and β cannot be checked.

**Literature.** The end form matches known kinetics [C-003].

**Alternatives.** Not applicable.

**Standard practice.** A legible derivation (P-2).

**Strongest reading.** The text outlines a steady-state carrier scheme.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 2-6
- **Would settle it:** A corrected PDF with the equations.
- **Summary:** The derivation is not readable.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
