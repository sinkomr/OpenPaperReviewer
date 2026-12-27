# Review of "Quantum Fluctuations drive Emerging Bosonic Quantum Phases in a Moiré Flatband Superconductor"

| | |
|---|---|
| Paper | arXiv:2611.17882, version v1 (18 pages; the Supplemental Material was not supplied) |
| Notices on the paper | none found (the arXiv listing shows no correction or retraction notice; no journal version located) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da); modified: all technique and claim checklist cards were removed for an ablation test, only the 7 core cards were used |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was run by a single agent in one context (no sub-agent tool was available), so the verification phase was not done in a fresh context (see `07_verification.md`).

## 1. Summary

The paper reports transport in alternating-twist magic-angle trilayer graphene (ATTG, about 1.3 degrees) at filling nu of about 2.5. It claims that quantum phase fluctuations are the organizing principle of the superconductor and of a neighbouring Bose-insulating state: a pairing scale of about 6 K well above Tc of about 1 K (B-04), a field-tuned transition with a universal critical resistance Rc of about 0.62 RQ (C-05), a bosonic insulator with a nearly quantized resistance (D-08), and a common regime at large bias (E-02). The measurements themselves are mostly sound as reported: the isotherm crossing, the finite-temperature scaling collapse, the logarithmic temperature dependence of the insulator, the zero-bias peak and the large-bias resistance are all visible in the figures (C-01, C-06, D-03, D-09, E-01). What does not hold is the step from these observations to the mechanism. The most important reason is that the critical resistance, the high-field plateau and the large-bias resistance all coincide with the device's own normal-state resistance of about 4 kOhm, so the "universal" Rc and the shared high-bias state do not discriminate a bosonic from a fermionic localization picture, and the 6 K "pairing" scale rests on a few-percent resistance minimum with no probe of pairing. The headline claims B-04, C-05 and G-01 are therefore rated Unsupported (Critical); C-04, D-08 and E-02 are Partially Supported (Major).

**In plain language.** The authors cool a twisted-graphene device until it conducts without resistance, then apply a magnetic field to switch it into an insulating state, and they say the switch behaves like a transition of strongly interacting pairs of electrons ("bosons"). The curves they measure are real and look as described. But the resistance at the switching point turns out to be the same as the device's ordinary resistance just above the superconducting temperature, so the number they call universal may only be that ordinary resistance. The data also fit a more conventional picture in which single electrons simply get stuck. The paper therefore shows an interesting transition but has not shown that quantum fluctuations of the superconducting phase are what drives it.

## 2. What the paper establishes

Observations and measurements that stand as reported: the zero-resistance dome between nu = 2 and 3 with a modest high-temperature feature near nu = 2.5 (A-01); the quadratic Tc-versus-doping relation over about a decade (A-03); the electric-field dependence of Tc (A-06); a flat resistance of a few percent between about 3 and 6 K, falling to zero below about 1.2 K (B-03); a stable high-field resistance near 6.8 kOhm, about 5% above h/4e^2 (B-06, D-07); a temperature-independent isotherm crossing near 0.37 T and 4.05 kOhm on both field polarities (C-01), with Rc/RQ = 0.617 (C-03) and a nine-isotherm collapse onto two branches with zv about 2.3 over a narrow window (C-06, C-07); an in-plane-field zero-bias peak similar to the out-of-plane one (C-12); a near-zero Hall signal at 1 T (D-01); a logarithmic temperature dependence of the zero-bias resistance over about a decade (D-03); a narrow zero-bias dV/dI peak above Bc (D-09); and a common dV/dI of about 4 kOhm at 200 nA for the superconducting and insulating branches (E-01). The exponential renormalization used in the model is present in the cited source (F-02), and the dip-to-peak evolution of Fig. 4c follows that of Fig. 4b (F-04).

Practices done well: both field polarities are shown for the crossing, and a quantitative scaling collapse is performed rather than only a crossing. What these results establish is a field-tuned superconductor-insulator crossover with scaling behaviour in this device at nu = 2.5. They do not by themselves identify its mechanism.

## 3. Main problems

### 3.1 Critical

**B-04: "distinct temperature scales for the pairing (~6 K) and the condensation (~1 K)".** The 6 K scale (T*) is defined from a few-percent resistance minimum (about 3.95 kOhm at 5 to 6 K against 4.2 kOhm at 7.5 K, Fig. 3e inset) with error bars of about 1 K (Figs. 1b, 1d). No measurement sensitive to pairing is shown at that temperature: no tunnelling gap, Nernst signal, fluctuation diamagnetism or fluctuation conductivity. The paper itself reads the nu = 2.5 resistance bump as a density wave (B-01), which could equally set a scale near 6 K. The pseudogap analogy cited relies on pairing-sensitive probes in other materials. Rated Unsupported, Critical, confidence Medium; it depends on B-03, which is Supported. What would resolve it: a pairing-sensitive probe at 5 to 6 K and nu = 2.5 with a stated T* criterion.

**C-05: "universal critical resistivity of Rc about 0.62 RQ".** The crossing resistance (3980 Ohm, 0.617 RQ) equals the resistance all curves reach at 3 to 7 K in Fig. 2a, the plateau of rho_xx(nu) above 2 K in Fig. 1a, and the large-bias dV/dI of Figs. 3a to 3e. Rc is therefore numerically the normal-state resistance at this nu and D. The paper's own text says Rc "need not be exactly universal" and "is not expected to be strictly universal", which contradicts the unqualified abstract. The closest cited analogue (Steiner et al., C-003) states that with weak disorder the critical resistance becomes "indistinguishable from the normal-state resistance", so this coincidence is the generic outcome there. Universality is tested by varying the normal-state resistance and showing Rc unchanged; the main text gives one device, one filling and one field orientation. The supplementary reproductions (C-09, C-10, C-13) could not be read. Rated Unsupported, Critical, confidence Medium. What would resolve it: Rc at several D and nu, and in a second sample, where the normal-state resistance differs.

**G-01: "we establish quantum phase fluctuations as the organizing principle".** The claim rests on B-04, C-05, D-08 and E-02. The first two are Unsupported and the others only Partially Supported. No stiffness, phase-sensitive probe or other independent line of evidence is presented; all evidence is transport. The paper's own wording elsewhere ("suggests", "may signal", "naturally interpreted") is weaker than "establish". A study of the same material class (C-001) reads overlapping data as Anderson localization with Rc well below RQ. Rated Unsupported, Critical, confidence Medium. What would resolve it: the three items listed for B-04 and C-05, plus the superfluid stiffness at the same filling and field.

### 3.2 Major

- **C-04** (bosonic superconductor-insulator transition): a field-tuned transition with crossing and scaling is shown, and a pair-localized origin is compatible with it, but the data do not separate it from fermionic localization (Partially Supported).
- **D-08** (nearly quantized insulator at RQ): saturation near 6.8 kOhm (1.05 RQ) is shown at nu = 2.5, but that value is a local maximum in ρ(nu), so a "quantized" value is not demonstrated (Partially Supported).
- **E-02** (same critical regime at large bias): both branches reach about 4 kOhm, equal to the normal-state resistance; heating and breakdown of superconductivity are not excluded (Partially Supported; E-01 itself is Supported).
- **C-08, C-14, D-02, D-10, E-03, G-04** (Unsupported): exponent 2.3 matching 7/3 is numerical, not a mechanism test (C-08); identical scaling in-plane is attributed to a common regime although Zeeman pair breaking and a field tilt are not excluded (if the in-plane critical field is about 4.6 T, a tilt of about 4.3 degrees, arcsin(0.345/4.6), would supply the out-of-plane Bc) (C-14, which depends on C-13); a near-zero Hall signal is not specific to localized bosons (D-02); the zero-bias peak has an equally ordinary fermionic reading (D-10); a shared high-bias resistance does not identify shared paired carriers (E-03); all four phenomena have ordinary fermionic readings (G-04).
- **D-04, D-05** (Partially Supported): weak localization is excluded at 1 T, but Altshuler-Aronov corrections and Anderson localization are not (D-04); reference [67] concerns a logarithmic Coulomb correction in normal granular metals and involves no superconducting phase fluctuations (D-05).
- **B-01, B-05** (Unsupported): a resistance bump is shown, but no measurement probes a density wave (B-01); the phase-over-amplitude premise is stated and not tested (B-05).
- **C-09** (Cannot Evaluate): reproduction across contacts and a 1.26-degree sample is in Supplemental Material Note 3, not supplied.
- **F-01, F-03, F-06** (Unsupported): the puddle-network picture, the Andreev-protection collapse and the two-channel fit are inferred through a model with no independent measure of its parameters.
- **G-02** (Unsupported): "clean" is asserted without a disorder measure, while the model requires puddles.

## 4. Minor and cosmetic points

- A-07 (Contradicted, Minor): the text gives Ic of about 85 nA, but the peaks in Figs. 3a, 3d and 4b sit near 55 to 57 nA; no later argument uses the 85 nA value.
- A-02 (Partially Supported): BKT-like V-I behaviour near 1 K is plausible, but no exponent jump or Halperin-Nelson fit is shown.
- A-04 (Partially Supported): the Tc maximum near nu = 2.5 is not shown to be half filling; nu is not defined and [16] places half filling at the start of the dome.
- A-05 (Unsupported): U/t of about 1 is asserted with no derivation or citation.
- C-02 (Partially Supported): Bc = 0.345 T versus the 0.38 T arrows in the figure, with no uncertainty or method stated.
- C-11 (Unsupported, depends on C-10): different exponents are read as different mechanisms without uncertainties; the identical Rc is the common normal-state resistance. C-10 itself (doping-driven scaling) is in Supplemental Material Note 4 (Cannot Evaluate).
- B-02, D-11, F-05 (Cannot Evaluate): the evidence sits in Supplemental Material Notes 2, 5 and the definition of C* in the Supplement.
- D-06 (Partially Supported): the logarithm spans about 0.3 to 3 K, not up to 6 K; the match with T* is not independent evidence.
- D-12 (Unsupported): saturation below 0.3 K is read as a localized-pair regime without a test of electron temperature or filtering.
- G-03 (Partially Supported): [63] and [64] are fairly described as non-bosonic, but [64] studied the same material class with overlapping measurements, a prior reading the paper does not engage in depth.
- G-05 (Unsupported): data are said to be "openly available" with no repository, identifier or link.
- A-03, B-03, B-06, C-01, C-03, C-06, C-07, C-12, D-01, D-03, D-07, D-09, E-01, F-02, F-04, A-01, A-06 are Supported, some with minor caveats recorded in the claim blocks (for example, uncertainties on zv are not given for C-06).

## 5. Concerns raised at intake

None. This was a standard review with no concerns specified in the request.

## 6. References

Eight cited references were opened at abstract or full-text level and their records matched the paper's list: Mahapatra et al. (C-001), Efetov and Tschersich (C-002), Steiner et al. (C-003), Feigel'man and Larkin (C-004), Feigel'man, Larkin and Skvortsov (C-005), Hao et al. (C-006), Khalaf et al. (C-007), Cao et al. (C-008). Two findings matter. First, the cited Efetov-Tschersich result [67] concerns normal granular metals, so it supports a logarithmic Coulomb correction but not a superconducting-fluctuation origin (D-05). Second, Steiner et al. [68] and Mahapatra et al. [64] both make the point that the critical resistance in weakly disordered systems sits at the normal-state value or well below RQ, which bears directly on C-05 and G-03. Fisher et al. [34] and Lee-Wang-Kivelson [69] could be confirmed only as bibliographic records (C-009, C-010), and no verdict rests on them. The 69 DOI-bearing references were record-checked with the method's script; two entries ([71], [72]) flagged only on apostrophe spelling, and the records for [7] and [50] carry correction notices that concern background statements and were not opened.

## 7. Methods

Ten topics were reviewed (see `05_methods.md`): transport measurement and excitation (excitation currents are stated; the electron temperature at 200 nA is not given, and this review computed a dissipation of 0.16 nW); sample characterization (one main device, replication only in the missing Supplement); Tc and BKT analysis (loose); the definition of T* (weak); scaling and the crossing point (sound as a procedure, narrow window, no exponent uncertainties); bosonic versus fermionic discrimination (not achieved); nonlinear transport (heating not excluded); the phenomenological model (qualitative fit, unmeasured parameters); consistency of numbers (Ic and Bc discrepancies); data and supplement availability (placeholder). Sound practice includes the two-polarity crossing and the explicit scaling analysis. No verdict changed at the close-out of the checklist.

## 8. What would settle the open questions

In order of decisiveness; items 1 and 2 are the smallest set that would resolve the Critical findings on B-04 and C-05, and with item 3 would address G-01.

1. Rc (and the normal-state resistance) at several D and nu, and in a second sample, so that Rc can be seen either to track 0.62 RQ or to track the normal-state resistance (C-05, C-04, C-11).
2. A pairing-sensitive probe at 5 to 6 K at nu = 2.5: tunnelling spectroscopy, Nernst effect or fluctuation diamagnetism, with a stated T* criterion and its uncertainty (B-04, B-05).
3. Superfluid stiffness at the same filling and field, to test the phase-fluctuation premise directly (G-01, B-05).
4. Exponent uncertainty for zv and a larger scaling window; a test of fermionic scaling alternatives (C-06, C-08, C-11).
5. Aligned in-plane-field isotherms with the tilt angle given, plus the in-plane scaling of Note 7 (C-12, C-13, C-14).
6. Electron-temperature checks and filtering tests below 0.3 K, and a heating test at 200 nA, for the saturation and large-bias regime (D-12, E-02).
7. Magnetoresistance or Hall tests that separate Altshuler-Aronov, Anderson-localization and pair-localization contributions (D-02, D-04, D-10, G-04).
8. Disorder measure (for example, from the width of the transition or independent spectroscopy) to support "clean" and the puddle picture (F-01, F-03, F-06, G-02).
9. Release of the Supplemental Material and of the data (B-02, C-09, C-10, C-13, D-11, F-05, G-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: distinct pairing (~6 K) and condensation (~1 K) scales | not established |
| C-01: temperature-independent isotherm crossing | established |
| C-04: bosonic superconductor-insulator transition | established in part |
| C-05: universal critical resistivity Rc about 0.62 RQ | not established |
| C-06: finite-temperature scaling collapse | established |
| C-12: in-plane field gives an insulating zero-bias peak like the out-of-plane field | established |
| C-13: in-plane scaling with the same exponents | not established (Cannot Evaluate: Supplement not supplied) |
| D-01: Hall signal near zero in the insulator | established |
| D-03: logarithmic temperature dependence | established |
| D-08: nearly quantized Bose insulator at RQ | established in part |
| D-09: zero-bias dV/dI peak | established |
| E-02: common critical regime at large bias | established in part |
| G-01: quantum phase fluctuations as the organizing principle | not established |

No headline claim is Contradicted. A-07 (Ic of about 85 nA) is the one non-headline claim whose text conflicts with the paper's own figures.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | It reveals a robust superconducting state with zero resistance between v... | 1 | Supported | none | High |
| A-02 | The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature [52,53]... | 2 | Partially Supported | Minor | Medium |
| A-03 | In the underdoped regime (v < 2), it shows a direct... | 1 | Supported | none | Medium |
| A-04 | Superconductivity is optimal near half-filling of the moiré flatband | 1 | Partially Supported | Minor | Medium |
| A-05 | Being a flatband system in the intermediate coupling regime with U/t... | 1 | Unsupported | Minor | Medium |
| A-06 | the displacement field hybridizes the two bands and leads to enhanced... | 1 | Supported | none | Medium |
| A-07 | At B = 0, it features a zero dV/dI at small... | 1 | Contradicted | Minor | Medium |
| B-01 | The resistivity peak near ν = 2.5 can be attributed to... | 2 | Unsupported | Major | Medium |
| B-02 | Similar resistance peaks also appear at D = 0 and in... | 1 | Cannot Evaluate | Minor | Low |
| B-03 | In the optimally doped regime (v ~ 2.5), it shows metallic... | 1 | Supported | none | Medium |
| B-04 | in which we observe distinct temperature scales for the pairing (~6... | 3 | Unsupported | Critical | Medium |
| B-05 | This separation between T ∗ and Tc establishes the central phase-fluctuation... | 3 | Unsupported | Major | Medium |
| B-06 | Such a scenario is further supported by the observation of a... | 1 | Supported | none | Medium |
| C-01 | ρxx(B) curves intersect at one single point | 2 | Supported | none | High |
| C-02 | a critical magnetic field Bc = 0.345 T and a critical... | 1 | Partially Supported | Minor | Medium |
| C-03 | the critical sheet resistance is about 0.62RQ, of the order of... | 2 | Supported | none | Medium |
| C-04 | We observe compelling evidence of a bosonic superconducting quantum phase transition | 3 | Partially Supported | Major | Medium |
| C-05 | with a universal critical resistivity of Rc ≈ 0.62RQ | 3 | Unsupported | Critical | Medium |
| C-06 | All the data are collapsed into two distinct branches, one for... | 2 | Supported | none | Medium |
| C-07 | finite-temperature scaling (FTS) gives a critical exponent 𝑧𝜈𝐵 = 2.3, in... | 2 | Supported | none | Medium |
| C-08 | 𝑧𝜈𝐵 ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair... | 3 | Unsupported | Major | Medium |
| C-09 | We reproduce the SIT scaling behavior with the same critical exponents... | 2 | Cannot Evaluate | Major | Low |
| C-10 | FTS of dopingdriven SIT yields a critical exponent product 𝑧𝜈𝐵 =... | 2 | Cannot Evaluate | Minor | Low |
| C-11 | The exponent product, which differs from 2.3 in the magnetic field-driven... | 2 | Unsupported | Minor | Medium |
| C-12 | Fig. 3(b) shows typical nonlinear behaviors in the insulating state at... | 2 | Supported | none | Medium |
| C-13 | FTS analysis reveals the identical quantum phase transition for both in-plane... | 2 | Cannot Evaluate | Major | Low |
| C-14 | The identical scaling and nonlinear evolution indicate that both field directions... | 3 | Unsupported | Major | Medium |
| D-01 | the Hall resistance is around zero during the magnetic field-induced phase... | 2 | Supported | none | Medium |
| D-02 | which further supports the scenario of localized bosons | 2 | Unsupported | Major | Medium |
| D-03 | the resistivity at zero bias follows a logarithmic decay with temperature,... | 2 | Supported | none | Medium |
| D-04 | the persistence of logarithmic dependence at B⊥ = 1 T therefore... | 2 | Partially Supported | Major | Medium |
| D-05 | phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which... | 2 | Partially Supported | Major | High |
| D-06 | the logarithmic dependence can persist up to T = T∆ ~... | 2 | Partially Supported | Minor | Medium |
| D-07 | the zero-bias resistivity of the insulator is saturated at around 6.8... | 1 | Supported | none | Medium |
| D-08 | the observed bosonic insulator shows a nearly quantized resistivity of RQ... | 3 | Partially Supported | Major | Medium |
| D-09 | The emergence of a narrow zero-bias resistivity peak for 𝐵 >... | 1 | Supported | none | High |
| D-10 | this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced... | 2 | Unsupported | Major | Medium |
| D-11 | the zero-bias anomaly is strongest near the displacement field with the... | 2 | Cannot Evaluate | Minor | Low |
| D-12 | The lowtemperature saturation of the zero-bias resistivity, as shown in Supplemental... | 2 | Unsupported | Minor | Medium |
| E-01 | for both the superconductor and the insulator subjected to sufficiently large... | 2 | Supported | none | High |
| E-02 | Both the superconductor and the bosonic insulator could be driven into... | 3 | Partially Supported | Major | Medium |
| E-03 | The convergence of the superconducting and insulating branches at large bias... | 3 | Unsupported | Major | Medium |
| F-01 | the system should not be viewed as a structurally granular film,... | 2 | Unsupported | Major | Medium |
| F-02 | In the Larkin-Feigel’man picture [71], this dissipative protection renormalizes the bare... | 2 | Supported | none | Medium |
| F-03 | Microscopically, increasing magnetic field collapses a coherent Josephson network by weakening... | 2 | Unsupported | Major | Medium |
| F-04 | The simulation results are shown in Fig. 4(c), exhibiting a qualitative... | 1 | Supported | none | Medium |
| F-05 | the increase of the zero-bias anomaly strength coefficient 𝐶 ∗ (defined... | 2 | Cannot Evaluate | Minor | Low |
| F-06 | The nonlinear response, together with the twoprocess analysis, provides powerful evidence... | 3 | Unsupported | Major | Medium |
| G-01 | Here, we establish quantum phase fluctuations as the organizing principle linking... | 3 | Unsupported | Critical | Medium |
| G-02 | Our results establish moiré flatband as a clean platform for studying... | 2 | Unsupported | Major | Medium |
| G-03 | Note that SITs were reported in graphene-based moiré superlattices [63,64]; however,... | 2 | Partially Supported | Minor | Medium |
| G-04 | The near-linear 𝑅 –ln𝑇 dependence, zero-bias anomaly, suppressed Hall response, and... | 3 | Unsupported | Major | Medium |
| G-05 | The data that support the findings of this study are openly... | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. S. Mahapatra, H. Pan, K. Watanabe, T. Taniguchi, J. H. Pixley, E. Y. Andrei, Quantum criticality and tunable Griffiths phase in superconducting twisted trilayer graphene, arXiv:2507.10687 (2025) | full_text | confirmed |
| C-002 | K. B. Efetov and A. Tschersich, Coulomb effects in granular materials at not very low temperatures, Phys. Rev. B 67, 174205 (2003) | full_text | confirmed |
| C-003 | M. A. Steiner, N. P. Breznay, A. Kapitulnik, Approach to a superconductor-to-Bose-insulator transition in disordered films, Phys. Rev. B 77, 212501 (2008) | full_text | confirmed |
| C-004 | M. V. Feigel'man and A. I. Larkin, Quantum superconductor-metal transition in a 2D proximity-coupled array, Chem. Phys. 235, 107 (1998) | full_text | confirmed |
| C-005 | M. V. Feigel'man, A. I. Larkin, M. A. Skvortsov, Keldysh action for disordered superconductors, Phys. Rev. B 61, 12361 (2000) | abstract | confirmed |
| C-006 | Z. Hao et al., Electric field-tunable superconductivity in alternating-twist magic-angle trilayer graphene, Science 371, 1133 (2021) | abstract | confirmed |
| C-007 | E. Khalaf, A. J. Kruchkov, G. Tarnopolsky, A. Vishwanath, Magic angle hierarchy in twisted graphene multilayers, Phys. Rev. B 100, 085109 (2019) | abstract | confirmed |
| C-008 | Y. Cao et al., Nematicity and competing orders in superconducting magic-angle graphene, Science 372, 264 (2021) | full_text | confirmed |
| C-009 | M. P. A. Fisher, P. B. Weichman, G. Grinstein, D. S. Fisher, Boson localization and the superfluid-insulator transition, Phys. Rev. B 40, 546 (1989) | metadata | unverified |
| C-010 | D.-H. Lee, Z. Wang, S. Kivelson, Quantum percolation and plateau transitions in the quantum Hall effect, Phys. Rev. Lett. 70, 4130 (1993) | metadata | unverified |

Citation verification: partial

Eight sources were confirmed; two (C-009, C-010) could be confirmed only as bibliographic records and are marked unverified. No verdict of Contradicted or Critical rests on an unverified source.

## Appendix C: Limits of this review

- The Supplemental Material (Notes 1 to 7 and the Methods details they hold) was not supplied and no ancillary file is listed on arXiv. Claims that depend on it are marked Cannot Evaluate (B-02, C-09, C-10, C-13, D-11, F-05).
- References [34] and [69] were confirmed only as records. Reference-level reading (Phase 4) was done for ten references; the remaining references were checked with the record script and by title and use, not read.
- No data or code were available; G-05 is Unsupported for that reason.
- The review used figures as rendered from the PDF; values read from the figures (Rc, Ic, Bc, plateaus) are estimates of about 5 to 10% in precision.
- Single agent, single context; no independent second reviewer and no human check.
