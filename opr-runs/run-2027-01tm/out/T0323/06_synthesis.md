# Review of "Three-dimensional topological insulator feature of ternary chalcogenide Ge2Bi2Te5"

| | |
|---|---|
| Paper | arXiv:2601.11339v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport, ARPES, pump-probe ARPES and density-functional calculations on Ge2Bi2Te5 and identifies it as a three-dimensional topological insulator. The transport results stand, a sharp unoccupied crossing near 0.29 eV above E_F is clearly measured, and the calculated Z2 = (000;1) agrees with outside calculations. What is weaker is the link between them: the measurement alone does not show that the crossing is a topological surface state, and the calculation, done for an ordered cell, differs from the data in the shape of the upper branch, with no overlay. The hole Fermi surface is not resolved in ARPES, and the quoted velocities and their anisotropy are not supported. No headline claim fails outright; several hold in narrower form.

**In plain language.** The authors made crystals of a compound and looked at how its electrons move. They see an X-shaped electron band of the kind expected at the surface of a "topological insulator". Theory says the material should be one. The experiment is consistent with that but does not by itself prove it, and some derived numbers are not reliable as given.

## 2. What the paper establishes

- Layered, c-axis oriented crystals were grown (A-02), with a measured composition slightly off 2:2:5 (A-05).
- Metallic resistivity, weak positive magnetoresistance, linear positive Hall resistivity, n of about 1.0e21 cm^-3 and mobility 33 to 12 cm^2/Vs (B-01 to B-05). These recompute from the plotted data; both field polarities were used.
- An unoccupied Dirac-like crossing at Gamma near 0.29 eV above E_F, seen along two directions (D-02), with contour shapes as described (D-10). Pump-probe ARPES was a well-chosen way to reach it.
- For the ordered structure, a bulk gap of about 50 meV, a strong topological index and a surface Dirac state (E-01, E-03, E-04), consistent with the earlier prediction (F-01).
- The remark that experiments on this family are scarce (F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The surface and topological character of the crossing is not tested (D-01, G-01)

All ARPES uses one photon energy (7.2 eV) and no spin resolution. Surface states are usually verified by the absence of k_z dispersion, and topological origin by spin polarization and crossing count (C-011). A Rashba-split or surface-resonance state is not excluded by measurement. The identification therefore rests on calculation (see I-2). A later preprint on this compound also concludes it is topological, but says ARPES alone cannot settle it for p-type crystals (C-002).

#### I-2: The calculation does not match the measurement and assumes full cation order (E-05, A-04)

Calculated node: about -0.01 eV; measured: about +0.29 eV (Figs. 3, 4); hole doping, which the paper states, can account for this offset. It does not account for the shape: the calculated upper branch turns over within about 40 meV of the node and then rises again (W shape), while the measured branch rises monotonically past 0.4 eV and is about 0.15 eV above the node at 0.15 1/Angstrom. No overlay or shift is given. The cell is fully ordered although the paper reports off-stoichiometry and possible antisites. A preprint reports about 30% Ge/Bi exchange in its melt-grown crystals and that the ordered cell fails to reproduce its ARPES (C-002); it is not peer reviewed and its crystals differ. Its finding that the index stays strong for all degrees of order favours the paper's conclusion.

#### I-3: The bulk gap is not located in the data (D-03)

The text puts bulk conduction states above 0.4 eV and bulk valence states near E_F. That window is several times the calculated 50 meV gap (also about 50 meV at Gamma in the projected bands of Fig. 4(b)), and no band edge is marked in Figs. 3(c,d).

#### I-4: Dirac velocities and anisotropy (D-04, D-05)

No fit or uncertainty is given. The dashed lines drawn in Fig. 3 have slopes of about 1.32 (left) and 1.75 (right) eV Angstrom along Gamma-M and 2.13 and 1.97 along Gamma-K (+-0.05, measured here from pixel positions), against quoted values of 1.34 and 1.83. The left-right spread in one cut (0.43) is nearly the quoted difference between directions (0.49). On a threefold-symmetric surface the velocity at the Dirac point is the same in every in-plane direction (C-001); a direction dependence can only appear away from the node, through warping or curvature. Both Gamma-K lines are steeper than both Gamma-M lines, which hints at such a dependence, but guide lines without a fit do not establish it. MDC fits on both sides, with errors and calibrated axes, would settle it. Both cuts are also labelled k_y.

![Fig. 3(c,d) of the paper](figures/fig3cd.png)

*Compare the slopes of the dashed lines left and right of k = 0. From Fig. 3(c,d) of Tian et al., arXiv:2601.11339v1; cropped and enlarged, otherwise unchanged.*

#### I-5: The hole Fermi surface is not resolved in ARPES (C-01, C-02)

Hall data establish hole-dominated conduction. In Fig. 3(a) the crossing of E_F is a short schematic dashed segment at one edge of the detector with no separate intensity beneath it; Fig. 3(b) shows maxima near -0.1 eV. No Fermi-surface map is shown. A map, with enclosed volume compared with the Hall density, would settle it.

## 4. Minor and cosmetic points

- A-01, A-03: no refinement statistics or occupancies; P-3m1 is trigonal, not rhombohedral.
- A-06: the Fig. 1 caption's colours contradict the figure's legend.
- B-06, B-07: statements resting on [19] could not be checked.
- C-03, C-04, C-05: guide lines through broad features; bulk assignment untested; agreement with transport is in sign only.
- D-06 to D-09: velocity difference not shown in contours; explanation of the missing linear upper branch does not account for the calculated W shape; "bulk conduction band with higher binding energy" is untested and misworded; sixfold contours are only partly visible.
- E-02: HSE result not shown.
- F-02: [46] predicts bulk Ge2Bi2Te5 to be topological; the other cited predictions hold only under pressure, in a superlattice or for some film stackings.
- G-02, G-03: family-wide and "unique platform" statements go beyond one compound with no memory measurement; another phase-change compound is already reported topological (C-010).
- Wording: "below EF" should read below the Dirac point; reference [18] lacks journal and year.

## 6. References

[46] supports its use, and supports the family statement for bulk Ge2Bi2Te5. [44], [45] and [47] support the family statement only in part (abstracts). [18] could be read only as an abstract, which gives no values. [19] could not be read. [54] was not checked.

## 7. Methods

Transport is sound. Structure determination is sound for phase and orientation but does not address cation order. The trARPES data are clear, but identification (photon energy, spin), dispersion fitting and an equilibrium energy reference are missing. Theory and data are shown side by side without overlay. No data or code statement.

## 8. What would settle the open questions

1. Spin-resolved and photon-energy-dependent (tr)ARPES of the crossing.
2. Cation occupancies for these crystals, a matching calculation, and its overlay on Fig. 3.
3. MDC fits with uncertainties on both sides of both cuts.
4. A Fermi-surface map compared with the Hall density.
5. Projected bulk bands over the pumped spectra to locate the gap.

There are no Critical findings; items 1 and 2 address the most important Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: Ge2Bi2Te5 is a 3D topological insulator | established in part |
| C-01: hole-type Fermi surface dominating transport | established in part |
| D-01: unoccupied topological surface state observed | established in part |
| D-02: Dirac point about 290 meV above E_F | established |
| E-03: calculated gap and Z2 = (000;1) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth and quality | 1 | Partially Supported | Minor | Medium |
| A-02 | (00l) reflections and exposed surface | 1 | Supported |  | High |
| A-03 | Powder refinement and lattice parameters | 1 | Partially Supported | Minor | Medium |
| A-04 | Ordered nonuple-layer structure | 2 | Partially Supported | Major | Medium |
| A-05 | EDX composition and antisites | 1 | Supported |  | Medium |
| A-06 | Colour key in the Fig. 1 caption | 1 | Contradicted | Cosmetic | High |
| B-01 | Metallic resistivity | 1 | Supported |  | High |
| B-02 | Weak positive magnetoresistance | 1 | Supported |  | High |
| B-03 | Hole-dominated transport | 1 | Supported |  | High |
| B-04 | Apparent carrier concentration | 2 | Supported |  | High |
| B-05 | Mobility | 2 | Supported |  | High |
| B-06 | Trend across the homologous series | 1 | Cannot Evaluate | Minor | Low |
| B-07 | Antisite carriers | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Hole-type Fermi surface and transport | 2 | Partially Supported | Major | High |
| C-02 | Band crossing E_F in ARPES | 2 | Unsupported | Major | High |
| C-03 | M-shaped bands | 1 | Partially Supported | Minor | Medium |
| C-04 | Assignment to bulk bands | 2 | Unsupported | Minor | High |
| C-05 | Agreement of ARPES with transport | 2 | Partially Supported | Minor | High |
| D-01 | Topological surface state observed | 2 | Partially Supported | Major | High |
| D-02 | Dirac-point energy | 2 | Supported |  | Medium |
| D-03 | Surface state spans the bulk gap | 2 | Unsupported | Major | High |
| D-04 | Dirac velocities | 2 | Unsupported | Major | High |
| D-05 | Anisotropic Dirac dispersion | 2 | Unsupported | Major | Medium |
| D-06 | Velocity difference in contours | 1 | Unsupported | Minor | Medium |
| D-07 | Why no linear upper cone | 2 | Unsupported | Minor | Medium |
| D-08 | Bulk conduction band above 0.4 eV | 2 | Unsupported | Minor | Medium |
| D-09 | Hexagonal contours below the node | 1 | Partially Supported | Minor | Medium |
| D-10 | Threefold contours at and above the node | 1 | Supported |  | Medium |
| E-01 | Calculated bulk gap | 1 | Supported |  | High |
| E-02 | HSE check | 2 | Cannot Evaluate | Minor | High |
| E-03 | Gap and Z2 invariant | 2 | Supported |  | Medium |
| E-04 | Surface states on the Te termination | 1 | Supported |  | High |
| E-05 | Calculation confirms the measured structure | 2 | Partially Supported | Major | High |
| F-01 | Earlier prediction | 1 | Supported |  | High |
| F-02 | Predictions for the A2B2X5 family | 1 | Partially Supported | Minor | Medium |
| F-03 | Scarcity of experiments | 1 | Supported |  | Medium |
| G-01 | Identification as a 3D topological insulator | 2 | Partially Supported | Major | High |
| G-02 | Materials platform | 1 | Unsupported | Minor | Medium |
| G-03 | Unique multifunctional platform | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Fu, Hexagonal Warping Effects in the Surface States of the Topological Insulator Bi2Te3, Phys. Rev. Lett. 103, 266801 (2009) [doi:10.1103/PhysRevLett.103.266801] | full_text | confirmed |
| C-002 | A. S. Frolov et al., Cation-intermixing driven evolution from a narrow avoided crossing to an enlarged inverted gap in Ge2Bi2Te5, arXiv:2611.15631 (2026) [arXiv:2611.15631] | full_text | confirmed |
| C-003 | J. Kim, J. Kim, K.-S. Kim, S.-H. Jhi, Topological Phase Transition in the Interaction of Surface Dirac Fermions in Heterostructures, Phys. Rev. Lett. 109, 146601 (2012) [doi:10.1103/PhysRevLett.109.146601] | full_text | confirmed |
| C-004 | T. M. Alakbarova et al., Phase equilibria of the GeTe-Bi2Te3 quasi-binary system in the range 0-50 mol% Bi2Te3, Phase Transitions 94, 366 (2021) [doi:10.1080/01411594.2021.1937625] | abstract | confirmed |
| C-005 | L. E. Shelimova et al., Structural and electrical properties of layered tetradymite-like compounds in the GeTe-Bi2Te3 and GeTe-Sb2Te3 systems, Inorg. Mater. 36, 235 (2000) [doi:10.1007/BF02757928] | metadata | unverified |
| C-006 | C. W. Sun, M. S. Youm, Y. T. Kim, Crystallization behavior of non-stoichiometric Ge-Bi-Te ternary phase change materials for PRAM application, J. Phys. Condens. Matter 19, 446004 (2007) [doi:10.1088/0953-8984/19/44/446004] | abstract | confirmed |
| C-007 | B. Sa et al., Pressure-induced topological insulating behavior in the ternary chalcogenide Ge2Sb2Te5, Phys. Rev. B 84, 085130 (2011) [doi:10.1103/PhysRevB.84.085130] | abstract | confirmed |
| C-008 | B. Sa et al., Topological Insulating in GeTe/Sb2Te3 Phase-Change Superlattice, Phys. Rev. Lett. 109, 096802 (2012) [doi:10.1103/PhysRevLett.109.096802] | abstract | confirmed |
| C-009 | Y. Li et al., Stacking-layer-tuned topological phases in M2Bi2Te5 (M = Ge, Sn, Pb) films, Phys. Rev. B 108, 085428 (2023) [doi:10.1103/PhysRevB.108.085428] | abstract | confirmed |
| C-010 | M. Nurmamat et al., Topologically Nontrivial Phase-Change Compound GeSb2Te4, ACS Nano 14, 9059 (2020) [doi:10.1021/acsnano.0c04145] | abstract | confirmed |
| C-011 | J. A. Sobota, Y. He, Z.-X. Shen, Angle-resolved photoemission studies of quantum materials, Rev. Mod. Phys. 93, 025006 (2021) [doi:10.1103/RevModPhys.93.025006] | full_text | confirmed |

## Appendix C: Limits of this review

- [19] (C-005) was not readable; B-06 and B-07 are Cannot Evaluate. [54] was not checked.
- [18], [44], [45], [47], [23] and [24] were read as abstracts only.
- C-001, C-003 and C-011 were read as arXiv versions. C-002 is a preprint; its figures were not viewed.
- Slopes and energies were read from rendered figures; no raw data are available.
- Background references were not checked.
