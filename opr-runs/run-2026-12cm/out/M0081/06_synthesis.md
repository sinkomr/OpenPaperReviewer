# Review of "Characterizing the Percoll-induced interaction potential of red blood cells from micro- to macro-scale"

| | |
|---|---|
| Paper | arXiv:2612.35635v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper states that a Claude model assisted with its code and text; this review was also written by a Claude model.

## 1. Summary

The paper measures a force peak between pairs of red blood cells in Percoll with optical tweezers and the neighbour structure of dense suspensions with confocal microscopy, and feeds both into a continuum model of band formation in density gradients. The confocal pair structure and the neighbour count of about three in dense samples are solid. The central claim, that the measured energy reproduces the onset Percoll concentration with no adjusted amplitude, is not established. The reason is that the closure divides the model's interaction term by the bulk volume fraction of 0.03. Part of that factor can be defended, but it leaves a drive 4 to 7 times larger than bond depth times neighbour count, and without that excess no measured condition would form bands. Further, the tweezer energy is integrated only to the first force minimum with the cells still attached, the millimetre length is taken from the pattern itself, and the model's gradient is lower than that of the Percoll series whose onset it is compared with.

**In plain language.** The authors measured how strongly red blood cells stick together and how many neighbours each has when crowded. They then used these numbers to explain why bands appear in a centrifuge tube. The measurements of crowded structure look reasonable, but the match between the small-scale numbers and the bands depends on a multiplying factor that is assumed, not derived or measured.

## 2. What the paper establishes

- The first force peak between two cells grows with Percoll content from 25 to 50% (A-01, A-04), and the adhesion is far above thermal energy (A-07).
- Dense suspensions form branched rouleaux with about three first-shell neighbours per cell (B-01, B-02, B-03); the first peak of g(r) sharpens with Percoll (B-04) and the neighbour count rises only weakly (B-05). The boundary correction of g(r), the second counting route and the disclosed exclusions are sound method.
- The linear analysis of the continuum model is correct (C-01) and the solver follows it to about 15% (D-07). The pair structure does not determine the stiffness length (C-05).
- The earlier model used a fitted interaction, and measuring it is a worthwhile aim (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The onset prediction depends on an unexplained factor of 4 to 7 in the drive (D-01)

The paper divides the interaction term by the bulk volume fraction, "Assuming a locally jammed system" (p. 7; SI S1(v)). The drive then equals n_c W_tw/(phi_s zeta), with phi_s = 0.15 to 0.25 the volume fraction of the confocal sample, and the threshold is E_int > 20.6 aJ. Eq. 6 with phi_0 = 0.03 and the paper's nu would need about 690 aJ. The authors can reply that a cell keeps its neighbours on dilution, which removes phi_0. That reply gives a drive of n_c W_tw/zeta only: bands then need n_c W_tw above 69 aJ, and the measured conditions reach about 35 aJ. The paper's own 3% data show fewer neighbours still (1.4 at IPS 80%, SI S12; about 13 aJ). A local phi_0 of 0.3 or 0.5 does not rescue the banding IPS 63% sample. The closure also removes any dependence on hematocrit, while the 1% sample does not band. What can be said is only that n_c W_tw is within an order of magnitude of the buoyancy scale. A derivation of the drive for a dilute aggregating suspension, or a measured growth rate against hematocrit and Percoll content, would resolve this.

### 3.2 Major

#### I-2: The tweezer energy is not shown to be the pair bond depth (A-06)

The integral stops at the first force minimum, over moving-trap displacement, while the cells are still attached; forces rise again afterwards and pairs were not always separated. The coordinate includes bead lag and cell stretching, and the effective width of 1.13 um is far larger than the size of the depleting particles. AFM measurements that integrate to separation give, for dextran, energies of hundreds of attojoules [C-002, preprint], a different depletant and method. Values above IPS 50%, including all banding conditions, are extrapolated. Pulls to complete separation with video-measured cell separation would settle it.

#### I-3: The drive rests on an assumed closure and a chosen density (C-02, C-03, C-04)

u = -W g is not derived by the athermal argument or by the thermal closure invoked for it. E_int also scales with phi_gel = 0.30, chosen below the 0.43 to 0.55 that the paper's own g(r) gives; the simulations do not depend on it, but E_buoy separates the groups only for phi_gel between 0.21 and 0.36. Particle simulations of the closure and a measured density inside bands would settle it.

#### I-4: Model gradient and sorting of conditions against the experiment (D-03, D-04)

The solver uses a gradient of about 134 kg/m^4, close to that of the hematocrit series (media 8 g/L apart). The IPS series, which supplies the observed onset, used media 14 g/L apart, nominally about 280 kg/m^4 over a 5 cm column (230 over 6 cm). That raises the threshold to 36 to 43 aJ and, at the upper value, removes bands at IPS 60 and 63%. The buoyancy criterion of Eq. 14 contains no gradient at all, and it sorts confocal conditions whose banding was not observed. For the banded samples the model itself crosses its band threshold by 60 min only at IPS 90% (SI S13). Measuring the tube density profiles and stating each spin time would settle these.

#### I-5: The millimetre length is taken from the pattern, and the spacing tests are weak (D-05, D-06, D-08, E-01)

The spacing is a centroid of a broad spectrum with several maxima. Reading it as the fastest linear mode is an assumption the paper says time-resolved data would be needed to test. The measured interaction gives a length of micrometres on its first shell, not hundreds. A constant 2.40 mm predicts the five centroids as well as the model does (mean absolute error 0.154 against 0.158 mm), and the spectrum runs use a drive 1.6 times that of the onset runs, without which none of the five samples crosses the band threshold at 75 min.

#### I-6: Dense-sample neighbour counts carried to dilute band samples (B-06)

The contact peak also forms at 3%, but neighbours per cell are far fewer: 1.4 against 3.2 to 3.9 at IPS 80% (SI S12) and, computed from the same section, about 0.3 against 2.5 to 2.8 at IPS 20%. The dense count is therefore not a conservative value for the dilute suspension.

#### I-7: Orientation argument (D-12)

The anisotropy that makes horizontal bands grow is read at the edge of the confocal window, where by the paper's own SI S6 the lengths are set by the uncorrelated background.

#### I-8: The micro-to-macro connection as a whole (E-02)

It inherits I-1 and I-5. What stands is a proposed scheme and an order-of-magnitude comparison.

## 4. Minor and cosmetic points

- A-01, A-02, A-03, A-05: state pair and donor numbers; quantify the second peak; test the peak assignment; flag extrapolated values wherever used.
- B-07: the confocal media list cannot produce the IPS 60-87% or 15% hematocrit conditions.
- D-02, D-09, D-11, D-13: single tubes; gain over the old model comes from the fitted length; sharpness scan has four points; hematocrit trend mixes protocols.
- D-10: the times of 48 to 69 min depend on grid and seeding; say so.
- E-04: "within a factor of 3" holds for the banding conditions only; say so.
- E-05: the Percoll-against-dextran force statement has no source and conflicts with AFM dextran forces.
- E-06: Zenodo DOIs did not resolve on 2026-12-26.
- Citation wording: B2 is an integral of the Mayer function, not of the interaction [C-006].

## 6. References

[24] supports the statements about the earlier model and the density spread; its linear-gradient protocol spins 30 min, against the 60 min given for the IPS series, and its hematocrit series (8 mg/mL over 5 cm) has about the gradient of the present solver. [9] supports the background statement and serves here as a benchmark. [6] was read only as an abstract, which supports that both mechanisms act in disaggregation. [40] supports rouleau formation in Percoll under centrifugation in dilute chambers. [23] supports aggregation in Percoll; the density spread was not seen in the part read. [36] supports the virial analogy only in part. The other references were not read.

## 7. Methods

Confocal analysis and disclosure of exclusions are sound. The tweezer integration, the model prefactor and gradient, and the band analysis with one tube per condition are the gaps. Trap calibration values and sample numbers are not reported.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) a derived or measured prefactor for the drive in a dilute suspension; (2) measured tube density profiles used as G in the model.

Then: (3) initial growth rate and wavelength from imaging during centrifugation; (4) complete-separation pulls at two rates with a PBS control; (5) structure inside banded samples; (6) a new prediction at a different gradient or IPS, made before measuring; the spin time of each series; (7) sample numbers and published data deposits.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: tweezers quantify the pair bond depth | established in part |
| A-07: bond far above thermal energy | established |
| B-01: coordination number from g(r) | established |
| C-03: drive is the cohesive binding energy | established in part |
| D-01: onset reproduced without adjusted amplitude | not established |
| D-06: stiffness length from the frozen fastest mode | established in part |
| E-01: spacing set by moments of the same interaction | established in part |
| E-02: micro to macro connection | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Separation force rises with IPS | 1 | Partially Supported | Minor | Medium |
| A-02 | Two peaks, the second independent of IPS | 2 | Partially Supported | Minor | Medium |
| A-03 | Attribution of the peaks to depletion and bridging | 2 | Partially Supported | Minor | Medium |
| A-04 | Linear force law | 1 | Supported | none | High |
| A-05 | Extrapolation above IPS 50% | 2 | Partially Supported | Minor | Medium |
| A-06 | Bond depth of the cell pair | 2 | Partially Supported | Major | High |
| A-07 | Bond far above thermal energy | 2 | Supported | none | Medium |
| B-01 | Coordination number from g(r) | 1 | Supported | none | Medium |
| B-02 | Agreement with direct contact count | 1 | Supported | none | Medium |
| B-03 | Rouleaux with cross-links | 1 | Supported | none | High |
| B-04 | First peak sharpens with IPS | 1 | Supported | none | Medium |
| B-05 | Weak rise of n_c, no hematocrit correlation | 1 | Supported | none | High |
| B-06 | Dense first shell applies at band volume fraction | 2 | Partially Supported | Major | High |
| B-07 | Density-matched confocal media | 1 | Contradicted | Minor | High |
| C-01 | Gradient expansion and fastest mode | 1 | Supported | none | High |
| C-02 | Structure-weighted interaction without Boltzmann closure | 2 | Unsupported | Major | Medium |
| C-03 | Drive equals cohesive binding energy | 2 | Partially Supported | Major | High |
| C-04 | Density of the bonded phase | 2 | Partially Supported | Major | High |
| C-05 | Pair structure holds no information on l | 2 | Supported | none | High |
| D-01 | Onset predicted with no adjusted amplitude | 3 | Unsupported | Critical | High |
| D-02 | Onset between IPS 27 and 63% | 1 | Partially Supported | Minor | Medium |
| D-03 | Model classification agrees with experiment | 2 | Partially Supported | Major | Medium |
| D-04 | One critical concentration from E_int against E_buoy | 2 | Partially Supported | Major | High |
| D-05 | Band spacing 2.3 mm | 2 | Partially Supported | Major | High |
| D-06 | Stiffness length from frozen fastest mode | 2 | Partially Supported | Major | High |
| D-07 | Solver reproduces linear spacing | 1 | Supported | none | Medium |
| D-08 | One l gives the mean spacing of five samples | 2 | Partially Supported | Major | High |
| D-09 | Improvement over the published model | 1 | Partially Supported | Minor | High |
| D-10 | Predicted time of appearance | 2 | Partially Supported | Minor | Medium |
| D-11 | Onset sharpest at the same l | 2 | Partially Supported | Minor | Medium |
| D-12 | Orientation: axial growth wins above onset | 2 | Unsupported | Major | High |
| D-13 | Threshold falls with hematocrit | 2 | Partially Supported | Minor | Medium |
| E-01 | Spacing set by moments of the same interaction | 2 | Partially Supported | Major | High |
| E-02 | Microscopic bond connected to macroscopic instability | 3 | Partially Supported | Major | High |
| E-03 | Interaction was previously assumed | 1 | Supported | none | High |
| E-04 | Measured energies within factor 3 of threshold | 1 | Partially Supported | Cosmetic | Medium |
| E-05 | Percoll forces above physiological and dextran | 2 | Contradicted | Minor | Medium |
| E-06 | Data and code availability | 1 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maurer et al., PNAS 2025 | full_text | confirmed |
| C-002 | Steffen et al., PRL 2013 | full_text | confirmed |
| C-003 | Moreno et al., Biophys. J. 2025 | abstract | confirmed |
| C-004 | Hoffman and Inoue, PNAS 2006 | full_text | confirmed |
| C-005 | Maurer et al., Cells 2022 | abstract | confirmed |
| C-006 | Noro and Frenkel, JCP 2000 | full_text | confirmed |
| C-007 | DOI handle records of the Zenodo deposits | full_text | confirmed |

## Appendix C: Limits of this review

- The code and data deposits could not be obtained, so no simulation or analysis was rerun; numbers above are hand recomputations from the paper's printed values.
- The solver gradient is computed from values in SI S8 to S10, not stated as a gradient; the experimental gradient is nominal from syringe densities and an approximate column height.
- [9] and [36] were read as preprints; [6] and [23] effectively as abstracts; the published main text of [24] was read in Phase 7, its published SI was not opened.
- Most background references were not read.
- Figure values were read at 300 dpi or at page scale with the stated reading uncertainties.
