# Group D: Slab calculations

### D-01: relaxation changes little

**Claim (verbatim).** "show minimal geometry changes for the shifted stack, and notably only a 0.05 Å outward relaxation of the interlayer spacing compared to bulk" (III.C)

**Internal evidence.** One number, with no table of coordinates, no value per functional (two were used), and no Td slab value for comparison. Relaxation was scalar-relativistic with fixed lattice vectors.

**Literature.** Not needed.

**Alternatives.** A surface layer relaxes outward in any slab, so comparison with bulk mixes surface and stacking effects.

**Standard practice.** Report both functionals and the unshifted slab (P-2).

**Strongest reading.** The calculated spacing of the shifted layer changes by about 0.05 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: II, III.C
- **Would settle it:** relaxed coordinates for both slabs and both functionals.
- **Summary:** The number is stated but its comparison basis is not shown.

### D-02: more dispersive surface band in the shifted slab

**Claim (verbatim).** "the shifted slab configuration shows much higher dispersion in the Γ − Y direction." (III.C)

**Internal evidence.** Reading the embedded band panels: the highlighted shifted band runs from about -85 meV (ky = 0) to -10 meV (ky = 0.2 1/Å), about 75 meV. The highlighted Td dots run from about -33 to 0 meV, about 35 meV. The unrelaxed geometry and the rule for highlighting bands are not discussed; layer weight is not plotted.

**Literature.** No prior calculation of this shift was found.

**Alternatives.** With two surfaces in the slab, only one of which is shifted, the choice of highlighted state matters; Fig. 4g shows weight on the top layers, which helps.

**Standard practice.** Surface-projected bands (P-16).

**Strongest reading.** As written, for the highlighted states of an unrelaxed slab along Γ-Y.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted calculation shows about twice the Γ-Y variation.

### D-03: broadened and shifted peak

**Claim (verbatim).** "This particularly broadens and shifts the previously prominent sharp peak near EF ." (III.C)

**Internal evidence.** No calculated density of states or LDOS is shown for either slab. The Γ-Y bands alone do not give a DOS: kx dispersion, other states and tunnelling matrix elements enter. In both calculations the highlighted band flattens near ky = 0.2-0.25 1/Å at about -10 to 0 meV, where a 1D-like band would still give a DOS peak just below EF.

**Literature.** Not needed.

**Alternatives.** A suppressed peak could come from loss of surface weight, tip coupling or a different termination.

**Standard practice.** Compare slab LDOS for both geometries with STS (P-16).

**Strongest reading.** The shifted-slab band spreads over a wider energy range along one direction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: III.C, Fig. 4d, h
- **Would settle it:** calculated surface-layer LDOS for both slabs over both momentum directions.
- **Summary:** The effect on the peak is asserted; no DOS was calculated or shown.

### D-04: state spans the top two layers

**Check.** Fig. 4c, g show weight mainly on the top two layers with little on the third. The plotted quantity is signed (two colours) and unnamed, and no isovalue is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The isosurfaces show this qualitatively.

### D-05: 2D character bridging two layers

**Claim (verbatim).** "the change in stacking order creates a 2-dimensional character that bridges the two layers." (III.C)

**Internal evidence.** Fig. 4c, g are views of the b-c plane only, so they cannot show how the state extends along a. By eye, the Td isosurfaces (4c) already connect across b and between the two top layers at least as much as the shifted ones (4g). The plotted quantity has positive and negative lobes, so it is not a charge density as captioned; no isovalue, k point or normalization is given. Nothing quantifies dimensionality (no kx dispersion, hopping or layer-resolved weight).

**Literature.** No source addresses this geometry.

**Alternatives.** The larger Γ-Y dispersion can follow from changed interlayer hopping phases or overlap without any change of "dimensionality".

**Standard practice.** Layer- and direction-resolved analysis (P-16).

**Strongest reading.** The real-space distribution of the chosen state differs between the two slabs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4c, g
- **Would settle it:** bands along kx for both slabs and a quantitative layer and in-plane decomposition of the same state.
- **Summary:** The figures show a difference, not a demonstrated 2D, bridging character.

### D-06: coupling character changes, strength hardly

**Claim (verbatim).** "the lateral displacement alters the character of the local interlayer coupling, with minimal influence on coupling strength" (III.C)

**Internal evidence.** "Strength" rests on the spacing result (D-01), not on any computed coupling; "character" rests on Fig. 4c, g (D-05).

**Literature.** Not needed.

**Alternatives.** Lateral shifts at fixed spacing change Te-Te overlaps and so can change coupling matrix elements.

**Standard practice.** Compare interlayer hoppings from the Wannier model, which the authors built.

**Strongest reading.** Interlayer spacing changes little and the state changes shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: III.C
- **Would settle it:** Wannier interlayer hoppings for both geometries.
- **Summary:** Coupling strength and character are inferred, not computed.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
