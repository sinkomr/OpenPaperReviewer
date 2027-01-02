# Review of "Observation of a structurally driven, reversible topological phase transition in a distorted square net material"

| | |
|---|---|
| Paper | arXiv:2602.03937 v2 |
| Notices on the paper | none found (arXiv abstract page; the page says "Accepted by PRL") |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that potassium deposited on GdPS closes the gap of a buried phosphorus layer, passes through a Dirac crossing, inverts the bands and forms a two-dimensional topological insulator, and that a structural relaxation, not doping, drives this. The ARPES data establish that the roughly 0.74 eV separation at Y closes with K dosing into linearly dispersing branches, and that annealing reopens a gap. The band inversion, the structural mechanism and the topological phase are weaker than stated. The most important reason is that the structural mechanism rests on a calculation: the offered ARPES evidence of a lattice change has no momentum scale and does not match the calculation, which keeps the lattice period fixed.

**In plain language.** Adding potassium atoms to the surface of this crystal clearly changes how electrons just below the surface move, and heating removes the change. The authors' computer model says a small shift of atoms causes it. The experiment does not yet show that shift. The special "topological" state is predicted by calculation, sits well below the energy where electrons conduct, and has not been seen.

## 2. What the paper establishes

- The P layers of GdPS are distorted chains, and the distortion opens a gap (A-01, A-02); the cleaved surface is best matched by the SGd termination (A-05).
- Pristine GdPS shows a Y-point pocket and a separation of about 0.74 eV (B-02, B-04), with a trivial calculated phase (B-06).
- K dosing closes the separation (C-01) into linear branches with no resolved gap over about 1.6-1.9 eV (C-06, C-07). The two light polarizations weight the two branches differently (D-01).
- Annealing once from the critical dose restores a gapped spectrum (G-01).
- Within DFT: charge without relaxation shifts the bands almost rigidly (E-01); the P-P angle falls from 100.5° to 98.0° (E-04); the first P layer is affected far more than deeper ones (E-08); the relaxed, dosed slab shows an inversion of about 0.2 eV (D-05). The pair of counterfactual slabs is a well-chosen test inside the model.
- The Fermi surface stays twofold, so the square net is not restored (E-07).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in at least a narrower form.

### 3.2 Major

#### I-1: The structural driver is a model result; the experimental support for a lattice change does not hold (E-03, E-05)

Figs. S5 and S6 show, within DFT, that gap closure needs the K-induced relaxation of the first P layer. The claim that this "directly" proves the observed transition is structurally driven goes further; the supplement says the structural change and doping cannot be separated experimentally (p. 14).

The "direct experimental evidence" is a smaller Y-Y spacing after dosing (Figs. S7, S8), about 4-5% as read from the marker lines. The plots have no momentum scale or uncertainties. A common momentum-scale change (work function, local fields, alignment) is not excluded: the reference features near Γ are about 3.5 times closer together than the Y markers, and the dosed map appears mirror-symmetrized. The calculation cannot predict the shift, because its cell is fixed: from the values in Fig. S6 the chain repeat is 5.383 Å before and 5.387 Å after. The supplement's statement that the first P layer changes its in-plane lattice constant is therefore contradicted by the figure it cites (E-06, a wording error for the mechanism itself). What changes are bond angles and bond lengths inside the same cell. In LaSbTe a similar K-driven switching was attributed to electron doping, with the surface structure left to be confirmed [C-004].

Resolution: a structural probe of the dosed surface (LEED, surface diffraction), or a calibrated momentum measurement, and wording that presents the mechanism as calculated.

#### I-2: The band inversion is not established by the data shown (D-03)

In Fig. 4(e), MDC peak positions and straight-line fits to them give an overlap of about 0.4-0.5 eV (apexes near -0.7 and -1.15 eV). Near a band edge MDC peaks persist in the lineshape tails, which can bias both the points and the vertices outward. Energy profiles this review took from the images of Fig. 4(c,d) at the two apexes peak near -1.0 eV for both polarizations, each about 0.5 eV wide. This is an indication from a colour image, not a refit of data. The calculated inversion is 0.21 eV (Fig. S4(b)). EDCs at Y in both polarizations, on one surface, would decide it.

#### I-3: The topological insulator phase is less than stated (F-02, F-03)

Fig. 4(j) shows edge branches, but the bulk continuum stripes run unbroken through its 40 meV window, so no gap is visible and none is quantified. Spin-orbit coupling, on which the Z2 invariant depends [C-009], is not mentioned. The relevant gap lies about 0.96 eV below E_F, and the calculated dosed layer has other bands crossing E_F (Figs. S3(d), 4(i)): it would be a metal with topologically nontrivial bands below the Fermi level, not a 2D insulator. The abstract's "as inferred from theory" is accurate about the method; the phase name is not.

Resolution: a calculation with stated spin-orbit coupling showing the gap, its size and position.

## 4. Minor and cosmetic points

- A-03: the X-ray refinement referred to in [34] is not supplied; the "[link]" is a placeholder.
- A-04: a comparison with a hypothetical square net does not show a "tetragonal to orthorhombic structural phase transition".
- A-06: layer weights do not show that the first P layer dominates photoemission; deeper P layers have nearly the same bands.
- B-03: the calculated constant-energy contours agree only loosely with the data.
- E-06: the in-plane lattice constant does not change in the slab calculation; bond angles and lengths do.
- B-05: the conclusion's "~1 eV" gap is 0.74 eV in Fig. 2(e).
- C-02, C-04: the flat band is not visible in Fig. 3(f,g); the critical dose is located by eye with a large dose step.
- C-05: lack of photon-energy dispersion does not distinguish a surface state from a quasi-2D bulk state [C-008].
- C-08: no data shown extend the dispersion beyond 2 eV.
- D-02: the geometry drawn in Fig. S4(a) does not give the two polarizations the parity the text assigns [C-008].
- E-02: Fig. S5(b) shows gap closure but does not demonstrate an inversion.
- F-01: the charge-centre plots agree with the stated Z2 only on close enlargement, and spin-orbit coupling is not stated.
- F-04: mirror protection holds only without spin-orbit coupling [C-005].
- G-02: one anneal from the critical dose does not show precise or complete control.
- H-01: the remark holds for substitution, but two of the paper's own strain references report reversible control [C-001] [C-002].
- H-03, H-04: the comparison omits that [22] already reported reversible K-driven switching [C-004]; "unique route" is not testable.
- Labelling: Fig. S11 panels say "GdS termination", its caption "SGd termination"; Fig. S5(a) gives 100.8° for the unrelaxed layer that Fig. S6 gives as 100.5°.

## 6. References

[9] and [10] support the strain-induced transitions they are cited for, but report reversibility, against the remark in the same sentence. [17] and [35] support their use. [30] supports the structural statements. [22] supports the comparison in part (restoration is inferred there). [27] supports the symmetry argument only without spin-orbit coupling. Other references were checked for their records only, not read; [5] and [10] carry published corrections, which were not opened.

## 7. Methods

ARPES dosing is monitored by K 3p core levels and referenced to Au, but panels are not tied to samples, temperatures or beamlines. Momentum axes, fit uncertainties and the symmetrization are missing. The DFT termination and counterfactual tests are sound in design; spin-orbit coupling and Gd 4f treatment are not stated. No replicate data, data statement or structure files are given.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. A structural measurement of the dosed surface, or a calibrated, unsymmetrized momentum comparison with a reference at large |k|.
2. EDCs at Y in LV and LH beyond critical dosing, fitted.
3. Gap, Z2 and edge spectrum with spin-orbit coupling stated, with the gap's energy relative to E_F.
4. Repeated dose-anneal cycles with core levels and gap values.
5. Raw spectra, XRD refinement and DFT inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: pristine gap of 0.74 eV | established |
| C-07: gapless Dirac state with about 2 eV dispersion | established |
| D-03: band inversion beyond critical dose | established in part |
| E-03: structurally, not electronically, driven | established in part |
| E-08: change confined to the sub-surface P layer (calculation) | established |
| F-03: 2D topological insulator | established in part |
| G-01: reversibility on heating | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | P layers form armchair chains | 1 | Supported | none | High |
| A-02 | Distortion gaps the square-net crossing | 1 | Supported | none | Medium |
| A-03 | Bond angle 100.6 degrees from XRD | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Tetragonal to orthorhombic transition | 2 | Unsupported | Minor | High |
| A-05 | Cleavage exposes the SGd termination | 2 | Supported | none | Medium |
| A-06 | First P layer dominates pristine ARPES | 2 | Partially Supported | Minor | Medium |
| B-01 | 81 eV probes the kz = 0 plane | 1 | Supported | none | Medium |
| B-02 | Fermi surface is a pocket at Y | 1 | Supported | none | High |
| B-03 | DFT captures most dispersions | 1 | Partially Supported | Minor | Medium |
| B-04 | Pristine gap of 0.74 eV at Y | 1 | Supported | none | High |
| B-05 | Conclusion: gap of about 1 eV | 1 | Partially Supported | Minor | High |
| B-06 | Pristine phase is trivial | 1 | Supported | none | Medium |
| C-01 | Dosing closes the gap | 2 | Supported | none | High |
| C-02 | Flat band stays unchanged | 1 | Partially Supported | Minor | Medium |
| C-03 | Cycles 4-5 give about one K monolayer | 1 | Supported | none | Medium |
| C-04 | Critical dose is where bands touch | 2 | Partially Supported | Minor | Medium |
| C-05 | No photon-energy dispersion proves surface state | 2 | Unsupported | Minor | High |
| C-06 | Linear MDC peaks show a Dirac crossing | 2 | Supported | none | Medium |
| C-07 | Gapless Dirac state at critical dosing | 2 | Supported | none | Medium |
| C-08 | Dispersion exceeds 2 eV | 2 | Unsupported | Minor | High |
| D-01 | Polarization separates hole and electron bands | 1 | Supported | none | High |
| D-02 | Dichroism follows from M100 symmetry | 2 | Unsupported | Minor | Medium |
| D-03 | Band inversion seen beyond critical dose | 2 | Partially Supported | Major | Medium |
| D-04 | Inverted gap too small for ARPES | 1 | Supported | none | High |
| D-05 | Slab DFT shows inversion after dosing | 2 | Supported | none | Medium |
| D-06 | Bulk remains gapped and trivial | 1 | Supported | none | Medium |
| E-01 | Doping alone does not close the gap | 2 | Supported | none | High |
| E-02 | Distortion alone gives inversion | 2 | Partially Supported | Minor | Medium |
| E-03 | Transition is structurally, not electronically, driven | 3 | Partially Supported | Major | High |
| E-04 | P-P angle falls to 98.0 degrees | 2 | Supported | none | High |
| E-05 | ARPES shows the lattice change directly | 3 | Unsupported | Major | Medium |
| E-06 | Only first P layer changes lattice constant | 3 | Contradicted | Minor | High |
| E-07 | Perfect square net is not restored | 1 | Supported | none | Medium |
| E-08 | Change confined to the sub-surface P layer | 2 | Supported | none | Medium |
| F-01 | Z2 changes from 0 to 1 | 3 | Cannot Evaluate | Minor | Medium |
| F-02 | Edge states connect bands inside the 2D gap | 3 | Unsupported | Major | Medium |
| F-03 | Dosed layer is a 2D topological insulator | 3 | Partially Supported | Major | Medium |
| F-04 | Mirror symmetry protects the Dirac bands | 2 | Partially Supported | Minor | Medium |
| G-01 | Annealing reopens the gap | 2 | Supported | none | Medium |
| G-02 | Transition precisely and reversibly controlled | 2 | Partially Supported | Minor | High |
| H-01 | Strain and substitution lack reversibility | 1 | Partially Supported | Minor | High |
| H-02 | LaSbTe restores glide symmetry under K | 1 | Supported | none | High |
| H-03 | Novelty relative to earlier work | 2 | Partially Supported | Minor | High |
| H-04 | Unique route to control topology | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Zhang et al., Observation and control of the weak topological insulator state in ZrTe5, Nat. Commun. 12, 406 (2021) | full_text | confirmed |
| C-002 | C. Lin et al., Visualization of the strain-induced topological phase transition in a quasi-one-dimensional superconductor TaSe3, Nat. Mater. 20, 1093 (2021) | full_text | confirmed |
| C-003 | J. Kim et al., Observation of tunable band gap and anisotropic Dirac semimetal state in black phosphorus, Science 349, 723 (2015) | full_text | confirmed |
| C-004 | J. Bannies et al., Electronic switching of topology in LaSbTe, Nat. Mater. 25, 427 (2026) | full_text | confirmed |
| C-005 | S. Klemenz, L. Schoop and J. Cano, Systematic study of stacked square nets: From Dirac fermions to material realizations, Phys. Rev. B 101, 165121 (2020) | full_text | confirmed |
| C-006 | G. Acharya et al., Insulator-to-metal transition and isotropic gigantic magnetoresistance in layered magnetic semiconductors, Adv. Mater. 36, 2410655 (2024) | full_text | confirmed |
| C-007 | Y. K. Kim et al., Fermi arcs in a doped pseudospin-1/2 Heisenberg antiferromagnet, Science 345, 187 (2014) | full_text | confirmed |
| C-008 | A. Damascelli, Z. Hussain and Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |
| C-009 | A. A. Soluyanov and D. Vanderbilt, Computing topological invariants without inversion symmetry, Phys. Rev. B 83, 235401 (2011) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data, structure files, DFT inputs or XRD refinement were available.
- Values read from figures (gap, Y spacing, DFT band positions, profiles of Fig. 4(c,d), the symmetrization test) come from the rendered PDF images and are approximate.
- Every outside source this review relies on was opened and is confirmed or corrected (citation verification: all). All were read as arXiv versions; published versions, and the published correction to [10], were not opened. The paper's other references were not read, and no finding rests on them.
- The published version of the paper, if any, was not opened.
