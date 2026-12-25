# Review of "Anisotropic Structural and Magnetic Response in Sm2Ir8Al31: Al-Sublattice Reconstruction upon Sm Substitution"

| | |
|---|---|
| Paper | arXiv:2610.36140v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports crystals of Sm2Ir8Al31, their average and superstructure, a comparison with UIr4Al15, and susceptibility, resistance and heat-capacity data. The structural work largely holds: the composition follows from the refined occupancies, the extra Al sits on a split site, and one Ir environment differs from the U compound far more than the other. The magnetic interpretation does not hold as written. The 45° susceptibility lies below both the 0° and 90° curves, which a tetragonal crystal in linear response cannot do, and the field-cooled and zero-field-cooled splitting below about 55 K is not discussed. Oxygen or other extrinsic sources are not excluded, so the feature is not shown to belong to the sample. That it has no sharp counterpart in heat capacity or resistance does hold.

**In plain language.** The paper's description of how the atoms are arranged is mostly well supported. Its magnetic measurements disagree with a basic symmetry rule for this kind of crystal. Until they are repeated with controls, the reported bump near 50 K should not be taken as a property of the material.

## 2. What the paper establishes

- A flux recipe that yields the crystals, with a dominant phase in powder (A-01, A-04).
- A P42/nmc average cell (B-01) and a √2 × √2 × 1 superstructure described by P-42(1)m (B-02, B-03); uniqueness of the space group is not tested.
- Split Al06/Al08 sites and an elongated Al07, giving Al30.8 (B-05, B-06, A-02). This recomputes from Table S2.
- A lattice larger than that of UIr4Al15 (C-01), with Sm-Ir1 3.1% longer than U-Ir1 and Sm-Ir2 only 0.3% longer (C-03).
- No step in lattice parameters between about 90 and 335 K (B-04), and no sharp anomaly in resistance or heat capacity (D-01, D-02, E-07).
- The plotted curves show the orientation pattern described (E-03), lower and broader than the reported UIr4Al15 step (E-04).
- The two compounds differ in Al arrangement and magnetic behaviour (E-06).
- The 50 K feature has no sharp heat-capacity or resistance counterpart, so it is not evidence of a bulk transition with large entropy (E-02, E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 50 K feature is not shown to be intrinsic, and the anisotropy is not quantified (E-01, E-02)

θ is measured from c toward a, so a tetragonal crystal must give χ(45°) = [χ(0°) + χ(90°)]/2. Digitised from the vector graphic of Fig. 4a (10⁻³ emu Oe⁻¹ mol⁻¹):

| T (K) | mean of 0° and 90° | measured 45° |
|---|---|---|
| 100 | 0.96-0.98 | 0.80-0.85 |
| 200 | 0.74-0.75 | 0.57-0.60 |
| 300 | 0.65-0.67 | 0.49-0.52 |

The FC step near 50 K is also much larger at 45° than this relation allows. Below about 55 K the 45° FC and ZFCW curves differ widely (2.28 against 1.70 at 20 K), which the text does not mention and which reversible thermal population of crystal-field levels would not produce. Condensed oxygen has a susceptibility jump at 43.8 K [C-002, C-003] that could contribute to the ZFCW rise near 40-49 K; it does not by itself explain the FC step down on warming or the splitting that persists to 2 K. No background, purge, specimen mass or repeat is reported. Real anisotropy may well be present (90° exceeds 0° by about 1.8 times at 20 K), and a ZFCW maximum appears at 0° as well as 45°, but the size of the anisotropy and the feature's origin are open. What stands is that the feature has no sharp counterpart in heat capacity or resistance (p. 10). **To resolve:** remeasure helium-purged, weighed, oriented crystals with a holder background, and require the tensor relation above 100 K.

#### I-3: The superstructure is attributed to Al alone (B-07)

Table S2 implies that some Ir sites sit up to about 0.1 Å from the average-cell positions (calculation made for this review, one best-fit origin), and the average-cell Ir1 displacement parameter is about 1.5 to 2 times those of the supercell sites derived from it. Ir scatters far more strongly than Al, so Ir shifts may carry much of the superlattice intensity. **To resolve:** refinements that let only Al, or only Ir, break the average symmetry.

#### I-4: "Chemical pressure" is not isolated (C-02)

The anisotropic difference from UIr4Al15 is clear, but ion size, 4f/5f character and Al content change together. The body says so (p. 8); the abstract does not. **To resolve:** a rare-earth series with measured Al content, or calculations that vary these separately.

## 4. Minor and cosmetic points

- The abstract and conclusion list lattice parameters among the quantities with no corresponding anomaly, but the data stop near 90-100 K (Fig. S2; p. 3; p. 9). Remove that item or measure from 10 to 100 K; heat capacity and resistance still carry the comparison (D-03).
- The Fig. S1 table swaps the Sm and Al labels, and its ±0.2 on normalised Al should be about ±1.3; EDS cannot tell Al30 from Al31 (A-03).
- The "less constrained environment" and electron-count explanations are not tested (C-04, C-05).
- The crystal-field and short-range-correlation explanation is a stated hypothesis (E-05).
- Sm ellipsoid anisotropy cannot be checked without displacement tensors (C-06).
- Refs 7-10 are zincide papers cited for Al20 cages (F-01); refs 37 and 38 appear to describe other absorption corrections than those named (F-02).
- Four sample names are used; density unit g/m³ should be g cm⁻³; Fig. S2 labels both series a; the contents list two "Figure S1"; the text cites "Tables 1 and 2" for S1 and S2; the Ir1 z esd 0.50266(17) looks like a misprint; per mole of what is not stated; the PXRD range differs between methods (15-85°) and figure.

## 6. References

Ref. 30 (arXiv:2610.01551) supports the structural numbers attributed to it; it also reports antiferromagnetism near 20 K in UIr4Al15, which this paper does not mention. Refs 32-34 were read as abstracts only: ref. 32 gives a crystal-field example in other rare-earth aluminides; refs 33 and 34 concern quadrupolar Pr physics and do not support the mechanism proposed for Sm.

## 7. Methods

Refinement statistics and occupancies are reported clearly and recompute. Gaps: no CIF, displacement tensors or absolute-structure test; magnetometry without background, mass or oxygen control; heat capacity without residuals or a non-magnetic reference; no data availability statement.

## 8. What would settle the open questions

1. Purged, background-subtracted magnetometry on several weighed, oriented crystals (smallest set for I-1).
2. Lattice data from 10 to 100 K.
3. CIF, Uij tables and restricted-model supercell refinements.
4. La analogue heat capacity and a crystal-field fit.
5. Wavelength-dispersive composition analysis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: crystals grown by Al flux | established |
| A-02: refined composition Al30.8 | established |
| B-02: √2 × √2 × 1 superstructure | established |
| B-03: describable in P-42(1)m | established |
| B-05: split and elongated Al sites | established |
| B-06: split sites account for extra Al | established |
| B-07: superstructure reflects Al ordering | established in part |
| C-02: chemical pressure gives anisotropic response | established in part |
| C-03: one Ir environment changes much more | established |
| D-01: no sharp resistance anomaly | established |
| D-02: no heat-capacity anomaly | established |
| E-01: direction dependence and 50 K anomaly | established in part |
| E-02: magnetic crossover rather than bulk transition | established in part |
| E-06: substitution restructures Al and changes magnetism | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | growth of the crystals | 1 | Supported |  | High |
| A-02 | refined composition Al30.8 | 1 | Supported |  | High |
| A-03 | EDS confirms 2:8:31 | 1 | Partially Supported | Minor | High |
| A-04 | majority phase in powder | 1 | Supported |  | Medium |
| B-01 | average cell | 1 | Supported |  | High |
| B-02 | √2 × √2 × 1 superstructure | 2 | Supported |  | Medium |
| B-03 | space group P-42(1)m | 2 | Supported |  | Medium |
| B-04 | smooth lattice parameters, 100-330 K | 1 | Supported |  | High |
| B-05 | split Al06, elongated Al07 | 2 | Supported |  | High |
| B-06 | origin of the extra Al | 1 | Supported |  | High |
| B-07 | superstructure attributed to Al ordering | 2 | Partially Supported | Major | Medium |
| C-01 | expanded lattice | 1 | Supported |  | High |
| C-02 | chemical pressure gives an anisotropic response | 2 | Partially Supported | Major | Medium |
| C-03 | one Ir environment changes much more | 2 | Supported |  | High |
| C-04 | less constrained Al environment | 2 | Unsupported | Minor | Medium |
| C-05 | Al stabilises a different electron count | 2 | Unsupported | Minor | High |
| C-06 | in-plane ellipsoids of Sm and Ir | 1 | Partially Supported | Minor | Medium |
| D-01 | no sharp anomaly in resistance | 1 | Supported |  | High |
| D-02 | heat capacity without anomaly | 1 | Supported |  | Medium |
| D-03 | no lattice-parameter anomaly corresponding to the 50 K feature | 2 | Unsupported | Minor | High |
| E-01 | direction dependence and a 50 K anomaly | 2 | Partially Supported | Major | Medium |
| E-02 | anisotropic magnetic crossover rather than bulk transition | 2 | Partially Supported | Major | Medium |
| E-03 | orientation in which the feature shows | 1 | Supported |  | High |
| E-04 | lower and broader than in UIr4Al15 | 1 | Supported |  | Medium |
| E-05 | crystal field, possibly with short-range correlations | 2 | Unsupported | Minor | Medium |
| E-06 | substitution can restructure Al and modify magnetism | 2 | Supported |  | Medium |
| E-07 | no conventional transition with large entropy | 1 | Supported |  | Medium |
| F-01 | RT2Al20 cages, refs 7-14 | 1 | Partially Supported | Cosmetic | Medium |
| F-02 | absorption-correction references | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., arXiv:2610.01551 | full_text | confirmed |
| C-002 | Cooper, Forró, Jánossy, arXiv:2303.00090 | full_text | confirmed |
| C-003 | Nomura et al., arXiv:1701.05096 | full_text | confirmed |
| C-004 | Sasaki et al., arXiv:cond-mat/0402355 | full_text | confirmed |
| C-005 | de Wijn et al. 1970 | abstract | confirmed |
| C-006 | Shimura et al. 2019 | abstract | confirmed |
| C-007 | Freyer et al. 2020 | abstract | confirmed |
| C-008 | Jia et al. 2008 | abstract | confirmed |
| C-009 | Parkin et al. 1995 | abstract | confirmed |
| C-010 | Walker and Stuart 1983 | abstract | confirmed |
| C-011 | Flack 1983 (checklist benchmark) | abstract | confirmed |
| C-012 | Jia et al. 2007 (ref. 7) | abstract | confirmed |
| C-013 | Torikachvili et al. 2007 (ref. 8) | abstract | confirmed |
| C-014 | Jia et al. 2009 (ref. 10) | abstract | confirmed |
| C-015 | Kangas et al. 2012 (ref. 11) | metadata | unverified |
| C-016 | Thiede et al. 1998 (ref. 12) | metadata | unverified |
| C-017 | Moze et al. 1998 (ref. 13) | metadata | unverified |
| C-018 | Niemann and Jeitschko 1995 (ref. 14) | metadata | unverified |

## Appendix C: Limits of this review

No CIF, raw data or displacement tensors were available. Fig. 4a values were digitised from the graphic, with FC and ZFCW told apart by marker style. The Ir displacement estimate uses a single fitted origin shift, not a group-theoretical mode analysis. Refs 7, 8, 10, 32-34, 37 and 38 were read as abstracts; refs 11-14 as titles only (unverified), so the F-01 remark that they concern aluminides rests on titles. The oxygen estimate assumes a 1 mg crystal and uses a susceptibility jump quoted second-hand in C-002.
