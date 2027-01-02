# Group C: Gap structure

### C-03: what Fig. 1f shows

**Claim (verbatim).** "Fig. 1(f) represents the temperature-dependent electronic specific heat (Cel ) at zero field." (p. 3)

**Internal evidence.** Fig. 1f and Fig. S3 should show the same measurement (β T³ is below 0.07 mJ/mol K under 0.9 K). They differ near the transition: at 0.93-0.95 K, 13.3 (Fig. 1f) against 11.2 (Fig. S3); at 0.97-1.01 K, 6.9-7.2 against 8.6. Fig. S3 has a rounded peak at 0.89 K; Fig. 1f rises to 0.93 K and drops in one step. Fig. 1f symbols are spaced uniformly by 0.040 K and show no visible scatter: above TC they fall on a line with 0.02 mJ/mol K rms (0.09 for Fig. S3). The paper does not say what the symbols are (P-13, P-14). Values from the PDF's vector drawing.

**Literature.** None needed.

**Alternatives.** The symbols could be an interpolation, an entropy-conserving reconstruction or a second run; none is stated.

**Standard practice.** Plot measured points, mark any idealized construction.

**Strongest reading.** Fig. 1f is a processed representation that follows Fig. S3 away from TC.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1f; Fig. S3
- **Would settle it:** the measured Cp table and a description of how Fig. 1f was made.
- **Summary:** Fig. 1f symbols differ from the Fig. S3 data near TC and their origin is not stated.

### C-01: s-wave best fit

**Claim (verbatim).** "The s-wave model provides the best fit, as shown by the solid blue curve in Fig. 1(f)." (p. 3)

**Internal evidence.** No other model is shown, so "best" has no comparison. The review computed the α-model [C-008] with the quoted α = 1.43 and TC = 0.96 K: it does not reproduce the plotted curve (for example 12.7 against 13.3 mJ/mol K at 0.93 K, and 0.008 against 0.18 at 0.13 K).

**Literature.** The α-model is the standard one-gap form [C-008].

**Alternatives.** Two gaps, an anisotropic gap or a non-superconducting fraction are not tested (P-6, P-18).

**Standard practice.** Show competing fits with residuals on a logarithmic low-T scale.

**Strongest reading.** A one-gap curve follows the data roughly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 1f; C-008
- **Would settle it:** fits of s, anisotropic, two-gap and nodal models to the measured data.
- **Summary:** No competing model is shown, and the stated one-gap parameters do not reproduce the plotted curve.

### C-02: isotropic gap from specific heat

**Claim (verbatim).** "∆(0)/kB TC = 1.43(1), confirming weakly electron-phonon coupled superconductivity with an isotropic nodeless superconducting gap." (p. 14)

**Internal evidence.** A single isotropic weak-coupling gap has Δ/kBTC = 1.76 and ΔC/γTC = 1.43; in the α-model the jump scales as α², giving 0.94 at α = 1.43 [C-008]. A value below 1.76 points away from a single isotropic gap: anisotropy or magnetic scattering can produce it [C-008], and several gaps or an incomplete superconducting fraction could also lower the fitted value. At low T the data exceed the model: in Fig. S3, C/γT is 0.39, 0.36 and 0.41 at 0.06, 0.11 and 0.17 K, where a full gap of this size gives nearly zero. Fig. 1f symbols are lower but still follow about T^2.6 from 0.05 to 0.3 K, not an exponential. TF-µSR gives Δ/kBTC = 1.23(3) (P-18).

**Literature.** Single crystals gave 2Δ/kBTC = 3.48 [C-002].

**Alternatives.** Residual normal fraction, nodes or a second small gap, or an addenda or nuclear term; none is tested.

**Standard practice.** As C-01.

**Strongest reading.** A sizeable part of the sample opens a gap.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. S3, p. 14; C-008
- **Would settle it:** C/T to 50 mK with a residual term fitted and reported.
- **Summary:** Low-T specific heat and Δ/kBTC below 1.76 are inconsistent with one isotropic full gap.

### C-04: specific-heat jump

**Claim (verbatim).** "The normalized electronic specific heat jump ∆Cel /γTC = 1.03" (p. 3)

**Internal evidence.** Fig. 1f gives (13.8 - 6.8)/(6.99 × 0.96) = 1.04. But the sharp step is not in Fig. S3, whose peak is lower and broad. Integrating C/T of Fig. S3 to 1.07 K gives 8.1 against γT = 7.5 mJ/mol K, 9% excess entropy; Fig. 1f balances to 1% (P-12).

**Literature.** 1.50 in single crystals [C-002].

**Alternatives.** The jump depends on how the broadened transition is idealized.

**Standard practice.** State the equal-entropy construction and an uncertainty.

**Strongest reading.** The jump is about 1, well below 1.43, with unstated uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 1f, S3
- **Would settle it:** the construction on the measured data.
- **Summary:** Value matches Fig. 1f but depends on an undescribed idealization and lacks an uncertainty.

### C-05: penetration depth

**Claim (verbatim).** "the corresponding magnetic penetration depth at 0 K was estimated as λ(0) = 376(5) nm, which is close to the GL penetration depth (λGL (0) = 369(6) nm" (p. 4)

**Internal evidence.** Fig. 2c plots λ^-2(0) = 4.6 µm^-2 and p. 14 quotes 4.59(2) µm^-2, which is λ = 466 nm, not 376 nm (7.1 µm^-2). The two come from different formulas: 4.59 follows from σ = 1.07×10^5/λ² (London limit, recomputed 467 nm); 376 nm follows from Brandt's form with (1-√b)³ [C-003]. Eq. 3 as printed omits the cube and would give 421 nm (P-11, P-17).

**Literature.** Brandt's approximation for κ ≥ 5 carries the cubed term [C-003].

**Alternatives.** None; this is arithmetic.

**Standard practice.** One conversion used throughout.

**Strongest reading.** λ(0) is 376 nm with Brandt's formula; the plotted λ^-2 is on another scale.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, p. 4, p. 14; C-003
- **Would settle it:** one stated formula applied to text, figure and supplement.
- **Summary:** The text's λ(0) = 376 nm conflicts with λ^-2 = 4.6 µm^-2 (466 nm) in Fig. 2c and the supplement.

### C-06: s-wave fit of superfluid density

**Check.** Fig. 2c's curve follows the points, with saturation below about 0.25 K. No other model is shown, and the claim is only that this one fits. The curve's scale factor (C-05) does not change its shape.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The one-gap curve follows the λ^-2(T) points.

### C-07: fully gapped state

**Claim (verbatim).** "Muon spin rotation and relaxation (µSR) experiments reveal a fully gapped superconducting state" (Abstract; p. 4 says "isotropic")

**Internal evidence.** λ^-2 is flat to within a few per cent from 0.02 to 0.25 K (Fig. 2c), which argues against line nodes on the dominant Fermi surface. It does not establish isotropy: Δ/kBTC = 1.23 is below 1.76, and the specific heat keeps a large low-T weight (C-02).

**Literature.** Single-crystal specific heat was fitted by an isotropic gap, at a different TC [C-002].

**Alternatives.** Anisotropic or two-gap states, or point nodes in a polycrystalline average, are not fitted (P-6).

**Standard practice.** Model comparison and a second probe that agrees (P-9).

**Strongest reading.** TF-µSR is consistent with a nodeless gap in the part of the sample that contributes to the vortex signal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S3
- **Would settle it:** low-T Cp and λ(T) on the same sample with competing gap models.
- **Summary:** µSR saturation suggests no line nodes, but isotropy and a full gap in the whole sample are not shown.

### C-08: TC to superfluid-density ratio

**Claim (verbatim).** "yields, TC/λ−2eff = 0.19, which is close to the range described for unconventional superconductors." (p. 14)

**Internal evidence.** 0.9/4.59 = 0.196 (recomputed). The same page gives the unconventional range as about 1-20 K µm² and the BCS range as 2.5×10^-4 to 1.5×10^-2. 0.19 is in neither: five times below the first. With λ = 376 nm it would be 0.13.

**Literature.** The arXiv version of ref. [74] states no such range [C-006]; the published version was not opened.

**Alternatives.** Intermediate values are not diagnostic.

**Standard practice.** Do not infer mechanism from a value outside both classes.

**Strongest reading.** The ratio is intermediate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 14
- **Would settle it:** a stated criterion with its source.
- **Summary:** 0.19 lies outside the unconventional range the paper itself quotes.

## Group C summary
- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
