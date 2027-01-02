# Review of "Quasi-one-dimensional topological band structure and van Hove singularities in monolayer TaIrTe4 from laser µ-ARPES"

| | |
|---|---|
| Paper | arXiv:2608.20978v2 (also Nano Lett. 26, 16221; published version not opened) |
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

The paper maps the occupied low-energy bands of lightly hole-doped, graphene-capped monolayer TaIrTe4 with laser µ-ARPES at 6 K, and uses the map to argue that van Hove singularities and correlations play a secondary role in the material's transport phase diagram. The mapping holds: strong quasi-1D anisotropy, a dispersion about twice as steep as plain DFT, a sharp enhancement of the density of states near −53 meV, and band shapes consistent with an inverted, spin-orbit-gapped structure. The interpretive conclusions are weaker than written. The van Hove filling has no uncertainty and the paper's own histogram allows roughly 5·10¹² to 1.3·10¹³ cm⁻²; preprints of the cited transport works report weak hole-side resistance features, some in a history-set superlattice state; and the insulating state being discussed is on the electron side, which this experiment does not reach.

**In plain language.** The authors photographed how electrons move in a one-atom-layer-thick crystal. The pictures are informative and show that electrons travel much more easily along one direction than across it. The further step, that a particular peak in the number of available states is unimportant for the crystal's unusual electrical behaviour, is not yet shown.

## 2. What the paper establishes

- The band structure is strongly anisotropic and flattens into an extended region near −60 meV, visible in unprocessed cuts and maps (B-01, B-07, D-01).
- PBE DFT underestimates the dispersion along the chains by up to about a factor of two; an empirical U of 2.5 eV places the valence bands well (B-03, B-04, B-06).
- Bands near the zone edge show the avoided-crossing shape that spin-orbit coupling produces in the calculation (C-03), with calculated gap values that reproduce (C-04, C-07, C-08).
- The data show a saddle-point singularity with a large density of states, though its exact position and energy are poorly fixed (D-02).
- The chain-direction nesting vector of the measured valence band is about 0.052 Å⁻¹, and some fillings give comparably large small-Q susceptibility (E-01, E-06).
- A bare nesting peak need not set a CDW period (E-07).
- The dispersion maps show no crossover to incoherence (F-02).
- Done well: assembly and transfer without air exposure, raw spectra shown beside the analysis, more than one device shown, and the DFT settings listed.

The other Supported claims are A-01 to A-04, B-02, D-01, D-04, D-06, F-01, G-08 and G-09.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The transport comparison behind the headline (G-01, G-02, D-03)

The abstract says the saddle point lies at a density where linear transport found no anomalies. Three things weaken this.

*Filling.* 6.2·10¹² cm⁻² has no uncertainty. Integrating the bars of Fig. 3b from −50 meV gives 4.7·10¹², from −52 meV 6.8·10¹², and from −56 meV 1.3·10¹³ cm⁻², and the paper's own figures place the singularity anywhere in that energy range (p. 8; Fig. 3c).

*Transport.* The arXiv version of ref. 24 shows, at −6.5·10¹² cm⁻², a 0.13 % jump in the linear resistance with temperature and, in one device, a weak resistance peak, both in the history-set superlattice state [C-002]. The preprint of ref. 22 reports a slight hole-side resistance increase [C-001], and that of ref. 26 an onset of increasing resistance at the highest hole doping [C-003]. None is a large peak or an insulating state, so a narrower statement survives. The published versions were not read in full.

*Reach.* The data probe the valence band at low hole doping. The correlated insulator is at electron doping, and the paper itself says the conduction band may differ. The secondary role of VHSs and correlations in the phase diagram is therefore a suggestion from the hole side, not a result about the phase diagram.

What would resolve it: a filling with an error bar, and gated ARPES at +6.5·10¹² cm⁻².

#### I-2: Line widths and "weak correlations" (F-03)

The energy-dependent part of the width along ΓX is small, about 20 meV, after a constant that the caption assigns to defects and does not state. The analysis covers one cut, one filling and one device, and not the flat region. It supports weak energy-dependent scattering there, not weak correlations in general. Reporting Γ0 and widths on the flat band would resolve it.

#### I-3: What the topology evidence shows (C-01)

The conduction band is not observed, as the paper says, so neither the gap nor the inversion is measured. Even with DFT, "unambiguously confirm" (p. 4) should read as the paper's own "strong evidence" (p. 12). Quantized edge conduction reported by transport supports the topological state independently [C-001]. Observing the conduction edge at Λ under doping would test it.

## 4. Minor and cosmetic points

- There are two inequivalent Dirac points, not four equivalent momenta (C-02).
- Fig. S3 shows a conduction-band splitting of about 17 meV, not more than 20 meV (D-05).
- Band inversion alone cannot give Berry curvature in the inversion-symmetric monolayer the paper describes [C-006, C-007; ref. 23 says as much, C-004]. Name what breaks inversion in the devices that show the nonlinear Hall signal (G-05).
- No susceptibility is shown at the superlattice vector (0.11, 0.07), Qx ≈ 0.18 Å⁻¹, which is beyond the plots and about as wide as the whole fitted band of Fig. 3a (E-04).
- Q* is the largest peak along Qy = 0, not the most intense feature of the 2D map, whose saturated regions are at Qx ≈ 0 (E-02).

![Static susceptibility map](figures/fig3d_susceptibility.png)

*The dark regions at Qx ≈ 0 compared with the ridge at Q*. From Fig. 3d of Boban et al., arXiv:2608.20978v2; cropped and enlarged.*

- The factor of 2 between the nesting density and the VHS filling inherits the filling uncertainty; the comparison with the many-body density does not (E-05).
- The support for a topological CDW is compatibility, not observation, as the paper's call for gated ARPES implies (G-06).
- The preprint of ref. 22 gives Q* = 0.068 (2π/a), not 0.052; check against the published version (E-03).
- The "much lower density than expected" statement is arithmetic the cited preprint does not draw (G-04).
- Ref. 26 does not call its third device class trivial (G-10).
- The 7 meV band-top offset and the pocket density need a method and uncertainty (A-05, A-06).
- One ΓX branch of one device differs by about 20 % (A-07); "still underestimate" at U = 2.5 eV holds only for some branches (B-05).
- At large U the valence maximum moves to Y but the conduction minima do not (C-05); no topological invariant is shown for the U range (C-06).
- The line-width feature near the VHS is a step, with no significance test (F-05); the comparison with simple metals has no numbers (F-04).
- The agreement of filling with transport densities (G-03) and the density mismatch (G-07) inherit the filling uncertainty and the valence/conduction difference.
- Supplementary figure numbers in the text are off by one; p. 17 refers to Fig. 3a where Fig. 3d is meant; keywords say nano-ARPES; the listing abstract lacks "linear" (methods, topic 6).

## 6. References

Refs. 23, 25 and 36 support the use made of them. Refs. 22, 24 and 26 support part of it: their preprints report hole-side resistance features that the abstract's statement passes over, ref. 22's preprint gives a different Q*, and ref. 26 does not call its third class trivial. Refs. 22 and 26 were read only as preprints, and ref. 24 in full only as a preprint. Predicted QSH order (refs. 19, 21) is supported.

## 7. Methods

The measurement and sample preparation are sound (topic 1). The step from spectra to E(k), DOS and filling lacks its procedure and uncertainties (topic 2). The line-width analysis omits the subtracted constant (topic 3). DFT+U is clearly described as an empirical fit (topic 4). The susceptibility is limited to small Q (topic 5). No data or code are deposited (topic 6).

## 8. What would settle the open questions

1. Gated or surface-doped µ-ARPES at electron filling near 6.5·10¹² cm⁻²: conduction edge, VHS, widths, replicas or gaps. (Most decisive.)
2. A filling and saddle-point fit with uncertainties, from released E(k) data. (With 3, the smallest set for I-1.)
3. Restate the transport comparison against the published refs. 22, 24 and 26.
4. Total line widths and Γ0, including the flat band, on two devices.
5. Full-zone susceptibility at the superlattice vector.
6. Symmetry-breaking Berry-curvature calculation.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: strongly anisotropic band structure | established |
| B-02: susceptible to density wave instabilities | established |
| C-01: topologically non-trivial, gapped | established in part |
| D-02: saddle-point singularity | established |
| G-01: no linear-transport anomaly at VHS density | established in part |
| F-03: weak correlations only | established in part |
| G-02: secondary role of VHSs and correlations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Measurement settings | 1 | Supported | none | Medium |
| A-02 | Monolayer identification | 1 | Supported | none | Medium |
| A-03 | Glide symmetry protects crossings | 1 | Supported | none | Medium |
| A-04 | Inversion symmetry | 1 | Supported | none | Medium |
| A-05 | Fermi level relative to band top | 1 | Partially Supported | Minor | Medium |
| A-06 | Hole pocket density | 1 | Partially Supported | Minor | Low |
| A-07 | Device-to-device reproducibility | 1 | Partially Supported | Minor | Medium |
| B-01 | Strong anisotropy | 1 | Supported | none | High |
| B-02 | Susceptible to density waves | 2 | Supported | none | Medium |
| B-03 | DFT underestimates dispersion | 1 | Supported | none | High |
| B-04 | U of 2.5 eV matches valence bands | 2 | Supported | none | High |
| B-05 | Dispersion still underestimated at U = 2.5 | 1 | Partially Supported | Minor | Medium |
| B-06 | Light and heavy bands hybridize | 1 | Supported | none | High |
| B-07 | Origin of hashtag contours | 1 | Supported | none | High |
| C-01 | Topologically non-trivial, gapped | 2 | Partially Supported | Major | Medium |
| C-02 | Number of Dirac points | 1 | Contradicted | Minor | High |
| C-03 | Avoided crossing at Λ | 2 | Supported | none | Medium |
| C-04 | Λ gap versus U | 1 | Supported | none | High |
| C-05 | Gap moves to Y | 1 | Partially Supported | Minor | Medium |
| C-06 | QSH state robust to U = 5 | 2 | Unsupported | Minor | High |
| C-07 | Global gap values | 1 | Supported | none | Medium |
| C-08 | Valley splitting agrees | 1 | Supported | none | Medium |
| D-01 | Sharp DOS peak | 2 | Supported | none | Medium |
| D-02 | Saddle-point singularity | 2 | Supported | none | Medium |
| D-03 | Filling at the VHS | 2 | Partially Supported | Major | Medium |
| D-04 | Saddle is fragile | 1 | Supported | none | High |
| D-05 | Conduction-band splitting size | 1 | Contradicted | Minor | High |
| D-06 | Valence singularity stays intact | 1 | Supported | none | Medium |
| E-01 | Quasi-1D susceptibility features | 1 | Supported | none | High |
| E-02 | Q* nests two VHSs | 2 | Partially Supported | Minor | Medium |
| E-03 | Resembles DFT structure | 2 | Partially Supported | Minor | Medium |
| E-04 | Negligible response at STM period | 2 | Unsupported | Minor | Medium |
| E-05 | Nesting density twice the VHS filling | 2 | Partially Supported | Minor | Medium |
| E-06 | Small-Q features can be larger | 1 | Supported | none | Medium |
| E-07 | CDW vectors and nesting | 1 | Supported | none | High |
| F-01 | Linewidth rises by about 20 meV | 2 | Supported | none | Medium |
| F-02 | No crossover to incoherence | 2 | Supported | none | Medium |
| F-03 | Weak correlations only | 2 | Partially Supported | Major | Medium |
| F-04 | Comparable to simple metals | 2 | Partially Supported | Minor | Low |
| F-05 | Anomaly at the VHS energy | 2 | Partially Supported | Minor | Medium |
| G-01 | No transport anomaly at VHS filling | 2 | Partially Supported | Major | Medium |
| G-02 | Secondary role of VHSs and correlations | 3 | Partially Supported | Major | Medium |
| G-03 | Coincidence with CB density | 2 | Partially Supported | Minor | Medium |
| G-04 | Many-body density below DFT nesting expectation | 2 | Partially Supported | Minor | Medium |
| G-05 | Berry curvature explains nonlinear Hall | 2 | Contradicted | Minor | Medium |
| G-06 | Support for topological CDW | 3 | Partially Supported | Minor | High |
| G-07 | Mismatch of density and wave vector | 2 | Partially Supported | Minor | Medium |
| G-08 | VHSs not yet established by experiment | 1 | Supported | none | Medium |
| G-09 | Few-layer CDW reports | 1 | Supported | none | High |
| G-10 | Device statistics of ref. 26 | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Tang et al., Dual quantum spin Hall insulator by density-tuned correlations in TaIrTe4, Nature 628, 515 (2024) | full_text | confirmed |
| C-002 | J. Tang et al., Bistable superlattice switching in a quantum spin Hall insulator, Nature 652, 68 (2026) | full_text | confirmed |
| C-003 | J. Li et al., Interaction-Driven Topological Transitions in Monolayer TaIrTe4, arXiv:2506.18412 (2025) | full_text | confirmed |
| C-004 | H. Jiang et al., Probing interplay of topological properties and electron correlation in TaIrTe4 via nonlinear Hall effect, Nat. Commun. 16, 6351 (2025) | full_text | confirmed |
| C-005 | S. A. Ekahana et al., Visualization of Tunable Electronic Structure of Monolayer TaIrTe4 (2026) | full_text | confirmed |
| C-006 | D. Xiao, M.-C. Chang, Q. Niu, Berry phase effects on electronic properties, Rev. Mod. Phys. 82, 1959 (2010) | full_text | confirmed |
| C-007 | I. Sodemann, L. Fu, Quantum nonlinear Hall effect induced by Berry curvature dipole in time-reversal invariant materials, Phys. Rev. Lett. 115, 216806 (2015) | full_text | confirmed |
| C-008 | M. D. Johannes, I. I. Mazin, Fermi surface nesting and the origin of charge density waves in metals, Phys. Rev. B 77, 165135 (2008) | full_text | confirmed |
| C-010 | L. Muechler et al., Topological Nonsymmorphic Metals from Band Inversion, Phys. Rev. X 6, 041069 (2016) | full_text | confirmed |
| C-011 | P.-J. Guo et al., Quantum spin Hall effect in monolayer and bilayer TaIrTe4, Phys. Rev. B 102, 041109 (2020) | full_text | confirmed |
| C-012 | J. Liu et al., van der Waals Stacking-Induced Topological Phase Transition in Layered Ternary Transition Metal Chalcogenides, Nano Lett. 17, 467 (2017) | full_text | confirmed |
| C-013 | D. V. Potorochin et al., Lifetime of quasiparticles in the nearly free electron metal sodium, Phys. Rev. B 106, 125138 (2022) | full_text | confirmed |
| C-014 | J. D. Koralek et al., Laser based angle-resolved photoemission, the sudden approximation, and quasiparticle-like spectral peaks in Bi2Sr2CaCu2O8+d, Phys. Rev. Lett. 96, 017005 (2006) | full_text | confirmed |
| C-015 | S. Smit et al., Momentum-dependent scaling exponents of nodal self-energies measured in strange metal cuprates and modelled using semi-holography, Nat. Commun. 15, 4581 (2024) | full_text | confirmed |
| C-016 | A. Damascelli, Z. Hussain, Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |
| C-017 | M. Z. Hasan, C. L. Kane, Colloquium: Topological insulators, Rev. Mod. Phys. 82, 3045 (2010) | full_text | confirmed |

## Appendix C: Limits of this review

- Several sources, including refs. 22 and 26, were read as arXiv versions only; ref. 24 in full only as arXiv, with the published abstract. The accepted manuscript of ref. 22 was on a host the network settings refused.
- The Nano Letters version of the reviewed paper was not opened.
- No raw data or E(k) grid exists to repeat the analysis; values read from figures carry the stated reading errors, and the MDC widths come from digitizing a small inset.
- Most background references were checked for their record only. Ref. 12 was not checked.
- Refs. 40–42 were not read for like-for-like linewidth numbers.
