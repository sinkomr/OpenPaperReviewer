# Review of "Helices at Twisted Ferroelectric Interfaces"

| | |
|---|---|
| Paper | arXiv:2611.25828v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that thermocompression-bonded, twisted LiNbO3 crystals form a screw-dislocation network whose cells are elastically twisted into nanoscale helices with polar counterparts. The network, the periodic vortical electron contrast and the periods at two twist angles are well shown, and elastic rotation within the cells is likely. Two headline claims do not stand. The circular-dichroic SHG reverses sign when the sample is turned 180° about the beam (D-04), which a handedness cannot do. The transport model offered to explain the electron images is for a different physical process (B-05). The inversion test (D-01) and the ptychography (C-01) each need a control before they carry as much as the text asks.

**In plain language.** Two crystals were pressed and heated together with one turned relative to the other, and electron microscopes show a regular honeycomb pattern at the join. It is reasonable that the atoms inside each honeycomb cell are slightly twisted, like a short piece of a spiral. The light-based test offered as proof of left- or right-handedness behaves in a way that handedness cannot. The computer model offered to explain the microscope pictures describes electric current in a solid, not a microscope's electron beam.

## 2. What the paper establishes

- A hexagonal network of screw dislocations at the bonded interface, from weak-beam imaging with three diffraction vectors (A-02, A-03).
- Periodic vortical DPC/4D STEM contrast with the network period, with opposite senses in bright and dark field (B-01, B-02, D-03).
- Coherent cells that are elastically rotated, with a model amplitude of the right order (A-06, B-04, F-04, C-03, C-04).
- A period near 5 nm at 56°, comparable with the moiré of the projected Nb columns, and a 15 nm period at 21°, consistent with a secondary network near Σ7 (F-01, F-02, F-03).
- Given that torsion, a piezoelectric transverse polarisation follows, as a model inference (E-01, E-04).
- The bonding route and two cited results check out against their sources (A-01, G-02, G-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The SHG dichroism does not behave like chirality (D-04, D-07, D-08)

The dichroism is right > left in geometry A and left > right after a 180° in-plane rotation (Fig. S10.1). For circular light along the sample normal and an on-axis objective, turning the sample by 180° leaves the excitation and the detection unchanged, so both intensities from the same spot must be unchanged, whatever the χ(2) tensor. The swap therefore points to a different spot, tilt or misalignment, and in any case not to an intrinsic handedness. The paper's account, that chirality is unchanged but its projection changes, cannot apply to a pseudoscalar. The map in Fig. 3h is a map of this orientation-dependent quantity, not of handedness. An azimuth series on one marked spot, with tilt control and bulk and untwisted references, would resolve it.

![SHG depth profiles and polar plots before and after 180 degree sample rotation](figures/fig_s10_1.png)

*Compare which colour is higher in geometry A (top) and geometry B (bottom); in the polar plots the legend colours differ from those of the profiles. From Fig. S10.1 of Holsgrove et al., arXiv:2611.25828v1; CC BY 4.0; cropped.*

#### I-2: The electron-path model does not explain the images (B-05, B-06)

S8 computes small-bias conduction through a single-orbital tight-binding lattice with a 35° twist. The images are formed by 200 keV electrons. No image, deflection map, sense, period or bright/dark-field reversal is computed. Helical streamlines in the toy lattice do not rationalise the data. A multislice or Bloch-wave simulation of relaxed and unrelaxed bicrystals at the experimental settings would.

### 3.2 Major

#### I-3: The inversion test lacks a rotation calibration (D-01)

Keeping the same sense after flipping excludes a simple in-plane vortex. It does not exclude a radial signal turned into a swirl by an uncorrected scan–detector angle, which is fixed in the instrument and also survives flipping. No calibration is reported. The images share a sense; they are not "identical". Chirality of the structure remains likely from the ptychography (C-03).

#### I-4: Ptychographic depth profile without a depth-resolution control (C-01)

Slices are 0.4 nm apart, but experimental depth resolution in comparable work is nanometres (2.2 nm and about 3.9 nm in two cases), and slices near the interface show both lattices superposed. A sharp boundary blurred in depth would also give smoothly varying, same-sense vortical shifts. The small signal persisting to 4–5 nm may well be real. A simulated abrupt bicrystal through the same pipeline would separate the two. The dependent profile and pitch statement (C-02, Minor) inherit this.

#### I-5: The contrast with van der Waals stacks is too broad (F-05, G-01)

The paper contrasts its bonded interfaces with van der Waals stacks, described as direct superpositions of undistorted lattices. Twisted bilayer graphene below 2° also relaxes into locally counter-rotated domains separated by a line network (Kazmierczak et al., arXiv:2008.09761), so twisted vdW layers are not in general plain superpositions. The contrast may hold at larger angles, where relaxation is weak (recollection, not checked), and bonded oxides can differ in bond strength and depth of the strain field. That is a narrower statement than a distinct kind of twistronics.

## 4. Minor and cosmetic points

- B-03: in Fig. 2a the maps share a period and cells, but the circulation centres sit about 1–2 nm from the rotation maxima (visual reading); neither the strain method nor the registration is described, and two strain components in Fig. S5.1 have large negative means.
- F-01 (Supported; presentation note): the cell drawn in Fig. 4a measures about 5.7 nm against its scale bar, not "~5nm", and S2 uses a/√3 at 56° but a/√7 (from the full translation a) at 21° without saying why.
- A-04: tail-to-tail and head-to-tail images are reported but not shown.
- A-05: bulk polarisation drops out, but mistilt, thickness and diffraction effects are not excluded.
- A-07 (cosmetic): [33] is a 1953 dislocation book, cited for DPC and 4D STEM sensitivity.
- C-02: the apparent torsion profile is no wider than plausible depth resolution.
- D-02: no convention links the clockwise DPC sense to "right-handed".
- D-05: "unusually large" has no comparison.
- D-06: the SHG depth peak is about 12 µm wide, with no bulk reference.
- E-02: no depth series shows the polarisation direction rotating.
- E-03: with the isotropic form used, the flexoelectric term of the dominant transverse mode is identically zero.
- G-04: the dataset has no DOI.
- The supplement labels figures "6.1" and "9.1", cites "Equation (2)" for S6.2 and a key "Landoldt1981"; Methods points to "Supplementary Material S4" for S8; video SV.1 was not supplied.

## 6. References

[31] and [25] support their uses. [26] supports in part. [35] could be read only as an abstract, which does not settle its use. [41] supports the acquisition recipe. [33] was not opened. Two works not cited bear on the findings: Kazmierczak et al. (relaxation in twisted bilayer graphene) and Sha et al. (a simulated control for ptychography of a twisted oxide bilayer).

## 7. Methods

Acquisition settings are reported for the microscopy and SHG; the dislocation analysis is sound; the SHG includes a sample-rotation control; the model inputs are listed. Gaps: DPC rotation calibration, ptychography depth resolution, contrast simulation suited to fast electrons, strain-mapping method, SHG references and same-spot registration, and a table of twist angles and region counts per figure. Fig. 1 has a period near 8 nm and no stated twist angle.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings and the main chirality question.

1. CD-SHG azimuth series on one marked spot, normal aligned to the beam, with bulk and untwisted references.
2. Multislice simulation of DPC/4D STEM for relaxed and unrelaxed bicrystals.
3. DPC scan–detector rotation calibration, with the flip test on one identified region.
4. Simulated abrupt and relaxed bicrystals through the ptychography pipeline.
5. Strain-mapping method and a registered overlay.
6. The Burgers-vector choice at both twist angles.
7. A sample table and a dataset DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: arrays of coherently bonded helices between screw dislocations | established |
| B-05: images rationalised by electron-path modelling | not established |
| C-01: helices directly imaged by ptychography | established in part |
| D-01: helicity confirmed by inversion | established in part |
| D-04: chirality established by CD-SHG | not established |
| E-01: dipolar helices inferred | established |
| F-04: arrays distinct from moiré patterns | established |
| G-01: a new and distinct kind of twistronics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bonding of twisted crystals | 1 | Supported | none | High |
| A-02 | screw-dislocation network | 1 | Supported | none | High |
| A-03 | twist mostly plastic | 1 | Supported | none | Medium |
| A-04 | other polarities | 1 | Cannot Evaluate | Minor | High |
| A-05 | bulk polarisation does not contribute | 1 | Partially Supported | Minor | Medium |
| A-06 | arrays of helices exist | 2 | Supported | none | Medium |
| A-07 | citation for DPC sensitivity | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | vortical DPC contrast | 1 | Supported | none | Medium |
| B-02 | bright and dark field senses opposite | 1 | Supported | none | High |
| B-03 | vorticity superposes on rotation | 2 | Partially Supported | Minor | Medium |
| B-04 | elastic model agrees with measured rotation | 1 | Supported | none | Medium |
| B-05 | images rationalised by electron-path model | 2 | Unsupported | Critical | High |
| B-06 | electrons channel along tilted bonds | 2 | Unsupported | Major | High |
| C-01 | helices directly imaged by ptychography | 2 | Partially Supported | Major | Medium |
| C-02 | pitch minimum at interface | 2 | Partially Supported | Minor | Medium |
| C-03 | same chirality above and below | 2 | Supported | none | Medium |
| C-04 | profile resembles tanh derivative | 1 | Supported | none | Medium |
| D-01 | inversion confirms helicity | 2 | Partially Supported | Major | Medium |
| D-02 | right-handed assignment | 2 | Unsupported | Minor | Medium |
| D-03 | uniform handedness | 1 | Supported | none | Medium |
| D-04 | chirality established by CD-SHG | 2 | Unsupported | Critical | High |
| D-05 | unusually large signals | 2 | Unsupported | Minor | High |
| D-06 | SHG from the interface | 1 | Partially Supported | Minor | Medium |
| D-07 | chirality map with reversed patches | 2 | Unsupported | Major | High |
| D-08 | odd signal behaves as pseudoscalar | 2 | Contradicted | Major | High |
| E-01 | dipolar helices inferred | 2 | Supported | none | Medium |
| E-02 | polarisation rotates with depth | 2 | Unsupported | Minor | Medium |
| E-03 | flexoelectric part opposes piezoelectric | 2 | Unsupported | Minor | Medium |
| E-04 | same handedness for both charged interfaces | 2 | Supported | none | Medium |
| F-01 | moiré period comparable at 56° | 2 | Supported | none | Medium |
| F-02 | 15 nm at 21° | 2 | Supported | none | High |
| F-03 | secondary network at Σ7 | 1 | Supported | none | Medium |
| F-04 | distinct from moiré | 2 | Supported | none | Medium |
| F-05 | vdW stacks are plain superpositions | 2 | Partially Supported | Major | Medium |
| G-01 | a new kind of twistronics | 3 | Partially Supported | Major | Medium |
| G-02 | citation: twist and conductivity | 1 | Supported | none | High |
| G-03 | citation: BaTiO3 vortex arrays | 1 | Supported | none | High |
| G-04 | data availability | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rogers et al., Nat. Commun. 17, 1842 (2026) | full_text | confirmed |
| C-002 | Kazmierczak et al., Nat. Mater. 20, 956 (2021) | full_text | confirmed |
| C-003 | Chen et al., Science 372, 826 (2021) | full_text | confirmed |
| C-004 | Sha et al., Nat. Commun. (2024) | full_text | confirmed |
| C-005 | Sandholt et al., arXiv:2603.27272 | full_text | confirmed |
| C-006 | Sanchez-Santolino et al., Nature 626, 529 (2024) | full_text | confirmed |
| C-007 | Addiego et al., APL Mater. 11, 051106 (2023); abstract only | abstract | unverified |
| C-008 | Read, Dislocations in Crystals (1953); not opened | none | unverified |

## Appendix C: Limits of this review

- Video SV.1, raw data and the dataset [44] were not available.
- [33] (book) and the Williams and Carter textbook were not opened; [35] was read as an abstract only.
- [41], [25], Kazmierczak et al. and Sha et al. were read as arXiv versions.
- [29], [30] and most background references were not read, and many have no identifier to check.
- Periods come from FFTs of the printed panels, and the Fig. 2a offset from visual inspection, not from raw data.
- The SHG symmetry argument assumes normal incidence, an on-axis collection aperture and the same spot, as the paper describes the geometry; the paper does not state the analyser setting.
- No multislice or finite-element calculation was run.
- That van der Waals relaxation weakens at larger twist angles (I-5) is recollection; the source read covers angles below 2°.
