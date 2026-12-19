# Group A: Samples and preparation

### A-01: Cooling-rate estimate

**Check.** Eqs. 1-3 (p. 5) give "≈ 2800 K/s" for the cooling of the melt; the paper says "we will not reproduce the algebraic calculations here", Eq. 3 is written as a spatial gradient (∂T/∂l) with units of K/s, and the thermal conductivity of Cu is quoted as 3.8 J/cm²°C (as typeset). The value is of the order that the Cu-Nb literature associates with fast quenching (cooling rates ≳ 1000 °C/s, [C-005], abstract only), so an order of magnitude is plausible, but nothing here lets a reader check the number, and nothing later uses it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Eqs. 1-3; C-005
- **Would settle it:** the algebra of Eq. 3 with the assumed drop time and contact area, or a measured cooling curve.
- **Summary:** An order-of-magnitude estimate is plausible but its derivation and units are not given.

### A-02: Regular grain spacing

**Claim (verbatim).** "the distribution of Nb grains in the copper matrix is quite adequate, as there is a very good regularity in the spacing between the grains of Nb in the Cu matrix" (p. 6)

**Internal evidence.** Asserted. The images and statistics are said to be in Ref. [16]; the v2 captions read "Shown in Ref. [18]" with no image (pp. 5-7). In v1, the SEM of Cu20wt%Nb-11-02 (v1 Fig. 6, ×650, 20 μm bar) shows grains of roughly 3-7 μm at spacings that vary from touching pairs to about 15 μm, with visible clusters; the Cu10wt%Nb image (v1 Fig. 4, ×6000) shows clumps of touching spheres. No spacing distribution is given.

**Literature.** [16] could not be opened (Phase 4 file ref_16).

**Alternatives.** Random dispersion with clustering gives the same type of image; nothing quantifies regularity.

**Standard practice.** A claim of regular spacing is normally backed by a nearest-neighbour distribution or a pair-correlation function (P-15, P-19).

**Strongest reading.** Nb particles are dispersed in Cu without a stated measure of regularity; the images in v1 suggest an irregular, partly clustered arrangement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5-7; v1 Figs. 4, 6
- **Would settle it:** a spacing distribution from scale-calibrated SEM sections in several planes.
- **Summary:** Regular spacing is asserted without a distribution, and the v1 images look irregular; the interference argument needs one area.

### A-03: Nanometric Nb grains

**Claim (verbatim).** "nanometric Nb precipitates" (Title "Nano-Nb"; Abstract; p. 3)

**Internal evidence.** The paper's own sizes are micrometre-scale: D_m > 2.2 μm (p. 6), ⟨D_m⟩ ≈ 1.0475 μm (p. 33) and "smaller dimensions than 1 μm" (captions, pp. 5-7). In v1 the Cu20wt%Nb section shows grains of about 3-7 μm (v1 Fig. 6, ±1 μm) and the Cu10wt%Nb surface spheres of about 0.5-1.5 μm (v1 Fig. 4). No size quoted or shown is below 100 nm.

**Literature.** The paper's coherence length (≈ 122-143 nm, Eqs. 8-10) is itself of the order of 10² nm, so grains of 1-5 μm are not at the nanoscale in the sense that matters for the physics claimed.

**Alternatives.** Not applicable (a size).

**Standard practice.** A size claim is backed by a size histogram with a scale-calibrated image (P-15, P-16).

**Strongest reading.** Nb particles of sub-micrometre to several-micrometre diameter. The size of 1.0475 μm on p. 33 is derived from the oscillation period, not measured (Eq. 62).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, p. 33, captions pp. 5-7
- **Would settle it:** a calibrated grain-size histogram of both samples.
- **Summary:** The stated sizes are micrometre-scale, so "nanometric" holds only in the narrower sense of sub-micrometre to micrometre grains.

### A-04: Microstructure numbers

**Claim (verbatim).** "d m 1.2 μm, where d mis the distance between grains. ... D m >2.2 μm, where D m >¿is the mean diameter of Nb grains. ... ρ 1.785 grain/ μ m2" (p. 6)

**Internal evidence.** The three values cannot all hold. A density of 1.785 μm⁻² gives a mean centre-to-centre spacing of 1/√ρ ≈ 0.75 μm, smaller than the stated grain diameter (> 2.2 μm), and grains of 2.2 μm at that density would cover about 680 % of the area. If d_m is an edge-to-edge distance, centre spacing is ≥ 3.4 μm and ρ ≤ 0.09 μm⁻². Nb at 20 wt% is about 21 vol% (8.57 and 8.96 g/cm³); at ρ = 1.785 μm⁻² that fraction implies a grain diameter of about 0.38 μm. The v1 image of the same sample (v1 Fig. 6, scale bar 20 μm, field about 190 × 140 μm) shows a few hundred grains, a density near 10⁻² μm⁻², about 150 times below 1.785 μm⁻², with spacings of several μm. In the PDF the relation sign before d_m and ρ is missing (read here as "="), and D_m is printed with ">".

**Literature.** [16] not opened.

**Alternatives.** ρ might be defined per unit area of a different object, or d_m might be a nearest-surface distance; the paper does not say.

**Standard practice.** Definitions, counts and the area examined should accompany a microstructure statistic (P-15, P-19).

**Strongest reading.** Nothing consistent can be extracted from the three numbers as printed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** the definitions and the image-analysis output behind the three numbers.
- **Summary:** The stated spacing, grain size and density are mutually inconsistent; the spacing is used in the check of the interference period.

### A-05: Sizes restated in the conclusion

**Check.** The conclusion (p. 33) gives "⟨D_m⟩ ≈ 1.0475 μm" as the size of the precipitates obtained, but this number is the junction diameter inferred from the oscillation period (Eq. 62), not a measured grain diameter, and it conflicts with D_m > 2.2 μm on p. 6.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, p. 33, Eq. 62
- **Would settle it:** reporting measured grain sizes separately from the inferred junction size.
- **Summary:** A derived junction size is reported as a measured grain size and disagrees with p. 6.

### A-06: Annealing and "ideal dispersion"

**Check.** Sec. II.I states a hold of "one to two hours" at 1100 °C (p. 6), the conclusion "48 hours" (p. 33); 1100 °C is above the quoted Cu melting point of 1083 °C. The stated aim, "ideal dispersion", is asserted; the same paper reports that Nb migrates to the surface (A-07).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 6, 33
- **Would settle it:** the actual anneal schedule and SEM before and after it.
- **Summary:** The anneal time differs between sections and the ideal dispersion is not shown.

### A-07: The "cocoon effect" determines the properties

**Claim (verbatim).** "Of course, the “cocoon effect” is determinant in the effective granular properties of the samples Cuxwt%Nb, because there is migration of large amounts of Nb to the outside the meltedCuxwt%Nb mass amount." (p. 9)

**Internal evidence.** The paper reports that Nb migrated to the outside of the melted mass and "involved" it in "a thin Nb film" (pp. 4-5, photos and SEM not in v2). The statement that this effect determines the granular properties is asserted. The strips for the superconducting measurements were prepared from the cut and polished pieces (p. 5), which may have removed the outer film; the paper does not say whether any of it remained on a measured strip, and no check of where the current flows, such as comparing strips with and without the outer layer, is described.

**Literature.** Roberge and Fihey (C-005, abstract only) found that superconductivity in Cu-rich Nb alloys follows continuous niobium chains, with proximity coupling contributing little.

**Alternatives.** A connected Nb shell or network can carry a supercurrent and produce two-step magnetic transitions; nothing in the paper excludes it.

**Standard practice.** An effect said to be decisive is tested, for example by measuring before and after removing the surface layer (P-6, P-26).

**Strongest reading.** Nb migration to the surface is reported; its influence on the electrical properties is stated and not tested, and it is a candidate alternative path for the supercurrent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4-5, 9; C-005
- **Would settle it:** transport and magnetization on a sample with the outer layer removed.
- **Summary:** The paper itself says a Nb surface film forms and is decisive, but never tests where the supercurrent flows.

### A-08: Cu dissolved in Nb as the reason for Tc = 8.2 K

**Check.** The reduction of Tc from 9.25 K to 8.2 K (1.05 K, p. 19) is attributed to Cu dissolved in Nb, with a quoted solubility of 0.07 wt% (p. 4). No composition of the grains is measured (EDS/EDX "will be showed elsewhere"). Other causes of a lowered Tc (interstitial impurities, strain, grain size, the proximity of Cu) are not discussed. The ± 2.02 K attached to Tc of pure Nb on pp. 4 and 29, cited to [1], is unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 4, 19-20
- **Would settle it:** EDS of the Nb grains and Tc of a pure Nb reference melted in the same furnace.
- **Summary:** A plausible cause is named without a measurement of the grain composition.

### A-09: Simple, reproducible route

**Check.** Two samples are reported out of more than 50 made (Table 1, p. 5: "exceeded 50"), and no replicate of either, no data for x = 3, 5, 15 wt%, and no spread of Tc or Ic between samples are shown. "Completely reproducible" is not supported by what is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, p. 33
- **Would settle it:** Tc and Ic for several samples of each composition.
- **Summary:** Reproducibility is claimed with data on two samples.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
