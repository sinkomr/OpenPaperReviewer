# Group D: Flat-band assignment and mechanism

### D-01: calculated flat band at K

**Claim (verbatim).** "What is most striking about the surface band structure of the monolayer kagome termination is the appearance of a small and detached flat band of minority-spin character at K̄, very close to EF." (Sec. II B, Fig. 3c-f)

**Assessment (internal evidence, literature, alternatives, practice; P-12).** Fig. 3e shows a narrow detached minority band at K̄ within about 10 meV of E_F and Fig. 3f the disks at K̄ and K̄′. Functional, slab thickness and k-mesh are in the absent Appendix B, so the calculation cannot be repeated; the output shown does support the statement. Figure momentum axes correspond to k/2π (|K| = 4π/3a = 2π × 1.25 nm⁻¹).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f
- **Summary:** The slab calculation shown has such a band.

### D-02: surface localization

**Claim (verbatim).** "and is confined to the surface layer." (Abstract)

**Assessment (internal evidence, literature, alternatives, practice; P-12).** The band carries heavy surface weight in Fig. 3e, and rhombohedral drumhead theory predicts localization on the outer layer near the zone corner [C-005]. No layer-resolved weight is shown; localization weakens toward the disk edge in any drumhead state. This is a calculated property, not measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; C-005
- **Summary:** The surface projection and drumhead theory support it for the calculation.

### D-03: peak taken as a flat band

**Claim (verbatim).** "show that it indeed hosts a flat band near the Fermi energy, which is manifested as a sharp peak in the differential tunneling conductance." (Abstract)

**Assessment (internal evidence, literature, alternatives, practice; P-5, P-9).** The peak is established (C-01). dI/dV on one termination does not measure dispersion or momentum; a defect resonance, a van Hove singularity or another surface state would also give a peak. The body itself says "We tentatively assign" before the field data. The field response (E-02, E-03) and DFT raise the plausibility but are not momentum-resolved. Tunnelling into K̄ states is suppressed: with κ ≈ 1.1 Å⁻¹ and k = 0.78 Å⁻¹, exp[−2(√(κ²+k²)−κ)·5 Å] ≈ 0.08, so visibility is possible but not a given. Established: a near-E_F peak consistent with the calculated flat band.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II B ("We tentatively assign"); Figs. 3-5
- **Would settle it:** Quasiparticle-interference imaging or photoemission showing states near K̄ with little dispersion; spatial and termination controls.
- **Summary:** STM shows a peak; flatness and momentum come only from calculation.

### D-04: mechanism of flattening

**Claim (verbatim).** "First-principles slab calculations reveal, however, that this band is flattened not by the destructive interference of intralayer hopping, but by interlayer hopping between rhombohedral-stacked kagome planes in Fe3Sn2" (Abstract)

**Assessment (internal evidence, literature, alternatives, practice; P-5, P-12).** The TB model (Fig. 6) and the theory cited [C-005, C-007] show that rhombohedral stacking can flatten surface bands. No calculation shown switches off or scales interlayer hopping in the Fe3Sn2 slab, or decomposes the DFT band, so "reveal" is stronger than what is shown. The model uses uniform ABC stacking, whereas the crystal has AA′BB′CC′ bilayers separated by Sn2 layers, and the surface Fe3Sn layer couples to the next kagome layer across Sn2. The remote frustrated bands (D-05) make a frustration origin unlikely. Established: the calculated band is consistent with a rhombohedral drumhead state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1e, 3e, 6; C-005; C-007
- **Would settle it:** A slab calculation or Wannier model in which interlayer hoppings are scaled or removed and the band is tracked.
- **Summary:** DFT shows a band; the interlayer mechanism is inferred by analogy with a simplified model.

### D-05: remnant frustrated bands

**Check.** Consistent with Fig. 3d along the plotted path.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Fig. 3d shows the remnant bands near +1.0 and −0.9 eV, dispersive.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
