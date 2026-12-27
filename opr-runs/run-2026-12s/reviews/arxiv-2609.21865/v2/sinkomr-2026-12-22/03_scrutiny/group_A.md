# Group A: RF tests and context

### A-01: Two cavities, two treatments

**Claim (verbatim).** "we report RF measurements of two 1.3 GHz bulk niobium cavities subjected to distinct EP and post thermal treatments in high vacuum (HV)" (Sec. II, p.2)

**Internal evidence.** Sec. II describes two cavities (120 °C bake; two-step bake). Fig. 1 and Table I show three states, including EP without bake. Which cavity gave the EP data, and whether it was the same surface before a bake, is not said. The caption gives 1.35-1.5 K, the text 1.35-1.7 K, and Fig. 1b spans 1/T = 0.23-0.73 K^-1 (about 1.4-4.3 K).

**Literature.** Not applicable.

**Alternatives.** The EP data are probably a pre-bake test of one of the two cavities; the paper does not say.

**Standard practice.** Cavity identity, EP removal depth, cooldown procedure and trapped-field environment are normally given (P-6, P-9).

**Strongest reading.** RF data exist for EP, 120 °C and two-step states of 1.3 GHz cavities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 1; Table I
- **Would settle it:** A cavity-by-cavity table of treatments, EP depth and test order.
- **Summary:** Three treatment data sets are shown for 'two' cavities, and the caption's temperature range does not match the plot.

### A-02: RF gap values from the Arrhenius fit

**Claim (verbatim).** "The superconducting energy gap Δ and residual resistance Rres were obtained from fits to the data in Fig. 1b using Eq. (5)." (Sec. III.A, p.4; Table I)

**Internal evidence.** Markers digitized from Fig. 1b (300 dpi, about ±2 px) and fitted with Eq. (5) in ln Rs give Δ = 1.31, 1.34, 1.47 meV and Rres = 5.5, 7.2, 5.1 nΩ (EP, 120 °C, two-step), matching Table I (1.33, 1.37, 1.49; 5.4, 7.2, 5.2). The arithmetic is sound.

**Literature.** Eq. (5) has a constant prefactor A. The low-frequency BCS result in the paper's own Ref. [17] is Rs ∝ (1/T) ln(C1 kBT/ħω) exp(-Δ/kBT), C1 = 4e^-γE ≈ 2.25 (the arXiv text prints ≈ 9/2) [C-001]. Refitting the same points: with A ∝ 1/T, Δ = 1.54, 1.61, 1.73 meV; with the logarithm as well (C = 2.25, f = 1.3 GHz), 1.49, 1.55, 1.68 meV. The fit residuals are nearly identical in all three, so the data cannot choose; theory does. Rres changes by less than 0.2 nΩ.

**Alternatives.** Strong-coupling or mean-free-path corrections could also shift the fitted Δ.

**Standard practice.** The temperature-dependent prefactor is normally kept, or the sensitivity to it stated (P-10). The quoted ±0.03-0.05 meV is fit scatter only.

**Strongest reading.** Rres values are established; Δ is an effective slope parameter with a model uncertainty of about 0.2 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (5); Fig. 1b; C-001
- **Would settle it:** Refit Rs(T) with the 1/T and logarithmic factors, or a full Mattis-Bardeen calculation, and state the fit range.
- **Summary:** Rres is reproduced, but the gap depends on the fit form; the standard 1/T prefactor, with or without the logarithm, raises it by 0.18-0.27 meV.

### A-03: RF parameters agree with literature

**Check.** Onset, maximum gradients and residual resistances fall in the ranges listed, which are typical of the field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** Onset, maximum gradients and residual resistances fall in the ranges listed, which are typical of the field.

### A-04: HFQS in EP, absent after bakes

**Check.** Fig. 1a shows the EP drop near 25 MV/m to about 31.5 MV/m, and bake curves to about 40 and 51 MV/m without it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** Fig. 1a shows the EP drop near 25 MV/m to about 31.5 MV/m, and bake curves to about 40 and 51 MV/m without it.

### A-05: Two-step bake record gradients

**Check.** Reference [6] reports 49 MV/m; reference [7], by its title a 704 MHz result above 40 MV/m, adds no support for this figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006
- **Summary:** Reference [6] reports 49 MV/m; reference [7], by its title a 704 MHz result above 40 MV/m, adds no support for this figure.

### A-06: Interstitial oxygen as a proposed mechanism

**Check.** The abstract of [9] attributes the effect to hydrogen-vacancy complexes and their dissociation [C-007]; it does not propose interstitial oxygen. The statement that several mechanisms have been proposed stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Cite an oxygen-diffusion model for this item.
- **Summary:** Oxygen models exist, but the cited work [9] proposes hydrogen-vacancy complexes, not interstitial oxygen.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
