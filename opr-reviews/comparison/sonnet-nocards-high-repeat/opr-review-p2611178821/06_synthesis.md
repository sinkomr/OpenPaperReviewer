# Review of "Quantum Fluctuations drive Emerging Bosonic Quantum Phases in a Moiré Flatband Superconductor"

| | |
|---|---|
| Paper | arXiv:2611.17882, version v1 (submitted 13 Nov 2026) |
| Notices on the paper | none found on the arXiv landing page (checked in this run); no ancillary files |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified for an ablation test: technique cards removed, 7 core cards only |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material the paper relies on was not available (see Appendix C); claims whose evidence is only there are marked Cannot Evaluate.

## 1. Summary

The paper reports transport in one alternating-twist trilayer graphene device (theta about 1.3 degrees) and concludes that quantum phase fluctuations are "the organizing principle" linking superconductivity and a Bose insulator: pairing at about 6 K, condensation at about 1 K, a field-driven superconductor-insulator transition (SIT) with a critical resistance of 0.62 RQ and zν = 2.3, and a nearly quantized Bose insulator at about RQ. What holds: the phenomenology in this device is well measured and clearly presented: superconductivity with a BKT-type transition near 1 K, a half-filling resistance peak, a field-tuned SIT with a nearly temperature-independent crossing at about 4 kOhm, a clean scaling collapse with zν near 2.3, a logarithmic insulator, and nonlinear dV/dI. What does not: nothing in the main text measures pairing, the carriers' charge or the phase dynamics. The critical resistance equals the normal-state plateau, the high-bias "dynamic regime" equals the same plateau, and the logarithmic insulator, zero-bias peak and Hall datum each have ordinary alternatives that are not excluded. The most important single reason: the central claim is an interpretation (bosonic, phase-fluctuation-driven) that is compatible with the data but not distinguished from fermionic and heating explanations, and the replications offered for "universality" are in supplementary material that was not supplied.

**In plain language.** The authors cool a sheet of twisted graphene layers and find it becomes a superconductor near 1 kelvin. Applying a magnetic field turns it into an insulator, and the way the resistance changes with temperature and field follows a neat pattern. They read this as electron pairs that still exist but lose their shared quantum phase. The measurements themselves look good, but the same curves could also arise from ordinary electrons, from the normal-state resistance of the material and from the sample heating up when a large current is applied, and the paper does not run the tests that would tell these apart.

## 2. What the paper establishes

Judged Supported (A-01, A-02, A-03, A-05, A-08, A-09, A-11, A-12, B-02, B-05, B-09, B-11, C-05, C-08, D-04), with Medium confidence for most because values are read from figures:

- In one device, superconductivity with zero resistance for 2 < nu < 3 at 60 mK, a Tc dome peaking near nu = 2.5, Tc about 1.2 K against T_BKT = 1.05 K from V~I^3 (A-01 to A-03), Fermi-liquid behaviour in the underdoped metal (A-08), a resistance peak at nu = 2.5 above 2 K with a plateau of about 4 kOhm (A-05) and a peak resistance of about 6.8 kOhm under field (A-12).
- A field-tuned transition at nu = 2.5 whose isotherms cross near a single point at 0.62 RQ (B-01 in part, B-02), with a single-parameter collapse at zν close to 2.3 over 0.3-1.1 K (B-09), numerically equal to the quantum-percolation value 7/3 (B-11). The resistance of the insulating branch rises roughly as ln T over 1.5-2 decades (B-05).
- Nonlinear dV/dI with a zero-bias peak in the insulating state, for both field directions (C-05), and a large-bias value of about 4 kOhm independent of field and temperature up to about 6 K (C-08).
- A phenomenological two-channel model reproduces the qualitative evolution of the zero-bias feature (D-04).

Measurement practice that is sound: raw transport curves are shown for the main results (Figs. 2a, 2b, 3a-d), the traces are well resolved and symmetric in current, panels are different measurements or are labelled as replotted (Fig. 4b), derived numbers are rounded correctly (0.617 RQ, 1.05 RQ), and the crossing at nu = 2.5 does not visibly drift with temperature, unlike the crossing in a related device [C-001].

## 3. Main problems

### 3.1 Critical

**A-06 (pairing at T* about 6 K, condensation at Tc), Unsupported, Critical.** The two temperature scales are read from a shallow feature of the resistance, a minimum near 6 K (about 3.95 against 4.2 kOhm at 7 K in the Fig. 3e inset, a few per cent). No probe of local pairing is presented: no Nernst or diamagnetic signal, no tunnelling gap, no stiffness, no fluctuation-conductivity analysis. The same temperature range holds the resistance peak that the paper attributes to a density wave or symmetry breaking (A-04). The analogy to the cuprate pseudogap [59]-[61] relies on measurements, such as the Nernst effect [C-009], that are not performed here. Basis: Sec. II.A p. 4, Fig. 1b, 1d, 3e inset; C-009. Resolution: a Nernst, magnetisation or tunnelling measurement between 1 and 8 K at nu = 2.5.

**C-09 ("same critical quantum fluctuation regime dynamically under a large bias"), Unsupported, Critical.** At |Idc| above about 100 nA every curve (0 T, 1 T, in-plane fields, temperatures to 6 K) sits at 3.9-4.0 kOhm. This is the same value as the zero-field normal-state plateau (Figs. 1b, 2a) and as Rc. A superconductor driven past its critical current, or an insulator whose electrons are heated, goes to its normal-state resistance in any scenario, so the convergence does not identify "paired degrees of freedom". Dissipation is about 160 pW at 200 nA (I^2 R, R = 4 kOhm) at a bath temperature of 60 mK and no electron temperature is given. Resolution: electron thermometry under bias and a test of dV/dI(I) against R(T_e).

**E-03 ("establish quantum phase fluctuations as the organizing principle"), Unsupported, Critical.** The claim needs A-06 (pairing versus condensation scales, not supported) and a demonstrated Bose insulator and phase dynamics (B-14 and C-09: compatible, not shown). No measurement determines the pairing amplitude, superfluid stiffness or the carriers' charge. Competing order or inhomogeneity (the paper's own density wave and puddle network) is an alternative organising principle that is not excluded. The abstract's "establish" and "compelling evidence" are stronger than the body, which says "suggests" (A-06) and "scenario" (B-14). Resolution: a direct probe of pairing amplitude and stiffness above and below Tc together with a probe sensitive to charge 2e in the insulating state.

### 3.2 Major

- **Rc is the normal-state resistance; "universal" is not shown (B-03, Partially Supported; B-14, Partially Supported).** The crossing resistance 3980 Ohm equals the plateau resistance for T between about 2 and 6 K (Figs. 1a, 2a, 3e inset). When the normal-state resistance hardly depends on temperature, isotherms of any SIT cross there. The benchmark phase diagram [C-003] places Rc equal to the normal-state resistance in the weak-disorder branch (zν about 1.3) and Rc near RQ at small Bc/Bc2 in the strong-disorder branch (zν = 2.3 ± 0.2); the paper has Rc = 0.62 RQ, an unreported Bc2 and zν = 2.3. The text itself says Rc is not strictly universal; the evidence for universality (other contacts, a 1.26 degree sample, the doping-driven SIT with zν = 1.5, in-plane field) is entirely in the missing SM (B-12, B-13, C-06). Resolution: Rc, normal-state resistance and Bc2 for several devices and fillings; the SM.
- **The logarithmic insulator, zero-bias peak and Hall datum have ordinary alternatives (B-07, C-02, B-04, E-06, D-05).** The sole cited theory for ln T [67] describes a granular *normal* metal with Coulomb interaction, in which the conductivity is logarithmic in T independent of magnetic field [C-002]; a closely related trilayer device attributes its ln T at about 0.45 T to Anderson localisation and calls its insulator different from a Bose insulator [C-001]. Only weak localisation is excluded (B-06). The zero-bias peak is what a ln T insulator shows when electrons are heated (about 4.5 pW at 30 nA), and no heating test is given. A zero Hall resistance near half filling is not diagnostic of bosons, and the theory the paper cites for the bosonic SIT predicts a finite Hall resistivity at the transition (abstract, C-005). The model in Fig. 4 reproduces only the zero-bias evolution, qualitatively, and uses theories for a superconductor-metal transition [C-007] and a normal granular metal [C-002]. Resolution: heating test; a probe discriminating pair from electron tunnelling; Hall density versus nu.
- **The exponent does not fix the mechanism (B-10, Unsupported).** zν = 2.3 is numerically the quantum-percolation value, but the same exponent range (0.6-2.4) occurs with different readings across systems [C-008], no uncertainty is given, ν and z are not separated, and the doping-driven transition gives 1.5 with "a distinct microscopic mechanism". Resolution: separate ν and z, uncertainties, fixed-exponent collapses.
- **Density wave and competing order (A-04, A-07, Unsupported).** Only a resistance peak is shown; the density-wave identification and the "pairing competes against the density wave" are asserted. Resolution: Hall density versus nu and a probe of broken translation symmetry.
- **"Nearly quantized" RQ (C-03, Partially Supported; A-13, Unsupported, Minor).** The insulator's zero-bias resistance reaches 6.5-7 kOhm at one filling (1.05 RQ), with flattening visible below 0.2 K and the saturation detail in missing SM Note 6; no plateau against a control parameter and no electron temperature (P-5). Resolution: R(T) to the lowest electron temperature at several B, fillings and devices.
- **Puddle network and model (D-01, Unsupported; D-03, Cannot Evaluate).** No spatial probe supports an "emergent" network; a related trilayer study identifies twist-angle disorder as the likely source of inhomogeneity [C-001]. How the field changes the coupling and the Andreev dissipation is in missing SM.
- **In-plane field (C-06, Cannot Evaluate; C-07, Unsupported).** The identical Rc and zν for in-plane field are only in SM Note 7; Zeeman coupling is a pair-breaking route, and the related study finds a sharp QCP in-plane against a Griffiths-broadened transition out of plane [C-001].
- **Missing replication (B-13, Cannot Evaluate).** All claims of reproducibility across contacts and a second sample are in SM Note 3.

## 4. Minor and cosmetic points

- B-01: the text's Bc = 0.345 T does not match the arrows in Fig. 2b (about 0.37-0.38 T on a 300 dpi render).
- C-01: the text says Ic about 85 nA; the dV/dI peaks in Figs. 3a, 3d are near 58 nA (Cosmetic).
- Fig. 2c's abscissa unit is printed T/K^2.3; the variable is |B-Bc|/T^(1/2.3).
- The abstract calls Rc "universal"; the text says it "need not be exactly universal" and is "not expected to be strictly universal".
- A-13 and C-03: "saturated" is called "nearly quantized"; 6.8/6.453 = 1.05, with no uncertainty.
- B-04, B-06, B-08: supportive signs (zero Hall, WL exclusion, match of T_Delta with T*) are weaker than stated.
- E-02 ("clean", "pristine") is not backed by a disorder metric, and the model invokes puddles and dissipation.
- E-04: "U/t ~ 1" has no value or source; E-05: "openly available" data have no pointer; A-10, C-04, D-06, B-12 depend on the missing SM.
- E-01: the claim about earlier moiré SITs is supported for [64]; [63] was not opened.
- Two references carry correction notices on their records ([7], [50]); no claim leans on them.

## 5. Concerns raised at intake

Not applicable: a standard review; no concerns were given.

## 6. References

Deep-dives (files in `04_references/`):

- [64] (C-001, full text): supports the statement it is cited for (fermionic conduction), and reports findings, namely Anderson-localised insulator, drifting crossing, in-plane sharp QCP, that the paper does not address.
- [67] (C-002, full text): supports in part. It is a theory of a granular normal metal; it does not treat Cooper-pair puddles or transport dV/dI.
- [68] (C-003, full text): supports in part. 2.3 matches 7/3; the source's criteria (Rc near RQ at small Bc/Bc2) are only partly met, and Rc equal to the normal-state resistance is its weak-disorder signature.
- [69] (C-004, abstract): supports in part (ν = 2.4 ± 0.2, z = 1 for quantum Hall plateau transitions).
- [62] (C-005, abstract) and [34] (C-006, abstract): [62] supports a universal finite critical resistivity but predicts a finite Hall resistivity; [34] could not be assessed beyond the abstract.
- [72] (C-007, full text): supports in part (superconductor-metal, not insulator; exponent normalisation unclear). [71] was checked at record level only.
- [40] (C-008, full text): supports the non-universality statement; it also shows that exponents and critical resistances vary widely.
- [60] (C-009, full text): supports a phase-fluctuating regime above Tc in cuprates and shows the missing kind of evidence.

All 70 reference records that have an identifier matched in Phase 1; [63], [59], [61], [54], [55], [66] and the rest were not read.

## 7. Methods

The measurements are of high apparent quality, but thermometry, filtering, excitation, device geometry, fit procedures and uncertainties are not given (Topic 1, 3). The scaling analysis is standard, well presented and lacks uncertainties and robustness checks (Topic 3). The alternatives for the insulating state, the heating test and an independent pairing probe are missing (Topics 4-6). The model is described qualitatively with parameters in missing SM (Topic 7). Numbers are mostly consistent, with three small discrepancies (Topic 8). Data availability is a statement without a pointer (Topic 9). See `05_methods.md`.

## 8. What would settle the open questions

Smallest set resolving the Critical findings is marked (*).

1. (*) Electron thermometry under bias, with dV/dI(I) compared with R(T_e), and R(T) to the lowest electron temperature (C-09, C-03, C-02).
2. (*) A pairing probe above Tc: Nernst or magnetisation, or tunnelling spectroscopy, between 1 and 8 K at nu = 2.5 (A-06, E-03).
3. (*) A measurement sensitive to the charge and phase dynamics of the insulating state (shot noise, flux periodicity in a patterned geometry), or the tests that discriminate from electron-interaction and Anderson localisation (B-14, E-03).
4. Rc, normal-state resistance and Bc2 across devices and fillings (B-03); uncertainty and fixed-exponent collapses; separate ν and z (B-09, B-10).
5. Hall coefficient versus nu and T; a probe of broken translation symmetry (A-04, B-04).
6. The supplementary material, in particular Notes 3, 4, 5, 6, 7 and the model section (B-12, B-13, C-04, C-06, D-03, D-06).
7. A repository for the data, the analysis and simulation code (E-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: pairing scale ~6 K and condensation ~1 K | not established |
| B-03: universal critical resistivity Rc ≈ 0.62 RQ | established in part |
| B-09: finite-temperature scaling zν ≈ 2.3 | established |
| B-14: bosonic superconducting quantum phase transition, both field directions | established in part |
| C-03: nearly quantized insulator resistivity at RQ | established in part |
| C-06: in-plane field gives the identical transition | not evaluated (supplementary material missing) |
| C-09: both branches driven into the same critical regime at large bias | not established |
| D-05: Andreev-dissipation Bose-Hubbard picture explains the transition | established in part |
| E-03: quantum phase fluctuations as the organizing principle | not established |
| E-06: ln T, ZBA, Hall and large-bias convergence explained by a Bose insulator | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | It reveals a robust superconducting state with zero resistance between v = 2 and... | 1 | Supported | none | High |
| A-02 | The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature [52,53] TBKT = 1.05... | 2 | Supported | none | Medium |
| A-03 | Here, superconductivity is observed optimally doped with the highest Tc at half filling of... | 1 | Supported | none | Medium |
| A-04 | it develops into a density wave state featured as a resistance peak at high... | 2 | Unsupported | Major | Medium |
| A-05 | In the optimally doped regime (v ~ 2.5), it shows metallic behavior at T... | 1 | Supported | none | Medium |
| A-06 | The observation of two characteristic temperatures, T* and Tc, suggests a scenario of pairing... | 3 | Unsupported | Critical | Medium |
| A-07 | Bosonic electron pairing sets in at a critical temperature of ~6 K, at which... | 3 | Unsupported | Major | Medium |
| A-08 | In the underdoped regime (v < 2), it shows a direct evolution from a... | 1 | Supported | none | Medium |
| A-09 | the displacement field hybridizes the two bands and leads to enhanced superconductivity at finite... | 1 | Supported | none | Medium |
| A-10 | Similar resistance peaks also appear at D = 0 and in a separate device | 1 | Cannot Evaluate | Minor | Low |
| A-11 | In the overdoped regime (v > 3), superconductivity is suppressed upon doping, leading to... | 1 | Supported | none | Medium |
| A-12 | a saturated sheet resistance of 6.8 kΩ at ν = 2.5 when superconductivity breaks... | 1 | Supported | none | Medium |
| A-13 | Strikingly, the saturated ρxx is close to RQ = h/4e2, consistent with transport dominated... | 2 | Unsupported | Minor | Medium |
| B-01 | ρxx(B) curves intersect at one single point, corresponding to a critical magnetic field Bc... | 1 | Partially Supported | Minor | Medium |
| B-02 | the critical sheet resistance is about 0.62RQ, of the order of the quantum resistance... | 2 | Supported | none | Medium |
| B-03 | with a universal critical resistivity of Rc ≈ 0.62 RQ | 2 | Partially Supported | Major | Medium |
| B-04 | the Hall resistance is around zero during the magnetic field-induced phase transition [inset of... | 2 | Partially Supported | Minor | Medium |
| B-05 | the resistivity at zero bias follows a logarithmic decay with temperature, i.e., ρxx ∝... | 1 | Supported | none | Medium |
| B-06 | the persistence of logarithmic dependence at B⊥ = 1 T therefore rules out WL... | 1 | Partially Supported | Minor | Medium |
| B-07 | phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which appears as an... | 2 | Partially Supported | Major | Medium |
| B-08 | the logarithmic dependence can persist up to T = T∆ ~ 6 K, above... | 2 | Partially Supported | Minor | Medium |
| B-09 | finite-temperature scaling of zνB ≈ 2.3 | 2 | Supported | none | Medium |
| B-10 | zνB ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where... | 3 | Unsupported | Major | Medium |
| B-11 | finite-temperature scaling (FTS) gives a critical exponent zνB = 2.3, in line with the... | 2 | Supported | none | Medium |
| B-12 | FTS of dopingdriven SIT yields a critical exponent product zνB = 1.5 and a... | 2 | Cannot Evaluate | Minor | Low |
| B-13 | We reproduce the SIT scaling behavior with the same critical exponents across different contact... | 2 | Cannot Evaluate | Major | Low |
| B-14 | To sum up, these observations systematically establish a scenario of a bosonic superconductor-insulator quantum... | 3 | Partially Supported | Major | Medium |
| C-01 | At B = 0, it features a zero dV/dI at small current and a... | 1 | Partially Supported | Cosmetic | Medium |
| C-02 | Rather than a hard single-particle gap, this feature is naturally interpreted as a zero-bias... | 2 | Unsupported | Major | Medium |
| C-03 | under high magnetic fields and low temperatures, the zero-bias resistivity of the insulator is... | 2 | Partially Supported | Major | Medium |
| C-04 | the zero-bias anomaly is strongest near the displacement field with the highest Tc and... | 2 | Cannot Evaluate | Minor | Low |
| C-05 | Fig. 3(b) shows typical nonlinear behaviors in the insulating state at B∥ > 4.6... | 1 | Supported | none | Medium |
| C-06 | FTS analysis reveals the identical quantum phase transition for both in-plane and out-of-plane magnetic... | 3 | Cannot Evaluate | Major | Low |
| C-07 | The identical scaling and nonlinear evolution indicate that both field directions flow to the... | 3 | Unsupported | Major | Medium |
| C-08 | for both the superconductor and the insulator subjected to sufficiently large DC currents, dV/dI... | 1 | Supported | none | Medium |
| C-09 | The convergence of the superconducting and insulating branches at large bias indicates that the... | 3 | Unsupported | Critical | Medium |
| D-01 | the system should not be viewed as a structurally granular film, but as an... | 2 | Unsupported | Major | Medium |
| D-02 | In the Larkin-Feigel’man picture [71], this dissipative protection renormalizes the bare charging energy into... | 2 | Partially Supported | Minor | Medium |
| D-03 | Magnetic field therefore drives the SIT through two cooperative effects: it weakens the coherent... | 2 | Cannot Evaluate | Major | Low |
| D-04 | The simulation results are shown in Fig. 4(c), exhibiting a qualitative agreement with the... | 2 | Supported | none | Medium |
| D-05 | The nonlinear response, together with the two-process analysis, provides powerful evidence for phase fluctuation-driven... | 3 | Partially Supported | Major | Medium |
| D-06 | In the high-field insulating regime, the spectra are well fitted by the insulating channel... | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Note that SITs were reported in graphene-based moiré superlattices [63,64]; however, the transitions are... | 2 | Partially Supported | Minor | Medium |
| E-02 | Our results establish moiré flatband as a clean platform for studying unconventional superconductivity and... | 1 | Unsupported | Minor | Medium |
| E-03 | we establish quantum phase fluctuations as the organizing principle linking superconductivity and Bose-insulating quantum... | 3 | Unsupported | Critical | Medium |
| E-04 | Being a flatband system in the intermediate coupling regime with U/t ~1, where U... | 1 | Unsupported | Minor | Medium |
| E-05 | The data that support the findings of this study are openly available. | 1 | Unsupported | Minor | High |
| E-06 | The near-linear R–lnT dependence, zero-bias anomaly, suppressed Hall response, and large-bias convergence of the... | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. S. Mahapatra, H. Pan, K. Watanabe, T. Taniguchi, J. H. Pixley, E. Y. Andrei, Quantum criticality and tunable Griffiths phase in superconducting twisted trilayer graphene, arXiv:2507.10687 (2025) (arXiv:2507.10687) | full_text | confirmed |
| C-002 | K. B. Efetov and A. Tschersich, Coulomb effects in granular materials at not very low temperatures, Phys. Rev. B 67, 174205 (2003) (doi:10.1103/PhysRevB.67.174205) | full_text | confirmed |
| C-003 | M. A. Steiner, N. P. Breznay, A. Kapitulnik, Approach to a superconductor-to-Bose-insulator transition in disordered films, Phys. Rev. B 77, 212501 (2008) (doi:10.1103/PhysRevB.77.212501) | full_text | confirmed |
| C-004 | D.-H. Lee, Z. Wang, S. Kivelson, Quantum percolation and plateau transitions in the quantum Hall effect, Phys. Rev. Lett. 70, 4130 (1993) (doi:10.1103/PhysRevLett.70.4130) | abstract | confirmed |
| C-005 | M. P. A. Fisher, Quantum phase transitions in disordered two-dimensional superconductors, Phys. Rev. Lett. 65, 923 (1990) (doi:10.1103/PhysRevLett.65.923) | abstract | confirmed |
| C-006 | M. P. A. Fisher, P. B. Weichman, G. Grinstein, D. S. Fisher, Boson localization and the superfluid-insulator transition, Phys. Rev. B 40, 546 (1989) (doi:10.1103/PhysRevB.40.546) | abstract | confirmed |
| C-007 | M. V. Feigel'man and A. I. Larkin, Quantum superconductor-metal transition in a 2D proximity-coupled array, Chem. Phys. 235, 107 (1998) (doi:10.1016/S0301-0104(98)00075-5) | full_text | confirmed |
| C-008 | B. Sacépé, M. Feigel'man, T. M. Klapwijk, Quantum breakdown of superconductivity in low-dimensional materials, Nat. Phys. 16, 734 (2020) (doi:10.1038/s41567-020-0905-x) | full_text | confirmed |
| C-009 | Y. Wang, L. Li, N. P. Ong, Nernst effect in high-Tc superconductors, Phys. Rev. B 73, 024510 (2006) (doi:10.1103/PhysRevB.73.024510) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material was not available: the paper cites Supplemental Material Notes 1-7 and a fitting and model section, with a placeholder URL; arXiv lists no ancillary files. Claims A-10, B-12, B-13, C-04, C-06, D-03 and D-06 are Cannot Evaluate for this reason; A-02, B-03, C-03 and D-02 are partly affected.
- Figures were assessed from the PDF rendered at 100 and 300 dpi; values read from plots (arrow positions, resistance plateaus, peak positions) carry a reading uncertainty of a few per cent.
- References not opened: [63] (cited in E-01), [59], [61], [54], [55], [66], [71] (record check only), [17], [48]-[51] and the other background references. Of the nine sources the review cites, [69], [62] and [34] were read as abstracts only and are used only for what the abstracts say.
- I did not recompute the scaling collapse or the simulation (no data or code available).
- Run as a single agent without sub-agents; Phase 7 was therefore done by the same agent, not in a fresh context.
- The review makes no judgement about the authors.
