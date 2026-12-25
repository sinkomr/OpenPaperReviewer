# Review of "Quantum Fluctuations drive Emerging Bosonic Quantum Phases in a Moiré Flatband Superconductor"

| | |
|---|---|
| Paper | arXiv:2611.17882v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in one alternating-twist trilayer graphene device and argues that quantum phase fluctuations organize its superconductivity and a "Bose insulator" reached by magnetic field. The measurements of superconductivity near 1 K, its field suppression into a weakly insulating state with resistance near h/4e^2, a zero-bias peak, a small Hall signal and an approximately logarithmic temperature dependence are shown. The interpretation is not: no measurement detects pairs outside the superconducting state, neither at 2-6 K nor above the critical field, so a pairing temperature of 6 K and a bosonic insulator are proposed, not established. The plotted data also do not give a temperature-independent crossing at the quoted field and resistance, the scaling exponent is weakly constrained, and the large-bias "critical regime" has the normal-state resistance.

**In plain language.** The device clearly superconducts when very cold, and a magnetic field switches this off. The paper says that electron pairs survive the switching-off but stop moving together. The data shown cannot tell that apart from the pairs simply breaking.

## 2. What the paper establishes

- Zero resistance between filling about 1.9 and 3.0, with a Tc scale near 1 K at filling 2.5 (A-01, A-02, A-11), and a Fermi-liquid-like T^2 law at low filling (A-08).
- A resistance minimum near 6 K and plateau at optimal filling (A-09), and a field-saturated resistance of 6.7-7.1 kOhm (A-13, C-01).
- A field-driven change from superconducting to weakly insulating behaviour (B-01), with peak and critical current suppressed by field (D-02).
- A zero-bias peak (C-03), a Hall resistance within about 0.12 kOhm up to 1.5 T (C-04), an approximately logarithmic R(T) over 0.3-3 K (C-05) that ordinary weak localization cannot explain at 1 T (C-07).
- A resistance maximum near filling 2.5 at high temperature, weak at zero field and clear under field (A-06).
- A common high-bias dV/dI for both states up to about 6 K (D-05).
- An exponent of 2.3 numerically consistent with the quantum-percolation value, within a weak constraint (B-06).

Sound practice seen in the figures: dense isotherms and bias traces, raw-looking curves at many fields and temperatures, a second in-plane data set, and simulation curves labelled as theory.

## 3. Main problems

### 3.1 Critical

#### I-1: No measurement shows pairing at 6 K (A-10, A-12)

The "pairing (~6 K)" scale is the onset of a shallow resistance upturn (3.85 kOhm at 6 K to 3.96 kOhm at 3 K, Fig. 1b). No gap, fluctuation or field-dependent signal of pairs is shown between Tc and 6 K; the 0-1 T curves nearly coincide above 3 K (Fig. 2a). The paper's own density-wave reconstruction, or an interaction correction, would give such an upturn. The separation of T* and Tc therefore cannot carry the preformed-pair premise [C-006]. Resolution: spectroscopy, Nernst or noise measurements between Tc and 6 K.

#### I-2: The insulator is not shown to be bosonic, so phase fluctuations are not shown to be the organizing principle (F-01, B-11, C-06, C-08, C-11, D-03, F-03)

- The evidence for bosons (crossing near h/4e^2, small Hall signal, ln T, zero-bias peak) has ordinary alternatives that no measurement excludes. Critical resistances are not universal [C-006].
- Zero Hall resistance has no normal-state control (C-06). The measured slope, about 40 Ohm/T, is small for any single band at this filling, which can happen in a compensated normal metal.
- The theory cited for the logarithm and the zero-bias anomaly treats a granular normal metal, where the logarithm appears with no Cooper pairs [C-001] (C-08, C-11).
- In-plane data show suppression and a zero-bias peak, not the character of the carriers (D-03).
- Twisted trilayer graphene elsewhere gave a perpendicular-field state read as Anderson-insulating, with filling- and orientation-dependent behaviour [C-002].

What remains: a field-driven superconductor to weakly insulating transition in a tunable device. Resolution: a probe of pairing (tunnelling gap, charge-2e noise or 2e flux periodicity) above Bc.

### 3.2 Major

#### I-3: Crossing point, universality and exponent are weaker than stated (B-03, B-04, B-07)

Coordinates extracted from the vector drawing of Fig. 2b: isotherms up to 0.95 K cross at about 0.36 T and 3.95 kOhm, higher isotherms near 0.40 T and 4.1 kOhm; at the quoted 0.345 T the 0.54-0.95 K curves coincide at 3.87 kOhm, not at the quoted 3980 Ohm (B-02, Minor). "Universal" rests on one device in the main text and is contradicted in tone by page 5. No uncertainty is given on zvB; the reviewer's re-collapse of four isotherms allows about 2-4.5 and the 0.95-1.9 K isotherms, mostly outside the paper's 0.3-1.1 K window, prefer a value below 1. Fig. 2c is not exactly reproduced from Fig. 2b (1-2% rms; up to about 5% at one end). A percolating pair network cannot be inferred from this exponent.

#### I-4: Large-bias convergence is the normal state (D-06, D-07)

Both states reach about 3.9 kOhm at 200 nA, which is the zero-field resistance at 3-6 K (Fig. 1b). Bias above Ic, or heating, removes low-energy features and leaves the normal state, whether or not pairs survive.

#### I-5: The microscopic model is not tested quantitatively (E-02, E-04)

Simulation is plotted against energy and data against current, with no mapping or parameters. After removing offsets, the simulated zero-bias value is 9.56 kOhm against 6.72 kOhm measured at 1 T and 6.50 against 5.35 at 0.5 T, although the text says the high-field spectra are well fitted. E_J, G_A and E_C are not measured, so the collapse of a Josephson network with field is a model assumption rather than a finding.

#### I-6: Replication and in-plane scaling are only in missing material (B-08, D-04)

The second device, other contacts and the in-plane scaling are in Supplementary Notes 3 and 7, which are not available. The paper's universality language leans on them.

#### I-7: Low-temperature saturation is not shown to be intrinsic (C-02)

Below 0.3 K the 1 T resistance stops following ln T but still varies by about 6% (6.5-6.9 kOhm). Electron overheating, the first suspect for such plateaus [C-004], is not addressed.

## 4. Minor and cosmetic points

- The simulation is, as the paper says, only in qualitative agreement with the data (E-01), and the moiré puddle network is a model ingredient that no measurement images (E-05).
- The zero-field density-wave-like feature at filling 2.5 is a weak hump of order 0.1-0.2 kOhm on 4 kOhm (A-06, supported as a description).
- Ic is quoted as about 85 nA; the peaks are at about 59 nA (D-01).
- "Highest Tc at half filling": the plotted maximum is near filling 2.35, not 2 (A-05).
- Bc = 0.345 T and "one single point" (B-02); symmetrization of Fig. 2b is not stated.
- T_BKT = 1.05 K cannot be read from unlabelled isotherms (A-03).
- The interaction correction is not discussed with the weak-localization argument (C-07).
- Density-wave attribution (A-07), bosonic-fluctuation wording (A-14), common origin of 6 K (C-09), quantum-critical insulator (C-13), U/t of about 1 (E-06) and collapse as proof (B-05) are not established.
- The axis of Fig. 2c reads T/K^2.3; the data and formula imply a power 1/2.3.
- Reference [47] has a placeholder URL; data are called openly available with no location.
- Unverifiable for lack of supplement: A-15, B-09, C-12, E-03.

## 6. References

[67] supports a Coulomb logarithm in granular normal metals, not localized pairs. [68] supports the percolation exponent values, for strongly disordered films. [72] supports the charging-energy form if G_A is in units of e^2/hbar. [64] supports the statement that a bosonic transition is not established there; its differing values are not reported by the paper.

## 7. Methods

Transport and bias data are dense and mutually consistent where panels share conditions. Gaps: fit procedure and uncertainties for the crossing and exponent; unstated symmetrization; no thermometry or excitation information; no normal-state Hall control; model parameters absent; supplement and data location missing.

## 8. What would settle the open questions

1. A direct probe of pairing above Bc and between Tc and 6 K (tunnelling, point contact, charge-2e noise, or 2e periodicity). **Settles the Critical findings.**
2. Normal-state Hall and R(B) at 6-10 K and at neighbouring fillings.
3. A filling or D where the normal-state resistance differs from the crossing resistance, to separate Rc from R_N.
4. Excitation-current dependence with noise thermometry.
5. Fitted Bc(T), Rc(T), dR/dB at Bc against T with uncertainties; the isotherms used in Fig. 2c.
6. The supplement, including the second device and in-plane scaling; a data repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Tc optimal near half filling | established |
| A-06: Density-wave-like peak | established |
| A-10: Pairing near 6 K | not established |
| A-11: Condensation near 1 K | established |
| B-03: Universal Rc 0.62 RQ | established in part |
| B-04: zvB = 2.3 | established in part |
| B-11: Bosonic SIT, both orientations | established in part |
| C-01: Near RQ, field-saturated | established |
| C-02: Saturates at low T | established in part |
| C-03: Zero-bias peak | established |
| C-04: Near-zero Hall | established |
| C-05: ln T dependence | established |
| D-06: Large-bias critical regime | established in part |
| F-01: Phase fluctuations organize the physics | not established |
| F-03: Clean platform for bosonic criticality | established in part |

"Established in part" for B-11 means only the field-driven transition, not its bosonic character.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Robust 2D superconductivity with BKT behaviour | 1 | Supported | none | Medium |
| A-02 | Zero resistance between v = 2 and 3 | 1 | Supported | none | High |
| A-03 | BKT temperature of 1.05 K | 1 | Partially Supported | Minor | Medium |
| A-04 | Superconductivity optimal near half filling | 2 | Supported | none | Medium |
| A-05 | Highest Tc "at" half filling | 1 | Contradicted | Minor | High |
| A-06 | Density-wave-like resistance peak at high temperature | 2 | Supported | none | Medium |
| A-07 | Peak attributed to symmetry breaking or a density wave | 2 | Unsupported | Minor | Medium |
| A-08 | Fermi-liquid to superconductor in the underdoped regime | 1 | Supported | none | Medium |
| A-09 | Optimal doping: metallic above 6 K, plateau below | 1 | Supported | none | High |
| A-10 | Pairing temperature of about 6 K | 3 | Unsupported | Critical | High |
| A-11 | Condensation scale of about 1 K | 1 | Supported | none | High |
| A-12 | Separation of T* and Tc as premise for preformed pairs | 3 | Unsupported | Major | High |
| A-13 | Saturated 6.8 kOhm under field at v = 2.5 | 2 | Supported | none | High |
| A-14 | Transport dominated by quantum fluctuations of paired bosons | 3 | Unsupported | Minor | Medium |
| A-15 | Similar peaks at D = 0 and in another device | 2 | Cannot Evaluate | Minor | High |
| B-01 | Field drives superconductor to insulating state | 2 | Supported | none | High |
| B-02 | Single temperature-independent crossing point | 2 | Partially Supported | Minor | High |
| B-03 | Universal critical resistivity 0.62 R_Q | 3 | Partially Supported | Major | High |
| B-04 | Scaling exponent znu = 2.3 | 2 | Partially Supported | Major | Medium |
| B-05 | Collapse as key evidence of a quantum phase transition | 2 | Partially Supported | Minor | Medium |
| B-06 | Exponent in line with 2D quantum percolation | 2 | Supported | none | Medium |
| B-07 | Quantum-percolative collapse of pair transport | 3 | Unsupported | Major | High |
| B-08 | Same exponents across contacts and a second device | 2 | Cannot Evaluate | Major | High |
| B-09 | Doping-driven SIT: znu = 1.5, same Rc | 2 | Cannot Evaluate | Minor | High |
| B-11 | Compelling evidence of a bosonic SIT in both field directions | 3 | Partially Supported | Major | High |
| C-01 | Insulator resistance near R_Q, saturating in field | 2 | Supported | none | Medium |
| C-02 | Saturation at low temperature | 2 | Partially Supported | Major | Medium |
| C-03 | Zero-bias peak in the high-field state | 1 | Supported | none | High |
| C-04 | Nearly zero Hall resistance | 2 | Supported | none | Medium |
| C-05 | Logarithmic temperature dependence | 1 | Supported | none | Medium |
| C-06 | Zero Hall supports localized bosons | 3 | Unsupported | Major | High |
| C-07 | Persistence of ln T at 1 T excludes weak localization | 1 | Supported | none | Medium |
| C-08 | Phase fluctuations renormalize inter-puddle conductance logarithmically | 2 | Partially Supported | Major | High |
| C-09 | ln T persisting to 6 K indicates same origin as T* | 2 | Unsupported | Minor | Medium |
| C-11 | Zero-bias peak is a phase-fluctuation anomaly of localized pairs | 3 | Unsupported | Major | High |
| C-12 | Zero-bias anomaly strongest where Tc is highest | 2 | Cannot Evaluate | Minor | High |
| C-13 | Insulator near a quantum-critical localized-pair regime | 3 | Unsupported | Minor | Medium |
| D-01 | Critical current of about 85 nA | 1 | Contradicted | Minor | High |
| D-02 | Peak and Ic suppressed by field, high-bias unchanged | 1 | Supported | none | High |
| D-03 | Same bosonic transition under in-plane field | 3 | Partially Supported | Major | High |
| D-04 | Identical Rc and exponent for both field directions | 3 | Cannot Evaluate | Major | High |
| D-05 | Large-bias dV/dI is common and constant to 6 K | 1 | Supported | none | High |
| D-06 | Both states driven into a critical fluctuation regime | 3 | Partially Supported | Major | High |
| D-07 | Convergence shows shared paired degrees of freedom | 3 | Unsupported | Major | High |
| E-01 | Andreev-dissipative Bose-Hubbard picture captures the data | 2 | Partially Supported | Minor | Medium |
| E-02 | High-field spectra well fitted by the insulating channel | 2 | Contradicted | Major | Medium |
| E-03 | Fitted anomaly strength C* grows with field | 2 | Cannot Evaluate | Minor | High |
| E-04 | Field collapses the Josephson network and restores charging energy | 3 | Unsupported | Major | High |
| E-05 | Emergent moiré network of paired puddles | 3 | Unsupported | Minor | High |
| E-06 | Intermediate coupling U/t about 1 | 2 | Unsupported | Minor | Medium |
| F-01 | Phase fluctuations as the organizing principle | 3 | Unsupported | Critical | High |
| F-02 | Bosonic SIT previously unexplored in graphene moiré systems | 2 | Supported | none | Low |
| F-03 | A clean platform for bosonic quantum criticality | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. B. Efetov and A. Tschersich, Coulomb effects in granular materials at not very low temperatures, Phys. Rev. B 67, 174205 (2003) | full_text | confirmed |
| C-002 | P. S. Mahapatra, H. Pan, K. Watanabe, T. Taniguchi, J. H. Pixley, E. Y. Andrei, Quantum criticality and tunable Griffiths phase in superconducting twisted trilayer graphene, arXiv:2507.10687 (2025) | full_text | confirmed |
| C-003 | M. A. Steiner, N. P. Breznay, A. Kapitulnik, Approach to a superconductor-to-Bose-insulator transition in disordered films, Phys. Rev. B 77, 212501 (2008) | full_text | confirmed |
| C-004 | V. F. Gantmakher and V. T. Dolgopolov, Superconductor-insulator quantum phase transition, Phys.-Usp. 53, 1 (2010) | full_text | confirmed |
| C-005 | C. W. J. Beenakker and H. van Houten, Quantum Transport in Semiconductor Nanostructures, Solid State Phys. 44, 1 (1991) | full_text | confirmed |
| C-006 | B. Sacépé, M. Feigel'man, T. M. Klapwijk, Quantum breakdown of superconductivity in low-dimensional materials, Nat. Phys. 16, 734 (2020) | full_text | confirmed |
| C-008 | M. V. Feigel'man and A. I. Larkin, Quantum superconductor-metal transition in a 2D proximity-coupled array, Chem. Phys. 235, 107 (1998) | full_text | confirmed |
| C-009 | H. S. Arora et al., Superconductivity in metallic twisted bilayer graphene stabilized by WSe2, Nature 583, 379 (2020) | full_text | confirmed |
| C-010 | H. Isobe, N. F. Q. Yuan, L. Fu, Unconventional superconductivity and density waves in twisted bilayer graphene, Phys. Rev. X 8, 041041 (2018) | full_text | confirmed |
| C-011 | Y. Jiang et al., Charge order and broken rotational symmetry in magic-angle twisted bilayer graphene, Nature 573, 91 (2019) | full_text | confirmed |
| C-012 | Y. Cao et al., Nematicity and competing orders in superconducting magic-angle graphene, Science 372, 264 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material (Notes 1-7, fit procedure) was available; six claims cannot be evaluated and the model was judged from Fig. 4 alone.
- Values "extracted" are coordinates of plotted graphics, not raw data. The collapse test used four isotherms and a simple interpolation-spread metric, not a full fit.
- Most of the paper's references were not opened; [27] and [43] were not looked up successfully. Sources opened were read as arXiv versions, in the passages relevant to the claim, not necessarily end to end.
- Novelty was not searched exhaustively.
- Citation verification covers the outside sources this review relies on (Appendix B): all were opened and are confirmed. The paper's other references were not checked for content.
