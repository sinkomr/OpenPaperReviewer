# Review of "Topologically compensated polar skyrmions in twisted oxide membranes"

| | |
|---|---|
| Paper | arXiv:2611.36781v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that two NaNbO3 membranes twisted by 15.2° form a coherent junction with depth-dependent shear strain, and host two polar skyrmion lattices with charges Q = +2 and -2 per moiré cell. The microscopy supports a flat coherent junction, moiré-periodic shear strain that changes sign across it, and in-plane polar vortex arrays whose rotation reverses between the two sides. It does not measure the moiré-scale out-of-plane polarization, so the skyrmion identification rests on an atomistic model. The most important single finding is that the model fields plotted in Fig. 4E-H give a net charge of magnitude 1 per moiré cell, carried by one of the two vortex cores, not 2 split between them.

**In plain language.** Two very thin oxide sheets were stacked with a small rotation, and electron microscopes show a regular pattern of swirls where they meet. Calling the swirls "skyrmions" depends on how they point up or down, which was calculated and not measured. The paper's own pictures of that calculation suggest half the quoted topological charge. The number also depends on where "zero" is set for the up-down direction.

## 2. What the paper establishes

- Moiré periods agree with geometry (A-01), and the strain pattern follows the moiré (A-02, A-06).
- Cross-sections from both zone axes show a flat junction without visible dislocations or amorphous layer over about 100 nm (B-02).
- Shear strain has opposite sign on the two sides of the junction (C-02), and a relaxed model gives similar textures (C-08).
- Ptychography shows in-plane vortex arrays at the moiré spacing in both interfacial planes (D-01), with opposite rotation in the two (D-02; digitized maps correlate at r = -0.68).
- Within the model, the two interfacial planes have net charges of opposite sign and the same handedness (E-06, E-07).
- The summaries of the SrTiO3 literature are accurate (C-10, F-02, F-03), and the cited work on NaNbO3 membranes reports them ferroelectric (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The skyrmion identification is a model result, and the plotted model does not show the quoted structure (E-03, E-04, E-05)

The experiment gives in-plane fields only; the paper says its ADF images cannot fix the moiré-scale out-of-plane component (p. 5). That component comes from u_z, a Nb-displacement proxy in an Orb-v3 model. In Fig. 4G-H the two kinds of vortex core have u_z of opposite sign:

| plane | CCW core (Å) | CW core (Å) | antivortex points (Å) |
|---|---|---|---|
| upper | +0.07 | -0.31 | -0.28 |
| lower | +0.38 | -0.19 | +0.19 |

(Reviewer's digitization; scatter between sites 0.01-0.04 Å.) A periodic cell with one CCW vortex, one CW vortex and two antivortices has Q = (1/2) Σ w·s (w the in-plane winding, s the sign of u_z). This gives +1 above and -1 below. |Q| = 2 would need both vortex cores to share a sign opposite to the antivortex points. A lattice calculation on a smooth field with these values gives basin charges of about 1 and 0, against the reported 1.08 and 0.92. In the upper plane, moving the zero of u_z by -0.10 Å gives Q = 0, and removing the panel mean gives -1. The experimental in-plane pattern is equally compatible with a meron-antimeron array or a vortex array without net charge until u_z is measured or the model's u_z is shown to be robust.

The strongest reply from the paper is that each plane still has a non-zero charge and is a skyrmion lattice with one unit per cell; that is accepted here (E-07). It does not restore |Q| = 2: vortices of one sense repeat at the moiré period (about 4 arrow spacings, L/a = 3.8), so a moiré cell holds one of each sense.

This rests on Fig. 4G-H being the field that was integrated. If the text's Q used a differently averaged field or a larger cell, that needs to be stated.

*Would resolve it:* release the polar field and basin masks; recompute Q over a periodic cell; test other polarization definitions against DFT; measure the out-of-plane component in depth.

![Model vorticity and out-of-plane displacement maps](figures/fig4_EtoH.jpg)

*In G only the counterclockwise sites (red in E) are lighter, at positive u_z, in a dark negative surround; in H only the clockwise sites (blue in F) are grey, at negative u_z, in a red positive surround. In both planes the two kinds of core differ in the sign of u_z. From Fig. 4 of Kim et al., arXiv:2611.36781v1; cropped to panels E-H.*

#### I-2: Depth extent and continuity of the reconstruction (C-01, C-03)

Fig. 3 uses through-focal HAADF at 2.8 nm steps, at positions called nominal, with no stated depth resolution or focus zero. If z = 0 is the interface, z = ±7.0 nm lie outside membranes of about 6 nm (top) and 5-6 nm (bottom, read from Fig. 2E), yet the +7.0 nm map shows strain. Depth of field for this kind of imaging is typically several nm [C-006]. Continuous lattice rotation is shown as a schematic without angles (Fig. 3G); the movie is not available. The relaxed model also rotates through the thickness (p. 4), which supports the picture but is not a measurement of it.

*Would resolve it:* strain and lattice angle against depth from ptychographic slices, with a simulation of a model distorted only at the interface.

#### I-3: Engineering of polar textures is not demonstrated (F-07)

Twist angle is varied for plan-view strain only; all polar and topological results are at 15.2°.

*Would resolve it:* polar maps at two or more angles.

## 4. Minor and cosmetic points

- A-03: 6.7° and 15.2° strain maps share a saturated ±7% scale, so growth of strain with angle is not shown between them.
- A-04: 7% is where the colour scale clips; no uncertainty.
- A-05: ref. 22 reports maximum gradients of ±4×10^7 m^-1, not ~10^7; the gradient here is about 5 to 7 times that, rather than a full order of magnitude [C-001].
- B-01: extra diffraction spots can arise from double diffraction [C-007].
- B-04: "strongly bonded" is not quantified.
- C-09: single model planes show that relaxation produces the strain pattern; a rigid-bilayer image simulation is still needed to bound any projection contribution to the experimental maps.
- D-03: model-experiment agreement is moderate (r about 0.65) and the vorticity scales differ by two, without units.
- D-04: folding imposes periodicity; say which panels were folded.
- E-02: the u_z proxy and its zero are not validated.
- E-08: ref. 26 already predicted an opposite-polarity, same-handedness "polar bilayer-skyrmion" in twisted SrTiO3 [C-004].
- F-01: depth-resolved polar vortices in twisted SrTiO3 have been measured [C-002].
- F-05: the in-plane field here is itself a vortex-antivortex array.
- Cannot Evaluate, supplement only: B-03, C-04, C-05, C-06, C-07, E-01.

## 6. References

Refs. 23, 25, 26 and 29 (abstract) support their use. Ref. 22 supports it in part: its gradient is misquoted. Ref. 27 was read as abstract only [C-009]. All 24 records checked by script matched; refs. 3 and 40 have published corrections [C-010, C-011] that were not opened and are not expected to bear on the claims (assumption). Bennett et al. [C-008], on meron-antimeron networks in twisted bilayers, would be a relevant addition.

## 7. Methods

Sound: four twist angles with periods matching geometry; cross-sections from both zone axes; multislice ptychography for in-plane fields; a model compared with several observations. Gaps: no rigid-bilayer image simulation for the experimental strain or polarization maps; unstated depth resolution; no first-principles check of the polar field in the main text; diffraction comparison without multiple scattering; one angle for the polar work; no uncertainties.

## 8. What would settle the open questions

1. Release the model polar field and Q analysis; recompute over a periodic cell (smallest set for I-1, with item 2).
2. Test Q against the u_z definition and zero, with a DFT check.
3. Measure the out-of-plane component on the moiré scale.
4. Run the rigid bilayer through the strain and polarization pipelines.
5. Depth-resolved strain and rotation from ptychographic slices.
6. Multislice SAED simulation.
7. Polar maps at other twist angles.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: coherent junction | established |
| C-01: strain through both membranes | established in part |
| C-02: strain reverses across interface | established |
| C-03: continuous rotation | established in part |
| D-01: in-plane vortex lattices | established |
| E-03: core-to-surround u_z reversal | established in part |
| E-05: skyrmion lattices revealed | established in part |
| E-07: opposite charges (model) | established |
| F-07: platform for engineering | established in part |

E-04 (Q = +2 and -2) is not counted as headline, because the title and abstract need only opposite non-zero charges; it is contradicted by Fig. 4E-H.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Moiré periods | 1 | Supported | none | High |
| A-02 | Strain follows the moiré | 2 | Supported | none | Medium |
| A-03 | Strain magnitude versus angle | 2 | Partially Supported | Minor | High |
| A-04 | Strain and gradient values | 2 | Partially Supported | Minor | Medium |
| A-05 | Comparison with twisted BaTiO3 | 2 | Partially Supported | Minor | Medium |
| A-06 | Strain locked to the moiré | 2 | Supported | none | Medium |
| B-01 | Extra diffraction spots | 2 | Unsupported | Minor | Medium |
| B-02 | Coherent junction | 1 | Supported | none | Medium |
| B-03 | Chemical continuity | 1 | Cannot Evaluate | Minor | High |
| B-04 | Strong bonding and reconstruction | 2 | Partially Supported | Minor | Medium |
| C-01 | Strain through both membranes | 2 | Partially Supported | Major | Medium |
| C-02 | Sign reversal across the interface | 2 | Supported | none | Medium |
| C-03 | Continuous rotation | 2 | Partially Supported | Major | Medium |
| C-04 | Ptychographic confirmation of rotation | 2 | Cannot Evaluate | Minor | High |
| C-05 | Lateral shift of the coincidence lattice | 2 | Cannot Evaluate | Minor | High |
| C-06 | Extent in nanometres | 2 | Cannot Evaluate | Minor | High |
| C-07 | Interface termination | 1 | Cannot Evaluate | Minor | High |
| C-08 | Model reproduces the strain texture | 2 | Supported | none | Medium |
| C-09 | Origin of the strain texture | 2 | Partially Supported | Minor | Medium |
| C-10 | Contrast with twisted SrTiO3 | 1 | Supported | none | High |
| D-01 | In-plane vortex lattices | 2 | Supported | none | Medium |
| D-02 | Reversal across the interface | 2 | Supported | none | Medium |
| D-03 | Model versus experimental vorticity | 2 | Partially Supported | Minor | Medium |
| D-04 | Folding and averaging | 1 | Partially Supported | Minor | Medium |
| E-01 | Out-of-plane components from cross-sections | 2 | Cannot Evaluate | Minor | High |
| E-02 | Choice of out-of-plane proxy | 2 | Partially Supported | Minor | Medium |
| E-03 | Core-to-surround reversal | 3 | Partially Supported | Major | Medium |
| E-04 | Topological charge per cell | 3 | Contradicted | Major | Medium |
| E-05 | Skyrmion lattices revealed | 3 | Partially Supported | Major | Medium |
| E-06 | Handedness preserved | 2 | Supported | none | Medium |
| E-07 | Opposite charges | 3 | Supported | none | Medium |
| E-08 | A synthetic anti-polar skyrmion pair | 2 | Partially Supported | Minor | High |
| F-01 | State of the field | 2 | Partially Supported | Minor | Medium |
| F-02 | Prior SrTiO3 work | 1 | Supported | none | High |
| F-03 | Predicted large-angle skyrmions | 1 | Supported | none | Medium |
| F-04 | Membranes are ferroelectric | 1 | Supported | none | Medium |
| F-05 | Difference from earlier vortex arrays | 2 | Partially Supported | Minor | Medium |
| F-06 | Flexoelectric stabilization | 2 | Supported | none | Low |
| F-07 | Platform for engineering | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sánchez-Santolino et al., A 2D ferroelectric vortex pattern in twisted BaTiO3 freestanding layers, Nature 626, 529-534 (2024) | full_text | confirmed |
| C-002 | Sha et al., Polar vortex hidden in twisted bilayers of paraelectric SrTiO3, Nat. Commun. 15, 10915 (2024) | full_text | confirmed |
| C-003 | Sandholt et al., Designing dislocation-driven polar vortex networks in twisted perovskites (2026) | full_text | confirmed |
| C-004 | Xu et al., Creating ferroelectricity and ultrahigh-density polar skyrmion in paraelectric perovskite oxide monolayers by moire engineering, Research 8, 0621 (2025) | full_text | confirmed |
| C-005 | Xu et al., Size-induced ferroelectricity in antiferroelectric oxide membranes, Adv. Mater. 35, 2210562 (2023) | abstract | confirmed |
| C-006 | Harikrishnan KP et al., Mind the Gap - Imaging Buried Interfaces in Twisted Oxide Moires (2025) | full_text | confirmed |
| C-007 | Mishima et al., Atomic-scale observation of moire potential in twisted hexagonal boron nitride layers by electron microscopy (2024) | full_text | confirmed |
| C-008 | Bennett et al., Polar meron-antimeron networks in strained and twisted bilayers (2022) | full_text | confirmed |
| C-009 | Kono et al., Ultrahigh-density atomic-scale polar skyrmion lattice in SrTiO3 via twist grain boundary engineering, Adv. Funct. Mater. 36, e78177 (2026) | abstract | confirmed |
| C-010 | Erratum to ref. 3, doi:10.1038/nature17420 (2016) | metadata | unverified |
| C-011 | Publisher correction to ref. 40, doi:10.1038/s41567-018-0195-8 (2018) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (methods, figs. S1-S12, text, movie S1) was not available. Several gaps noted above may be answered there.
- Figure values were read from the embedded PDF images; this assumes panels within a row share a field of view and that colour maps are linear in the quantity.
- The lattice Q calculation uses an idealized field with the digitized values, not the authors' data.
- Refs. 27 and 29 were read as abstracts only; refs. 23 and 25 as arXiv versions; refs. 20, 21 and 24 were not opened.
- The literature search for prior experimental work was limited.
