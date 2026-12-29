# Review of "Observation of Critical Current Minimum in Super-Honeycomb Josephson Junction Arrays"

| | |
|---|---|
| Paper | arXiv:2607.16500v2 |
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

The paper reports transport on three Al–InAs junction arrays. The central observation stands: in the small super-honeycomb device at one flux quantum per unit cell, the critical current vanishes near 100 mT of in-plane field and returns, and the other two devices show no such minimum in the sweeps given. What is not established is why. One device of each type cannot separate geometry, size and junction hybridisation; hybridisation is never observed; orbital effects under the superconducting islands are not examined; and the model shown computes no critical current. The most important reason is that the attribution rests on a three-device comparison in which several things change at once.

**In plain language.** The researchers found that a particular honeycomb-like chip briefly loses its ability to carry current without resistance at a certain magnetic field, then regains it. That observation is clear in their data. Their explanation for it is a possibility that has not yet been tested.

## 2. What the paper establishes

- Commensurate critical-current peaks with periods that match the lattice areas (B-01, B-02).
- Clear four-fold-like and six-fold modulation with in-plane field angle, following junction orientations (C-01, C-02), in line with single-junction data (C-04).
- Smooth decay with in-plane field in the square array and in the small array at zero flux (D-01, D-02).
- A distinct minimum and recovery at f = 1 in the small super-honeycomb, with a second, independent sweep (Fig. 3d) showing that only f = ±1 is suppressed at 100 mT (D-03, D-04), and no such minimum in the other two devices (D-05).
- That a single-junction Fraunhofer pattern is unlikely to cause the minimum: the same device at f = 0 has none at 100 mT (D-06).
- XY ground states with complementary plaquette occupation at f = 1 and 2 (E-01), and an explicit statement that the XY model does not explain the minimum (E-04).

Fig. 3d is a useful control: peaks at 0, ±2 and ±3 sit at their nominal fields at 100 mT, which argues against a perpendicular-field offset as the cause of the minimum (provided that axis was not re-centred).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The origin of the minimum is not isolated (A-02, F-01)

The control is not cleanly outside the hybridisation regime: its 6-junction plaquettes have d = 670 nm against ξ ≈ 671 nm, and d/ξ across all devices spans only 0.35 to 1.9. The square array, "inside" the regime, shows no minimum. The large array also differs in cell area, island width, critical current and frustration response. Hybridisation is not measured or calculated. Orbital phases in the proximitised 2DEG under the islands, whose size also differs between devices [C-006], are not examined either; a single-junction Fraunhofer node is disfavoured (D-06), but an orbital effect acting through the network is not excluded. What stands: the minimum depends on the device's geometry or scale. Resolution: replicate devices with graded island length, and a model with non-nearest-neighbour coupling and orbital phases that reproduces it.

#### I-2: The model does not carry the statements made about it (E-02)

No calculated critical current is shown, although the text says the reduction aligns with experiment. For equal junction lengths, φ0 ∝ L sin θ on a lattice of equal bonds is a gradient, φ0_ij = χ_j − χ_i, and can be absorbed into the island phases: a uniform in-plane field then changes nothing in the bulk of Eq. (1). Every modelled field effect therefore comes from the random lengths, whose width is not stated. The paper's own statement that the model does not explain the minimum (p. 5) does not supply the missing Ic for the decay. Resolution: disorder-averaged Ic(B∥) with stated parameters.

#### I-3: Rashba attribution of the angle dependence (C-03)

The data show modulation locked to junction directions, not which mechanism produces it. The cited junction study measures the perpendicular maximum; its model reproduces it when Rashba coupling exceeds Dresselhaus but not the finding that it is always perpendicular, which it says has previously been attributed to flux focusing by the Al contacts [C-001]. Resolution: gate or crystal-axis dependence, or modelling of flux focusing and orbital terms.

#### I-4: Vortex positions are simulated, not observed (B-08)

The abstract states that vortices localise on distinct plaquettes "as predicted". Integer-f peaks show commensurate states but not where vortices sit. The body and conclusion word this as a prediction; the abstract should too. Resolution: word as a model prediction, or image the vortices.

## 4. Minor and cosmetic points

- A-01: ξ is an order-of-magnitude estimate; Δ = 1.764 kBTc at 1.1 K is 167, not 160 µeV.
- B-03: no f = 2/3 feature is distinguishable.
- B-04: the 0-to-1-flux suppression reads as about 0.2–0.4, not 1/2π. B-05: its stated origin is untested.
- B-06: what rises with Ic is finite-bias dV/dI, not a measured normal resistance.
- B-07: adding Φ0 to every plaquette is a symmetry; the swap is between f = 1 and f = 2.
- C-05: the cited preprint quotes 150 nm, not 300 nm, and neither value follows from its own m* and α by the usual formulas (about 64 or 127 nm, calculation).
- C-06: the 0°/90° asymmetry explanation is untested. A tilt of about 0.19° about the current axis would give the square array's ratio (from Fig. 1d, assuming its f dependence holds at 220 mT). This does not affect the six-fold pattern or Fig. 3 at θ = 0.
- D-06: the Fraunhofer margin is overstated; counting the islands, the node estimate is about 0.3–0.55 T, 3–5 times the field of the minimum, not more than ten.
- E-03: the f = 1 versus f = 0 disorder comparison rests on one set of snapshots with unstated parameters; the conclusions do not depend on the ordering.
- Fig. 4(e) is labelled f = 1 while its caption says f = 0.
- C-07, D-07: supplementary data absent; every reference to it reads "S.??".
- F-02: next-nearest-neighbour explanation is a presumption.
- F-03: of [52]–[54], [54] reports the minimum; the preprint of [53] says its devices could not reach that limit.
- Measurement temperature and sweep protocol are not stated. "ξABC" (p. 2) is a typo; [45] and [50] are one paper listed twice.

## 6. References

[50], [54], [28], [37], [47], [32] support their use. [46] supports the observation but not a Rashba-only reading. [36] supports in part (150 nm in the preprint; published title differs from the preprint's). [53] does not support the observation attributed to it (preprint). [52] could not be judged: its preprint reports no critical-current minimum. [34] supports the concept in one dimension. [42], [43] and the older array literature were checked only at record level or not at all; no finding rests on them.

## 7. Methods

Transport maps show the headline features directly (sound). Field-misalignment handling is not described. One device per geometry. Orbital effects in the network are not treated. The simulation illustrates ground states but reports no observable to compare. No data or code statement and no supplement.

## 8. What would settle the open questions

No finding is Critical. In order of value:
1. Reproduce the minimum in a second small device and a graded series of island lengths (I-1).
2. Single-junction or orbital calculation for the in-plane response at these island sizes (I-1).
3. Disorder-averaged Ic(B∥, f) from the model, with and without longer-range coupling (I-2).
4. Ic(B∥) at f = 2: Eq. (1) makes f = 1 and 2 equivalent, so a difference isolates physics outside it.
5. B⊥ re-zeroed at each (B∥, θ); posting the supplement; temperature and protocol.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: devices inside and outside the hybridisation regime | established in part |
| B-01: peaks at rational fillings | established |
| B-08: vortices on distinct plaquettes | established in part |
| C-01: periodic angular oscillations | established |
| C-03: they reflect Rashba coupling | established in part |
| D-03: minimum at f = 1 | established |
| D-05: absent in the other arrays | established |
| F-01: joint geometric and hybridisation origin | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coherence-length estimate | 1 | Partially Supported | Minor | Medium |
| A-02 | Which arrays are inside the hybridisation regime | 2 | Partially Supported | Major | Medium |
| B-01 | Peaks at rational fillings | 1 | Supported | none | High |
| B-02 | Periods match unit-cell areas | 1 | Supported | none | Medium |
| B-03 | Feature near f = 2/3 | 1 | Unsupported | Minor | Medium |
| B-04 | Suppression from zero to one flux | 1 | Partially Supported | Minor | Medium |
| B-05 | Origin of the Fraunhofer-like envelope | 2 | Unsupported | Minor | Medium |
| B-06 | Resistance tracks critical current | 1 | Partially Supported | Minor | Medium |
| B-07 | Flux-addition symmetry argument | 1 | Partially Supported | Minor | High |
| B-08 | Vortex localisation on distinct plaquettes | 2 | Partially Supported | Major | High |
| C-01 | Periodic angular oscillations | 1 | Supported | none | High |
| C-02 | Maxima where the field is normal to a junction current | 1 | Supported | none | Medium |
| C-03 | Rashba origin of the oscillations | 2 | Partially Supported | Major | Medium |
| C-04 | Single-junction precedent | 1 | Supported | none | High |
| C-05 | Spin-orbit length | 1 | Partially Supported | Minor | Medium |
| C-06 | Explanation of the 0°/90° asymmetry | 2 | Unsupported | Minor | Medium |
| C-07 | Where the angular effect is strongest | 1 | Cannot Evaluate | Minor | High |
| D-01 | Square-array field dependence | 1 | Supported | none | High |
| D-02 | Small array at zero filling | 1 | Supported | none | Medium |
| D-03 | Minimum at f = 1 in the small super-honeycomb | 2 | Supported | none | High |
| D-04 | Only the f = 1 peak is reduced at 100 mT | 1 | Supported | none | High |
| D-05 | Minimum absent in the other two arrays | 2 | Supported | none | Medium |
| D-06 | Fraunhofer interference ruled out | 2 | Supported | none | Medium |
| D-07 | Same features at 60° and 120° | 2 | Cannot Evaluate | Minor | High |
| E-01 | Simulated stable configurations | 1 | Supported | none | Medium |
| E-02 | Simulated reduction of critical current | 2 | Unsupported | Major | High |
| E-03 | Disorder stronger at f = 1 | 2 | Partially Supported | Minor | High |
| E-04 | XY model does not explain the minimum | 1 | Supported | none | Medium |
| F-01 | Joint geometric and hybridisation origin | 2 | Partially Supported | Major | High |
| F-02 | Missing next-nearest-neighbour coupling | 2 | Unsupported | Minor | High |
| F-03 | Minimum as topological signature in single junctions | 1 | Partially Supported | Minor | Medium |
| F-04 | Step towards a 2D topological state | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. F. Schiela, M. Mikalsen, D. Crawford, S. Ilić, W. M. Strickland, F. S. Bergeret, J. Shabani, Gate-tunable polarity inversions and three-fold rotation symmetry of the superconducting diode effect (2025) | full_text | confirmed |
| C-002 | S. M. Farzaneh et al., Observing magnetoanisotropic weak antilocalization in near-surface quantum wells, Phys. Rev. Research 6, 013039 (2024) | full_text | corrected |
| C-003 | O. Lesser, A. Stern, Y. Oreg, Josephson junction arrays as a platform for topological phases of matter, Phys. Rev. B 109, 144519 (2024) | full_text | confirmed |
| C-004 | F. Pientka et al., Topological superconductivity in a planar Josephson junction, Phys. Rev. X 7, 021032 (2017) | full_text | confirmed |
| C-005 | H. Ren et al., Topological superconductivity in a phase-controlled Josephson junction, Nature 569, 93 (2019) | full_text | confirmed |
| C-006 | A. Fornieri et al., Evidence of topological superconductivity in planar Josephson junctions, Nature 569, 89 (2019) | full_text | confirmed |
| C-007 | M. C. Dartiailh et al., Phase signature of topological transition in Josephson junctions, Phys. Rev. Lett. 126, 036802 (2021) | full_text | confirmed |
| C-008 | E. Prada et al., From Andreev to Majorana bound states in hybrid superconductor-semiconductor nanowires, Nat. Rev. Phys. 2, 575 (2020) | full_text | confirmed |
| C-009 | A. Buzdin, Direct coupling between magnetism and superconducting current in the Josephson phi0 junction, Phys. Rev. Lett. 101, 107005 (2008) | full_text | confirmed |
| C-010 | D. Z. Haxell et al., Demonstration of the nonlocal Josephson effect in Andreev molecules, Nano Lett. 23, 7532 (2023) | full_text | confirmed |
| C-011 | A. E. Dahl, A. Maiani, M. Geier, J. Shabani, K. Flensberg, Directional conductance of Andreev crystals in hybrid Josephson junction arrays (2025) | full_text | confirmed |
| C-012 | M. Lankhorst et al., Annealed low energy states in frustrated large square Josephson junction arrays, Condens. Matter 3, 19 (2018) | metadata | unverified |
| C-013 | M. S. Rzchowski et al., Vortex pinning in Josephson-junction arrays, Phys. Rev. B 42, 2041 (1990) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists in the posting; claims C-07 and D-07 could not be evaluated.
- Values read from colour maps carry about ±0.02 µA; no raw data were available.
- Sources were read mostly as arXiv preprints, several only in relevant sections; published versions were not opened. F-03 and C-05 rest on preprint versions.
- [42] and [43] were not opened (hosts blocked or no open copy found), so citation verification is partial; no finding rests on them.
- DOIs used for record checks were supplied by the reviewer where the paper prints none; [12], [15], [16], [23], [25], [26], [39] were not checked.
