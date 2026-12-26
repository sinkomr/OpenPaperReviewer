# Review of "Quantum Fluctuations drive Emerging Bosonic Quantum Phases in a Moiré Flatband Superconductor"

| | |
|---|---|
| Paper | arXiv:2611.17882, v1 (submitted 13 Nov 2026) |
| Notices on the paper | none found (arXiv landing page opened; no ancillary files) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim cards removed for an ablation test |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: 11 of 12 outside sources were opened at abstract level (full texts were not opened) and one (C-006, ref. [71]) was confirmed only as a bibliographic record. The Supplemental Material that the paper cites for several results was not available, and six claims are therefore Cannot Evaluate.

## 1. Summary

The paper reports transport in a twisted trilayer graphene device (ATTG, about 1.3°) that is superconducting between fillings 2 and 3 with Tc about 1.2 K. It reads a resistance crossover near 6 K as the onset of Cooper pairing, a magnetic-field-tuned superconductor-insulator transition (SIT) as a bosonic quantum phase transition (crossing at Rc = 0.62 RQ, scaling exponent product zν = 2.3), and the insulating state as a Bose insulator of localized pairs. The measurements are of good quality and the field-tuned SIT with a clean crossing point and scaling collapse is well documented in the main text. What does not hold is the conclusion drawn from them. Every feature offered as evidence for pairing (a critical resistance near RQ, a vanishing Hall signal, ln T dependence, a zero-bias peak, convergence at large bias) has an explanation without pairs, in some cases from the paper's own sources, and no measurement directly sensitive to charge-2e carriers is shown. The most important reason is that nothing shows pairs above Tc or in the insulator (B-02, G-01).

**In plain language.** A thin graphene device carries current without resistance below about 1 K, and a modest magnetic field turns it into an insulator. The authors show careful measurements of how that switch happens and argue that electrons stay paired but lose their common phase, like a crowd that stops marching in step. The measurements are consistent with that picture, but similar signals could come from ordinary electrons that never paired, and nothing in the paper separates the two. Several results are in supplementary files that were not available.

## 2. What the paper establishes

- A superconducting dome with zero resistance for 2 < ν < 3 and a resistance peak near ν = 2.5 at higher T (A-01), a resistance minimum or plateau at 2-6 K above the superconducting transition (B-03), and Fermi-liquid-like behaviour on the underdoped side (A-06). A BKT-like transition near 1 K is consistent with the V-I data (A-03, partly).
- A field-tuned SIT in out-of-plane field at ν = 2.5, D = -0.6 V/nm, with curves crossing at about 4 kΩ over 0.3-1.9 K (C-02, partly) and a good two-branch collapse over 0.3-1.1 K with zν ≈ 2.3 (C-05, partly). The arithmetic Rc = 0.617 RQ is right (C-03).
- A strongly nonlinear insulating state with a narrow zero-bias dV/dI peak (D-02), ln T dependence over about a decade (C-10, partly) that is not weak localization (C-11), and a zero-bias resistance near 1.05-1.08 RQ at the lowest temperatures (D-01, partly).
- The same dV/dI ≈ 4 kΩ for both branches at large bias and above about 6 K (D-05), and a similar nonlinear evolution under in-plane field (E-01).
- Methods done well: a dual-gated device with independent n and D control; the full raw ρxx(B) data at each T are plotted next to the collapse (P-10); large-bias and temperature data are plotted for both branches in the same panels, so the common value is visible; and the paper itself states that Rc "need not be exactly universal".

## 3. Main problems

### 3.1 Critical

**B-02 and G-01: preformed pairs and 'organizing principle' are not established.** The paper's central premise (Sec. II.A) is that the 6 K scale T* is a pairing temperature and Tc is where phase coherence sets in. T* is the position of a shallow resistance minimum (about 5% variation over 2-7 K, Fig. 2a) whose definition changes with filling (Fig. 1b caption; B-01), and the paper itself attributes the nearby resistance peak to a competing density wave. No measurement sensitive to pairing (spectroscopy, Nernst or fluctuation conductivity, superfluid stiffness) is shown. G-01 ('we establish quantum phase fluctuations as the organizing principle') therefore outruns the evidence, and it depends on B-02. Evidence: Fig. 1b,d; Fig. 2a. What would resolve it: a pair-sensitive probe between Tc and T*, and a stiffness measurement on the same device.

### 3.2 Major

- **The bosonic character of the transition and of the insulator is not distinguished from unpaired alternatives (C-01, C-09, C-12, D-03, F-04).** Rxy ≈ 0 has a particle-hole symmetry explanation, and Fisher's theory predicts a finite Hall value at the transition [C-005]. The ln T and zero-bias anomaly are tied to ref. [67], which treats a granular normal metal and finds logarithmic conductivity independent of magnetic field [C-001]. Resolution: a charge-2e-sensitive measurement in the insulator.
- **Rc equals the field-independent normal-state resistance (C-03, C-04).** In Fig. 2a the curves merge near 4 kΩ above 3 K at all B, and dV/dI at large bias is about 4 kΩ for all B (Fig. 3a,d). The paper does not compare Rc with the normal-state resistance, and in other films Rc follows the normal-state resistance [C-008]. 'Universal' also conflicts with the paper's own Sec. I statement. Resolution: Rc and the normal-state resistance at several (ν, D) and in other devices.
- **Scaling exponent uncertainty and attribution (C-05, C-06).** No uncertainty on zν, a half-decade window capped near Tc and TBKT, and zν = 2.3 is compatible with quantum percolation [C-004], the dirty-boson bounds [C-010], and a Griffiths-phase scenario [C-002]. Resolution: zν with uncertainty versus window and independent z and ν.
- **Large-bias convergence (D-06, D-07).** The same 4 kΩ is reached at 200 nA (about 0.16 nW dissipated) and at T ≳ 6 K; no heating estimate is given and the value equals the B-independent normal state. Resolution: electron thermometry versus bias.
- **In-plane field and the model (E-02, E-03, F-01 to F-03).** The in-plane scaling is in a missing supplement (Cannot Evaluate), and the Zeeman route is the paper's own definition of the fermionic scenario. The model's parameters and the energy-to-current mapping are not in the main text.
- **'Clean platform' (G-02)** is asserted without any disorder measurement while the model requires a puddle network.

## 4. Minor and cosmetic points

- Bc = 0.345 T is quoted whereas the arrows in Fig. 2b sit near ±0.37-0.38 T (C-02); Ic ~ 85 nA in the text, peaks near 55 nA in Fig. 3a,d (D-08); Fig. 2c axis unit printed 'T/K^2.3' (should be T/K^(1/2.3)); 'oxide interfaces [35,36]' cites two films; U/t ~ 1 has no source (A-05); T* is used with different meanings at different fillings (B-01); 6.8 kΩ is a peak in ν, not a plateau (B-04).
- The ν convention (half-filling at ν = 2.5) is not stated (A-02); the BKT exponent a(T) is not shown (A-03).
- Novelty: a related field-tuned SIT in twisted trilayer graphene, framed as Cooper-pair localization, is already reported [C-002]; the statement 'bosonic SIT unexplored' (G-03) is overstated.

## 5. References

Opened at abstract level: [67] (supports in part: normal granular metal), [64] (supports in part), [68] (supports), [69] (supports in part), [62] (supports in part), [34] (supports in part). [71] was not read beyond its record (could not access); the formula E_C* = E_C exp(-π G_A/4) attributed to it is unverified. Records for the references checked matched; no notices were found. No reference was read in full text.

## 6. Methods

Device and measurements are standard and the main raw data are shown. Gaps: sheet-resistance geometry and uncertainty, absence of uncertainties on Bc, Rc, zν, no a(T) for BKT, no heating estimate, no comparison of Rc with the normal state, one main device, and all replication and several key results in a supplement not available for this review. The data statement ('openly available') gives no pointer.

## 7. What would settle the open questions

Most decisive first. The smallest set that resolves the Critical findings is items 1 and 2.
1. Pair-sensitive probe above Tc and in the insulator (tunnelling spectroscopy, Nernst or fluctuation conductivity, shot noise or Little-Parks-type oscillations).
2. A superfluid-stiffness measurement of the same device, to test that Tc is stiffness-controlled.
3. Rc and the normal-state resistance at several (ν, D) and in other devices, and the doping-driven SIT (SM Note 4).
4. zν with uncertainty versus temperature window; separate z and ν.
5. Electron-temperature estimate versus dc bias.
6. Release of the Supplemental Material and the data.

## 8. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: quantum phase fluctuations are the organizing principle | not established |
| B-01: distinct pairing (~6 K) and condensation (~1 K) scales | established in part (two scales; 'pairing' label not) |
| B-02: T*-Tc separation establishes preformed-pair phase fluctuations | not established |
| C-01: evidence of a bosonic SIT in out-of-plane and in-plane field | established in part (SIT with scaling, not its bosonic nature) |
| C-04: universal Rc ≈ 0.62 RQ | established in part (value in one device) |
| C-05: zνB ≈ 2.3 | established in part (no uncertainty) |
| D-01: nearly quantized RQ insulator | established in part (1.05-1.08 RQ at lowest T) |
| D-07: same critical regime under large bias | established in part (same dV/dI, not a critical regime) |
| E-02: same Rc and exponent under in-plane field | not evaluated (supplement missing) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | It reveals a robust superconducting state with zero resistance between... | 1 | Supported | none | High |
| A-02 | Superconductivity is optimal near half-filling of the moiré flatband and... | 2 | Partially Supported | Minor | Medium |
| A-03 | The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature... | 1 | Partially Supported | Minor | Medium |
| A-04 | The resistivity peak near ν = 2.5 can be attributed... | 2 | Unsupported | Minor | Medium |
| A-05 | Being a flatband system in the intermediate coupling regime with... | 1 | Unsupported | Minor | Medium |
| A-06 | In the underdoped regime (v < 2), it shows a... | 1 | Supported | none | Medium |
| B-01 | in which we observe distinct temperature scales for the pairing... | 2 | Partially Supported | Major | Medium |
| B-02 | This separation between T∗ and Tc establishes the central phase-fluctuation... | 3 | Unsupported | Critical | Medium |
| B-03 | In the optimally doped regime (v ~ 2.5), it shows... | 1 | Supported | none | High |
| B-04 | Such a scenario is further supported by the observation of... | 2 | Partially Supported | Major | Medium |
| B-05 | Strikingly, the saturated ρxx is close to RQ = h/4e2,... | 3 | Unsupported | Major | Medium |
| C-01 | We observe compelling evidence of a bosonic superconducting quantum phase... | 3 | Partially Supported | Major | Medium |
| C-02 | ρxx(B) curves intersect at one single point, corresponding to a... | 1 | Partially Supported | Minor | Medium |
| C-03 | the critical sheet resistance is about 0.62RQ, of the order... | 2 | Partially Supported | Major | Medium |
| C-04 | with a universal critical resistivity of Rc ≈ 0.62 RQ | 2 | Partially Supported | Major | Medium |
| C-05 | finite-temperature scaling of zνB ≈ 2.3 | 2 | Partially Supported | Major | Medium |
| C-06 | Thus, zνB ≃ 2.3 reflects a quantum-percolative collapse of the... | 3 | Unsupported | Major | Medium |
| C-07 | FTS of dopingdriven SIT yields a critical exponent product zνB... | 2 | Cannot Evaluate | Minor | High |
| C-08 | We reproduce the SIT scaling behavior with the same critical... | 2 | Cannot Evaluate | Major | High |
| C-09 | the Hall resistance is around zero during the magnetic field-induced... | 2 | Partially Supported | Major | Medium |
| C-10 | the resistivity at zero bias follows a logarithmic decay with... | 1 | Partially Supported | Minor | Medium |
| C-11 | it is readily suppressed by magnetic fields [66]; the persistence... | 1 | Supported | none | Medium |
| C-12 | phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67],... | 2 | Partially Supported | Major | Medium |
| C-13 | the logarithmic dependence can persist up to T = T∆... | 2 | Unsupported | Major | Medium |
| D-01 | the observed bosonic insulator shows a nearly quantized resistivity of... | 3 | Partially Supported | Major | Medium |
| D-02 | The emergence of a narrow zero-bias resistivity peak for B... | 1 | Supported | none | High |
| D-03 | Rather than a hard single-particle gap, this feature is naturally... | 2 | Unsupported | Major | Medium |
| D-04 | The lowtemperature saturation of the zero-bias resistivity, as shown in... | 2 | Cannot Evaluate | Minor | High |
| D-05 | for both the superconductor and the insulator subjected to sufficiently... | 1 | Supported | none | Medium |
| D-06 | The convergence of the superconducting and insulating branches at large... | 3 | Unsupported | Major | Medium |
| D-07 | Both the superconductor and the bosonic insulator could be driven... | 2 | Partially Supported | Major | Medium |
| D-08 | a sharp dV/dI peak at a critical current Ic ~... | 1 | Partially Supported | Minor | Medium |
| D-09 | Notably, the zero-bias anomaly is strongest near the displacement field... | 2 | Cannot Evaluate | Minor | High |
| E-01 | Fig. 3(b) shows typical nonlinear behaviors in the insulating state... | 1 | Supported | none | Medium |
| E-02 | FTS analysis reveals the identical quantum phase transition for both... | 2 | Cannot Evaluate | Major | High |
| E-03 | The identical scaling and nonlinear evolution indicate that both field... | 3 | Unsupported | Major | Medium |
| F-01 | Magnetic field therefore drives the SIT through two cooperative effects:... | 2 | Unsupported | Major | Medium |
| F-02 | The simulation results are shown in Fig. 4(c), exhibiting a... | 2 | Cannot Evaluate | Major | High |
| F-03 | The nonlinear response, together with the two-process analysis, provides powerful... | 3 | Unsupported | Major | Medium |
| F-04 | Above the critical field, local pairs survive but lose global... | 3 | Unsupported | Major | Medium |
| G-01 | we establish quantum phase fluctuations as the organizing principle linking... | 3 | Unsupported | Critical | Medium |
| G-02 | Our results establish moiré flatband as a clean platform for... | 2 | Unsupported | Major | Medium |
| G-03 | Note that SITs were reported in graphene-based moiré superlattices [63,64];... | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. B. Efetov and A. Tschersich, Coulomb effects in granular materials at not very low temperatures, Phys. Rev. B 67, 174205 (2003) | abstract | confirmed |
| C-002 | P. S. Mahapatra et al., Quantum criticality and tunable Griffiths phase in superconducting twisted trilayer graphene, arXiv:2507.10687 (2025) | abstract | confirmed |
| C-003 | M. A. Steiner, N. P. Breznay and A. Kapitulnik, Approach to a superconductor-to-Bose-insulator transition in disordered films, Phys. Rev. B 77, 212501 (2008) | abstract | confirmed |
| C-004 | D.-H. Lee, Z. Wang and S. Kivelson, Quantum percolation and plateau transitions in the quantum Hall effect, Phys. Rev. Lett. 70, 4130 (1993) | abstract | confirmed |
| C-005 | M. P. A. Fisher, Quantum phase transitions in disordered two-dimensional superconductors, Phys. Rev. Lett. 65, 923 (1990) | abstract | confirmed |
| C-006 | M. V. Feigel'man and A. I. Larkin, Quantum superconductor-metal transition in a 2D proximity-coupled array, Chem. Phys. 235, 107 (1998) | metadata | unverified |
| C-007 | M. V. Feigel'man, A. I. Larkin and M. A. Skvortsov, Keldysh action for disordered superconductors, Phys. Rev. B 61, 12361 (2000) | abstract | confirmed |
| C-008 | P. Phillips and D. Dalidovich, Electron-like quasiparticles drive the superconductor-insulator transition in homogeneously disordered thin films, Philos. Mag. B (2001) | abstract | confirmed |
| C-009 | A. F. Hebard and A. T. Fiory, Critical-exponent measurements of a two-dimensional superconductor, Phys. Rev. Lett. 50, 1603 (1983) | abstract | confirmed |
| C-010 | M. P. A. Fisher, P. B. Weichman, G. Grinstein and D. S. Fisher, Boson localization and the superfluid-insulator transition, Phys. Rev. B 40, 546 (1989) | abstract | confirmed |
| C-011 | Y. Cao et al., Nematicity and competing orders in superconducting magic-angle graphene, Science 372, 264 (2021) | abstract | confirmed |
| C-012 | A. F. Hebard and M. A. Paalanen, Magnetic-field-tuned superconductor-insulator transition in two-dimensional films, Phys. Rev. Lett. 65, 927 (1990) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (Notes 1-7 and the model fitting details) was not supplied and the arXiv page lists no ancillary files; six claims are Cannot Evaluate (C-07, C-08, D-04, D-09, E-02, F-02).
- All outside sources were read at abstract level (or record level for [71]); no full text was opened, so cited-source verdicts are Medium confidence at best. Refs [3]-[33] and [37]-[61] other than those listed in Appendix B were not read.
- The figures were inspected as rendered images; values read from them (crossing field, Ic, resistance levels) are estimates to a few per cent.
- No verification sub-agent was available; Phase 7 was run by the same agent (see 07_verification.md).
- Statements about physical alternatives (Coulomb effects, particle-hole symmetry, heating) are the reviewer's judgement and are marked as such in the claim blocks.
