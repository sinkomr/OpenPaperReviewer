# Review of "Graphene-capped bismuthene on SiC as a platform for correlated quantum spin Hall edge states"

| | |
|---|---|
| Paper | arXiv:2603.02397v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports bismuthene islands grown under graphene on SiC, with STM, STS, diffraction and DFT. The structural work, a bulk gap of about 0.5 eV and extra, edge-localized spectral weight at energies inside that gap are reasonably supported. Two headline statements that go further are not. No measurement locates an edge-state Dirac point, so "charge neutral" is not shown. The "enhanced correlations" rest on a Luttinger exponent read from a bias window where the data follow the graphene inelastic-gap line shape. The explanation offered, screening by graphene, runs opposite to the cited work on screening. The most important single fact for the edge physics is that the Fermi level lies below the bulk valence maximum (the paper's own band assignment, and published ARPES on this system), so at zero bias the bulk is not gapped.

**In plain language.** The authors made small patches of a special one-atom-thick bismuth layer and covered them with graphene. Their microscope images show the patches well and show that the rims behave differently from the middle. They have not shown that the rim electrons are electrically neutral or that they interact more strongly because of the graphene cover. The measurements are too blurred and mixed with a graphene effect to tell.

## 2. What the paper establishes

- Bismuthene islands with the √3 lattice form under graphene by Bi intercalation and hydrogenation, on flat terraces (B-01, B-07, B-08). The step height matches the structural model (B-02), and the marked edge period matches the armchair value (D-07).
- The interior shows a suppressed density of states with a conduction onset near +0.5 to +0.6 V, independent of island size between 22 and 55 nm (C-07). Calculated bismuthene bands show the expected spin-orbit splitting (C-01).
- The interior has a gap of about 0.5 eV, roughly 0.4 to 0.6 eV from the spread of onsets; the paper states no uncertainty (C-06).
- Near the boundary the in-gap region fills (D-01) with edge weight at in-gap energies (D-04), and spectra along one armchair edge are V-shaped with a narrow minimum (D-08, E-01).
- The graphene cover interacts weakly (F-01). Protection from air is established by earlier work (F-03).
- Including spectra of hydrogen-intercalated graphene next to the islands is a useful control: it is what allows the inelastic-gap problem to be seen.

## 3. Main problems

### 3.1 Critical

#### I-1: Charge neutrality of the edge states is not measured (D-06)

No figure determines where the edge-state Dirac point lies. The only Dirac point labelled on an island, V_D = −0.16 V (Fig. 3d), is attributed to graphene. The bismuthene is hole-doped: the paper puts the S1 maximum above E_F, and earlier ARPES on this system reports roughly 10^13 holes per cm² [C-006, C-007]. A linear 1D Dirac band would give a flat density of states, so a V shape does not trace a Dirac cone [C-008]. A suppression pinned at E_F, if it were a Luttinger anomaly, would appear there at any filling. Resolving it needs a probe of the edge dispersion or a gating or doping series.

#### I-2: Enhanced correlations, and screening as their cause (E-04, E-05, E-03)

Three points, in order of weight.

1. **The exponent is not determined.** In the Fig. 5f inset the α = 0.41, 0.6 and 0.85 curves nearly coincide below about 15 mV. At larger bias, where they differ, the data lie on the paper's own dashed curve for the graphene phonon gap beyond about ±20 mV, and leave the α = 0.85 curve clearly beyond about ±50 mV. The central dip does fall below the graphene curve, so something beyond the phonon gap suppresses the edge signal there; that part cannot rank the exponents. With V_rms = 12 mV the instrumental width is about √3 × √2 × 12 = 29 mV (FWHM), so the narrow central minimum is not resolved. No broadening, fit range, offset or uncertainty is stated.
2. **The comparison is not like for like.** α = 0.41 comes from uncapped edges measured with 1 mV modulation, a broadened model and temperature scaling [C-004]. No uncapped edge was measured here. The relation α = (K + 1/K − 2)/2 would turn 0.41 and 0.85 into K ≈ 0.42 and 0.29, but the second number has no support.
3. **The sign of the screening argument is opposite to the cited work.** Screening lowers the interaction energy W, which raises K ≈ (1 + W/πħv_F)^(-1/2) toward 1 and lowers α. The cited study found edges on a metallic substrate less correlated (α ≈ 0.45) than on a poorer screener (α ≈ 0.98) [C-008]. A change of Fermi velocity or edge width under the cap could act the other way, but none is shown.

![Fig. 5f inset: edge data, three Luttinger curves and the graphene-gap curve](figures/fig5f_inset.png)

*Compare the green data with the dashed pink curve beyond about ±20 mV, and note that the three solid curves nearly coincide near zero. From Fig. 5f of H. T. Ngo et al., arXiv:2603.02397v1; cropped to the inset and resized.*

What would resolve it: edge spectra at several temperatures with few-mV modulation, on capped and uncapped edges with the same settings, fitted with the inelastic response included.

### 3.2 Major

#### I-3: The Fermi level is not in the bulk gap, so the transport outlook does not follow (F-05)

The edge weight does extend across in-gap energies, about +0.1 to +0.6 V (D-04). But the S1 maximum is above E_F (Fig. 3a), so at zero bias and throughout the ±80 mV analysis window the edge overlaps bulk valence states. "Excellent conditions for transport" does not follow: bulk holes would conduct in parallel. Earlier work moved E_F into the gap with alkali atoms on the graphene [C-006, C-007]; in [C-006] the 6H-SiC substrate alone was not enough.

#### I-4: Metallic edge channels are indicated, not demonstrated beyond doubt (D-09)

Edge points show extra in-gap weight and non-zero dI/dV at E_F where the interior is near zero, so bulk states alone do not explain the excess. The tip-height protocol between positions is not described, and there is no control boundary. Earlier work reports edge signal in capped bismuthene [C-007], so the states very likely exist; "unambiguously" is stronger than this data set carries.

#### I-5: Termination is observed, not controlled (B-05)

Armchair segments are imaged, but no preparation variable changes the termination, and island outlines are largely rounded (Figs. 1c, 3b, 4b).

#### I-6: Topological character and "platform" (F-02, F-04)

Nothing here tests a topological property: no invariant, backscattering test or transport. The band structure and edge signal are consistent with the topological phase that earlier work infers [C-006, C-007]. The data support a protected candidate material; tunability and correlated quantum spin Hall states are not shown.

## 4. Minor and cosmetic points

- A-02: silicene's quantum spin Hall effect is a prediction, not a realization [C-002].
- A-03: the cited review reports no high-temperature edge conductance for bismuthene [C-003].
- B-03: "the island boundary" is armchair only for the segments shown.
- B-04, B-06, C-03: rest on supplementary material that was not supplied.
- C-02: the calculation does not show the origin of the p-doping; state how E_F was set.
- C-04: the +0.1 V shoulder read as S1 sits where the graphene inelastic gap ends, and EG/H/SiC rises along the same line up to there (Fig. 5f). The gap size survives because published hole doping bounds the valence maximum.
- C-05: Fig. 3d gives Δs ≈ 0.35 eV, the Fig. 3c markers about 0.26 eV.
- D-02: conductance is higher at the edge in Figs. 4d and 5f, but in Fig. 5b the edge curve is lower below −0.1 V and above +0.55 V.
- D-03: maps at +0.5 and +1 V show edge contrast but not metallicity.
- D-05: no band warping is extracted from Fig. 4c.
- E-02: reference [40] concerns ZrTe5 and does not discuss Luttinger behaviour [C-010].
- Fig. 2c is labelled +1.6 V, its caption says +2 V. References [22] and [29] are incomplete. The Dirac energies are read as bias values without the phonon offset (about −0.10 eV rather than −0.16 V for graphene on bismuthene) [C-011].
- All gap centres in Fig. 5f sit near −16 mV, suggesting a common bias offset that should be stated.

## 6. References

Supporting their use: [20] for gap and edge states, [22] for weak coupling and air stability, [23] for doping, [25] for the uncapped benchmark, [37] for the inelastic gap. Supporting in part: [21], [38], [50] (abstract only). Not supporting: [12] (theory cited as realization), [19], [40] (preprint versions), and [41] for the screening argument. Most other references were not read. Several were read as preprints.

## 7. Methods

Sound: phase identification by diffraction and bias-selective imaging; control spectra on hydrogen-intercalated graphene; island-size comparison. Gaps: modulation too large for low-bias analysis; inelastic gap not removed; Fermi level not tuned; no temperature series; no numbers of samples, islands or edges; supplementary material and data absent.

## 8. What would settle the open questions

1. Temperature-dependent edge spectra with few-mV modulation, capped and uncapped with identical settings (smallest set for I-2, with item 2).
2. Fit including broadening and the graphene inelastic response, with range and uncertainty.
3. Samples with E_F in the gap (alkali doping), then repeat the edge spectroscopy (I-1, I-3).
4. A probe of the edge Dirac point, or a doping series (I-1).
5. A control boundary without bismuthene, and statistics over edges and islands.
6. Supplementary material, data, and the bias and height calibration protocol.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: bismuthene islands realized | established |
| B-05: controlled terminations | established in part |
| C-06: bulk gap about 0.5 eV | established |
| D-04: edge states inside the bulk gap | established |
| D-06: edge states charge neutral | not established |
| D-09: metallic edge channels | established in part |
| E-04: enhanced correlations | not established |
| E-05: screening promotes correlations | contradicted |
| F-01: weak graphene interaction | established |
| F-02: topological character preserved | established in part |
| F-03: environmental protection | established |
| F-04: robust, tunable, correlated platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bismuthene edge states premise | 1 | Supported | none | High |
| A-02 | QSH realized in silicene and others | 1 | Contradicted | Minor | High |
| A-03 | Edge conductance at elevated temperatures | 2 | Unsupported | Minor | High |
| A-04 | TLL at uncapped armchair and zigzag edges | 2 | Supported | none | Medium |
| A-05 | Open question for capped bismuthene | 2 | Supported | none | Medium |
| B-01 | Intercalated islands realized | 1 | Supported | none | High |
| B-02 | Step height matches the model | 1 | Supported | none | Medium |
| B-03 | Armchair termination of the boundary | 2 | Partially Supported | Minor | High |
| B-04 | Fraction of armchair edges | 2 | Cannot Evaluate | Minor | High |
| B-05 | Controlled terminations | 2 | Partially Supported | Major | Medium |
| B-06 | Armchair edges more stable than zigzag | 2 | Cannot Evaluate | Minor | High |
| B-07 | Coverage argument for islands | 1 | Supported | none | Medium |
| B-08 | Islands on flat terraces | 1 | Supported | none | High |
| C-01 | DFT bismuthene bands | 1 | Supported | none | Medium |
| C-02 | DFT p-doping | 2 | Partially Supported | Minor | Medium |
| C-03 | DFT with graphene | 2 | Cannot Evaluate | Minor | High |
| C-04 | STS band edges | 2 | Partially Supported | Minor | Medium |
| C-05 | SOC splitting from STS | 2 | Partially Supported | Minor | Medium |
| C-06 | Bulk gap of about 0.5 eV | 2 | Supported | none | Medium |
| C-07 | Gap independent of island size | 1 | Supported | none | Medium |
| C-08 | Dirac point of hydrogen-intercalated graphene | 1 | Supported | none | Medium |
| C-09 | Dirac point of graphene on bismuthene | 1 | Supported | none | Medium |
| D-01 | Gap fills toward the boundary | 2 | Supported | none | Medium |
| D-02 | Higher conductance at boundaries | 2 | Partially Supported | Minor | Medium |
| D-03 | Edge contrast in conductance maps | 2 | Partially Supported | Minor | High |
| D-04 | Edge states inside the bulk gap | 2 | Supported | none | Medium |
| D-05 | Band warping toward edges | 2 | Unsupported | Minor | Medium |
| D-06 | Edge states charge neutral | 2 | Unsupported | Critical | High |
| D-07 | Edge periodicity | 1 | Supported | none | High |
| D-08 | V-shaped edge spectra | 2 | Supported | none | Medium |
| D-09 | Metallic edge channels demonstrated | 2 | Partially Supported | Major | Medium |
| E-01 | Small low-energy dip | 2 | Supported | none | Medium |
| E-02 | Dip associated with TLL behaviour | 1 | Partially Supported | Minor | High |
| E-03 | Exponent 0.85 needed | 3 | Unsupported | Major | High |
| E-04 | Enhanced correlations relative to uncapped | 3 | Unsupported | Critical | High |
| E-05 | Screening promotes correlations | 3 | Contradicted | Critical | Medium |
| E-06 | Comparable large exponents elsewhere | 2 | Supported | none | Medium |
| F-01 | Weak graphene-bismuthene interaction | 1 | Supported | none | High |
| F-02 | Topological character preserved | 2 | Partially Supported | Major | Medium |
| F-03 | Environmental protection | 1 | Supported | none | High |
| F-04 | Robust tunable platform | 3 | Partially Supported | Major | High |
| F-05 | Conditions for transport and high temperature | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Reis et al., Bismuthene on a SiC substrate: A candidate for a high-temperature quantum spin Hall material, Science 357, 287 (2017) | full_text | confirmed |
| C-002 | C.-C. Liu, W. Feng, Y. Yao, Quantum spin Hall effect in silicene and two-dimensional germanium, Phys. Rev. Lett. 107, 076802 (2011) | full_text | confirmed |
| C-003 | M. S. Lodge et al., Atomically thin quantum spin Hall insulators, Advanced Materials 33, 2008029 (2021) | full_text | confirmed |
| C-004 | R. Stühler et al., Tomonaga-Luttinger liquid in the edge channels of a quantum spin Hall insulator, Nature Physics 16, 47 (2020) | full_text | confirmed |
| C-005 | R. Stühler et al., Effective lifting of the topological protection of quantum spin Hall edge states by edge coupling, Nature Communications 13, 3480 (2022) | full_text | confirmed |
| C-006 | N. Tilgner et al., Reversible switching of the environment-protected quantum spin Hall insulator bismuthene at the graphene/SiC interface, Nature Communications 16, 6171 (2025) | full_text | confirmed |
| C-007 | L. Gehrig et al., Bismuthene under cover: Graphene intercalation of a large gap quantum spin Hall insulator, Advanced Materials 37, 2502412 (2025) | full_text | confirmed |
| C-008 | J. Jia et al., Tuning the many-body interactions in a helical Luttinger liquid, Nature Communications 13, 6046 (2022) | full_text | confirmed |
| C-009 | S. Goler et al., Revealing the atomic structure of the buffer layer between SiC(0001) and epitaxial graphene, Carbon 51, 249 (2013) | full_text | confirmed |
| C-010 | X.-B. Li et al., Experimental observation of topological edge states at the surface step edge of the topological insulator ZrTe5, Phys. Rev. Lett. 116, 176803 (2016) | full_text | confirmed |
| C-011 | Y. Zhang et al., Giant phonon-induced conductance in scanning tunnelling spectroscopy of gate-tunable graphene, Nature Physics 4, 627 (2008) | full_text | confirmed |
| C-012 | H. Cai, W.-Y. Liao, L. He, L.-J. Yin, Evidence of Tomonaga-Luttinger liquid at the folding edge of graphene, Applied Physics Letters 126, 151601 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary information was not supplied, and none was found on arXiv; B-04, B-06 and C-03 could not be judged.
- [12], [19], [20], [22], [25], [37], [38], [40] were read as arXiv versions; [50] only as an abstract.
- Most background references were not opened; some were not record-checked.
- Values read from plots carry about ±0.02 V (±3 mV in Fig. 5f). No raw data were available, so the Luttinger fits could not be repeated.
- No search for other work on priority or on this system beyond the cited references was made.
