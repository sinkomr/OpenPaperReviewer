# Review of "Phase fluctuations dominated superconductivity in a thick Granular Boron-Doped Diamond film"

| | |
|---|---|
| Paper | arXiv:2610.34319, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport, pulsed I-V and two-coil penetration-depth measurements on a 1.2 µm granular boron-doped diamond film. The measurements show a long penetration depth (8.8 µm at 0.3 K), and a superfluid density that is roughly linear in temperature from about 1.2 to 2.8 K and close to 1 − BT² below 1.1 K. The interpretation, that both pieces are the thermal and quantum regimes of long-wavelength phase fluctuations with a stiffness of 0.5 to 0.8 K, is not established. The main reason: the linear part is fitted with a first-order small-fluctuation formula where its correction is 40 % to more than 90 %, and the fitted coupling of 0.5 K would put the ordering temperature of the phase-only (3D XY) model near 1.1 K, while the film superconducts to 3 K (D-01).

**In plain language.** The film is made of tiny diamond grains, and it carries supercurrent unusually weakly. How that weakness changes with temperature is measured and looks unusual. The paper explains it by random twisting of the superconducting "phase" between grains, but its own numbers do not yet support that explanation, and other causes were not tested.

## 2. What the paper establishes

- A granular film, 1.2 µm thick, with a broad grain-size distribution, that behaves as a weakly coupled network (A-01, A-02, A-03).
- A zero-resistance transition near 3 K with field-dependent resistance well above it (A-05), and a low-temperature conductivity in high field that follows σ0 + A√T (A-09).
- A long penetration depth, about 8.8 µm at 0.3 K, from a well-established two-coil technique whose raw mutual inductance is shown (C-01, C-02). This is about 14 to 57 times weaker superfluid response than a homogeneous-film estimate from the resistivity.
- The shape of n_s(T): approximately linear over 1.2 to 2.8 K (C-05) and quadratic below 1.1 K (C-06).
- Two films from other batches behave differently, and the paper shows them (C-07).
- Effective-mass choice does not affect the fitted relative quantities (C-04), and the coherence length follows from H_c2 (D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The thermal phase-fluctuation reading of the linear n_s(T) is not established (D-01, D-02, E-01, E-02)

Equation (3) is the leading term for small phase fluctuations. With J_s/k_B = 0.5 K the mean-square fluctuation is 2.4 rad² at 1.2 K and 5.6 rad² at 2.8 K, so the depletion term is 0.40 to 0.93 (p. 6; Fig. 3c). The fitted line reaches zero at 6J_s/k_B = 3.0 K because that is where the data vanish. A simple-cubic 3D XY model with the same coupling orders at k_BT = 2.20 J [C-001], that is 1.1 K. Quantum fluctuations would lower it. A broad distribution of couplings could move this, but then the uniform-coupling formula used does not apply.

An ordinary alternative is the temperature dependence of the junction couplings themselves. The paper's voltage-criterion critical current I′_c falls to 0.80, 0.53 and 0.21 of its 0.45 K value at 1.5, 2.1 and 2.6 K; n_s falls to 0.66, 0.39 and 0.18 of its 0.35 K value (both read from the figures). This is a lead to test, not a proof.

The fit itself is reproducible (D-02). What it lacks is a model valid where it is applied. Two consequences follow for the summary's "validated the central predictions" and "near perfect realization" (E-01, E-02). The supplement's films, with 4 to 5 times the low-temperature n_s and only 20 to 25 % higher T_c, do not show T_c following the stiffness.

Resolved by: a phase-model simulation with couplings fixed by λ(0) and the grain size, including E_J(T), that gives n_s(T) and T_c together.

#### I-2: The T² regime is not shown to be quantum phase fluctuations (D-07, D-08)

The evidence is the functional form over 0.33 to 1.1 K, where n_s changes by about 14 %. No sub-gap dissipation is measured; δ⁻² is indistinguishable from zero below 2.3 K (Fig. 3b). The cited theory gives T² for a d-wave model with dissipation [C-003]; a spread of local gaps gives similar power laws [C-004]. The "quantum suppression" ratio 0.77 is the ratio of the two fit intercepts and inherits both readings.

Resolved by: data below 0.3 K, a measurement of low-temperature dissipation, and films with different dissipation.

### 3.2 Major

#### I-3: The 0.5 to 0.8 K stiffness depends on a cutoff taken from the fit (D-03, D-05)

λ(0) fixes a stiffness per length, ρ_s/k_B ≈ 8×10⁷ K/m, not an energy. The cutoff a = 6.1 nm is obtained from the fitted J_s, so the "two" estimates in the abstract are one. The film is described as junctions between grains of 50 to 500 nm; with a cutoff of 50 to 200 nm the same λ(0) gives J ≈ 4 to 16 K. At 4 to 16 K, first-order thermal depletion at 2.5 K would be about 10 % to 3 %, against 78 % observed. The upper value 0.8 K is not derived in the text.

#### I-4: The AH description and the gap between 31 K and 0.5 K (B-01, B-04)

The AH form is fitted to the foot of the I-V curves, below about 1 mV out of up to 75 mV, with γ and I_c free at each temperature. The factor of about 60 between the fitted junction energy and J_s is attributed to the strongest links without a calculation. γT is the same (63 K) at the three lowest temperatures, and the paper does not say whether this was imposed.

#### I-5: The quantum consistency check is weak (D-09)

E_c is solved from a crossover temperature read off the same curve through an order-of-magnitude relation. A factor of 2 in T^cross moves the estimate from 0.91 to 0.63.

#### I-6: Causal and general conclusions rest on one film (E-03, E-05)

Weak coupling as the cause is not tested across films, and only one of three films shows the linear form. Granular BDD remains a candidate system for studying phase fluctuations, not yet an established model system.

## 4. Minor and cosmetic points

- Onset temperature 12.3 K depends on a 0.5 % threshold and may include normal-state magnetoresistance (A-06, A-07).
- The cited photoemission film is a homoepitaxial single crystal with T_c = 6.6 K (A-08).
- Hall data are not shown (A-04).
- The cited microwave values of λ are 2 to 4 µm, not 8.8 µm (C-03).
- One of the two T² sources concerns d-wave cuprates, the other gives a disorder-dependent exponent (D-06).
- D-10: the sentence reconciling 0.82 with 0.77 has the sign reversed. Dissipation weakens quantum suppression, which would raise the predicted ratio further above the measured one.
- Rounding of I-V curves has other possible causes (B-02); the 31 K value lacks an uncertainty and junction count (B-03).
- The more complex behaviour of other films is shown; its cause is not (E-04). The priority statement on granular superconductors was not checked (E-06).
- Wording: "µ0 is the vacuum permittivity" should be permeability; ⟨Δθ²⟩ is the mean square, not the root mean square; reference [20] lists authors that differ from the registry record for Phys. Rev. B 40, 182 (first author Jaeger) [C-011].

## 6. References

Mondal 2011 reports the linear behaviour in disordered NbN, and itself concludes that classical phase fluctuations alone cannot explain it (supports in part). Benfatto 2001 and Khvalyuk 2024 support a power law from low-energy modes in other systems (in part). Swanson 2014 (in part), Ishizaka 2007 (in part, different kind of film), Beloborodov 2003 (supports) and Oripov 2021 (in part) were read as preprints. Raychaudhuri and Dutta 2022, Ambegaokar and Halperin 1969 and Tinkham's book were not read; no finding rests on them. Not cited but relevant: Klemencic et al. on phase slips in granular diamond [C-009].

## 7. Methods

SEM, the field-dependent R(T) set, pulsed I-V and the two-coil measurement are sound choices, and raw M′ and M″ are shown. Gaps: no uncertainties anywhere, no drive-amplitude or pulse-width test, no coil background for this run, no fit windows for AH, no data statement. The analysis, not the measurement, is the weak point.

## 8. What would settle the open questions

1. A phase-model calculation (Monte Carlo) with grain-scale cutoff, couplings fixed by λ(0), and E_J(T), compared with n_s(T) and T_c. **(smallest set for I-1)**
2. Measured low-temperature dissipation and data below 0.3 K. **(smallest set for I-2)**
3. Several films spanning coupling strength, with λ(T), I-V and T_c^on on each.
4. One network model fitting I-V and λ together.
5. Drive-amplitude and pulse-width tests; uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: granular film is a junction network | established |
| B-01: transport well described by AH | established in part |
| C-02: λ(0) ≈ 8.8 µm | established |
| C-05: n_s linear over a wide range | established |
| D-01: linearity marks thermal phase fluctuations | not established |
| D-05: stiffness 0.5 to 0.8 K | established in part |
| D-07: T² is the quantum regime | not established |
| E-01: LWPF predictions validated | not established |
| E-02: phase-fluctuation-dominated superconductivity | not established |
| E-05: model system | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film thickness | 1 | Supported | — | High |
| A-02 | film is a Josephson-junction network | 2 | Supported | — | Medium |
| A-03 | crystallite sizes | 1 | Supported | — | Medium |
| A-04 | carrier density | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | zero-field transition | 1 | Supported | — | High |
| A-06 | onset temperature 12.3 K | 2 | Partially Supported | Minor | Medium |
| A-07 | onset read as grain superconductivity | 2 | Partially Supported | Minor | Medium |
| A-08 | literature on gap closing | 1 | Partially Supported | Minor | High |
| A-09 | square-root conductivity | 1 | Supported | — | Medium |
| B-01 | transport described by AH theory | 2 | Partially Supported | Major | Medium |
| B-02 | rounding as thermal phase slips | 2 | Partially Supported | Minor | Medium |
| B-03 | coupling energy from AH fit | 2 | Partially Supported | Minor | Medium |
| B-04 | why 31 K does not give the bulk stiffness | 2 | Unsupported | Major | Medium |
| C-01 | shielding onset | 1 | Supported | — | High |
| C-02 | penetration depth | 2 | Supported | — | Medium |
| C-03 | agreement with microwave work | 1 | Partially Supported | Minor | High |
| C-04 | effective mass does not matter | 1 | Supported | — | High |
| C-05 | linear n_s(T) | 2 | Supported | — | Medium |
| C-06 | quadratic low-temperature form | 2 | Supported | — | High |
| C-07 | other batches differ | 1 | Supported | — | High |
| D-01 | linearity as hallmark of thermal phase fluctuations | 3 | Unsupported | Critical | Medium |
| D-02 | fitted J_s and n_s0 | 3 | Unsupported | Major | Medium |
| D-03 | cutoff length 6.1 nm | 3 | Unsupported | Major | High |
| D-04 | coherence length | 1 | Supported | — | Medium |
| D-05 | stiffness 0.5-0.8 K | 3 | Partially Supported | Major | High |
| D-06 | T² predicted from dissipative quantum fluctuations | 1 | Partially Supported | Minor | High |
| D-07 | T² regime is quantum phase fluctuations | 3 | Unsupported | Critical | Medium |
| D-08 | size of quantum suppression | 3 | Unsupported | Major | Medium |
| D-09 | consistency estimate 0.82 | 3 | Unsupported | Major | High |
| D-10 | direction of the dissipative correction | 2 | Contradicted | Minor | High |
| E-01 | LWPF predictions validated | 3 | Unsupported | Critical | Medium |
| E-02 | phase-fluctuation-dominated superconductivity | 3 | Unsupported | Critical | Medium |
| E-03 | weak coupling causes separation and phase dominance | 2 | Unsupported | Major | Medium |
| E-04 | stronger coupled films are a mixed regime | 2 | Partially Supported | Minor | Medium |
| E-05 | model system | 2 | Partially Supported | Major | Medium |
| E-06 | no earlier detailed test in granular superconductors | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Campostrini et al. (arXiv:cond-mat/0010360) | full_text | confirmed |
| C-002 | Mondal et al. (doi:10.1103/PhysRevLett.106.047001) | full_text | confirmed |
| C-003 | Benfatto et al. (doi:10.1103/PhysRevB.63.174513) | full_text | confirmed |
| C-004 | Khvalyuk et al. (doi:10.1103/PhysRevB.109.144501) | full_text | confirmed |
| C-005 | Swanson et al. (doi:10.1103/PhysRevX.4.021007) | full_text | confirmed |
| C-006 | Ishizaka et al. (doi:10.1103/PhysRevLett.98.047003) | full_text | confirmed |
| C-007 | Beloborodov et al. (doi:10.1103/PhysRevLett.91.246801) | full_text | confirmed |
| C-008 | Oripov et al. (doi:10.1063/5.0051227) | full_text | confirmed |
| C-009 | Klemencic et al. (arXiv:2101.01685) | full_text | confirmed |
| C-010 | Mondal (arXiv:1303.7396) | full_text | confirmed |
| C-011 | Jaeger et al. (doi:10.1103/PhysRevB.40.182) | abstract | confirmed |

## Appendix C: Limits of this review

- Journal sources were read as arXiv preprints; published versions were not opened.
- Refs. [2], [3], [26] and [31] and other background references were not read.
- Values from figures were read or digitized from the PDF images; the raw data are not available.
- The XY ordering temperature assumes a uniform nearest-neighbour coupling on a simple cubic lattice; a strongly disordered network can differ.
- The search for earlier work was limited; E-06 was not judged.
- No person has checked this review.
