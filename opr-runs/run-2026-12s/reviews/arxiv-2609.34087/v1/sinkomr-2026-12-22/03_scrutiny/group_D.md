# Phase 3: Group D: Quantitative field and calibration

### D-01: Bias-dependent field reconstructed quantitatively

**Claim (verbatim).** "we combine operando scanning transmission electron microscope electron-beam-induced current (STEM-EBIC) with four-dimensional-STEM (4D-STEM) to quantitatively reconstruct the bias-dependent electric field spatial distribution" (Abstract; Fig. 6a)

**Internal evidence.** Strength: a free linear fit to the Fig. 6b points from -2 to 0 V gives slope -0.94 ± 0.03 and intercept 0.73 V, close to the expected -1. This checks the combined angle and thickness scale to roughly 10%. Peak values are consistent with Eq. 9 for t_eff ≈ 175 nm. Gaps: no error bars on E; the step used for 4D-STEM is not stated (teff = 170 nm for the 200 nm step, with ±20 nm on t alone, about ±12%); a bias-dependent residual remains in LSMO (B-02); tilt broadening is not included (E-02).

**Literature.** The approach of correlating 4D-STEM and EBIC follows ref. 35 [C-008] (abstract only).

**Alternatives.** The slope test cannot detect errors in spatial shape, and an integral that includes stray terms can still track bias.

**Standard practice.** Uncertainty propagation (P-4) and a stated thickness are expected.

**Strongest reading.** The bias dependence and integrated potential drop are measured to roughly 10-15%; the local profile is a projected, broadened field with unquantified uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5d, 6a-b; Sec. 4.5
- **Would settle it:** State the step used and give E(x) with a propagated uncertainty band and repeat scans.
- **Summary:** The integrated potential tracks bias well, but the field profiles carry no uncertainty and include unexplained terms.

### D-02: Nanometre-scale resolution

**Claim (verbatim).** "we reconstruct, for the first time, the bias dependent electric field distribution across an operating oxide Schottky junction device with nanometer scale resolution." (Sec. 1, p.4; title; p.13)

**Internal evidence.** The paper gives a probe of about 10 nm (p.8). Points in Fig. 6 are about 6 nm apart. The specimen is tilted 6-8° (p.16); if this inclines the interface, projection spreads it over t·tanθ ≈ 170 nm × 0.12 ≈ 21 nm. Structure finer than this comes from the forward model, not the measurement.

**Literature.** Refs. 25 and 27 describe precession and off-axis conditions for such measurements [C-011], [C-012].

**Alternatives.** Deconvolution with a parametric model can give sharp features that the data do not require.

**Standard practice.** A resolution claim normally comes with a measured edge response, for example on the interface MIP step or vacuum edge.

**Strongest reading.** The data resolve field structure on a scale of roughly 10-25 nm; the sampling is finer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.8 (10 nm probe); Sec. 4.5 (tilt); Fig. 6
- **Would settle it:** Measure the edge response across the interface at the tilt used, or repeat with the interface edge-on.
- **Summary:** The stated probe is about 10 nm and the tilt may add about 20 nm of projected spread.

### D-03: Built-in potential agrees with barrier

**Claim (verbatim).** "The built-in potential Vbi at zero bias is estimated to be ~0.65 ± 0.04 V, which is in good agreement with ≈ 0.67 eV from the J-V analysis." (Sec. 2.4c, p.12; Fig. 6b)

**Internal evidence.** Recomputed: with slope fixed at -1 the Fig. 6b points (-2 to 0 V) give 0.67 ± 0.06 V (standard deviation); a free fit gives 0.73 V. The ±10% thickness uncertainty alone moves Vbi by about ±0.07 V or more and is not in ±0.04 V.

**Literature.** A barrier from I-V with n = 2.7 is an uncertain comparator [C-010].

**Alternatives.** Agreement could be fortuitous given the uncertainties of both numbers.

**Standard practice.** A combined uncertainty (P-4).

**Strongest reading.** Vbi ≈ 0.7 ± 0.1 V, compatible with φB ≈ 0.67 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; Sec. 4.5 thickness errors
- **Would settle it:** Full uncertainty budget and an independent Vbi (C-V) on a comparable junction.
- **Summary:** The value is reproducible from Fig. 6b, but its uncertainty omits thickness errors.

### D-04: Inactive thickness from EBIC extrapolation

**Claim (verbatim).** "Extrapolation of this relationship to zero EBIC signal gives a tinactive approximately 30 ± 5 nm." (Sec. 2.4b, p.11; Fig. 5d)

**Internal evidence.** Refitting the Fig. 5d points gives an intercept of 31 ± 10 nm (1σ, residuals only). The peak values plotted in Fig. 5c are 0.1-0.2 nA lower than the Fig. 5d points and give 47 ± 10 nm. Extrapolating from 200-371 nm to zero magnifies any offset.

**Literature.** A thickness-series study of Nb:STO found the same 30 nm total intercept (15 nm per face) [C-006], which supports the value.

**Alternatives.** Thickness-dependent collection (surface recombination, the width change in Fig. 5c) makes the maximum not strictly proportional to active thickness. An EBIC dead layer need not equal the layer inactive for fields.

**Standard practice.** The uncertainty should include the fit and the choice of amplitude measure.

**Strongest reading.** An inactive thickness of roughly 30-50 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-d; C-006
- **Would settle it:** Explain the Fig. 5c/5d offset and quote the fit covariance.
- **Summary:** 30 nm matches an independent Nb:STO study, but ±5 nm understates the extrapolation uncertainty.

### D-05: EBIC supplies thickness and width constraints

**Claim (verbatim).** "STEM-EBIC provides complementary information addressing several key limitations in quantitative 4D-STEM field mapping for heterojunctions." (Abstract; Conclusion)

**Internal evidence.** Fig. 5d gives an inactive thickness and Fig. 4f a depletion width with stated large uncertainty. The third use, a zero-field condition, is judged separately (B-03).

**Literature.** Thickness-series EBIC for dead layers is used elsewhere [C-006].

**Alternatives.** None that would remove the information itself.

**Standard practice.** Both constraints carry sizeable uncertainty (D-04, C-04).

**Strongest reading.** EBIC adds constraints that help; 'addressing' does not mean removing the uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4f, 5d; C-006
- **Summary:** EBIC gives an inactive-thickness estimate and a depletion width that 4D-STEM alone does not.

### D-06: Series resistance negligible in reverse bias

**Check.** Reverse current at -2 V is of order 10 nA (Fig. 2c), so even 3.4 MΩ drops about 0.03-0.05 V, under 3% of the bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 2c
- **Summary:** Reverse current of order 10 nA drops only tens of millivolts across a few megohms.

### D-07: Junction voltage under forward bias

**Check.** Fig. 6b plots a potential drop of 0.10 ± 0.03 V at +0.8 V. The wording is also ambiguous (remaining junction potential, or forward voltage on the junction).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** Correct the number or say what 0.03 V refers to.
- **Summary:** The +0.8 V point of Fig. 6b is at about 0.10 V, not 0.03 V.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
