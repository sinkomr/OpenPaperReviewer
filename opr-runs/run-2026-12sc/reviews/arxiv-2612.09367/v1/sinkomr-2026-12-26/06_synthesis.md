# Review of "Supercurrent Confined to Edges in Bulk-Conducting SnTe(111) Films"

| | |
|---|---|
| Paper | arXiv:2612.09367v1 |
| Notices on the paper | none found (arXiv listing and Crossref record of the published version, doi:10.1038/s41563-026-02824-y; the publisher page was not reached) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Nb/SnTe(111)/Nb junctions in which 10-bilayer films, though bulk-conducting, carry a supercurrent weighted to the edges, survives large fields and shows a Josephson diode effect, and attributes this to helical edge states. The interference data do establish a strongly non-uniform supercurrent in five devices, a clear change to conventional bulk behaviour in thick films, tolerance of fields of hundreds of mT, and a diode effect. They do not establish that the current is confined to two strictly one-dimensional helical channels. The main reason is that nothing measured distinguishes helical from other narrow edge paths, and several supporting numbers (the 0.8 T limit, the 13 nm width, the fitted transparency) do not follow from the data as presented.

**In plain language.** The team sees that superconducting current in their thinnest devices prefers to flow near the two sides of the strip. That is a real and interesting observation. Whether these side paths are the special "topological" edge channels, only one atom-scale wide, is a calculation-backed proposal and not yet a measured fact.

## 2. What the paper establishes

- The d = 10 films conduct in the bulk (A-02), and the band structure moves with thickness (E-04).
- All five d = 10 devices show multi-period, slowly decaying interference, unlike the d = 40 junction: the current is strongly non-uniform and consistent with two dominant paths near the edges (narrower form of B-02, B-03).
- Zero-resistance supercurrent in JJ-10A survives to about 6 T along one in-plane direction (C-02).
- A diode effect, odd in Bz, appears in four devices, clearest in JJ-10D; it implies non-sinusoidal interfering paths (D-03, D-05).
- The thickness series shows a crossover to a Fraunhofer pattern with growing Ic (E-01).
- Calculations show spin-momentum-locked edge branches at the measured Fermi level for an ideal ribbon (A-03, A-04).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Confinement to two 1D channels is not shown (B-02, B-03, B-04)

The critical current never approaches zero between lobes: minima are about 0.40 to 0.75 of maxima (Figs. 3e; ED Figs. 8b, 9b,e). For two narrow paths this needs strongly unequal edges or a further, non-interfering current. A skewed current-phase relation lifts the minima too, but with equal edges not above about 0.19 at the fitted τ of 0.805, or 0.50 at full transparency. The two peaks of the only reconstructed profile (Fig. 2c), in the ratio 49:78, would alone give minima of 0.23 to 0.27 of maxima against about 0.57 observed; the difference sits in weight outside the peaks. That inversion assumes a sinusoidal current-phase relation, which the paper argues against, and such profiles give little quantitative detail [C-001]. No effective length is stated, so the ±1 µm peak positions are not an independent test.

The 13 nm width uses a Fraunhofer period of 160 mT, but the quoted nodes (160, 520 mT) and lobe centres (330, 600 mT) fit no single period, and they cannot be made out in Fig. 2e. The number of modes is not measured: 150 nA through two single modes needs an induced gap of at least 0.31 meV (2eΔ/ħ bound [C-002]; twice that gap for helical modes), which the paper does not state.

What would resolve it: fits of each d = 10 pattern with edge and bulk terms, the Ic(Bz) line data to 700 mT, and the induced gap.

#### I-2: The 0.8 T out-of-plane limit is not in the data (C-01)

With the paper's own definition (Ic where dV/dI reaches half of RN), JJ-10A has no critical current at 500 mT (zero-bias 0.52 kΩ against about 0.8 kΩ), JJ-10B is at the threshold at 700 mT, and the 800 mT map of JJ-10A shows at most a faint residual dip. The supportable statement is roughly 0.4 to 0.7 T depending on device. A curve at 0.8 T meeting the criterion would change this.

#### I-3: Field resilience does not show one-dimensionality (C-03, C-04)

The film is about 3.6 nm thick and the junction 50 nm long, so one flux quantum threads the in-plane cross-section only near 11 T: a two-dimensional current would also survive several tesla. Out of plane, oscillations lasting to hundreds of mT do indicate narrow paths (tens of nm at most, if the streaks in Fig. 2e are supercurrent), which is a narrower statement than one-dimensional channels; the cited 1D example behaves differently (field-independent Ic) [C-010]. A bulk-dominated junction measured at the same Bx would test the in-plane argument.

#### I-4: The fitted transparency and the short-junction argument are not constrained (D-01, D-02)

The gap and Tc used in Eq. 1 are not stated. A refit of values read from Fig. 3b gives fits of similar quality (rms about 3 %) with τ from about 0.2 to 0.98, depending on the assumed Δ0/kTc between 1.4 and 3.0; at the BCS value 1.76 it gives 0.67. The quoted ±0.027 therefore does not describe the uncertainty. Thermal fluctuations may also shape Ic(T), since EJ/kB is about 0.8 K at 35 nA [C-003]. Saturation at low temperature does not by itself separate edge from bulk, and the bulk coherence length rests on an unsupplied figure. The 200 nm device JJ-10D also follows Eq. 1, but with a free τ, no stated gap and no Thouless energy.

#### I-5: Helical states and spin locking are a proposal, not a result (A-05, A-06, A-07, F-01)

No measurement sees an edge state or its spin. The abstract states that spin-momentum locking gives the long coherence length; the discussion says a clean trivial edge channel could do the same and that further experiments are needed. Trivial edges carrying supercurrent are known [C-007]. In the calculation, opposite spin at opposite momenta is required by time-reversal symmetry for any edge band, so it does not show protection where the invariant is trivial (0.5 % strain). The measured strain, about 1.3 %, is not computed. No edge calculation at another thickness is shown; the d = 11 to 15 junctions show that edge-weighted current persists, not that it is helical.

#### I-6: The broad energy window was not tested (F-02)

Each device sits at one Fermi level and none is gated. The window of about 300 meV is a calculated edge dispersion. Gate or doping dependence would test it.

## 4. Minor and cosmetic points

- A-01: strain used for Fig. 1g is not stated; the film's measured strain is not computed. The cited theory [C-005], [C-006] does place 10 BL in a nontrivial range.
- B-01: state Leff and show the pattern recomputed from Fig. 2c.
- B-05: the "good agreement" of 16 nm with 13 nm falls with B-04.
- D-04, D-06: a diode effect needs no spin-orbit coupling or topology [C-004]; inequivalent helical edges are asserted only.
- E-02: edge fractions rest on unsupplied Fig. S9. Applied to Ic, they would give 0.58 and 0.77 µA of "edge" current at d = 15 and 40, above what two single modes can carry.
- E-03: the in-plane-field trend is not quantified.
- Field periods differ by about 1.8 times between nominally equal devices, and JJ-10A changes from about 2.0 to 2.5 mT under By; neither is discussed.
- ED Fig. 10a-c: current axis reads "nA" where µA is evidently meant.

## 6. References

Refs. 11, 12, 15, 27 and 28 support their use. Refs. 25 and 37 support a narrower or different-regime statement. Ref. 36 [C-012] was not opened beyond its record. The first version of this review applied the even-layer result of ref. 27 [C-005] to the odd-layer slab; this is corrected, and the conclusion (the slab lies in a nontrivial range) is unchanged. The other references were not checked. Two relevant works not cited: on limits of this inversion [C-001] and on diode effects in plain two-junction interferometers [C-004].

## 7. Methods

Replication at d = 10 (five devices, three geometries), the thickness series with a bulk-like end point, and ARPES on matched thicknesses are strengths. Gaps: unstated inversion length and fit parameters, no edge-type control, no length series, and supplementary figures not available. The stated Zenodo deposit could not be reached from this run.

## 8. What would settle the open questions

Smallest set for the main issues (there are no Critical findings): items 1 to 3.

1. Gate- or doping-tuned interference patterns, and a length series, separating edge and bulk terms.
2. A spin- or helicity-sensitive probe, or a comparison across edge preparations.
3. Induced gap, Leff per device, Ic(Bz) line data to the highest field.
4. Edge calculations at the measured strain and at several thicknesses, with pair counting.
5. A CPR measurement in an asymmetric SQUID.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: supercurrent confined to edges | established in part |
| B-03: carried by two 1D channels | established in part |
| C-01: up to 0.8 T out of plane | established in part |
| C-02: about 6 T in plane | established |
| D-03: skewed CPR and diode effect | established |
| A-06: helical edge states shown to persist | established in part |
| F-01: spin locking gives edge dominance | established in part |
| F-02: broad-window gate-free platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | nontrivial invariant of the 10 BL slab | 2 | Partially Supported | Minor | Medium |
| A-02 | bulk-conducting at d = 10 | 1 | Supported | none | High |
| A-03 | calculated edge dispersion window | 1 | Supported | none | Medium |
| A-04 | strain-driven transition | 2 | Supported | none | Medium |
| A-05 | helical edge states regardless of the invariant | 3 | Partially Supported | Major | Medium |
| A-06 | helical edge states shown to persist | 3 | Partially Supported | Major | High |
| A-07 | robust against thickness and strain | 2 | Partially Supported | Major | Medium |
| B-01 | reconstructed current profile | 2 | Partially Supported | Minor | Medium |
| B-02 | supercurrent confined to edges in all five devices | 3 | Partially Supported | Major | Medium |
| B-03 | two 1D channels | 3 | Partially Supported | Major | Medium |
| B-04 | edge channel width 13 nm | 2 | Unsupported | Major | Medium |
| B-05 | agreement with calculated penetration depth | 2 | Unsupported | Minor | Medium |
| C-01 | 0.8 T out of plane | 2 | Partially Supported | Major | High |
| C-02 | 6 T in plane | 2 | Supported | none | High |
| C-03 | out-of-plane resilience as evidence for 1D channels | 2 | Partially Supported | Major | Medium |
| C-04 | in-plane resilience as evidence for 1D | 2 | Unsupported | Major | High |
| D-01 | transmission 0.805 ± 0.027 | 2 | Unsupported | Major | Medium |
| D-02 | short-junction behaviour excludes bulk | 3 | Unsupported | Major | Medium |
| D-03 | diode effect and skewed CPR | 2 | Supported | none | Medium |
| D-04 | diode effect consistent with helical edge states | 2 | Partially Supported | Minor | High |
| D-05 | diode efficiency values | 1 | Supported | none | Medium |
| D-06 | inequivalent edges from inversion breaking | 2 | Unsupported | Minor | Medium |
| E-01 | RN and Ic with thickness | 1 | Supported | none | Medium |
| E-02 | edge fractions from two-channel fits | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | in-plane field raises the edge share | 2 | Partially Supported | Minor | Medium |
| E-04 | bands move with thickness | 1 | Supported | none | Medium |
| F-01 | coherence length from spin-momentum locking | 3 | Partially Supported | Major | High |
| F-02 | broad-window gate-free platform | 3 | Partially Supported | Major | High |
| F-03 | earlier edge supercurrent mostly below 10 mT | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H.-Y. Hui, A. M. Lobos, J. D. Sau, S. Das Sarma, Proximity-induced superconductivity and Josephson critical current in quantum spin Hall systems, Phys. Rev. B 90, 224517 (2014) | full_text | confirmed |
| C-002 | C. W. J. Beenakker, Three universal mesoscopic Josephson effects, in Transport Phenomena in Mesoscopic Systems (Springer, 1992) | full_text | confirmed |
| C-003 | V. Ambegaokar and B. I. Halperin, Voltage due to thermal noise in the dc Josephson effect, Phys. Rev. Lett. 22, 1364 (1969) | abstract | confirmed |
| C-004 | R. Seoane Souto, M. Leijnse, C. Schrade, The Josephson diode effect in supercurrent interferometers, Phys. Rev. Lett. 129, 267702 (2022) | full_text | confirmed |
| C-005 | J. Liu and L. Fu, Electrically tunable quantum spin Hall state in topological crystalline insulator thin films, Phys. Rev. B 91, 081407 (2015) | full_text | confirmed |
| C-006 | S. Safaei, M. Galicka, P. Kacman, R. Buczko, Quantum spin Hall effect in IV-VI topological crystalline insulators, New J. Phys. 17, 063041 (2015) | full_text | confirmed |
| C-007 | F. K. de Vries et al., h/e superconducting quantum interference through trivial edge states in InAs, Phys. Rev. Lett. 120, 047702 (2018) | full_text | confirmed |
| C-008 | S. Hart et al., Induced superconductivity in the quantum spin Hall edge, Nature Physics 10, 638 (2014) | full_text | confirmed |
| C-009 | V. S. Pribiag et al., Edge-mode superconductivity in a two-dimensional topological insulator, Nature Nanotechnology 10, 593 (2015) | full_text | confirmed |
| C-010 | J. Barrier et al., One-dimensional proximity superconductivity in the quantum Hall regime, Nature 628, 741 (2024) | full_text | confirmed |
| C-011 | T. Le et al., Magnetic field filtering of the boundary supercurrent in unconventional metal NiTe2-based Josephson junctions, Nature Communications 15, 2785 (2024) | full_text | confirmed |
| C-012 | R. C. Dynes and T. A. Fulton, Supercurrent density distribution in Josephson junctions, Phys. Rev. B 3, 3015 (1971) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S12 were not available; E-02 and parts of B-01 and D-02 depend on them.
- The Zenodo data and the publisher's version were not reached.
- Values were read from figures by eye; the Ic(T) refit uses a reading of Fig. 3b (about ±2 %) and an assumed BCS-like Δ(T).
- Ref. 36 was not opened; only references listed in Appendix B were read.
- No person has checked this review.
