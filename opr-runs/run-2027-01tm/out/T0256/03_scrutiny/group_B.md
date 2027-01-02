# Phase 3: Group B, k·p band structure

### B-01: Hybridization can flatten inverted bands

**Check.** Level anticrossing between electron and hole subbands flattening the edges is ordinary two-band behaviour, and the prior study [C-001] calculates this family of structures. Fig. 1 gives no energies, wave vectors or thicknesses, so it serves as an illustration rather than a checkable calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-001
- **Summary:** Hybridization reshaping inverted bands is standard; Fig. 1 parameters are missing.

### B-02: Flatter than any bilayer

**Claim (verbatim).** "utilizing a quad-layer InAs/GaSb quantum well stack to increase the flattened region about the Γ-point – flatter than in any InAs/GaSb quantum well bilayers" (Sec. I, p. 2)

**Internal evidence.** No bilayer dispersion, no scan over bilayer thicknesses and no bilayer measurement appears anywhere, including the supplement.

**Literature.** No reference is cited for the comparison. Ordinary InAs/GaSb bilayers have reported electron masses of 0.04 to 0.055 m0 (15 nm/10 nm) [C-003] and 0.04 m0 (12.5 nm/5 nm) [C-005], both at higher density,, overlapping the 0.053 m0 found here. Mass at a finite Fermi energy is not the size of the flat region, so this does not contradict the claim; it shows the measurement cannot decide it.

**Alternatives.** An optimized bilayer could have an equally wide or wider flat region; nothing in the paper excludes this.

**Standard practice.** A superlative needs the comparison set computed with the same code and the same flatness measure (P-3).

**Strongest reading.** This quad layer has a calculated lowest conduction band that is flat near Γ (B-03). Its standing relative to bilayers is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I; no bilayer calculation or data in the paper; C-003
- **Would settle it:** The same k·p calculation over a grid of bilayer widths, with one flatness measure for both.
- **Summary:** No bilayer is calculated or measured, and measured masses overlap bilayer values.

### B-03: Calculated flat band edge near Γ

**Claim (verbatim).** "regime of structural parameters where quad-layer InAs/GaSb samples exhibit a high degree of band flattening around the Γ-point in the lowest (highest) energy conduction (valence) band, due to band inversion" (Sec. V, p. 9; Fig. 2A)

**Internal evidence.** Digitizing Fig. 2A, the lowest conduction band (edge 0.1283 eV) rises 0.2 meV by k = 0.04 nm^-1 and 0.5 meV by 0.05 nm^-1, then about 4 meV by 0.10 nm^-1 (±0.3 meV). The top valence band is similarly flat to about 0.05 nm^-1. This holds for the one structure computed. The Fermi level sits about 4.4 meV above the edge, at k near 0.10 nm^-1, outside the flat part. The words 'regime of structural parameters' go beyond one structure; this is judged with the scope of the design claim (A-02).

**Literature.** Consistent with the anticrossing picture of the prior double-well work [C-001].

**Alternatives.** The result could depend on the hand-set conduction-band offset or on charge transfer, which this zero-field calculation omits (p. 5 states it is for the intrinsic case); no sensitivity study is shown.

**Standard practice.** State the inversion character (orbital weights) and the sensitivity to layer thickness; neither is shown for Fig. 2A (P-13).

**Strongest reading.** For 6,9,9,8 nm, the intrinsic eight-band calculation gives band edges flat within about 0.5 meV out to about 0.05 nm^-1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A
- **Summary:** Fig. 2A shows a flat lowest conduction and highest valence band near Γ.

### B-04: Two-band Hall fit

**Claim (verbatim).** "best fit to data reads 𝐸𝐸𝐹𝐹 = 0.133 eV" (Sec. IV A, p. 5; Eq. 1)

**Internal evidence.** E_F gives n = 1.53 and 0.41 x 10^11 cm^-2 (the second is misprinted as n_CB1). My digitized k_F of the lowest pair gives 1.56 x 10^11 cm^-2, consistent with Fig. 2A. The fit curve, field range, mobilities and residuals are absent, and the Hall-bar W and L are not given.

**Literature.** The two-carrier expression is standard [38], not opened.

**Alternatives.** A single-carrier fit may describe the nearly linear low-field Rxy equally well; not tested.

**Standard practice.** Show data and fit with parameters and uncertainties (P-2).

**Strongest reading.** The total density 1.9 x 10^11 cm^-2 is consistent with the Hall slope of Fig. 4B.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1 and p. 5
- **Would settle it:** The plotted fit with both mobilities and their uncertainties.
- **Summary:** The fit, its data range and the fitted mobilities are not shown.

### B-05: Calculated masses of the two subbands

**Claim (verbatim).** "As a result, 𝑚𝑚CB1 = 0.049 𝑚𝑚𝑒𝑒 and 𝑚𝑚CB2" (Sec. IV A, p. 5; Eq. 2)

**Internal evidence.** Eq. 2 takes the inverse second derivative at E_F. For a non-parabolic isotropic band, SdH and cyclotron resonance measure m_c = ħ² k_F / (dE/dk) = (ħ²/2π) dA/dE, with A the Fermi-surface area. The two agree only for a parabola. From the digitized Fig. 2A at E_F = 0.1327 to 0.1330 eV (even-polynomial fits, orders 6 to 10): lowest pair k_F = 0.099 to 0.102 nm^-1, m_c = 0.060 to 0.064 m0, curvature mass 0.037 to 0.049 m0 (strongly fit-dependent). Upper bands: m_c about 0.062 and 0.044 m0. So the quoted 0.049 for CB1 is not the comparable quantity; m_c is about 25% larger.

**Literature.** No source is cited for Eq. 2 as the measured mass.

**Alternatives.** The CB1-CB2 mean of 0.054 agreeing with experiment may be coincidence of two errors: a different mass definition and an unweighted mean (CB1 holds 79% of carriers).

**Standard practice.** Compute the cyclotron mass from the dispersion or from the Landau levels (P-9).

**Strongest reading.** The calculated conduction masses near E_F are of order 0.05 to 0.06 m0, within roughly 20% of experiment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 2, Fig. 2A
- **Would settle it:** m_c = ħ² k_F / (dE/dk) evaluated from the numerical k·p bands, per subband.
- **Summary:** Eq. 2 is a curvature mass, not the mass SdH or cyclotron resonance measure.

### B-06: Calculated mass exceeds bulk InAs

**Check.** Both the paper's values and the cyclotron masses in B-05 are 2 to 3 times the quoted bulk InAs band-edge mass of 0.023 m0 ([39], not opened; Jiang et al. determine 0.024 m0 for InAs wells [C-001]). What this says about flattening is B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5; C-001
- **Summary:** 0.049 to 0.059 m0 is about twice 0.023 m0, by either mass definition.

### B-07: Higher mass taken to indicate a flatter band at E_F

**Claim (verbatim).** "indicating a flatter band even at this Fermi energy" (Sec. IV A, p. 5)

**Internal evidence.** The reference is the bulk InAs band-edge mass. The carriers here sit in a 9 nm and an 8 nm InAs layer, well above the bulk band edge, where confinement and non-parabolicity raise the mass with no hybridization. In Fig. 2A the Fermi wave vector (about 0.10 nm^-1) lies outside the flat part (about 0.05 nm^-1).

**Literature.** A near-surface InAs well gives an average 0.04 m0, explained by confinement and non-parabolicity [C-004]; InAs/GaSb bilayers give 0.04 to 0.055 m0 [C-003]. Neither is flat-band engineered. Both were measured at higher density and other widths, so neither is a like-for-like control: at equal density they could be lighter, which the authors could argue.

**Alternatives.** Non-parabolicity of confined InAs; hole admixture from ordinary hybridization as in any bilayer; disorder does not enter. None is separated from 'flat-band' enhancement.

**Standard practice.** Compare with a control structure or a calculation of the same InAs wells without interwell hybridization (P-3, P-10).

**Strongest reading.** The calculated band at E_F is less dispersive than bulk InAs at its band edge, which is literally what the sentence compares (Sec. IV A). It does not show that the quad-layer design caused this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A, p. 5; C-003; C-004
- **Would settle it:** Cyclotron mass against gate-tuned density for the quad layer and for a non-inverted or bilayer control.
- **Summary:** Heavier than bulk InAs, but no like-for-like comparison shows the quad-layer design caused it.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-07
- Registry changes made in this phase: none
