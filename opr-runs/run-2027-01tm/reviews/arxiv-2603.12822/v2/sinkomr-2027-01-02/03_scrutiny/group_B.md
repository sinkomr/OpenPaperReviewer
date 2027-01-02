# Phase 3: Group B, Structure and composition

### B-01: Laue pattern

**Check.** Fig. 3c shows compact, unsplit spots and a calculated (010) pattern. It probes one illuminated region of one crystal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Spots are compact and unsplit at the resolution of the reproduced image; the (010) orientation matches.

### B-02: Phase purity by powder XRD

**Check.** No unindexed peak is visible. The difference curve has large excursions near 12.2, 25.4, 49.5 and 50.2° (intensity mismatch, possibly preferred orientation, not discussed); GOF 2.30 = 8.79/3.83 recomputes. The sensitivity limit for minor phases is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Table I
- **Summary:** No unindexed peak is visible; residuals at strong reflections are intensity misfits at indexed positions.

### B-03: Lattice constants

**Check.** Ref. [26] (preprint) gives a = 3.9813, b = 14.5053, c = 13.7030 Å for flux crystals [C-002]; the paper's values differ by 0.13, 0.15 and 0.19 % (volume 0.48 %), and come from powder data against single-crystal data there. V and density recompute from a, b, c (Z = 4: 6.092 g/cm3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; C-002
- **Summary:** Within 0.2 % of ref. [26] in each axis.

### B-04: Cmcm phase with excellent crystallinity

**Claim (verbatim).** "Comprehensive morphology, structural and chemical characterizations, including scanning electron microscopy, Laue backscattering and Rietveld refinement, confirm a high-purity Cmcm phase with excellent crystallinity" (abstract; §IV)

**Internal evidence.** Powder refinement (B-02), Laue (B-01) and a face scan showing only (0k0) reflections (Fig. 3e) agree. The rocking-curve evidence (B-05) and the Wyckoff labels (B-09) do not affect this.

**Literature.** Cmcm is the established ZrTe5 structure [C-002][C-006].

**Alternatives.** A minor phase below the powder-XRD limit cannot be excluded.

**Standard practice.** Adequate for a tier-1 identification.

**Strongest reading.** As written, with 'excellent' a qualitative judgement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-e; Table I
- **Summary:** XRD, Laue and (0k0) reflections agree on single-phase, oriented Cmcm ZrTe5.

### B-05: Rocking curve and mosaicity

**Claim (verbatim).** "The X-ray rocking curve of the (020) peak displays a full-width at half-maximum (FWHM) of only 0.06◦, confirming the exceptional crystalline mosaicity of the synthesized samples" (§III.B; Fig. 3e inset)

**Internal evidence.** The inset x-axis runs 12.0–12.3° on the panel's 2θ axis. Bragg's law for d = b/2 = 7.264 Å and λ = 1.5418 Å gives 2θ = 2 asin(1.5418/14.528) = 12.18°, where the peak sits. A rocking curve scans ω about θ ≈ 6.09° with the detector fixed. The instrument listed is a powder diffractometer.

**Literature.** No source given.

**Alternatives.** The trace is probably a θ–2θ peak, whose width reflects instrumental resolution and d-spacing spread, not mosaic tilt. The axis could instead be mislabelled or the ω values offset; the paper does not say.

**Standard practice.** Mosaic spread needs an ω scan with stated optics and instrument resolution (P-12). The trace has few points across the peak.

**Strongest reading.** A narrow (020) reflection, about 0.06° wide on the plotted axis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; §II.B
- **Would settle it:** The ω scan itself, with scan type, optics and instrumental width.
- **Summary:** The inset is plotted against 2θ near the (020) Bragg angle, which is not an ω rocking scan.

### B-06: EDS stoichiometry

**Check.** 83.19/16.81 = 4.949. No uncertainty or number of crystals is given; ref. [26] quotes 1 : 4.98 ± 0.17 for flux crystals by EDS [C-002], which indicates the scale of the error. The claim does not, and could not, show stoichiometry at the level that sets a 10^17 cm−3 carrier density (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g; C-002
- **Summary:** 83.19/16.81 = 4.95; 'near ideal' is right within EDS precision.

### B-07: Uniform element distribution

**Check.** The maps (panel f in the figure, cited as 3(g) in the text) show no visible clustering. Field of view is not stated; homogeneity is shown only at that scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** Maps show no clustering at the imaged scale.

### B-08: ZrTe3 unit described as a tetrahedron

**Check.** Ref. [14] (preprint) describes 'Trigonal prismatic chains of ZrTe3' [C-006]; [34] likewise calls the chains prismatic [C-003]. Fig. 3a shows chains consistent with that.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-006; C-003
- **Would settle it:** Wording correction: trigonal prism.
- **Summary:** The ZrTe3 units are trigonal prismatic chains.

### B-09: Wyckoff labels in Table I

**Check.** Table I gives Te(3) and Zr as 4e with coordinates (0, y, 0.25). In Cmcm that position is 4c; 4e is (x, 0, 0). Ref. [26] lists 'Zr and Te1 atoms at 4c (0, y, ¼) sites' [C-002]. The coordinates themselves are consistent with the known structure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table I; C-002
- **Would settle it:** Correct the labels and check the refinement input.
- **Summary:** A (0, y, 1/4) site in Cmcm is 4c, not 4e.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
