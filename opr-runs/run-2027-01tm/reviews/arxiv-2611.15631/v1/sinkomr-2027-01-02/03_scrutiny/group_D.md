# Group D: Comparison with calculation and band evolution

### D-01: Ordered calculation fails

**Claim (verbatim).** "(α = 1); left panel of Fig. 3, for which the calculated band structure fails to reproduce the experimental ARPES data." (p.5)

**Internal evidence.** The ordered case is the right-hand panel (Fig. 3g), and no ARPES is overlaid on it. Fig. 2S(b) gives calculated values at α = 1 far from experiment for the second separation (about 0.24 against 0.41 eV), but those values do not follow the stated definitions (D-03).

**Strongest reading.** The failure may well be real; it is not demonstrated in a checkable way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 2S
- **Would settle it:** the α = 1 calculation overlaid on the data with one stated energy shift.
- **Summary:** No direct comparison with the ordered calculation is shown.

### D-02: Agreement at α = 0.41 and 0.31

**Claim (verbatim).** "Good agreement with experiment is obtained for α = 0.41 and α = 0.31 , consistent with the value derived from SC-XRD." (p.5)

**Internal evidence.** The overlays in Fig. 3c,d cover half the panel and are placed with the data's E_F well away from the calculated E_F: in Fig. 2S(a) the b1 maximum sits near 0.57 eV against 0.28 eV in Fig. 2a, a shift of about 0.3 eV that is not stated (the paper says the crystals are p-doped, which makes a shift expected, but gives no value). No calculation at α = 0.31 is shown to be better than at 0.25 or 0.5. The quantitative metrics are defective (D-03). The calculations were run at the XRD α values, so "consistent with SC-XRD" is not an independent determination of α.

**Alternatives.** A rigid shift chosen by eye lets several α values look similar for the occupied bands; nothing excludes this.

**Standard practice.** One stated shift per sample and a misfit measure across all α (P-6).

**Strongest reading.** After an unstated rigid shift, the dispersion of the upper valence bands resembles the calculation at α ≈ 0.3–0.4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d, Fig. 2S(a), Fig. 2a
- **Would settle it:** peak positions from the data against every calculated α with a fitted shift and residuals.
- **Summary:** Qualitative resemblance only, after an unstated energy shift.

### D-03: Quantitative DFT–ARPES agreement

**Claim (verbatim).** "The experimental and calculated values show qualitative agreement in both their magnitudes and their variation between the two samples" (SI)

**Internal evidence.** Fig. 2S(a) defines Δ_I = max E(a) − min E(b1) and Δ_II = max E(b1) − min E(b1). Its own arrows span about 0.68 and 0.21 eV. Fig. 2a gives b1 from about 0.52 to 0.28 eV binding (Δ_II ≈ 0.24 eV) and, extrapolating the a guide to Γ, Δ_I ≈ 0.64 eV. Fig. 2S(b) plots Δ_I ≈ 0.16 and Δ_II ≈ 0.41 eV at α = 0.41, both "calculated" and "experimental". Neither matches its definition (reading uncertainty about 0.03 eV). The sample-to-sample differences plotted (about 0.03 and 0.01 eV) are within or at the error bars (±0.015 eV).

**Alternatives.** The legend or definitions may be mislabelled (0.41 eV is close to max E(a) − max E(b1) ≈ 0.40 eV); the paper does not say so. In that case calculation and experiment may well agree, so the data shown do not disprove agreement; they do not establish it for the quantities defined.

**Strongest reading.** Some calculated and measured separations agree; which separations they are cannot be told.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2S(a,b), Fig. 2a
- **Would settle it:** a corrected figure with the band positions listed for data and for each α.
- **Summary:** Plotted separations do not follow the figure's own definitions, so the agreement cannot be checked.

### D-04: Intermixing increases the bulk gap

**Check.** Δ_full in Fig. 5g rises monotonically from about 0.003 eV (α = 1) to 0.35 eV (α = 0) and the surface spectra change with α (Fig. 3). This is the calculation's trend, with the disorder model unstated (Topic 3). The surface-projected gap in Fig. 3a looks near 0.1 eV, smaller than Δ_full, which Topic 5 takes up: the magnitude of the global gap is therefore uncertain, though the growth from nearly zero at α = 1 remains.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g, Fig. 3
- **Summary:** The calculated path gap grows with disorder.

### D-05: Gradual growth at both Γ and Z

**Claim (verbatim).** "one can clearly observe a gradual growth of the inverted band gap at both the Γ and Z points." (p.6–7)

**Internal evidence.** Fig. 5g: one curve (labelled Δ_Γ) reads 0.132, 0.128, 0.03, 0.10, 0.195, 0.43 eV for α = 1, 0.75, 0.5, 0.41, 0.25, 0. It falls by a factor of four before rising. Figs. 5a–f show the same, at Z (see D-06). Only the other point grows monotonically (0.055 to 0.545 eV).

**Alternatives.** Counting an inverted gap as positive, the gap at Z runs from about −0.13 (α = 1, not inverted) through zero to +0.43 eV (α = 0), which does grow steadily. The sentence speaks of the inverted gap, and at Z there is none at α ≥ 0.75.

**Severity.** Minor: the paper itself says that inversion occurs first at Γ alone and only later at Γ and Z (§5, p.7, Fu–Kane paragraph), and its conclusion places the enlargement below α ≈ 0.5, where both gaps do grow. Correcting the sentence leaves the conclusions standing. What the dip means for a gap closing is judged in D-08.

**Strongest reading.** The gap at one of the two points (Γ, per Figs. 4e and 5) grows monotonically; at the other it first closes to about 0.03 eV and reopens.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5g, Fig. 5a–f
- **Would settle it:** a finer α grid with signed (parity-resolved) gaps at Γ and Z.
- **Summary:** The gap at Z shrinks fourfold before growing; it is not inverted when ordered.

### D-06: Fig. 5g gap labels

**Claim (verbatim).** "Evolution of the band-gap sizes at Γ and Z as a function of the ordering parameter α." (Fig. 5 caption)

**Internal evidence.** At α = 0.41, Fig. 4e shows a separation of about 0.25 eV at Γ (both at the path's start and at "G") and about 0.10 eV at Z, and Fig. 5c agrees. Fig. 5g gives Δ_Γ = 0.10, Δ_Z = 0.255. The same interchange fits α = 0, 0.25 and 1 read from Fig. 5a,b,f. The y axis is labelled "Orbital contribution" and has no unit.

**Alternatives.** The Γ and Z tick labels of Figs. 4 and 5 could be the wrong ones; either way the figures disagree.

**Strongest reading.** The values are plotted; Δ_Γ and Δ_Z are interchanged and the axis is mislabelled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e, Fig. 5a–g
- **Would settle it:** the tabulated gaps.
- **Summary:** Γ and Z gap labels are interchanged relative to the band plots.

### D-07: Narrow gap of several meV when ordered

**Claim (verbatim).** "The minimum local separation is only several meV, placing the ordered and weakly intermixed structures in a narrow-gap regime." (p.7)

**Internal evidence.** Δ_full ≈ 0.017, 0.013, 0.003 eV at α = 0.5, 0.75, 1 (Fig. 5g). No k-point density along the path, no check for a true crossing, no band-character analysis of the avoidance, no vdW or lattice-relaxation statement.

**Literature.** An independent calculation for the ordered Te-Bi-Te-Ge-Te-Ge-Te-Bi-Te stacking finds a bulk gap of about 50 meV with PBE and an inversion of about 50 meV with HSE [C-001].

**Alternatives.** Gaps of a few meV in PBE depend on lattice constants, interlayer spacing and functional; nothing tests this (P-7).

**Strongest reading.** With this set-up the ordered structure has a much smaller path gap than the disordered ones; "several meV" is not established as a property of ordered Ge2Bi2Te5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g, methods p.9; C-001
- **Would settle it:** the ordered gap with stated structure and vdW correction, checked with a hybrid functional.
- **Summary:** Computational details are missing and an independent ordered calculation gives a larger gap.

### D-08: No closing and reopening

**Claim (verbatim).** "this evolution does not correspond to a closing and reopening of the global bulk gap." (p.7)

**Internal evidence.** Six α values are sampled. The gap at Z (labelled Δ_Γ) goes 0.128 → 0.03 → 0.10 eV across α = 0.75, 0.5, 0.41 while the orbital character at Z reverses (E-04): the usual signature of a band inversion, with a possible closing between samples. Linear extrapolation of either branch reaches zero between α ≈ 0.42 and 0.54 (calculation). In Fig. 5a–f the ordering at Z itself flips: cation-like states lie above the Te-like state at α = 0.75 and below it at α = 0.41. "Global" is evaluated along chosen paths that omit part of the zone (E-03), and the projected gap at α = 0 in Fig. 3a (about 0.1 eV against Δ_full = 0.35 eV) suggests the path does not find the smallest gap.

**Alternatives.** An anticrossing of same-symmetry states, as the paper proposes, gives a finite minimum; it is not demonstrated (E-05).

**Strongest reading.** The path gap stays positive at the six sampled α.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a–g
- **Would settle it:** parity eigenvalues and gaps on a fine α grid between 0.4 and 0.75, over the whole zone.
- **Summary:** A gap closing between sampled α is not excluded.

### D-09: 25 % intermixing at α = 0.5

**Check.** For Ge:Bi = 1, α = 0.5 means x_M1 = 0.75, x_M2 = 0.25, so a quarter of each site is exchanged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic is correct.

### D-10: Surface state evolves to a Dirac-like cone

**Claim (verbatim).** "With increasing intermixing, the surface-state dispersion becomes more complex and evolves towards a Dirac-like cone with a finite parabolic contribution." (p.5)

**Internal evidence.** In Fig. 3 a clear linear crossing is visible in the ordered panel (g); in the panels at α ≤ 0.41 the surface branch near the gap looks like a rounded parabola or meets the bulk continuum, with no visible cone. No magnified view is given.

**Strongest reading.** The surface-state shape changes with α.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3
- **Would settle it:** magnified surface spectral functions around Γ with the Dirac point marked.
- **Summary:** The figure does not visibly show a cone emerging.

### D-11: Intermixing causes the sample differences

**Claim (verbatim).** "the intermixing is slightly different in vapor-grown and melt-grown crystals, which leads to small differences in their band structures." (p.5)

**Internal evidence.** The visible difference between Fig. 2a and 2b is mainly an energy offset of about 0.2 eV, matching a 4.3-fold difference in hole density (Table II). The shape differences in Fig. 2S(b) are within about the error bars.

**Alternatives.** Doping, composition and surface band bending; none is ruled out (P-5).

**Strongest reading.** The two crystals differ in E_F position; an effect of α on the dispersion is not isolated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b, Table II, Fig. 2S(b)
- **Would settle it:** samples differing in α at matched carrier density, or dispersion fits after aligning E_F.
- **Summary:** Doping is confounded with ordering.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05
- Registry changes made in this phase: none
