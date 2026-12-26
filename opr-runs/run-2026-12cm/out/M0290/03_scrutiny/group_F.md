# Scrutiny, group F: DFT calculations

### F-01: Bands of all four 2+ models cross EF, strongly along Γ–A

**Check.** All four 2+ panels of Fig. 4 have dispersive bands crossing EF along Γ–A. This is a statement about the chosen models (PBE-D3 geometry, PBE0 bands); Co2+ used relaxed optimisation thresholds, and the Table S1 spin search was not available.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Bands of all four 2+ models cross EF, strongly along Γ–A.

### F-02: In-plane bands of Ni2+ cross EF; the other three 2+ models show small separations

**Claim (verbatim).** "in-plane they behave as very narrow-gap semiconductors, but out of plane they are metals with strong band dispersion." (p. 11, Fig. 4)

**Internal evidence.** On Γ–M–K–Γ, several Ni2+ bands cross the Fermi level. Fe2+, Co2+ and Cu2+ show small in-plane separations (for Cu2+ about 0.06 eV, with the upper band touching EF at Γ; read from the plot).

**Literature.** Not applicable.

**Alternatives.** Plot resolution; zooming at 450 dpi does not remove the Ni crossings.

**Standard practice.** P-9.

**Strongest reading.** The description holds for Fe2+, Co2+ and roughly Cu2+, not for Ni2+, so not for all four.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Band plots on an expanded energy scale with in-plane gaps tabulated.
- **Summary:** Ni2+ bands cross EF in plane; Fe2+, Co2+ and Cu2+ show small in-plane separations, so the description fails for Ni.

### F-03: Plotted gaps agree with the quoted values

**Check.** Fig. 4 reads about 1.9 eV (Co3+), 1.9 eV (Fe3+) and 0.72 eV (Cu+), within 0.1 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Plotted gaps agree with the quoted values.

### F-04: Conduction bands are flat; several valence bands disperse by about 1 eV out of plane

**Claim (verbatim).** "band morphology indicating large effective masses." (p. 11, Fig. 4)

**Internal evidence.** Co3+ and Cu+ valence bands fall by about 1 eV from Γ to A. No effective masses are computed.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** P-9.

**Strongest reading.** Flat in-plane bands and flat conduction bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Tabulated effective masses by direction.
- **Summary:** Conduction bands are flat; several valence bands disperse by about 1 eV out of plane.

### F-05: Ni3+ is metallic like Ni2+

**Check.** Both Ni panels show bands crossing EF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Ni3+ is metallic like Ni2+.

### F-06: Na+ and the electron count change together, so the structural cause is not isolated

**Claim (verbatim).** "presence of Na+ counterions disrupt this interaction, leading to semiconducting behavior in all metals except Ni." (pp. 11–12)

**Internal evidence.** The +3 (+1) models add Na+ and change the electron count and geometry at once.

**Literature.** Not applicable.

**Alternatives.** Band filling alone, or the Na-induced geometry, or both.

**Standard practice.** P-5.

**Strongest reading.** The Na-containing models are gapped (except Ni) and lack the dispersive out-of-plane bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Band structures with the geometry fixed and Na removed, or Na added without changing charge count.
- **Summary:** Na+ and the electron count change together, so the structural cause is not isolated.

### F-07: Figure S10 was not supplied

**Claim (verbatim).** "for Ni3+-THT, we have also found a metastable high-spin configuration, which exhibits half-metallic behavior" (p. 13)

**Internal evidence.** Evidence is Supplementary Figure S10 only.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-1.

**Strongest reading.** Not judgeable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** Figure S10 and Table S1.
- **Summary:** Figure S10 was not supplied.

### F-08: [31] is about quantum algorithms on qubits, not half-metals

**Claim (verbatim).** "Half-metals are desirable for applications as spin filters in quantum computing, and our prediction highlights the potential of organic crystals in quantum applications.[31,32]" (p. 13)

**Internal evidence.** No evidence in the paper.

**Literature.** [31] proposes quantum-circuit algorithms that project a spin wave function onto total-spin eigenstates [C-012, full text of the preprint]; it does not concern half-metals or spintronic spin filters. [32] was not opened beyond its record.

**Alternatives.** Not applicable.

**Standard practice.** None.

**Strongest reading.** A half-metal would be of interest for spintronics.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-012
- **Would settle it:** A source on half-metallic spin filtering for quantum devices.
- **Summary:** [31] is about quantum algorithms on qubits, not half-metals.

### F-09: The plotted gap is about 0.23 eV

**Check.** Fig. 5c shows a gap of 0.23 ± 0.01 eV. It holds for one 1:1 ordering with relaxed thresholds and a 1×1×2 optimisation grid, not for the measured 70:30 ratio; the paper presents it as indicative.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Summary:** The plotted gap is about 0.23 eV.

### F-10: Only the in-plane conduction band is clearly more dispersive than in Fe3+; out of plane it is less

**Claim (verbatim).** "the enhanced band dispersion suggests smaller carrier effective masses, highlighting the potential for efficient band-like charge transport." (p. 13; Fig. 5; Conclusions)

**Internal evidence.** Read from the plots (± 0.02 eV). In plane (Γ–M–K–Γ): conduction-band width about 0.06 eV mixed against under 0.01 eV Fe3+; top valence band 0.03 against about 0.1 eV. Γ–A: conduction about 0.02 against about 0.3 eV (the mixed conduction band spans about 0.07 eV or more only if the L and H points are included). The paper does not say whether the two cells and k-paths are equivalent, which the Γ–A comparison would need. No effective masses are computed, and the two figures differ fivefold in energy scale.

**Literature.** Not applicable.

**Alternatives.** Visual impression from the expanded scale of Fig. 5c.

**Standard practice.** P-9.

**Strongest reading.** Electrons in plane would be lighter in the mixed model; the other frontier directions are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fe3+ panel; paper: Fig. 5c
- **Would settle it:** Effective-mass tensors for both frontier bands of Fe3+ and Fe2+/3+ models.
- **Summary:** Only the in-plane conduction band is clearly more dispersive than in Fe3+; out of plane it is less.

### F-11: Only Fe was modelled in a mixed state, and XPS reports no mixed valence in the other three

**Claim (verbatim).** "in the presence of mixed-valence ions, most of the M-THT MOFs can acquire a narrow-gap semiconductor character." (p. 14)

**Internal evidence.** A mixed-valence calculation exists for Fe only. p. 5 reports Co, Ni and Cu as 2+.

**Literature.** [14] found iron unusual among metals in promoting conductivity through mixed valence, in other MOF families [C-006], which argues against carrying the Fe result over.

**Alternatives.** Disorder, grain boundaries or ligand oxidation could account for activated transport in Co, Ni, Cu.

**Standard practice.** P-4, P-5, P-7.

**Strongest reading.** An ordered 1:1 Fe2+/3+ model is a narrow-gap semiconductor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13; paper: Fig. 1c
- **Would settle it:** Mixed-valence calculations for Co, Ni and Cu, with experimental evidence that they are mixed-valent.
- **Summary:** Only Fe was modelled in a mixed state, and XPS reports no mixed valence in the other three.

## Group F summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01, F-09, F-10, F-11
- Registry changes made in this phase: none
