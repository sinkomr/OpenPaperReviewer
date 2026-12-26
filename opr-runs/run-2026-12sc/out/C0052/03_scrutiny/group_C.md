# Phase 3: Group C: Low-temperature spectrum and BTK analysis

### C-01: Symmetric finite-bias features

**Check.** Peaks at ±0.15 mV and dips at ±0.34 mV are symmetric in both panels. "Pronounced" refers to structure of 2 to 3 % of the normal conductance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 shows symmetric peaks at ±0.15 mV and dips at ±0.34 mV.

### C-02: Features consistent with Andreev reflection

**Claim (verbatim).** "A stable spectroscopic junction exhibits conductance features consistent with Andreev reflection" (Abstract; Sec. III)

**Internal evidence.** A double-peaked enhancement of 3.4 % that vanishes on warming (Figs. 2, 3a) is what Andreev reflection through a moderate barrier can give. The same spectrum has dips of 2.2 % at ±0.34 mV, two thirds of the peak height. No contact resistance or size is stated; the axis unit mΩ^-1 would imply 50 µΩ and 40 A at 2 mV (calculation: 1/20 000 S; 2 mV/50 µΩ), so the unit is very likely wrong. "Stable" is asserted.

**Literature.** BTK has no such dips. Sheet et al. ascribe them to the critical current in a contact that is not ballistic [C-002]; the review [10] calls them a sign of non-ideal conduction [C-003].

**Alternatives.** Critical current of the superconductor beneath the contact, which alone can produce a zero-bias enhancement with flanking dips [C-002]. Nothing in the paper excludes it: no resistance dependence, contact-size estimate or current-scale analysis. A proximity layer is a second explanation listed in [10].

**Standard practice.** Contact resistance and a ballistic or diffusive estimate (P-11) are needed. Field dependence is optional.

**Strongest reading.** The junction has a symmetric, temperature-dependent low-bias structure in the superconducting state that may contain an Andreev contribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-002; C-003
- **Would settle it:** Spectra from contacts of different resistance, showing whether the dips scale away while the peaks remain, with each resistance stated.
- **Summary:** A sub-gap-like enhancement is present, but equally large dips signal non-ideal conduction that the paper does not analyse.

### C-03: Single-gap BTK describes the junction

**Claim (verbatim).** "is reasonably well described within a single-gap Blonder–Tinkham–Klapwijk framework" (Abstract; Sec. III, Fig. 2b; Sec. IV)

**Internal evidence.** Fig. 2b: the curve follows the central region (0.018 to 0.020 at zero bias, 0.032 to 0.034 at the peaks, in G/G_N − 1). Beyond about 0.2 mV it departs completely: at 0.34 mV the data are at 0.978 and the curve is above 1. The dips are not mentioned anywhere in the text.

Recalculation (reviewer's BTK with Dynes broadening and thermal convolution at 0.33 K, stated Δ, Z, Γ): G/G_N is 1.125 at zero bias and 1.205 at the peaks, about six times the plotted curve. Multiplying the excess by about 0.16 reproduces the plotted curve. Such a factor is not stated.

**Literature.** Reduced amplitude is common in soft contacts [C-003], so a weight factor is defensible if stated. Fitting while ignoring large dips can overestimate the gap [C-002].

**Alternatives.** A critical-current contribution can shape the whole low-bias structure [C-002; C-004]; not tested.

**Standard practice.** State any weight, series resistance and fit window (P-12); model or justify excluding the dips.

**Strongest reading.** The positions and relative shape of the two central peaks can be matched by a scaled single-gap BTK curve.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-002
- **Would settle it:** A fit that states every parameter including scale factors and models the dips (for example a BTK plus critical-current model).
- **Summary:** The curve follows the two peaks only after an unreported amplitude reduction, and misses the dips entirely.

### C-04: Low-bias structure not captured

**Check.** The low-bias mismatch in Fig. 2b is small (about 0.002). The dips are a misfit of about 0.022 to 0.03. The cited works [C-002; C-004] concern exactly such dips from critical current and show that they can bias the gap, a consequence the paper does not carry into its value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-002; C-004
- **Would settle it:** Naming the dips and estimating their effect on Δ.
- **Summary:** The hedge is fair, but the large misfit is the dips at ±0.34 mV, which are not low-bias and are not named.

### C-05: Gap of about 0.14 meV

**Claim (verbatim).** "yielding a low-temperature superconducting gap of approximately 0.14 meV." (Abstract; Sec. III; Sec. IV; Figs. 2b, 3b)

**Internal evidence.** The raw peaks sit at ±0.15 mV, so an energy scale of that order is visible. The gap itself comes from a fit that needs an unstated scale factor (C-03).

Recalculation on data digitized from Fig. 2b, fitting Δ, Γ, Z and a weight at 0.33 K: Δ ≈ 0.20 meV for |V| ≤ 0.18 mV, 0.16 for ≤ 0.30 mV, about 0.15 for ≤ 0.5, 1 or 2 mV (one near-equal-quality solution at 0.12 for one window; an independent Phase 7 refit gave 0.15 to 0.21); Γ goes to 0 and the weight to 0.03 to 0.05. The fits are poor where dips enter. The best-fit value therefore moves between about 0.15 and 0.2 meV with the window, more than the quoted 0.01.

**Literature.** Dips of this kind can lead to an overestimated gap [C-002; C-004].

**Alternatives.** Peak positions set by a critical current rather than by Δ [C-002]; not excluded. A reduced local gap at the polished surface.

**Standard practice.** Uncertainty with origin and parameter correlations (P-2, P-14).

**Strongest reading.** The spectrum has a characteristic scale of roughly 0.1 to 0.2 meV that, if the peaks are Andreev features, estimates the local gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-002
- **Would settle it:** Dip-free (higher-resistance) contacts with a fit whose Δ is stable against window and weight.
- **Summary:** An energy scale of about 0.15 meV is seen as peak positions; its identification as the bulk gap, and its precision, are not established.

### C-06: Fit parameters and uncertainty

**Check.** With the stated Δ, Z, Γ at 0.33 K the reviewer's BTK gives peaks of G/G_N = 1.205 against 1.032 plotted. An unstated factor of about 0.16 (or a series resistance or other modification) is needed, so the parameter set is incomplete. No method is given for ±0.01, and the reviewer's refits move Δ by more than that (C-05). This assumes the standard BTK form [C-006] with Dynes broadening added in the usual way; a different convention would have to be stated.

The narrower statement that holds: with the excess scaled by about 0.16 (and a baseline of 0.998), the stated Δ, Z and Γ reproduce the plotted curve closely (Phase 7 refit, rms 0.0003). The values are therefore the parameters of a scaled fit; the scale factor and the ±0.01 are what is missing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Sec. III
- **Would settle it:** The full model, including the factor that sets the amplitude, and the fit covariance.
- **Summary:** The stated parameters reproduce the plotted curve only after an unstated scaling of about 0.16, and ±0.01 has no stated origin.

### C-07: Anisotropy and multiband not excluded

**Check.** With one junction, unknown directionality and a model that does not fit the full spectrum, anisotropy and multiband effects cannot be excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Summary:** A correct statement of a limit of the data.

### C-08: Second junction reproduces the scale

**Check.** Fig. S1 is not in the PDF, the arXiv listing or its source archive. The text does not say whether S1 shows dips, what its resistance is or whether it was fitted. The inference that the scale "is not specific to a single contact" rests only on it. Both contacts are on a sample described only by reference to [6].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Supplying Fig. S1 with resistance, temperature and fit.
- **Summary:** Supplementary Fig. S1 is not available, so nothing about the second junction can be checked.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: splits or merges, or none: none
