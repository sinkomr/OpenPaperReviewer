# Group B: Static imaging of vortices

Re-read before judging: Sec. II (p. 2); Fig. 1 and caption (p. 8, viewed as an image); Methods II; Ext. Data Figs. 5, 7.

### B-01: Point features absent from fluorescence; fewer after ZFC

**Check.** Fig. 1c (top, FC ~16 G) shows a dense array of point features and bright line features in the field map; Fig. 1b (fluorescence) shows only the flake edge. Fig. 1c (bottom, ZFC) shows a much sparser array in an ODMR-contrast map. The comparison is direct, with the caveat that the two panels are different quantities (field vs contrast), which the caption states.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Spacing matches the Abrikosov lattice constant

**Check.** Recomputed: a0 = (2Φ0/√3 B)^1/2 with Φ0 = 20.678 G·µm² gives a0 = 4.887 µm·G^1/2 × (1/√B); at 1/√B = 0.30 G^-1/2 this is 1.47 µm and at 0.17 it is 0.83 µm, matching the plotted theory line in Fig. 1d. The five measured points (0.8-1.6 µm) lie on the line within their error bars. The x-axis is the applied field; Ext. Data Fig. 7 shows the mapped field component is below the nominal applied value (~12-14 G for a 16 G FC), so the agreement also implies that the field scale used is the applied field, not the mapped component. Adequate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: One flux quantum per Voronoi cell

**Check.** Recomputed: Φ0 = h/2e = 6.62607015×10⁻³⁴/(2 × 1.602176634×10⁻¹⁹) = 2.067834×10⁻¹⁵ Wb = 20.678 G·µm² (1 Wb = 10¹⁶ G·µm²). The quoted slope 20.68(3) G·µm² agrees. The quoted uncertainty (0.15%) can only be statistical: the conversion uses γ = 2.8 MHz/G (Methods II; the NV value is ≈2.80 MHz/G to three figures), the measured component is the projection on an NV axis whose orientation relative to the field is not stated, and the Voronoi integration at 120 nm stand-off includes the uniform background (P-23, P-25, P-26). The agreement with Φ0 is good enough to identify single-quantum vortices; the precision of the third decimal should not be read as a calibration.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Features are superconducting vortices

**Claim (verbatim).** "These experiments unambiguously identify these point-like magnetic features as superconducting vortices [Fig. 1e]." (Sec. II, p. 2)

**Internal evidence.** Three independent observations: (1) the features appear below Tc on field cooling and are far fewer after ZFC (B-01); (2) their spacing follows the triangular-lattice constant over a factor of two in spacing (B-02); (3) the average flux per feature equals Φ0 over about 2000 features (B-03). Ext. Data Fig. 5 shows the pattern persisting from 10 to 80 K, and Ext. Data Fig. 14a shows it vanishing in a narrow window near T*.

**Literature.** NV imaging of single vortices with flux-quantum calibration is established (record of [24] matches; not opened, not needed). The identification is the ordinary one for a type-II superconductor field-cooled at ~16 G.

**Alternatives.** Magnetic impurities or strain-induced ODMR shifts would not scale with applied field and would not carry exactly one Φ0 each; the line features (Fig. 1c) are not claimed to be vortices. Nothing ordinary competes.

**Standard practice.** Field-dependence of density and flux per vortex are the standard checks (P-11); both are present.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c-e; Ext. Data Fig. 5

### B-05: Hundreds of vortices imaged simultaneously

**Check.** Fig. 1e counts about 2000 vortices across Voronoi cells and Fig. 1c shows hundreds in one field of view. Supported as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (all vortex-based claims in C, D, E)
- Registry changes made in this phase: none
