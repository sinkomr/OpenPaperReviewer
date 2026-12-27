# Phase 3: Group D: Model

### D-01: Model agrees quantitatively and shows the role of the moiré

**Claim (verbatim).** "We model the interlayer EPC in the TLG/hBN moiré system with calculable wavefunctions and obtain results consistent with the experimental observations, demonstrating quantitatively the role of the moiré superlattice." (p. 3)

**Internal evidence.** Fig. 3(b) overlays γ0 + η·γEPC and E0 + η·EEPC on the fits. η is adjusted, and its value is not given; γ0 = 0.12 meV and E0 = 101.93 meV are further inputs; D is converted to Δ in the SM. Shape agreement is good for Δ ≈ −75 to −45 and 40 to 80 meV and poorer at the ends (D-07). Because the scale is fitted, the size of the coupling is not predicted. Reviewer's order-of-magnitude estimate (rough; assumptions stated): zero-point displacement u = sqrt(ħ/2μω) = 5.8 pm (μ = 6.1 u, ħω = 102 meV). With a moiré potential of 10–30 meV and an assumed decay length near 0.045 nm, g = 0.2–0.7 eV/nm and g·u = 1.3–4 meV. Golden-rule half width γ = π(g·u)²ρ with ρ = joint density of states per BN cell: 0.04–0.4 meV⁻¹ per moiré cell divided by 3600 cells. This gives 6×10⁻⁵ to 6×10⁻³ meV, against γ − γ0 ≈ 0.4–0.9 meV: short by a factor of roughly 70 or more. Spreading the phonon over several hBN layers lowers it further.

**Literature.** The model basis ([18], [55]) was not examined in depth.

**Alternatives.** A different coupling (for example the long-range field of the A2u dipole acting on the interlayer potential) could produce D-dependent γ and EΩ and was not modelled; broadening from disorder or resolution that varies with D.

**Standard practice.** P-2, P-26: report η with units and compare it with an independent dV/dz; show the fit without moiré modulation.

**Strongest reading.** A moiré continuum model, with one free overall scale plus bare width and energy, reproduces much of the D dependence of width and energy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), p. 4
- **Would settle it:** The fitted η in physical units against a first-principles dV/dz, and the same fit for a competing coupling model.
- **Summary:** Shape is reproduced with a free scale; magnitude is untested and may be hard to reach.

### D-02: Moiré-only transitions dominate the coupling

**Check.** Fig. 2(c) shows I3 far above the others and I2 above I4; I1's peak (about 0.5) is comparable with I2's (about 0.63), and I5–I9 are not shown. Dominance is shown for I3 among I1–I4 at Δ = 40 meV only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** Integrated EPC strength of all nine transitions versus Δ.
- **Summary:** Shown for I1–I4 at one Δ; the other six are not plotted.

### D-03: Contrast between transition groups

**Check.** For I4, I2 and I3 the contrast is visible. I1's EPC peak (about 0.5 a.u.) is close to I2's (about 0.63 a.u.), so I1 is not weakly coupled relative to I2 in peak height, though its area is smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** Integrated strengths quoted per transition.
- **Summary:** I1 and I2 have comparable EPC peak heights.

### D-04: Momentum selection rule

**Check.** With no moiré potential, a photon carries negligible momentum and cannot connect states differing by a moiré reciprocal vector. This is standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard selection rule.

### D-05: One unknown parameter

**Check.** The text does say η is the unknown of the EPC matrix element. The comparison in Fig. 3(b) also uses γ0 = 0.12 meV, for which no independent source is given, E0 to 0.01 meV against literature values known to about 1 meV, and a D to Δ conversion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** A statement of which of η, γ0, E0 and the D–Δ factor were fitted, with values and uncertainties.
- **Summary:** One unknown in the coupling; the data comparison has more adjustable inputs.

### D-06: Bare energy agrees with earlier values

**Check.** Read in this run: about 820 cm⁻¹ (101.7 meV) for monolayer hBN in [60] (C-009), about 103 meV in [59] (C-010) and 102.5 meV in [61] (C-011). 101.93 meV lies within these.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009; C-010; C-011
- **Summary:** Within earlier reported values.

### D-07: Good agreement of fits and calculation

**Check.** Agreement is close over much of the range. At Δ ≈ −100 meV, γ is 0.77 meV against a curve at 0.55 and the curve flattens while the data rise; at Δ ≈ 84 meV, EΩ is 101.3 meV against 101.6 (read ±0.03 meV, several error bars apart). No goodness-of-fit measure is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Residuals and reduced chi-square for the fit.
- **Summary:** Good in the middle of each branch, discrepant at the extremes.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-07
- Registry changes made in this phase: none
