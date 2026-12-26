# Phase 3, Group A: Samples, cleavage and termination assignment

### A-01: crystal quality

**Check.** Only the growth method is stated; "high-quality" rests on characterisation in [37], which was not supplied (no XRD, composition, residual-resistivity or rocking-curve data in the main text). The main text does not report the number of crystals or their size.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 Methods, characterisation deferred to [37]
- **Would settle it:** the XRD pattern and composition analysis of the crystals used.
- **Summary:** quality is asserted; the characterisation is in unavailable supplementary material.

### A-02: two classes of FS patterns

**Claim (verbatim).** "we reproducibly observed two distinct classes of Fermi-surface (FS) patterns after cleaving different samples." (p. 2)

**Internal evidence.** Fig. 1(c) and 1(e) show one map of each class: a small two-lobed pocket at Γ′ (extent about ±0.1 Å⁻¹) at 85 eV and a ring of radius about 0.45 ± 0.05 Å⁻¹ at 88 eV, on different cleaves. The two maps differ clearly. "Reproducible across multiple cleaves and samples" has no count and no second example of either class.

**Literature.** none needed.

**Alternatives.** The maps use different photon energies (85 and 88 eV, so different k_z by a few tenths of π/c) and different matrix elements; the classes could in part reflect k_z or light-polarisation geometry. At normal emission with V0 = 15 eV (the paper's Fig. S2 estimate) and a work function of about 4.5 eV (assumed), k_z = 0.512·√(E_kin+V0) Å⁻¹ gives 5.006 Å⁻¹ at 85 eV and 5.084 Å⁻¹ at 88 eV, a shift of about 0.08 Å⁻¹; the ring and pocket differ by far more than that, so the existence of two classes is plausible; the paper does not show the classes at a common photon energy.

**Standard practice.** Report the number of cleaves per class and show both at a common photon energy (P-19, P-21).

**Strongest reading.** Two different low-energy FS patterns were measured on different cleaves; their reproducibility is stated but not documented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,e), p. 2; no cleave count
- **Would settle it:** maps of both classes at one photon energy, with the number of cleaves per class.
- **Summary:** two patterns are shown; "reproducibly" has no numbers and the maps use different photon energies.

### A-03: assignment to As1 and CeAs2 terminations

**Claim (verbatim).** "Two distinct surface electronic structures are assigned to the As1 and CeAs2 terminations through their characteristic Fermi-surface geometries and termination-specific calculations." (Abstract)

**Internal evidence.** The assignment is a binary choice between two calculated FS images (Fig. 1d,f) for two measured FS images (Fig. 1c,e). The text says the calculated contours "capture characteristic differences … providing a self-consistent basis" (p. 2); the paper calls the basis self-consistent, not decisive. By eye (300 dpi page, ±0.05 Å⁻¹): the measured As1 map is a small pocket of extent about 0.1 Å⁻¹ at Γ′, whereas the calculated As1 map (1d) has a central pocket of about 0.25 Å⁻¹ and large arcs reaching the zone boundary that the measured map lacks (the text calls them "additional weaker features"). The measured CeAs2 ring of radius about 0.45 Å⁻¹ (1e) has no evident counterpart ring in the calculated CeAs2 map (1f), which has nested squares inside about 0.3 Å⁻¹ and large arcs. The calculation treats Ce 4f as core and applies termination-specific rigid energy offsets whose size is not given and which were chosen to "align the reference bands" (p. 2), so the energy at which the FS is evaluated is itself a fitted quantity; a free offset in each of the two comparisons weakens a two-way discrimination. No probe independent of the fit identifies the surface layer (core-level intensity ratios, photon-energy-dependent surface/bulk weights, STM or LEED), and the supplementary photon-energy evidence (Figs. S2, S3) was not supplied. The paper states that "individual bands need not all be purely surface localized".

**Literature.** Termination-resolved ARPES on a Kondo/topological system is established practice [16] (Kim et al., SmB6; C-007, record only, not opened). The paper's own citations [24, 36] concern HAXPES surface sensitivity, not termination identification (A-06).

**Alternatives.** (1) The labels are swapped (the pocket belongs to the CeAs2 surface and the ring to the As1 surface). (2) Both maps come from one termination at different k_z and different cleave quality (surface disorder, Bi-flux residue). (3) A reconstructed or partially covered surface. The paper excludes none of these by measurement. Strongest reply for the authors: the near-E_F Ce 4f weight appears only on the class labelled CeAs2, where Ce is the top layer (Fig. 3b vs 3d). Answer: the paper's own text says that on As1 "resonance enhances the Ce-derived emission at higher binding energy" (p. 4), and the band near −0.25 eV is strong on both classes, so Ce emission is present on both and the contrast is not a Ce-top versus Ce-buried difference. It shows that the classes differ physically; it does not select the labelling.

**Standard practice.** An independent termination probe (core-level ratios, photon-energy-dependent surface/bulk weights, STM), stated offsets, and a quantitative FS-contour comparison (P-26, P-2).

**Strongest reading.** Two distinct surface spectral classes exist, and a calculation of the two possible terminations gives a plausible, qualitatively matching but not uniquely discriminating, assignment (with the labelling not independently confirmed).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c–f), p. 2 ("self-consistent basis", offsets not given); p. 4 (Fig. 3a,b text); C-007
- **Would settle it:** an independent surface-sensitive termination identification (core-level or photon-energy-dependent intensity ratios, STM) and the calculated FS at the measured photon energy with the offsets stated.
- **Summary:** two classes exist, but the As1/CeAs2 labels rest on a qualitative match with free offsets and no independent probe.

### A-04: same rigid offset

**Check.** The offset is described only in words ("rigid energy offsets … to align the reference bands"); its value, the reference bands, and the energy at which each calculated FS is evaluated are not given. The sentence is a procedural statement; it cannot be checked without [37].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, offsets not stated in the main text
- **Would settle it:** the offset values and the bands used to set them.
- **Summary:** the main text never gives the offset values it says were applied.

### A-05: cleavage at the weak interface

**Claim (verbatim).** "The relatively weak bonding between the Ce-containing block and the As1 square-net layer favors cleavage at this interface, exposing either an As1 or a CeAs2 termination." (p. 2)

**Internal evidence.** Fig. 1(a) draws the cleavage plane; no bond-strength, cleavage-energy or fracture analysis is shown.

**Literature.** none opened.

**Alternatives.** Cleavage could also occur elsewhere (e.g. between Cu and As2 layers), giving other terminations; the paper reports two surface classes but identifies them by calculation only (A-03).

**Standard practice.** A calculated cleavage energy for the candidate planes; routine for a layered compound, optional for the claim.

**Strongest reading.** The As1 layer is a plausible cleavage plane; it is stated, not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1(a), no cleavage-energy evidence
- **Would settle it:** the calculated cleavage energies of the candidate planes.
- **Summary:** a plausible but unsupported structural expectation.

### A-06: HAXPES sensitivity [24, 36]

**Claim (verbatim).** "Previous hard x-ray photoelectron spectroscopy (HAXPES) measurements highlighted the sensitivity of the Ce-derived electronic structure to the surface environment [24, 36]." (p. 2)

**Internal evidence.** Not applicable (citation).

**Literature.** Both records exist and match the cited text (Crossref: [24] Appl. Phys. Lett. 123, 201902 (2023); [36] J. Phys.: Conf. Ser. 2164, 012044 (2022); C-005, C-006). The publisher pages could not be opened in this run (HTTP 403 from the proxy), so the content of both is unverified. The titles ("Unusual spectral features in square-net based nonsymmorphic Kondo lattice system", "Electronic structure of a Kondo lattice system CeCuAs2") and the paper's own earlier line ("surface–bulk differences in the electronic structure and hybridization [24, 36]") are consistent with the statement, but I did not read either.

**Alternatives.** none relevant.

**Standard practice.** Cited work in the same material.

**Strongest reading.** Cannot be judged against the cited text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005; C-006
- **Would settle it:** reading the Ce 3d/4d HAXPES sections of [24] and [36].
- **Summary:** the cited records exist; their content was not opened in this run.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-02, B-03, B-04, B-05, C-01, C-05, D-04, D-05), A-02, A-04
- Registry changes made in this phase: none
