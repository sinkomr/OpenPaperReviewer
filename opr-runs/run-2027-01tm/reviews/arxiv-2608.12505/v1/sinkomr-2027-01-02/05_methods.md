# Phase 5: Methods

## Topic 1: Inelastic neutron scattering

**What the paper does.** CNCS, Ei = 3.32 meV, 2 K and 30 K, two crystal orientations, 503.7 mg of co-aligned crystals (Sec. II.B). Integration ranges are given in the captions.

**What standard practice requires.** Stated resolution, and linewidths compared with it before broadening is read physically, as done for MnBi2Te4 in C-005.

**Assessment.** Sound: two orientations, two temperatures, explicit integration ranges, a spurious line identified, and an L dependence that tests the mode assignment. Gap: no resolution, background or empty-can information, no widths.

**Claims affected.** B-04, B-05, B-06.

**What would close it.** Resolution function, background treatment, and cuts with fitted widths.

## Topic 2: Composition of the measured crystals

**What the paper does.** Takes p = 0.588 and q = 0.129 from the refinement of an AFM crystal, cited to [27].

**What standard practice requires.** That the composition entering a model is that of the measured material.

**Assessment.** Gap: the paper does not say the INS crystals are from that batch; C-002 shows composition varies with growth temperature. The simulation also describes the material as "pure antisite mixing", which it is not (A-03).

**Claims affected.** A-02, A-03, D-01, D-06.

**What would close it.** Composition or TN measurements on the INS crystals.

## Topic 3: Spin-wave fit

**What the paper does.** Gaussian peak centres fitted to a virtual-crystal tri-layer model with D = Jc = 0.

**What standard practice requires.** Fitted couplings compared with independent values (C-001, C-003) and model limits stated.

**Assessment.** Sound: the model is derived in Appendix C, its limitation for disorder is stated, the formulae for E1–E3 reproduce, and J′ agrees with independent values. Gap: errors are statistical only, and the printed stiffness ratio derived from it is low by a factor of 2.

**Claims affected.** D-01, D-06, D-07.

**What would close it.** Systematic errors from S, p, q and the model; corrected stiffness expression.

## Topic 4: Stochastic Landau-Lifshitz simulation

**What the paper does.** 40×40×4 cells with quenched disorder, 24 samples, Sunny.jl (Sec. IV.C).

**What standard practice requires.** Validation against TN and measured dispersions, with spin length, temperature convention and energy broadening stated (my judgement; no source checked).

**Assessment.** Sound: real-space disorder is treated, which the spin-wave model cannot do, and thermalization settings are given. Gap: comparison is by colour map only; TN is about one third low; ordered-state dispersion departs from the data; convention settings are missing.

**Claims affected.** E-01 to E-08.

**What would close it.** Extracted dispersions and L cuts overlaid on data; settings; a J′ scan.

## Topic 5: Bond identification from the Q dependence

**What the paper does.** Compares Fig. 3b with two calculated dimer patterns.

**What standard practice requires.** Several candidate bonds and a quantitative fit (C-003).

**Assessment.** Sound in the main: the second-neighbour bond is visibly preferred, and my recalculation agrees. Gap: no fit or residual, and isolated-dimer wording goes beyond a continuum spectrum.

**Claims affected.** C-02, C-03, C-05.

**What would close it.** A fit of weights for the first three bonds.

## Topic 6: Availability

**What the paper does.** Points to [49], which is a placeholder.

**What standard practice requires.** A working deposit.

**Assessment.** Gap.

**Claims affected.** A-04.

**What would close it.** A repository identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | A-04; Topic 6 |
| P-2 | Uncertainties on headline values | departs | B-04, D-01 |
| P-3 | Resolution and normalization stated | departs | Topic 1 |
| P-4 | Background and controls | not enough detail to tell | Topic 1 |
| P-5 | Alternatives tested | departs in part | B-02, C-05, E-07 |
| P-6 | Processing described | complies in part | Topic 1 |
| P-7 | Conclusions match results | departs | E-01 |
| P-8 | Known limits respected | departs | D-05, D-06 |
| P-9 | Internal consistency | departs | A-03, B-04, B-09, C-04, E-08 |
| P-10 | Sample identity and unit | not enough detail to tell | Topic 2 |
| P-11 | Widths against resolution | departs | B-06 |
| P-12 | Several bonds, discrete levels | complies in part | C-02, C-03 |
| P-13 | Couplings compared independently | complies | D-02, D-04 |
| P-14 | Simulation validated quantitatively | departs | E-01, E-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed B-08 and E-04 (see 07_verification.md).
