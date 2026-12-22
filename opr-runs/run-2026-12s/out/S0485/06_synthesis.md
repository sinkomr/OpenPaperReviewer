# Review of "Optimization-Based Thickness Estimation and Depth-Resolved Quantification of FIB-Induced Amorphous Layers via Multislice Electron Ptychography"

| | |
|---|---|
| Paper | arXiv:2610.09465v2 |
| Notices on the paper | none found on arXiv or Crossref (publisher page not opened) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper tunes thickness, probe defocus and slice number of a multislice ptychography reconstruction by Bayesian optimization, then reads the amorphous-layer thickness of focused-ion-beam (FIB) milled silicon from the depth profiles of atomic columns. The optimization itself is well documented: at 2 kV it finds one repeatable optimum that is stable against iteration count and regularization. The physical interpretation is weaker than the wording. The thickness agrees with a nominal BaTiO3 value from a different film, and follows the sign but not the size of the thickness change seen by EELS. The amorphous-layer values have not been tested against any known truth, while the transition widths in the 2 kV depth profile are wider than the thinner layers.

**In plain language.** The authors show a computer method for working out how thick a tiny slice of material is, and how much of its surface was damaged while it was cut. The method gives the same answer when repeated. It has not yet been shown that the damage thickness it reports is correct to the precision the plot suggests.

## 2. What the paper establishes

- The joint optimum in thickness, defocus and slice number is single and repeatable at 2 kV (B-03, B-04), with t* stable between 75 and 100 iterations (B-02) and against layer regularization (B-08).
- Thickness, defocus and slice number are coupled, so fixing one biases the others (B-05, B-06). This is shown clearly in Fig. 2d-e.
- t* increases down the 2 kV wedge (C-01), and lattice order is followed in depth at sub-angstrom lateral resolution (D-01, D-03).
- The non-crystalline length grows with final milling voltage (D-05), with symmetric faces to within a slice (D-06), little dependence on the fitting function and disclosed exclusions (D-07).
- The analysis needs no separate cross-section as a procedure (E-03). Depth slicing near N=20 is near its useful limit (B-07).
- The amorphous-layer values agree reasonably, as a qualitative statement, with the plotted cross-sectional values (D-10); the match is weakest at 2 kV.
- Supporting statements that hold: A-02, A-03, C-05, E-01.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Thickness validation is narrower than worded (C-02, C-03, C-04)

At 2 kV, t* rises by 3.3 nm over three subregions where EELS rises by 1.5 nm, and the ratio t*/EELS runs from 0.83 to 0.90, so a wrong mean free path alone cannot explain the difference (Fig. 3b, 3d). The 2% figure compares one measurement (20.4 nm) with a nominal 20 nm taken from a cross-section of another film, with no uncertainty, and that specimen has no FIB damage. What stands: t* is a repeatable estimate, about 2% from nominal on one crystalline membrane and 10-17% below EELS on the lamella. Resolved by co-registered EELS over a wider range, a same-specimen reference and a simulated known-thickness test.

#### I-2: Amorphous-layer and roughness values lack a truth test and an uncertainty budget (D-02, D-04, D-09)

t_a = (t* - t_c)/2, so half of any error in t* goes into each layer. For scale (calculation), taking the EELS value at the 2 kV middle region would move t_a from 3.2 to about 5.3 nm at fixed t_c. The fitted 10-90% transition width in a 2 kV column is 7.6 nm (Fig. S6b), and the outer 2 kV slices still show the lattice (Fig. S10a). The plotted bars are column-to-column ranges in one 2.3 x 2.3 nm2 area. Sec. 4 mentions surface blurring, but the quoted values carry no allowance for it. The roughness values include fit noise with no noise floor. Native oxide or carbon on the faces would also count as non-crystalline (hypothesis; not tested in the paper). Resolved by running the pipeline on simulated stacks with 0-30 nm amorphous faces and flat interfaces, or by cross-sectioning the same regions.

## 4. Minor and cosmetic points

- Not a finding (D-10, Supported): at 2 kV the value, 3.2 nm, is about three times three of the four plotted amorphous-layer values (about 1 nm, read from Fig. 6); the fourth is about 3 nm and the total-damage value 7 nm. Kato et al. and Giannuzzi et al. support the 30 keV scale; the other plotted values could not be checked, and the abstract of Burnett et al. concerns steel and WC-Co, so the origin of those silicon points is worth checking.
- A-01: total thickness is obtainable from the lamella (EELS, PACBED); only the depth distribution is hard.
- B-01: perturbed parameter sets cross each other after 100 iterations (Fig. S3d, f); only the optimum stays lowest.
- B-09: at 30 kV, N = 29 to 31 are nearly degenerate (Fig. S8e) and no restarts are shown.
- D-08 (cosmetic): the largest spread in Table S4 is 0.28 nm, not about 0.2 nm.
- D-11: the stated causes of the 30 kV deviation are not tested.
- E-02: the warning about broad bounds has no run behind it.
- E-04: the workflow also needs calibration sweeps, tilt, bounds on defocus and N, and hours of computing per area.
- E-05: the data deposit could not be opened from this environment.
- Not a claim: the nominal crossover of 30 nm above center implies about +4 nm defocus at 30 kV (calculation), while the fit gives +17.5 nm; the text calls the setting approximate.

## 6. References

Kato et al. [18] and Malis et al. [36] support their use (abstracts). Giannuzzi et al. [19] supports the 30 keV value and trend only. Mayer [17] and Uzuhashi and Ohkubo [24] could not be read; Burnett [22] could not be judged from its abstract. The record check of the reference list found no mismatch in authors and year among those with identifiers that the registry holds, and no retraction notice; [30] was not in the registry queried.

## 7. Methods

Sound: restarts, grid map, iteration and regularization sweeps at 2 kV; counted exclusions; four fitting criteria; declared data and code deposit. Gaps: no known-truth simulation; restarts only at 2 kV; EELS collection angle and registration not given; BaTiO3 reference from a different film without uncertainty; 2 kV transition width larger than the thinner layers; one small area per voltage.

## 8. What would settle the open questions

1. Simulated Si stacks with amorphous faces of 0-30 nm and known total thickness, at the experimental dose with thermal displacements, through the full pipeline: report bias in t*, t_a and roughness. This is the smallest single step for I-1 and I-2.
2. Cross-section of the same four regions, or of the measured BaTiO3 membrane.
3. Co-registered EELS and 4D-STEM over a wider thickness range, with slopes and uncertainties and stated angles.
4. Several areas per voltage and BO restarts for 5, 8, 30 kV.
5. A table of literature values with geometry, definition and primary source.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: local thickness variation follows EELS with 10-17% offset | established in part |
| C-03: t* estimates physical thickness | established in part |
| C-04: accuracy confirmed within 2% on BaTiO3 | established in part |
| D-04: amorphous layers 3.2, 5.0, 7.0, 26.4 nm | established in part |
| D-05: monotonic increase with milling voltage | established |
| D-10: reasonable agreement with cross-sectional values | established (qualitatively; weakest at 2 kV) |
| E-03: damage from the same lamella without a separate cross-section | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lamella information not accessible | 1 | Partially Supported | Minor | High |
| A-02 | Scope of earlier BO work | 1 | Supported | none | Medium |
| A-03 | EELS mean free path for damaged silicon | 1 | Supported | none | Medium |
| B-01 | Ranking stable beyond 100 iterations | 1 | Partially Supported | Minor | High |
| B-02 | Iteration budget | 1 | Supported | none | High |
| B-03 | Single joint minimum at 2 kV | 2 | Supported | none | High |
| B-04 | Reproducibility across restarts | 1 | Supported | none | High |
| B-05 | Thickness-defocus coupling | 1 | Supported | none | High |
| B-06 | Coupling to slice number | 2 | Supported | none | High |
| B-07 | Depth resolution and slice number | 1 | Supported | none | Medium |
| B-08 | Stability against regularization | 2 | Supported | none | High |
| B-09 | Well-defined optimum for other regions | 2 | Partially Supported | Minor | Medium |
| C-01 | Subregion thicknesses increase downwards | 1 | Supported | none | High |
| C-02 | Local variation matches EELS, offset 10-17% | 2 | Partially Supported | Major | High |
| C-03 | t* estimates physical thickness | 2 | Partially Supported | Major | Medium |
| C-04 | Accuracy within 2% on BaTiO3 | 2 | Partially Supported | Major | High |
| C-05 | BaTiO3 iteration count | 1 | Supported | none | High |
| D-01 | Sub-angstrom lattice in all regions | 1 | Supported | none | High |
| D-02 | Disordered surface at 2 kV | 2 | Partially Supported | Major | Medium |
| D-03 | Amorphous to crystalline progression | 1 | Supported | none | High |
| D-04 | Amorphous layers 3.2, 5.0, 7.0, 26.4 nm | 2 | Partially Supported | Major | Medium |
| D-05 | Monotonic with voltage | 1 | Supported | none | High |
| D-06 | Symmetry of the two layers | 1 | Supported | none | Medium |
| D-07 | Excluded columns | 1 | Supported | none | High |
| D-08 | Insensitivity to fit criterion | 1 | Partially Supported | Cosmetic | High |
| D-09 | Interface roughness | 2 | Partially Supported | Major | Medium |
| D-10 | Agrees reasonably with literature | 1 | Supported | none | Medium |
| D-11 | Cause of the 30 kV deviation | 2 | Unsupported | Minor | Medium |
| E-01 | Surface plasmons bias EELS thickness | 1 | Supported | none | Medium |
| E-02 | Loose bounds admit unphysical solutions | 2 | Unsupported | Minor | Medium |
| E-03 | Damage from the same lamella | 2 | Supported | none | High |
| E-04 | Workflow requirements | 2 | Partially Supported | Minor | High |
| E-05 | Data and code availability | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-003 | N.I. Kato et al. (doi:10.1116/1.581795) | abstract | confirmed |
| C-004 | S. Rubanov et al. (doi:10.1111/j.0022-2720.2004.01327.x) | abstract | confirmed |
| C-005 | M.C. Cao et al. (arXiv:2204.11815) | full_text | confirmed |
| C-006 | D. Yoon et al. (doi:10.1093/mam/ozae044.121) | abstract | confirmed |
| C-007 | T. Malis et al. (doi:10.1002/jemt.1060080206) | abstract | confirmed |
| C-008 | K. Iakoubovskii et al. (doi:10.1002/jemt.20597) | abstract | confirmed |
| C-009 | Z. Chen et al. (arXiv:2101.00465) | full_text | confirmed |
| C-010 | S. Karapetyan et al. (arXiv:2507.07265) | full_text | confirmed |
| C-012 | P.L. Potapov et al. (doi:10.1016/j.ultramic.2014.05.010) | metadata | unverified |
| C-013 | H.L. Xin et al. (doi:10.1017/S1431927612000189) | abstract | confirmed |
| C-014 | L.A. Giannuzzi et al. (doi:10.1017/S1431927605507797) | abstract | confirmed |
| C-015 | T.L. Burnett et al. (doi:10.1016/j.ultramic.2015.11.001) | abstract | confirmed |
| C-016 | J. Mayer et al. (doi:10.1557/mrs2007.63) | metadata | unverified |
| C-017 | J. Uzuhashi et al. (doi:10.1016/j.ultramic.2024.113980) | metadata | unverified |
| C-018 | K.A. Mkhoyan et al. (doi:10.1016/j.ultramic.2006.09.003) | metadata | unverified |
| C-019 | S. Karapetyan, dataset (doi:10.5281/zenodo.15882443) | metadata | unverified |

## Appendix C: Limits of this review

- Publisher and repository hosts were largely blocked: [17], [22], [24], [39] and [55] were not read in full or at all, and several others only as abstracts.
- The Zenodo data and code deposit was not opened; no reconstruction was rerun.
- The published Ultramicroscopy version was not compared with arXiv v2.
- Values read from plots carry the stated reading uncertainties.
