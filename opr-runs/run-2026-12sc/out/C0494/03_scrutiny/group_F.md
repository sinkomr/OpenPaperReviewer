# Phase 3, group F: Strain analysis and interface chemistry

### F-01: Microstrain values

**Claim (verbatim).** "The film with the highest average microstrain is Ta on TaN (𝐾 𝐷 · 𝜀𝑇 𝑎𝑁 = 19.8 ·10−3 ± 4.2 · 10−3 ), followed by Ta on TiN" (Sec. II.E, p.8, Fig. 6a)

**Internal evidence.** Digitised Fig. S6c, (2 sinθ, β cosθ): (0.654, 0.0102), (0.925, 0.0194), (1.137, 0.0159), (1.315, 0.0260). Least squares gives slope 0.0198 ± 0.0084 (1 s.e.) and intercept -0.0021 ± 0.0087, against the quoted 0.0198 ± 0.0042. With 2 degrees of freedom the 95 % interval on the slope is -0.016 to 0.056. Leaving out one point moves the slope from 0.013 to 0.023. The (110) widths fitted from Fig. 6b are nearly equal (0.62°, 0.60°, 0.58° for Nb, TaN, TiN), so the ranking rests on the higher-angle, weaker reflections. Nb and TiN fits are not shown.

**Literature.** Williamson-Hall assumes one isotropic strain and size for all reflections; ref. [57] was not opened.

**Alternatives.** Reflection-dependent (anisotropic) broadening, stacking defects, strain gradient or a second Ta population would give the same scatter.

**Standard practice.** Positive intercept and residuals within the errors (P-8); per-peak widths with errors for all three films (P-2).

**Strongest reading.** Peak widths differ somewhat at high angle; a microstrain ranking is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6c; paper: Fig. 6b
- **Would settle it:** Theta-2theta or rocking-curve line-shape data with enough reflections, all three fits and residuals published, or a strain measurement that does not rely on a Williamson-Hall fit.
- **Summary:** The one fit shown has a negative intercept and about twice the quoted slope uncertainty.

### F-02: Crystallite sizes

**Claim (verbatim).** "Ta on the TaN seed layer shows the largest one DT a+T aN = 64.2 ± 18.4 nm." (SI Sec. 6, p.22)

**Internal evidence.** Eq. 1: intercept = K_L λ / D. The line drawn in Fig. S6c has intercept -0.0022 (digitised), so D = 0.9 × 0.154 nm / (-0.0022) = -63 nm (-58 to -70 nm for a one-pixel shift). The magnitude matches the printed 64.2 nm, the sign does not. A negative size is unphysical. D would also exceed the roughly 10 nm Ta thickness. No conclusion of the paper uses D (Sec. II.E, Sec. III); what the intercept means for the strain fit is carried by F-01 and H-03.

**Literature.** Standard Williamson-Hall reading.

**Alternatives.** A different fit from the one plotted could have been used; the paper shows no other.

**Standard practice.** P-8.

**Strongest reading.** The data give no usable crystallite size for Ta on TaN.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6c
- **Would settle it:** Report the fitted intercept and slope for all three films.
- **Summary:** The plotted line's intercept is negative, which gives D of about -63 nm, not +64 nm; no conclusion uses D.

### F-03: Macroscopic peak shift

**Check.** Fits to the embedded image give these centres (±0.02°). The TaN shift corresponds to a d-spacing about 0.8 % above the reference. Instrumental zero and sample height errors are not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** Fitted centres 38.45°, 38.36°, 38.16° against 38.47°.

### F-04: Shift read as tensile strain

**Claim (verbatim).** "corresponding to the strongest (relative) increase of lattice constant in these latter samples, possibly caused by tensile strain in the direction of X-ray diffraction." (Sec. II.E, p.8)

**Internal evidence.** A lower 2θ means a larger d.

**Literature.** Not tested against a source.

**Alternatives.** Nitrogen taken up by the first Ta layers from TaN or TiN also expands bcc Ta; the Nb-seeded film has no nitrogen source.

**Standard practice.** Sin-squared-psi stress analysis or EELS N profile.

**Strongest reading.** The Ta(110) spacing is larger on the nitride seeds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** Sin²ψ stress measurement and a nitrogen depth profile on the 10 nm films.
- **Summary:** Lattice expansion follows; stress and nitrogen uptake are not separated.

### F-05: TiN versus TaN difference

**Claim (verbatim).** "one main reason for their dissimilar RF performance must be originated in the structural properties and chemistry at the interface." (Sec. II.E, p.9)

**Internal evidence.** The argument treats the two reactive depositions as similar. SI Sec. 5 gives TiN 20 % N2 at 2.5 µbar and TaN 10 % at 18 µbar; Sec. IV.A gives 2 sccm for both.

**Literature.** The authors' earlier study attributes the TaN result to a recipe not optimized for stoichiometry, unlike TiN (C-001).

**Alternatives.** Off-stoichiometric, disordered TaN (702 µΩ·cm) at exposed seed edges or with a different interface; different ion energies at different pressures. The thickness series (E-04) argues against loss in the TaN volume.

**Standard practice.** Vary the TaN recipe with the interface otherwise fixed (P-3).

**Strongest reading.** Something specific to the TaN recipe or stack, material or interface, raises the loss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 5; paper: Sec. IV.A; C-001
- **Would settle it:** Resonators on TaN seeds grown at several N2 fractions and pressures, with composition measured.
- **Summary:** The two nitrides were not made alike, so interface effects are not isolated from the TaN recipe.

### F-06: Lattice mismatch argument

**Claim (verbatim).** "This mismatch is even more pronounced for cubic TaN with respect to Ta." (Sec. II.E, p.8)

**Internal evidence.** Table 1 compares a(TaN) 4.336 and a(TiN) 4.241 with a(Ta) 3.306 Å, fcc against bcc. No in-plane orientation relation is measured or assumed.

**Literature.** Established crystallography: mismatch depends on the matched planes and directions. For a 45° cube relation a/√2 gives -7 % (TaN) and -9 % (TiN) against Ta, the reverse ordering; for Ta(110) on nitride(111) the near-neighbour spacings give other values.

**Alternatives.** Deposition stress, N uptake.

**Standard practice.** Pole figures or TEM diffraction to fix the relation.

**Strongest reading.** Both nitrides differ structurally from bcc Ta, more than Nb does. The TiN/TaN difference is assigned in Sec. III to nitride-specific chemistry and ion effects, not to mismatch, so no conclusion depends on the ordering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Determine the orientation relationships and compute mismatch from them.
- **Summary:** Comparing cubic constants without an orientation relation does not give the mismatch.

### F-07: TaN intermixes

**Claim (verbatim).** "TaN as a compound comprising Ta (the material of the layer above), is prone to form intermixing layers and graded interfaces" (Sec. II.E, p.9)

**Internal evidence.** The paper's EELS shows no significant intermixing.

**Literature.** The publisher page of [53] could not be reached; the abstract (C-008) concerns phases and hardness.

**Alternatives.** Not applicable.

**Standard practice.** Line profiles are mentioned as not shown.

**Strongest reading.** Undetermined.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S8
- **Would settle it:** Show the EELS line profiles and quote the passage of [53] relied on.
- **Summary:** Cited source could not be read; its abstract says nothing about intermixing.

### F-08: TiN epitaxy, TaN needs buffer

**Claim (verbatim).** "TiN has been demonstrated to grow epitaxially and reproducibly on silicon substrates, while TaN often requires a TiN buffer layer to achieve high crystalline quality" (Sec. II.E, p.9)

**Internal evidence.** The paper shows no epitaxy of its own room-temperature seeds.

**Literature.** [55] abstract: epitaxial TaN on Si with a TiN buffer, by pulsed laser deposition (C-009); [54] could not be read.

**Alternatives.** Not applicable.

**Standard practice.** Different growth method and conditions.

**Strongest reading.** Epitaxial TaN has been grown using a TiN buffer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** XRD pole figures of the paper's own seeds.
- **Summary:** [55] shows epitaxial TaN on a TiN buffer by laser deposition, not by sputtering at room temperature.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03
- Registry changes made in this phase: none
