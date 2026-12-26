# Review of "Crystallographic texture and magnetic anisotropy of CeCo5 nanomagnets with functional gradient prepared via a simple melt-spinning route"

| | |
|---|---|
| Paper | arXiv:2612.24738v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports CeCo5 ribbons melt-spun at 40 and 50 m/s, with a textured wheel face, a random free face, a through-thickness "functional gradient", in-plane magnetic anisotropy, grain refinement and a change in magnetic domain structure. The 40 m/s ribbon has the CaCu5-type structure, its two faces differ strongly in texture, the grains are finer at 50 m/s, and coercivity is higher at 50 m/s. The domain conclusions do not stand on the images shown: in-focus Lorentz images are read as showing domain walls, and no magnetic contrast is separated from diffraction and grain-boundary contrast. The in-plane versus out-of-plane difference is measured without a demagnetization correction, which by itself can produce a large part of it. The wheel-face (002) reflection survives and the free face is far from a powder pattern, so the texture description needs narrowing.

**In plain language.** The authors made thin ribbons of a cerium-cobalt magnet by squirting the molten alloy onto a spinning copper wheel. The two sides of the ribbon really do differ in how the crystals are oriented. But the claims about how the tiny magnetic regions inside change are not shown by the pictures, and part of the measured directional magnetism comes simply from the ribbon being thin. The magnet performance shown is modest.

## 2. What the paper establishes

- The 40 m/s sample refines in the hexagonal CaCu5-type cell with a = 4.952 Å and c = 3.979 Å, and XRD peak positions agree with it (A-02). No second phase is visible in that ribbon (part of A-01).
- The two faces of the 40 m/s ribbon have clearly different XRD intensity ratios; (111) and (101) are strongly suppressed on the wheel face (parts of B-01, B-05).
- Grain size falls with wheel speed; means recomputed from the histograms are about 406 and 335 nm (D-01).
- Loops in two field directions at two speeds show a larger in-plane than out-of-plane remanent moment in applied-field terms, and higher coercivity at 50 m/s (parts of C-01, D-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Magnetic domain evolution and exchange coupling are not shown (D-03, D-04, D-05)

An in-focus Fresnel image normally holds no magnetic contrast; walls appear as bright or dark lines on defocus [C-001]. The paper reads "transgranular domain walls" from the in-focus image (D-04). The yellow dashed circles it cites are not on Fig. 5 but in an uncaptioned schematic on p. 11, on all three focus settings. The focal series of Figs. 4 and 5 mostly show grain boundaries, grain-to-grain intensity and dark bands present in focus too. The 50 m/s defocus images also hold a few thin straight lines absent in focus; some could be walls, but they are not separated from boundary or defect fringes. I do not find the ripple or labyrinth patterns described (D-03). This rests on the images as embedded in the PDF. The exchange-coupling inference follows from these images, and the remanence, equal at both speeds in the Fig. 2 inset, gives it no support (D-05). Resolution: matched under- and over-focus images of one area with a reconstructed induction map, and δM or recoil-loop measurements.

### 3.2 Major

#### I-2: Demagnetization and the definition of Ms (C-01, C-02, C-03)

No demagnetization correction is stated. Reviewer estimate for a thin sheet (N near 1, SI) [C-002]: with density 8.54 g/cm³, the out-of-plane internal field at zero applied field is about −1.4 kOe, and the intrinsic out-of-plane remanence is about 15–24 emu/g against 27.7 in plane. The apparent ratio of 2.2 becomes about 1.2–1.8 (assumes N = 0.8–1 and a loop slope of 2–4.4 emu/g/kOe). Ms is undefined, each direction seems to use its own unsaturated 7 T moment, and the 40 m/s ratios (0.60, 0.38) differ from those the inset gives (0.55, 0.33). The attribution "primarily" to the wheel-face layer is not isolated by any measurement. Resolution: corrected loops, one Ms, and loops before and after removing the wheel face.

#### I-3: The texture description is stronger than the XRD allows (B-01, B-02, B-03)

A (002) peak, which a c-axis lying in the plane cannot produce, remains on the wheel face at 0.36 of (200) and 0.76 of (110), about the powder value for the latter (0.79, reviewer calculation). (110) is not enhanced relative to (200). The free face, called nearly random, has (111)/(200) = 1.21 and (101)/(200) = 0.44 against calculated powder values of 2.81 and 1.47. The wheel face is strongly textured, and the free face less so. The calculation uses form factors from memory and peak heights; a powder scan on the same instrument would test it. Resolution: pole figures on both faces.

#### I-4: Missing data for 50 m/s and for the gradient (A-01, B-04, B-05)

No diffraction data for the 50 m/s ribbon are shown, although single phase and similar texture are asserted for it. The "gradient" rests on the two outer faces of one ribbon; no depth profile or property gradient is measured. Resolution: 50 m/s patterns and cross-sectional EBSD.

#### I-5: Cause of the face difference (B-06)

No thermal or microstructural test is made. Ref. [10], cited by the paper for c-in-plane texture, reports for melt-spun CeCo5.4 at 5–35 m/s that the grains near the wheel face are random and the texture is near the free face [C-003] (abstract read). The paper does not mention this. Resolution: both faces over several speeds, with a discussion of ref. [10].

#### I-6: Pinning mechanism (D-06)

Coercivity rises from 1.06 to 1.21 kOe in plane and 1.63 to 2.22 kOe out of plane. That does not by itself identify domain-wall pinning. Resolution: initial curves and minor loops.

#### I-7: Performance and novelty (C-05, E-01, E-02)

Coercivities of 1.1–2.2 kOe do not "solve" low coercivity: binary CeCo5 ribbons at 40 m/s with 1.6 kOe were described as low [C-012]. No energy product is given, so the permanent-magnet route is not established. The "first time" claim depends on the domain result, and ref. [10] already covered texture, anisotropy, coercivity and pinning against wheel speed. Resolution: (BH)max and a direct comparison with earlier CeCo5 ribbons.

## 4. Minor and cosmetic points

- A-05: the paper's site moments add to 5.30(7) μB per formula unit, not 6.5–7.1 μB.
- A-06: ref. [20] reports a non-negligible Ce 4f moment [C-009], against the statement that it approaches zero.
- A-04: magnetic model and magnetic R-factor are missing.
- A-03: no reference lattice values are quoted; ref. [19] is a calculation.
- B-07: the 10^6 K/s cooling rate has no source and is not a "gradient".
- B-08, D-07, E-03, E-04: several citations are about other compounds or methods.
- C-04: out-of-plane coercivity is 1.5–1.8 times higher, not "slightly".
- D-02: no Scherrer data; 300–400 nm is beyond its usual range.
- Fig. 3a: "(200)" at 41.3° is (111), "(003)" at 67° is (301), "(113)" at 77.9° is (221); no neutron wavelength.
- The yellow dashed circles cited for Fig. 5 appear only in an uncaptioned, uncited schematic on p. 11.
- Fig. 1b,c: "percentages" sum to 78 and 81.
- The text says 300 nm was observed "at velocities exceeding 50 m/s"; only 50 m/s is shown.
- Ref. [14] is cited with page e312; the record gives e132–e135.

## 5. Concerns raised at intake

None: standard review.

## 6. References

The deep-dives found: ref. [20] contradicts the use made of it; refs [7], [15], [16], [19] and [23] do not support theirs (all but [7] judged from abstracts); ref. [10] supports c-in-plane texture only in part and reports the wheel face as random. Refs [9], [22] and [24] could not be read beyond the record or title. Refs [22]–[24], offered as confirmation of a gradient in CeCo5 ribbons, are by title or abstract about YCo5 or LaCo5 materials. All records matched apart from the page of ref. [14].

## 7. Methods

XRD was taken on both faces, which is the right comparison, but without a powder reference or pole figure. The loops cover both directions and speeds, but lack demagnetization correction and a defined Ms. The neutron fit is visually good but under-reported. The Lorentz focal series is recorded but the interpretation does not separate magnetic contrast. Grain counts, ribbon thickness, composition and a data statement are missing.

## 8. What would settle the open questions

1. Induction maps of both ribbons (settles the Critical finding, with 2).
2. δM or recoil-loop measurements (exchange coupling).
3. Demagnetization-corrected loops with one saturation value.
4. Pole figures on both faces and a crushed-powder scan.
5. XRD of the 50 m/s ribbon and cross-sectional EBSD.
6. (BH)max and a comparison with earlier CeCo5 ribbons.

The smallest set for the Critical findings is 1 and 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Single phase at 40 and 50 m/s | established in part |
| A-02: Neutron structure refinement | established |
| B-01: Wheel-face texture, c in plane | established in part |
| B-03: Free face nearly random | established in part |
| B-05: Texture gradient through thickness | established in part |
| B-06: Gradient from asymmetric cooling | established in part |
| C-01: Remanence ratios | established in part |
| C-02: Texture causes anisotropy | established in part |
| D-01: Grain size 400 to 300 nm | established |
| D-03: Domain structure evolution | not established |
| D-05: Enhanced exchange coupling | not established |
| D-06: Enhanced pinning | established in part |
| E-01: Scalable permanent-magnet route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single-phase CeCo5 nanomagnets with a self-organized functio… | 2 | Partially Supported | Major | High |
| A-02 | Neutron diffraction refinement at 293 K confirms the CaCu5-t… | 1 | Supported | none | Medium |
| A-03 | which agree well with those reported for CeCo5 by Daalderop … | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Co atoms occupying the two high-symmetry crystallographic si… | 2 | Partially Supported | Minor | Medium |
| A-05 | Their combined contribution to the total magnetic moment per… | 1 | Contradicted | Minor | High |
| A-06 | The inherent mixed valence state (trivalent/tetravalent) of … | 1 | Contradicted | Minor | Medium |
| B-01 | the wheel-side surface develops a pronounced caxis texture, … | 2 | Partially Supported | Major | Medium |
| B-02 | the intensity of the (00l) plane diffraction peaks on the wh… | 1 | Partially Supported | Major | Medium |
| B-03 | whereas the free side retains a nearly random grain orientat… | 1 | Partially Supported | Major | Medium |
| B-04 | Similar local texture characteristics on the wheel-contact s… | 2 | Unsupported | Major | High |
| B-05 | Consequently, the sample exhibits a texture gradient distrib… | 2 | Partially Supported | Major | High |
| B-06 | The intrinsic functional gradient is attributed to direction… | 2 | Partially Supported | Major | Medium |
| B-07 | The formation of this texture stems from the intense cooling… | 1 | Unsupported | Minor | High |
| B-08 | This aligns with patterns reported in the literature for rap… | 1 | Partially Supported | Minor | Medium |
| C-01 | For the ribbon prepared at 40 m/s, the in-plane remanence ra… | 1 | Partially Supported | Major | Medium |
| C-02 | This asymmetric crystallographic texture gives rise to clear… | 2 | Partially Supported | Major | Medium |
| C-03 | The significant enhancement in in-plane remanence primarily … | 2 | Unsupported | Major | Medium |
| C-04 | The coercivity is slightly higher in the out-of-plane direct… | 1 | Partially Supported | Minor | Medium |
| C-05 | This solves the problems of low coercivity and poor structur… | 3 | Contradicted | Major | Medium |
| D-01 | increasing the wheel speed refines the grains from approxima… | 1 | Supported | none | Medium |
| D-02 | The grain size, estimated by the Scherrer equation and verif… | 1 | Unsupported | Minor | Medium |
| D-03 | Lorentz transmission electron microscopy further reveals the… | 2 | Unsupported | Critical | Medium |
| D-04 | The in-focus image clearly resolves transgranular domain wal… | 2 | Contradicted | Major | Medium |
| D-05 | indicating enhanced exchange coupling… | 2 | Unsupported | Critical | Medium |
| D-06 | domain-wall pinning in the finer-grained ribbons… | 2 | Partially Supported | Major | Medium |
| D-07 | This trend is highly consistent with observations in melt-sp… | 1 | Unsupported | Minor | Medium |
| E-01 | providing a scalable route toward low-cost, rare-earth-lean … | 2 | Partially Supported | Major | Medium |
| E-02 | this study achieves synergistic regulation of magnetic domai… | 2 | Unsupported | Major | Medium |
| E-03 | Recent studies on melt spinning and microstructural modifica… | 2 | Unsupported | Minor | Medium |
| E-04 | Previous studies have shown that RECo5 series alloy ribbons … | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. M. Reeve, H.-J. Elmers, F. Büttner, M. Kläui, Magnetic Imaging and Microscopy, arXiv:1806.07767 (2018) | full_text | confirmed |
| C-002 | J. A. Osborn, Demagnetizing Factors of the General Ellipsoid, Phys. Rev. 67, 351 (1945) | abstract | confirmed |
| C-003 | L. Lu et al., The crystallographic texture and magnetic anisotropy of melt-spun CeCo5.4 ribbon, J. Magn. Magn. Mater. 321, 2382 (2009) | abstract | confirmed |
| C-004 | T. N. Lamichhane et al., Single-Crystal Permanent Magnets: Extraordinary Magnetic Behavior in the Ta-, Cu-, and Fe-Substituted CeCo5 Systems, Phys. Rev. Applied 11, 014052 (2019) | full_text | confirmed |
| C-005 | J.-J. Zhang et al., Morphology and magnetic properties of CeCo5 submicron flakes prepared by surfactant-assisted high-energy ball milling, J. Magn. Magn. Mater. 324, 3272 (2012) | metadata | unverified |
| C-006 | K. P. Hilleke et al., Substitution Patterns Understood through Chemical Pressure Analysis, Cryst. Growth Des. 17, 1610 (2017) | abstract | confirmed |
| C-007 | O. Moze et al., Magnetic structure and anisotropy of Ga- and Al-substituted LaCo5 and YCo5 intermetallics, Phys. Rev. B 53, 11550 (1996) | abstract | confirmed |
| C-008 | G. H. O. Daalderop, P. J. Kelly, M. F. H. Schuurmans, Magnetocrystalline anisotropy of YCo5 and related RECo5 compounds, Phys. Rev. B 53, 14415 (1996) | abstract | confirmed |
| C-009 | L. Nordström, O. Eriksson, M. S. S. Brooks, B. Johansson, Theory of ferromagnetism in CeCo5, Phys. Rev. B 41, 9111 (1990) | abstract | confirmed |
| C-010 | A. Asali, J. Fidler, D. Suess, Influence of changes in electronic structure on magnetocrystalline anisotropy of YCo5 and related compounds, J. Magn. Magn. Mater. 485, 61 (2019) | metadata | unverified |
| C-011 | H. W. Chang et al., Magnetic property improvement of melt spun LaCo5-based nanocomposites with Y, Fe and C substitutions, J. Alloys Compd. 821, 153271 (2020) | abstract | confirmed |
| C-012 | H. W. Chang et al., Improvement of Magnetic Property for Melt Spun CeCo5 Ribbons Due to Fe and C-Doping, IEEE Trans. Magn. 59(11) (2023) | abstract | confirmed |
| C-013 | H. W. Chang et al., Magnetic properties and microstructure of melt spun YCo5-xMx ribbons (M = C and Sn; x = 0-0.3), J. Alloys Compd. 747, 236 (2018) | metadata | unverified |
| C-014 | A. R. Yan et al., Melt-spun magnetically anisotropic SmCo5 ribbons with high permanent performance, J. Magn. Magn. Mater. 210, 10 (2000) | metadata | unverified |
| C-015 | A. Santana Gil et al., In-plane magnetic properties of as-spun YxPr1−xCo5 ribbons, J. Magn. Magn. Mater. 316, e132 (2007) | metadata | unverified |
| C-016 | M. T. Onyszczak et al., Structural and magnetic properties of the CeCo5–CeZn5 solid solution, J. Magn. Magn. Mater. 482, 192 (2019) | metadata | unverified |

## Appendix C: Limits of this review

- The published Acta Physica Sinica version (Chinese) and its publisher page were not opened.
- Figures were read from the images embedded in the PDF; fine Lorentz contrast could be lost at that resolution.
- No raw data are available. Loop values are read from the figure; the demagnetization and powder-pattern figures are reviewer estimates.
- Refs [9], [18], [22] and [24] were not read beyond record or title; refs [10], [15], [16], [19], [20], [23] were read as abstracts only; ref. [7] as arXiv:1805.06545v1.
- Refs [14] (C-015) and [17] (C-016) were checked as records only; refs [1]-[6], [8], [11]-[13], [21] are background and were not read.
