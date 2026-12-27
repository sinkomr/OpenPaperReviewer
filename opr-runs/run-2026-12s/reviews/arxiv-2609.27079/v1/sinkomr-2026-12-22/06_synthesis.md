# Review of "Spectroscopic signatures of persistent exciton condensation in a bulk magnetic topological insulator"

| | |
|---|---|
| Paper | arXiv:2609.27079v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses time-resolved photoemission on Sb-doped MnBi2Te4 to report a long-lived state and reads it as a light-induced BCS-like exciton condensate with a 20 meV gap and Tc near 150 K. The delayed, long-lived above-E_F population and the flattening of its fitted dispersion are shown. The condensate reading is not: the peak drift read as a gap (15-20 meV) is comparable to the late-time drift in the 300 K data where the paper says no pairing occurs, and the "exciton" peak ends at the same energy as the conduction-band peak.

**In plain language.** A laser pulse puts electrons into higher energy levels of a crystal, and some of them stay there for a surprisingly long time. The authors argue that these electrons pair with holes and act together as one quantum state. The measurements show the long-lived electrons, but do not show that they have paired or act together.

## 2. What the paper establishes

- Sb substitution turns the crystals from n-type to p-type near d = 0.3 (A-01).
- A feature above E_F is present before time zero and absent with the pump off (A-04), so excitation survives the 4 µs pulse spacing (B-03).
- Intensity near 0.25 eV builds up over a few ps as higher states empty (B-01).
- At 300 K the fitted dispersion stays dispersive, unlike 110 K at late delay (C-03).
- The faster relative loss away from Γ at higher fluence has the sign expected of bimolecular recombination (E-04).
- The temperature is far above magnetic ordering (B-06).

The experiment includes useful controls: pump-off, two temperatures, several fluences, an off-Γ cut and a valence-band position check.

## 3. Main problems

### 3.1 Critical

#### I-1: No gap, hence no Tc and no demonstrated condensate (D-02, D-03, F-02, F-03)

The gap is the drift of one fitted Γ peak from about 0.259 to 0.244 eV (Figs. 2b, 3b) with 50 meV resolution. No second branch or splitting is seen. From 3.0 to 26.5 ps, after most cooling, the 300 K peak still drifts about 16 meV (Fig. 3c), against 9-12 meV at 110 K. (Its whole 300 K shift, 65-83 meV, includes hot-carrier cooling and is not the like-for-like figure.) Theory for 3D topological insulators at large dielectric constant gives below 1 meV [C-001], which is an estimate, not a bound. Tc = 150 K is computed from this one value at one temperature; with the input accepted, weak-coupling BCS gives about 160 K, so the arithmetic is not the problem. The conclusion's "multiple hallmarks" and demonstration of non-resonantly generated excitonic order rest on this. Resolution: a splitting or back-bending resolved directly, with an onset temperature or density.

### 3.2 Major

#### I-2: Flattening is shown; the Mexican hat and its BCS reading are not (C-01, C-02, F-01)

The paper's own fit has the hat at 0.7 ps with about 50 meV depth; it shrinks to 1-4 meV on a tilted background by 26.5 ps (Fig. 3b). The text calls the 0.7 ps curve an upward parabola. A bend that is largest before the state forms does not indicate Bogoliubov quasiparticles. Exciton photoemission is expected to carry valence-band-like dispersion [C-014]. "Consistent with a condensate" holds only as not excluded.

#### I-3: The binding energy is a cooling shift (D-01)

The upper peak cools from about 0.365 to 0.244 eV and ends at the energy of the "exciton" peak (Fig. 2b). A nonzero binding energy is not resolved.

#### I-4: The room-temperature control does not do what is asked of it (C-04)

A single-peak analysis without a flat feature does not confirm absence of pairing, and there are no intermediate temperatures.

#### I-5: Surface photovoltage is not excluded at the needed precision (B-05)

The surface-photovoltage bound (about 10-20 meV, my estimate from Fig. 7) is as large as the shift it protects.

#### I-6: Fluence dependence does not show a condensate (E-02, E-03)

Dispersions agree within about 4-8 meV from 15 to 60 µJ/cm2, which a single-particle state would also do. The cited Rothwarf-Taylor work concerns quasiparticle buildup in a cuprate and does not give the stated saturation mechanism [C-015].

#### I-7: The sample state relied on is not shown (A-02)

E_F is above the valence band top at the surface, but no surface state is observed.

#### I-8: Temperature comparison rests on the Tc (D-04)

The literature values are right [C-006, C-011]; the value compared with them is not established.

## 4. Minor and cosmetic points

- B-07: the sentence says exciton-driven Floquet sidebands need pump-probe overlap; the cited works say that effect is driven by the exciton field and outlasts the drive [C-008; C-009, abstract only]. No conclusion depends on the sentence.
- C-05: the stated 25 meV room-temperature shift disagrees with Figs. 3c and 8c (65-83 meV over the plotted delays).
- A-03: Supplementary Note 1 gives MnBi1.7Sb0.3Te4; d = 0.3 means MnBi1.4Sb0.6Te4.
- B-02: the 70% is a box intensity at Γ, not a carrier fraction.
- B-04: the 40 ps drift is assigned to condensation without a test.
- C-06, C-07: coherence and Mott-transition readings are not tested.
- C-08: the valence-band change is an unquantified second-derivative impression.
- D-05: refs. 8 and 9 report monolayer excitonic behaviour far above a few kelvin [C-004, C-005].
- D-06: the larger gap than in the parent is asserted without data.
- E-01: the Γ ratio has three points, to 60 µJ/cm2.
- F-04: the protective role of the surface state is a hypothesis.
- F-05: retained topology comes from the literature.
- Presentation: peak count differs between p. 5-6, p. 14 and Fig. 2; p. 7 points to Note 3 for Note 4 content; methods give 20-120 µJ/cm2 but 15 is plotted; "Brilloin", "Coloumb".

## 6. References

[41], [23], [10], [5], [11], [27], [49] support their use. [16], [24], [38] support in part. [40] does not support the bottleneck statement. [8] and [9] do not fit the milli- to few-kelvin description. [29] (arXiv version) and [30] (abstract) do not support the overlap statement about Floquet sidebands. [30] has a publisher correction that was not read.

## 7. Methods

Acquisition is standard and the controls are welcome. The weak points are the meV-scale reading of fitted positions without uncertainties or stated energy referencing, overlapping two-peak fits, a changed fit model between temperatures, and no composition analysis or replicate count. Data are stated to be on Zenodo; the deposit was not opened.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Temperature series from 110 to 300 K through 150 K with one fit model, tracking the flat feature and Γ shift.
2. Raw EDC stacks and, with better energy resolution, a direct test for two branches or back-bending at a fixed momentum.
3. Fluence series extended downward to find a threshold.
4. Peak uncertainties and fit-model variations; an E_F reference and SPV bound at few meV.
5. Equilibrium data showing the surface state and the measured composition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: E_F tuned to the topological surface state | established in part |
| B-01: delayed emergence with BCB depopulation | established |
| B-03: microsecond lifetime | established |
| C-01: flattening and Mexican-hat profile | established in part |
| D-02: 20 meV gap | not established |
| D-03: Tc about 150 K | not established |
| F-01: consistent with a metastable condensate | established in part |
| F-02: multiple hallmarks of BCS-like condensation | not established |
| F-03: non-resonant generation of excitonic order | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | n-to-p crossover with Sb | 1 | Supported | none | High |
| A-02 | chemical potential tuned to the topological surface state | 2 | Partially Supported | Major | Medium |
| A-03 | composition of the characterised crystal | 1 | Contradicted | Minor | High |
| A-04 | no above-E_F signal without pump | 1 | Supported | none | Medium |
| B-01 | delayed emergence as the conduction band empties | 1 | Supported | none | Medium |
| B-02 | about 70% of carriers remain at 26.5 ps | 1 | Partially Supported | Minor | Medium |
| B-03 | lifetime reaches microseconds | 2 | Supported | none | Medium |
| B-04 | 40 ps is the condensation time | 3 | Unsupported | Minor | High |
| B-05 | surface photovoltage excluded | 2 | Partially Supported | Major | Medium |
| B-06 | not magnetic order | 1 | Supported | none | Medium |
| B-07 | exciton-driven Floquet excluded by the lifetime | 2 | Contradicted | Minor | Medium |
| C-01 | flattening and a Mexican-hat profile | 2 | Partially Supported | Major | High |
| C-02 | shape indicates a BCS condensate | 3 | Unsupported | Major | Medium |
| C-03 | no flattening at room temperature | 1 | Supported | none | High |
| C-04 | room-temperature data confirm no pairing | 3 | Unsupported | Major | Medium |
| C-05 | room-temperature shift of 25 meV | 1 | Contradicted | Minor | Medium |
| C-06 | faster rise at 300 K reflects coherence at 110 K | 3 | Unsupported | Minor | High |
| C-07 | Mott transition and gap renormalization at 300 K | 2 | Unsupported | Minor | Medium |
| C-08 | valence band also modified | 2 | Unsupported | Minor | Medium |
| D-01 | exciton binding energy of about 100 meV | 3 | Unsupported | Major | High |
| D-02 | a 20 meV BCS gap opens | 3 | Unsupported | Critical | High |
| D-03 | Tc of about 150 K, a lower bound | 3 | Unsupported | Critical | High |
| D-04 | Tc compared with other systems | 2 | Unsupported | Major | High |
| D-05 | 2D equilibrium condensates occur only at milli- to few kelvin | 3 | Contradicted | Minor | Medium |
| D-06 | larger gap than the undoped parent | 2 | Unsupported | Minor | High |
| E-01 | Γ intensity ratio independent of fluence | 2 | Partially Supported | Minor | High |
| E-02 | Rothwarf-Taylor bottleneck explains the saturation | 3 | Unsupported | Major | High |
| E-03 | fluence-independent dispersions show a robust condensate | 3 | Partially Supported | Major | Medium |
| E-04 | BCB population follows bimolecular recombination | 1 | Supported | none | Medium |
| F-01 | signatures consistent with a metastable condensate | 3 | Partially Supported | Major | Medium |
| F-02 | multiple hallmarks of BCS-like condensation | 3 | Unsupported | Critical | High |
| F-03 | demonstrates non-resonant generation of excitonic order | 3 | Unsupported | Critical | High |
| F-04 | the surface state protects the pairs | 3 | Unsupported | Minor | Medium |
| F-05 | tunability without losing topology | 2 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Triola et al., Excitonic gap formation in pumped Dirac materials, Phys. Rev. B 95, 205410 (2017) | full_text | confirmed |
| C-002 | B. Chen et al., Intrinsic magnetic topological insulator phases in the Sb doped MnBi2Te4 bulks and thin flakes, Nat. Commun. 10, 4469 (2019) | full_text | confirmed |
| C-003 | J.-Q. Yan et al., Evolution of structural, magnetic, and transport properties in MnBi2-xSbxTe4, Phys. Rev. B 100, 104409 (2019) | full_text | confirmed |
| C-004 | B. Sun et al., Evidence for equilibrium exciton condensation in monolayer WTe2, Nat. Phys. 18, 94 (2022) | abstract | confirmed |
| C-005 | Y. Jia et al., Evidence for a monolayer excitonic insulator, arXiv (2020) | full_text | confirmed |
| C-006 | R. Qi et al., Observation of two-component exciton condensates in an excitonic insulator, arXiv (2026) | full_text | confirmed |
| C-007 | P. E. Majchrzak et al., Van der Waals engineering of ultrafast carrier dynamics in magnetic heterostructures, arXiv (2022) | full_text | confirmed |
| C-008 | Y.-H. Chan et al., Giant self-driven exciton-Floquet signatures in time-resolved photoemission spectroscopy of MoS2 from time-dependent GW approach, PNAS 120, e2301957120 (2023) | full_text | confirmed |
| C-009 | V. Pareek et al., Driving Floquet physics with excitonic fields, Nat. Phys. 22, 209 (2026) | abstract | confirmed |
| C-010 | J. A. Sobota et al., Ultrafast electron dynamics in the topological insulator Bi2Se3 studied by time-resolved photoemission spectroscopy, J. Electron Spectrosc. Relat. Phenom. 195, 249 (2014) | full_text | confirmed |
| C-011 | A. Kogar et al., Signatures of exciton condensation in a transition metal dichalcogenide, Science 358, 1314 (2017) | full_text | confirmed |
| C-012 | A. L. Gross et al., Nanosecond dynamics in intrinsic topological insulator Bi2-xSbxSe3 revealed by time-resolved optical reflectivity, Phys. Rev. B 103, L020301 (2021) | full_text | confirmed |
| C-013 | K. D. Nguyen et al., Signatures of a light-induced exciton condensate exhibiting BEC-BCS crossover, arXiv (2026) | full_text | confirmed |
| C-014 | A. Rustagi and A. F. Kemper, Photoemission signature of excitons, Phys. Rev. B 97, 235310 (2018) | full_text | confirmed |
| C-015 | W. Zhang et al., Stimulated emission of Cooper pairs in a high-temperature cuprate superconductor, Sci. Rep. 6, 29100 (2016) | full_text | confirmed |
| C-016 | R. Mori et al., Spin-polarized spatially indirect excitons in a topological insulator, Nature 614, 249 (2023) | abstract | confirmed |
| C-017 | K. Volckaert et al., Surface electronic structure engineering of manganese bismuth tellurides guided by micro-focused angle-resolved photoemission, Adv. Mater. 35, 2301907 (2023) | metadata | unverified |

## Appendix C: Limits of this review

- The Zenodo data were not opened (host blocked). Values from figures were read by eye.
- Sources read only as abstracts: refs. 8, 30, 42.
- Ref. 25, which the paper cites for where E_F sits relative to the surface state, was not opened (host blocked); the A-02 verdict rests on what this paper shows. Refs. 39, 44, 45, 52 and 35-37 and 34 were not opened; no verdict rests on them.
- The correction to ref. 30 was not read.
- Some reference records were not checked (rate limits).
- The weak-coupling BCS relation used to check the Tc arithmetic is textbook theory, not checked against ref. 34 in this run.
- One person or model produced Phases 0-6; Phase 7 is a separate agent.
