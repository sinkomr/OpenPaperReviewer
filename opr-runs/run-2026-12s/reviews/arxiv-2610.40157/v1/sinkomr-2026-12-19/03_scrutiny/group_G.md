# Group G: LO coupling and model inputs

### G-01: Model inputs adjusted to the data

**Check.** The Methods (pp. 11-12) say ω_TO and ω_LO of MnTe and its Faust-Henry coefficient were "adjusted in this work so as to best fit the experimental data", the last "so as to fairly replicate the experimental intensity ratio ... at x=0.67 (not shown)". The values are disclosed (188.0 and 214.5 cm-1, C_FH −6.65×10^-3). The adjustment is not shown, has no uncertainty, and mTO frequencies and damping per x are taken from the backward spectra. The consequence is that agreement between the PP-RCS and the forward spectra is partly built in and is not an independent test; this is relevant to F-04, F-06 and F-07. A disclosed adjustment is ordinary practice (P-3, P-7); not showing it is the gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 11-12
- **Would settle it:** the fit that fixes C_FH, with the uncertainty on each adjusted parameter.
- **Summary:** adjustments disclosed but not shown; model-data agreement is partly fitted.

### G-02: Two-oscillator MREI-like LO coupling suffices in first approximation

**Check.** I recomputed the two undamped LO frequencies of a two-oscillator dielectric function from the paper's parent parameters (ε∞ 7.3/7.0; ω_TO 177.5/188.0; ω_LO 207.0/214.5 cm-1; S = ε∞(ω_LO² − ω_TO²)/ω_TO² = 2.63 and 2.11), with ε∞ and strengths mixed linearly in x and ω_T,p(x) read from Fig. 1 (±1 cm-1): x = 0.37 gives 180.9 and 211.6 cm-1, x = 0.67 gives 172.2 and 212.1 cm-1, against ≈ 183.5/213 and ≈ 174/213 cm-1 plotted in Fig. 1. Differences are 1 to 3 cm-1, comparable with the reading uncertainty. The observed LO modes are therefore consistent with a two-oscillator description, as the paper says; they do not distinguish it from the percolation scheme, which the paper also notes ("in first approximation").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** recomputed MREI LO frequencies agree with Fig. 1 to 1-3 cm-1.

### G-03: Higher bond-mixing τmax than Cd1-xZnxTe and Ga1-xInxAs

**Claim (verbatim).** "Remarkably, zb-Zn1-xMnxTe achieves a higher bond-mixing (τmax~0.5 at x~0.10) than zb-Cd1-xZnxTe and zb-Ga1-xInxAs (τmax~0.4 at x~0.05)" (p. 8; SI p. 25)

**Internal evidence.** Fig. S5d gives τ rising to a maximum of ≈ 0.48 near x ≈ 0.10 (±0.01 in x, ±0.01 in τ), in line with the text. τ is computed from the model with the adjusted MnTe inputs (G-01), with no uncertainty, in a range (x → 1 for the figure) where zb-MnTe is not a stable phase ("virtually expanded", p. 8); the comparison values (0.4 at x ≈ 0.05) are taken from Ref. 29 (Fig. 7d therein). Whether 0.48 versus 0.4 is a difference depends on the sensitivity of τ to the adjusted inputs, which is not given. Ref. 29 was not opened beyond its abstract (C-004), which says the E_L coupling "achieves maximum in the Zn-dilute limit", and its record carries an erratum (doi:10.1063/5.0150353) whose content was read in Phase 7 via OpenAlex: it completes an affiliation and corrects the x value at the bottom of Fig. 2(a) of that article (x = 1 to x = 0); it does not concern Fig. 7d or the τ values.

**Literature.** C-004.

**Alternatives.** Not applicable (a model output).

**Standard practice.** A model output compared across systems needs an input uncertainty (P-3, P-4).

**Strongest reading.** The model gives τmax ≈ 0.48 near x ≈ 0.1 for Zn1-xMnxTe; that this exceeds the value for the other two alloys by more than the model's uncertainty is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S5d, p. 30; C-004
- **Would settle it:** τmax with an uncertainty from varying the adjusted inputs, and the values in Ref. 29 (the erratum concerns only an affiliation and a Fig. 2(a) label).
- **Summary:** τmax ≈ 0.48 at x ≈ 0.10 matches Fig. S5d; "higher" has no uncertainty and Ref. 29 was not opened beyond its abstract.

## Group G summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01
- Registry changes made in this phase: none
