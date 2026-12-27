# Review of "Quantum Fluctuations drive Emerging Bosonic Quantum Phases in a Moiré Flatband Superconductor"

| | |
|---|---|
| Paper | arXiv:2611.17882v1 (preprint, submitted 2026-11-13) |
| Notices on the paper | none found (arXiv landing page opened 2026-12-14) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is `all` for the nine outside sources this review relies on (full text for six, abstracts for three, listed in Appendix B). It does not mean every reference in the paper was read: of the paper's 72 references, 70 had their bibliographic records checked and eight were read for the review (see section 6). The Supplement, which the paper cites for eight Notes of evidence, was not supplied, and six claims are Cannot Evaluate because of that.

## 1. Summary

The paper reports transport in one alternating twisted trilayer graphene device near filling v = 2.5. It shows a robust superconducting state with a BKT-like transition near 1 K, a magnetic-field-tuned transition to an insulator with a clean isotherm crossing near 4 kOhm (0.62 h/4e²) and a scaling collapse (zνB ≈ 2.3), and a zero-bias dV/dI peak, logarithmic temperature dependence and small Hall resistance in the insulator. It concludes that quantum phase fluctuations are 'the organizing principle', that pairs form near 6 K and condense near 1 K, that the insulator is a 'bosonic' state with a 'nearly quantized' resistance, and that Rc = 0.62 RQ is 'universal'. The measurements are competently presented and the transition itself is well shown. The interpretation is not. Every signature offered for bosonic character (a logarithm, a zero-bias anomaly, a small Hall signal, equal resistance at large bias, a resistance near RQ) is also what normal interacting electrons, a heated state, or the device's normal-state resistance would give, and the sources the paper cites for them (Efetov and Tschersich; Feigel'man, Larkin and Skvortsov) treat normal electrons. No measurement addresses whether pairs exist above Tc or in the insulator. The single most important reason is that the headline interpretation rests on non-specific transport features in one device, with the key supporting data in an unavailable Supplement.

**In plain language.** The authors cool a single graphene device to near absolute zero and find that a magnetic field flips it from a perfect conductor to an insulator at a sharp point. They say the electrons stay paired in the insulating state and that the transition is governed by quantum fluctuations of the pairs' phase. The sharp transition is convincing. The pairing story is not yet shown: ordinary unpaired electrons with strong interactions would give the same resistance curves, and the experiments that would tell the two apart were not done.

## 2. What the paper establishes

- A robust two-dimensional superconducting state at v ≈ 2.1-3.1 with zero resistance at 60 mK (A-02) and a transition temperature of about 1.2 K that agrees with the BKT-style TBKT of 1.05 K within the stated criterion spread (A-03).
- The resistance sequence at v = 2.5: metallic above about 6 K, a plateau near 4 kOhm, then superconductivity (B-05); and a resistance of about 6.8 kOhm there under 2-4 T (B-06).
- A magnetic-field-tuned superconductor-insulator transition with a near temperature-independent crossing at about 4 kOhm and a scaling collapse of the 0.3-1.1 K isotherms (C-01 in narrower form, C-02, C-04). Rc = 3980 Ohm is 0.617 RQ (recomputed).
- A logarithmic insulating branch that is not conventional weak localisation (C-10, C-11), a zero-bias dV/dI peak that grows above Bc (D-02, C-17), a small Hall resistance at the scale shown (C-08) and large-bias convergence of both branches to about 4 kOhm (D-08). A qualitative simulation of the dV/dI evolution (E-03).
- Background and motivation statements (F-03, F-04, F-05).

In narrower form: the field-tuned transition exists with a crossing and collapse (C-07); the insulator levels off near 1.05 RQ at one filling (C-18); there is a resistance peak at v ≈ 2.5 whose origin is open (B-02); two resistive scales exist, near 6 K and 1 K (B-05, with B-03 unsupported as to pairing).

## 3. Main problems

### 3.1 Critical

**Pairing at 6 K and the phase-fluctuation 'premise' (B-03, B-04, F-01).** T* is the temperature below which rho_xx(T) departs from metallic behaviour (Fig. 1b, 1d); it is a resistive crossover and the same 6 K appears where all field-dependence disappears (Figs. 2a, 3e). No gap, pseudogap, Nernst, fluctuation-diamagnetism or superfluid-stiffness data are shown. The upturn above Tc has the wrong sign for superconducting fluctuation conductivity. The Sacepe review [C-003] states that preformed pairs are 'obviously difficult to identify based on transport measurements' and are identified by local spectroscopy. Alternatives (a correlated-metal crossover that also produces the resistance peak of B-02; interaction corrections) are untested. Unsupported, Critical. What would resolve it: a spectroscopic or thermodynamic probe at 2-6 K and a measured superfluid stiffness for the same device.

**'Universal' critical resistivity (C-03).** The paper's own text says Rc 'need not be exactly universal' and is 'not expected to be strictly universal', yet the abstract says 'universal'. Rc = 3980 Ohm equals the field-independent resistance at 2-6 K (Fig. 2a) and the large-bias dV/dI (Figs. 3a, 3e), i.e. the device's normal-state resistance, which is the weak-disorder expectation. Steiner et al. [C-001] find Rc approaches RQ only for strongly disordered films and falls to the normal-state resistance for weak disorder; Sacepe et al. [C-003] report Rc from 1 to 30 kOhm across materials; the twisted trilayer device of Mahapatra et al. [C-002] gives Rc much less than RQ. The doping-driven SIT, said to share Rc, has a different exponent (1.5), which argues against Rc marking a universality class (C-16). Unsupported, Critical. Resolve with Rc and the normal-state resistance for several devices and fillings.

**Survival of pairs in the insulator (E-07, with F-01).** Pair survival is the defining feature of a Bose insulator. The four supporting features are each non-specific: the logarithm and the zero-bias anomaly follow from the cited theory of normal granular metals [C-004] and a normal-metal Coulomb-phase zero-bias anomaly [C-008] (C-12, D-03); a small Hall resistance is not specific (C-09; the dirty-boson theory predicts a finite universal Hall resistivity [C-006, abstract only]); equal resistance at large bias is what a heated or normal state gives (D-09). The closest prior work on this material family assigns a similar insulating state to Anderson localisation [C-002]. Unsupported, Critical. Resolve with a pair-sensitive measurement in the insulator (h/2e flux periodicity, shot noise, Nernst or tunnelling).

### 3.2 Major

- **Exponent and its meaning (C-05, C-06).** zνB = 2.3 has no uncertainty, no stated treatment of Bc, and no window dependence; the arrows in Fig. 2b mark the crossing near 0.375 T, not the quoted 0.345 T (C-01). Exponent values from 0.6 to 2.4 are reported across the field [C-003], and 7/3 is also the quantum Hall value [C-005]. Calling the value 'quantum percolation of a Cooper-pair network' has no support beyond the number (C-06, Unsupported).
- **Bosonic character of the transition in both field directions (C-07, D-06, D-07, E-06).** The in-plane scaling is only in the missing Supplement; Zeeman depairing is the standard fermionic route; 4.6 T is about twice the weak-coupling Pauli estimate (~2.2 T for Tc = 1.2 K, my recomputation from a recalled textbook coefficient); the related device of Mahapatra et al. shows contrasting in-plane and perpendicular behaviour [C-002].
- **'Nearly quantized' insulator resistance (B-07, C-18).** 6.8 kOhm = 1.05 RQ (recomputed) at one filling and equals the resistance maximum that the paper attributes to a density wave; the in-plane insulator peaks near 5.5 kOhm (0.85 RQ); the critical value is 0.62 RQ, a different 'quantum' resistance.
- **Large-bias 'critical regime' (D-09, D-10).** The convergence value equals the 2-6 K resistance; electron temperature under bias is not established.
- **Mechanism (E-01, E-02, E-04).** A multi-channel model reproduces curves qualitatively; no alternative is fitted, parameters and the energy-to-current mapping are in the missing Supplement, and 'powerful evidence' is not earned. The cited Andreev-dissipation theory [C-009] concerns a superconductor-to-metal transition.
- **Density-wave assignment (B-02) and 'clean platform' (F-02, A-01, E-05).** A resistance peak is shown, not a density wave; 'clean' is asserted and is in tension with the paper's own puddle picture.
- **Evidence missing from the Supplement (C-14, C-15, D-06, E-02, and D-04, A-05):** reproduction on other contacts and a second sample, doping-driven SIT, in-plane scaling, field dependence of model parameters, ZBA versus D, twist-angle determination.

## 4. Minor and cosmetic points

- D-01 (Cosmetic): text gives Ic ~ 85 nA; the dV/dI peaks in Figs. 3a and 3d are at about 55 nA.
- C-01: Bc = 0.345 T in the text; the crossing is marked at about 0.375 T in Fig. 2b; no uncertainties on Bc or Rc.
- A-04: data availability statement gives no repository or link (Unsupported, Minor); the Supplement URL is a placeholder.
- B-01: 'half filling' at v = 2.5 is a label, not derived; half filling of a four-fold band is usually v = 2.
- C-09, C-13, C-16, B-08, E-05: over-reading of a small Hall signal, two eye-estimated 6 K scales, different exponents with equal Rc, density-wave correlation and an unimaged puddle network.
- Refs [35,36] are cited for 'oxide interfaces'; neither concerns an oxide interface. Records of refs [7] and [50] carry a correction notice; neither supports a claim.

## 5. Concerns raised at intake

None (standard review). The request was automated, so the intake question was not asked.

## 6. References

Eight references were read in depth (ten files in `04_references/`):
- [64] Mahapatra et al. (full text): supports the paper's characterisation of prior moiré SITs as fermionic, and reports findings (Rc << RQ, non-constant zv, contrasting in-plane behaviour, Anderson-localised insulator) that the paper does not discuss.
- [68] Steiner et al. (full text): supports zv ≈ 2.3 with Rc ≈ RQ only in the strong-disorder limit; shows Rc falls to the normal-state resistance in weak disorder.
- [67] Efetov and Tschersich (full text): supports the logarithm and zero-bias anomaly for normal granular metals, not for paired bosons.
- [71] and [72] Feigel'man, Larkin and others (full text): support an Andreev-dissipation framework; neither contains a Bose-Hubbard puddle network; [72] studies a superconductor-to-metal transition; the pi/4 coefficient was not verified.
- [62] Fisher 1990 (abstract) and [69] Lee, Wang and Kivelson (abstract): support their use for scaling and the exponent value, with the Hall prediction and the quantum Hall context noted.
- [40] Sacepe et al. review (full text): benchmark for the spread of Rc and exponents.
- [66] (abstract only) and [34] (not opened) could not be assessed; no verdict rests on them.
Records of 70 of the paper's 72 references match their identifiers; [47] (Supplement) and [70] (a textbook) have none. No reference was found to be nonexistent or mismatched.

## 7. Methods

Sound: the measurements are smooth and mutually consistent in the main text; the scaling collapse is visible; weak localisation is excluded by the field argument; the two quoted ratios to RQ recompute correctly (0.617, 1.05). Gaps: geometry factor and contact configuration; electron temperature and heating at large bias; fit uncertainties and window dependence for the scaling; no discrimination between bosonic and interacting-fermion insulators; one device; no homogeneity data; model parameters not shown; Supplement and data not available (Phase 5, 8 topics, 57 checklist items answered).

## 8. What would settle the open questions

Smallest set resolving the Critical findings (marked *):
1. * A pair-sensitive measurement in the insulator and above Tc: h/2e flux periodicity in a patterned loop, shot-noise charge, tunnelling spectroscopy or Nernst signal (B-03, E-07, F-01).
2. * Rc, the normal-state resistance and zνB with uncertainties on several independent devices and fillings (C-03, C-05).
3. * Superfluid stiffness of the same device against TBKT (B-04).
4. Electron temperature versus bias, and a bias-scaling analysis (D-09, D-10).
5. The scaling exponent against window and Bc, and with fixed 4/3, 2 and 7/3 collapses (C-05, C-06).
6. A fit of a normal-electron Coulomb-blockade model to Fig. 4b (E-01, E-04, D-03).
7. The Supplement and a data repository (Appendix C).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: quantum phase fluctuations as the organizing principle | not established |
| B-03: pairing at ~6 K, condensation at ~1 K | not established (two resistive scales exist; pairing assignment not shown) |
| B-02: density-wave-like resistance peak | established in part (peak shown; origin open) |
| C-07: bosonic SQPT in both field directions | established in part (SIT with crossing and collapse; bosonic character and in-plane scaling not shown) |
| C-03: universal Rc ≈ 0.62 RQ | not established |
| C-05: zνB ≈ 2.3 | established in part (collapse shown; no uncertainty) |
| C-18: nearly quantized insulator at RQ | established in part (levels off near 1.05 RQ at one filling) |
| C-08, C-10, D-02: Hall, ln T, zero-bias peak | established (as observations) |
| D-10: same critical regime at large bias | established in part (same dV/dI; critical regime not shown) |
| E-01: Josephson-network collapse in Bose-Hubbard model | established in part (qualitative) |
| F-02: clean platform | established in part |

No journal recommendation was requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Clean, robust 2D superconductivity with a BKT transition | 2 | Partially Supported | Minor | Medium |
| A-02 | Zero resistance between v = 2 and 3 | 1 | Supported | none | Medium |
| A-03 | Tc agrees with TBKT | 2 | Supported | none | Medium |
| A-04 | Data availability | 1 | Unsupported | Minor | High |
| A-05 | Twist angle of the device | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Tc maximum at v = 2.5, called half filling | 1 | Partially Supported | Minor | Medium |
| B-02 | Resistance peak attributed to a density wave | 2 | Partially Supported | Major | Medium |
| B-03 | T* ~ 6 K as the pairing temperature | 3 | Unsupported | Critical | Medium |
| B-04 | 'Establishes the central phase-fluctuation premise' | 3 | Unsupported | Critical | Medium |
| B-05 | rho_xx(T) at v = 2.5 | 1 | Supported | none | Medium |
| B-06 | 6.8 kOhm at v = 2.5 under field | 1 | Supported | none | Medium |
| B-07 | 6.8 kOhm 'close to RQ' read as bosonic transport | 3 | Unsupported | Major | Medium |
| B-08 | Intimate correlation between superconductivity and density wave | 2 | Unsupported | Minor | Medium |
| C-01 | Crossing point at Bc = 0.345 T, Rc = 3980 Ohm | 2 | Partially Supported | Minor | Medium |
| C-02 | Rc about 0.62 RQ, 'of the order of' RQ | 2 | Supported | none | Medium |
| C-03 | 'Universal' critical resistivity | 3 | Unsupported | Critical | High |
| C-04 | Collapse into two branches | 2 | Supported | none | Medium |
| C-05 | zv_B = 2.3 from finite-temperature scaling | 2 | Partially Supported | Major | Medium |
| C-06 | zv = 2.3 read as quantum percolation of a Cooper-pair network | 3 | Unsupported | Major | Medium |
| C-07 | Bosonic superconductor-insulator transition in both field directions | 3 | Partially Supported | Major | Medium |
| C-08 | Near-zero Hall resistance | 2 | Supported | none | Medium |
| C-09 | Zero Hall resistance read as support for localized bosons | 2 | Unsupported | Minor | Medium |
| C-10 | R ~ -ln T at zero bias | 1 | Supported | none | Medium |
| C-11 | WL excluded by 1 T | 1 | Supported | none | Medium |
| C-12 | ln T attributed to phase fluctuations of paired puddles | 2 | Partially Supported | Major | High |
| C-13 | T_Delta ~ 6 K matches T* ~ 6 K | 2 | Partially Supported | Minor | Medium |
| C-14 | Reproduction on other contacts and a 1.26 deg sample | 2 | Cannot Evaluate | Major | Low |
| C-15 | Doping-driven SIT: zv = 1.5, Rc = 0.62 RQ | 2 | Cannot Evaluate | Major | Low |
| C-16 | Different exponent, same Rc, read as universality | 2 | Unsupported | Minor | Medium |
| C-17 | Zero-bias resistance saturates near 6.8 kOhm | 2 | Supported | none | Medium |
| C-18 | 'Nearly quantized resistivity of RQ' | 3 | Partially Supported | Major | Medium |
| D-01 | Critical current of ~85 nA | 1 | Contradicted | Cosmetic | Medium |
| D-02 | Zero-bias peak for B > Bc | 2 | Supported | none | Medium |
| D-03 | ZBA attributed to a phase-disordered localized-pair state | 2 | Partially Supported | Major | Medium |
| D-04 | ZBA strongest at highest Tc | 2 | Cannot Evaluate | Minor | Low |
| D-05 | Similar nonlinear behaviour in in-plane field | 2 | Supported | none | Medium |
| D-06 | Same Rc and zv for in-plane and perpendicular field | 2 | Cannot Evaluate | Major | Low |
| D-07 | Both field directions flow to the same phase-fluctuation regime | 3 | Unsupported | Major | Medium |
| D-08 | Large-bias dV/dI saturates at 0.62 RQ up to ~6 K | 2 | Supported | none | Medium |
| D-09 | Convergence at large bias read as shared paired degrees of freedom | 3 | Unsupported | Major | Medium |
| D-10 | Same critical quantum fluctuation regime reached dynamically | 3 | Partially Supported | Major | Medium |
| E-01 | Josephson-network collapse in a Bose-Hubbard framework | 3 | Partially Supported | Major | Low |
| E-02 | Field weakens J and suppresses G_A, restoring E_C* | 3 | Cannot Evaluate | Major | Low |
| E-03 | Qualitative agreement of simulation with data | 2 | Supported | none | Medium |
| E-04 | 'Powerful evidence' for phase-fluctuation-driven SIT | 3 | Unsupported | Major | Medium |
| E-05 | Emergent puddle network, not a granular film | 2 | Unsupported | Minor | Medium |
| E-06 | Zeeman coupling as a route to phase fluctuations | 3 | Unsupported | Major | Medium |
| E-07 | Local pairs survive above Bc | 3 | Unsupported | Critical | Medium |
| F-01 | Quantum phase fluctuations as the organizing principle | 3 | Unsupported | Critical | Medium |
| F-02 | Moire flatband as a clean platform for bosonic quantum criticality | 2 | Partially Supported | Major | Medium |
| F-03 | Prior moire SITs obscured or fermionic | 2 | Supported | none | Medium |
| F-04 | Background sentence on quantum fluctuations | 1 | Supported | none | Medium |
| F-05 | Motivation: interplay remains challenging | 1 | Supported | none | Medium |

Verdict counts: 17 Supported, 13 Partially Supported, 16 Unsupported, 1 Contradicted, 6 Cannot Evaluate (53 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. A. Steiner, N. P. Breznay, A. Kapitulnik, Approach to a superconductor-to-Bose-insulator transition in disordered films, Phys. Rev. B 77, 212501 (2008) | full_text | confirmed |
| C-002 | P. S. Mahapatra et al., Quantum criticality and tunable Griffiths phase in superconducting twisted trilayer graphene, arXiv:2507.10687v2 (2025) | full_text | confirmed |
| C-003 | B. Sacepe, M. Feigel'man, T. M. Klapwijk, Quantum breakdown of superconductivity in low-dimensional materials, Nat. Phys. 16, 734-746 (2020) | full_text | confirmed |
| C-004 | K. B. Efetov and A. Tschersich, Coulomb effects in granular materials at not very low temperatures, Phys. Rev. B 67, 174205 (2003) | full_text | confirmed |
| C-005 | D.-H. Lee, Z. Wang, S. Kivelson, Quantum percolation and plateau transitions in the quantum Hall effect, Phys. Rev. Lett. 70, 4130-4133 (1993) | abstract | confirmed |
| C-006 | M. P. A. Fisher, Quantum phase transitions in disordered two-dimensional superconductors, Phys. Rev. Lett. 65, 923-926 (1990) | abstract | confirmed |
| C-007 | P. A. Lee and T. V. Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287-337 (1985) | abstract | confirmed |
| C-008 | M. V. Feigel'man, A. I. Larkin, M. A. Skvortsov, Keldysh action for disordered superconductors, Phys. Rev. B 61, 12361-12388 (2000) | full_text | confirmed |
| C-009 | M. V. Feigel'man and A. I. Larkin, Quantum superconductor-metal transition in a 2D proximity-coupled array, Chem. Phys. 235, 107-114 (1998) | full_text | confirmed |

Appendix B lists only the outside sources the review relies on. The paper's own reference list was record-checked with `scripts/verify_citations.py` in Phase 1 (70 matches).

## Appendix C: Limits of this review

- The Supplement (Notes 1-7) was not supplied: reference [47] reads '[URL will be inserted by publisher]' and arXiv lists no ancillary files. Claims A-05, C-14, C-15, D-04, D-06 and E-02 are Cannot Evaluate; C-03, C-07, D-07 and E-01 are affected.
- No sub-agents were available; the whole method ran in one agent, so Phase 7 was not done in a fresh context (see 07_verification.md).
- References [34] was not opened; [62], [66], [69] were read at abstract level only. No verdict of Contradicted or Critical rests on an abstract-only source.
- The Pauli-limit estimate in E-06 uses a recalled textbook coefficient (1.86 T/K) and is marked as such; the Hall-scale estimate in C-08 is an order-of-magnitude of my own.
- Values read from figures (Ic ~ 55 nA, crossing near 0.375 T, plateau heights) were read from rendered pages at 100-250 dpi; they are approximate.
- Other moiré SIT literature was not surveyed; F-03 (novelty) is Medium confidence.
- Paper abstract mathematical glyphs in quotations were normalised to plain letters.
