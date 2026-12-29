# Scrutiny, group D: Interfaces

### D-01: Gradient regularization accounts for interface width

**Claim (verbatim).** "while gradient regularization accounts for the finite width of their interfaces through an equilibrium reference profile." (Abstract; Eqs. (5)-(7))

**Internal evidence.** p.3: the coefficient is estimated 'from the measured stretch profiles from DIC'. A positive coefficient then guarantees a finite width of the fitted size. p.3 says this openly, but the summary goes further: regularization 'determines the finite width and energetic cost of their interfaces' (p.5-6). No comparison of fitted and measured profiles is in the main text. D̂ changes about threefold between 35 °C and higher temperatures (Fig. 4b inset).

**Literature.** Strain-gradient 1D necking models for slender bodies are the cited basis [C-009, unverified]; a near-critical version is in [C-006].

**Alternatives.** Specimen thickness and width set neck-front widths by 3D geometry, and DIC filtering sets a floor; neither is separated from a material gradient energy.

**Standard practice.** P-16 departs: no independent test.

**Strongest reading.** A gradient term can represent the observed finite width with a fitted, temperature-dependent coefficient.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 4(a), Fig. 4(b) inset
- **Would settle it:** Predict widths for another specimen thickness or width from coefficients fitted on one.
- **Summary:** The gradient coefficient is fitted to the measured profiles, so the widths are described and not predicted.

### D-02: Comparable loading and unloading coefficients

**Check.** The inset shows loading and unloading values overlapping. Fit procedure and error bar definition are in the SM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b) inset
- **Summary:** The two sets agree within their error bars at most temperatures.

### D-03: Inverse-square-root width scaling

**Claim (verbatim).** "Fig. 4(a) shows that both loading and unloading widths broadly follow the inverse-square-root scaling." (p.4, Fig. 4(a))

**Internal evidence.** Digitizing by eye the five temperatures, a log-log least-squares fit gives Ŵ ∝ (ΔΦmax/μ)^(-0.30 ± 0.07), not -0.5 (standard error from five means; reading error adds to it). The range is a factor 2.7; the predicted ratio is 1.65, the observed about 1.4. Five temperatures are plotted against six in the D̂ inset; which is left out is not stated, and at 35 °C D̂ is about three times larger, contrary to the constant-D̂ assumption the text names.

**Literature.** Not needed.

The text writes 'broadly' and states the constant-D̂ assumption (p.4). The plotted error bars are about as large as the departure from a -1/2 line, and the quoted standard error ignores them, so -1/2 is not excluded; it is not established either.

**Alternatives.** D̂ and Ŵ come from the same profiles, so agreement is partly built in; a weakly temperature-dependent width would look similar.

**Standard practice.** P-16 departs.

**Strongest reading.** Widths decrease as the normalized barrier rises.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. 4(b) inset, Eq. (7)
- **Would settle it:** Tabulated widths, D̂, C_W and barriers at every temperature, with a fit exponent.
- **Summary:** Widths fall with barrier height, but the data do not establish the -1/2 exponent over this short range with unexplained temperature selection.

### D-04: Interfacial cost appreciable on the scale of hysteresis

**Claim (verbatim).** "Their comparable magnitudes show that interfacial costs are appreciable on the scale of the mechanical cycle." (p.4, Fig. 4(b))

**Internal evidence.** Eq. (9) divides the interfacial energy of two fronts by μLg; hysteresis work per volume has no such factor. The ratio Ê_int/Ê_hys therefore scales as 1/Lg if propagation stresses are length independent, and Lg is not varied or stated in the main text. The paper does say interface translation need not dissipate proportionally.

**Literature.** Length dependence of 1D phase separation is analysed in [C-006].

**Alternatives.** Shared temperature dependence of μ, contrast and stress gap can correlate the two axes.

**Standard practice.** P-16.

**Strongest reading.** For these specimens the two energies have the same order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (9), Fig. 4(b)
- **Would settle it:** The same comparison for two gauge lengths.
- **Summary:** The comparison holds only for this specimen length, since the interface term scales as one over length.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
