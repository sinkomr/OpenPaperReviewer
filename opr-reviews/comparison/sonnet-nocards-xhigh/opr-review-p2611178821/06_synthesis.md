# Review of "Quantum Fluctuations drive Emerging Bosonic Quantum Phases in a Moiré Flatband Superconductor"

| | |
|---|---|
| Paper | arXiv:2611.17882, version v1 |
| Notices on the paper | none found (the arXiv abstract page was checked on 2026-12-15; v1 only, no journal reference, no correction or retraction) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), run with all technique and claim checklist cards removed for a controlled comparison test; only the seven core cards were used |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was run by a single agent in one context (no sub-agent tool was available), and the Supplemental Material (Notes 1 to 7) was not supplied. Claim ids (for example B-03) refer to Appendix A; source ids (for example C-001) refer to Appendix B.

## 1. Summary

The paper reports low-temperature transport in one alternating twisted trilayer graphene device (twist angle about 1.3 degrees). It shows a superconducting dome with T_c of about 1.2 K and a resistive "pairing" scale T* of about 6 K at filling 2.5; a field-driven superconductor-insulator transition with crossing isotherms at about 4 kΩ (0.62 R_Q) and a scaling collapse with zν_B of about 2.3; a logarithmic insulator that reaches about 6.8 kΩ (about R_Q) at low temperature; a zero-bias differential-resistance peak; a convergence of the superconducting and insulating branches to about 4 kΩ at large bias; and a puddle-network model. From these it concludes that quantum phase fluctuations are "the organizing principle" and that the insulator is a localized-pair Bose insulator. The measurements as described hold up where they could be checked against the figures: the zero-resistance dome, the BKT-like V-I curves, the isotherm crossing and the collapse, the logarithmic temperature dependence, the small Hall signal and the large-bias value are all visible in the data. The step from these observations to "pairing", "bosonic" and "organizing principle" does not hold on the evidence given. The most important reason is that the same resistance of about 4 kΩ appears at the critical crossing, as the plateau above T_c at every field, and at large bias, and the paper neither measures pairing directly nor compares R_c with the normal-state resistance or H_c with H_c2, nor excludes electron heating at 200 nA; each offered discriminator of bosonic character has a fermionic reading that the data cannot exclude. The evidence for the in-plane-field equivalence and the replications is in the Supplemental Material, which was not supplied.

**In plain language.** The authors cool a stack of three atom-thin graphene layers to very low temperature and find that it conducts without resistance, then loses this property when a magnetic field is applied and becomes a weak insulator. They argue that the insulator is made of electron pairs that are stuck in place rather than single electrons, and that the pairs' quantum jitter drives both states. The measurements themselves look sound, but the same numbers can also be explained by ordinary, unpaired electrons in a disordered sheet, and the paper does not run the test that would tell the two stories apart.

## 2. What the paper establishes

The following hold on the evidence in the main text, and several rest on methods that were done well.

- **A superconducting dome with zero resistance and a BKT-like transition (A-01, A-02, A-04, A-05, A-06, B-02).** At 60 mK the resistance sits at the instrument floor for 2 < ν < 3 (A-01); the underdoped metal follows aT² + b from about 0.5 to 7 K (A-02); superconductivity ends near ν = 3 and the overdoped side is insulating-like (A-04); T_c at ν = 2.5 depends on the displacement field and peaks at finite D (A-05); T_c is maximal near the middle of the dome, with a resistance hump at the same filling above about 2 K (A-06); and at ν = 2.5 the resistance rises slightly above 6 K, is a plateau of about 4 kΩ from about 1.5 to 6 K and vanishes below 1.2 K (B-02). The V-I curves are BKT-like with a V ~ I³ stretch near 1 K (A-03, in part).
- **A field-driven superconductor-insulator transition at one filling (C-01, C-02, C-06 in part).** Seven isotherms from 0.3 to 1.9 K cross within 0.07 kΩ near 4.0 kΩ (own digitisation), and 3980/6453.2 gives 0.617, so "about 0.62 R_Q" is arithmetically right (C-02). A scaling collapse is shown from the same isotherms, with scatter of 1% to 3% near the critical point (C-06 in part).
- **The insulating branch is real and log-like in temperature (D-01, D-03, D-04, D-06).** At 1 T the resistance follows ρ = 5.2 - 1.0 ln(T/K) kΩ between 0.3 and 2.5 K to within 0.05 kΩ, better than an activated form (D-03); it flattens at 6.5 to 6.9 kΩ below about 0.3 K, within about 5% of R_Q (D-01); the Hall resistance stays below 0.12 kΩ through the transition (D-04); and the persistence of the logarithm with a slope that grows with field excludes ordinary weak localization (D-06).
- **Nonlinear transport (E-05, E-08) and the model's qualitative sequence (F-01).** The insulating nonlinearity in in-plane field resembles that in perpendicular field (E-05); at 200 nA both branches give the same dV/dI of about 4 kΩ from 0.06 to 2.5 K (E-08); and the model reproduces the dip, filling-in and growing peak (F-01).
- **Context (C-04, G-03).** Earlier moiré-graphene transitions are described accurately (C-04), and the background statement on quantum fluctuations is standard (G-03).
- **Practice done well.** The headline resistances and their ratios agree across Figs. 1b, 2b, 3a and 3e; raw isotherms accompany the collapse; the paper hedges where it should (the value of R_c "is not expected to be strictly universal", "scenario", "qualitative agreement"); the Fig. 4b data agree with those of Fig. 3a; and the derived numbers are recomputable from the figures (checked in `07_verification.md`).

## 3. Main problems

### 3.1 Critical

**3.1.1 The 6 K "pairing scale" is a feature of a resistance plateau (B-03; B-04 and B-05 depend on it; B-01 is related).** The claim is that "distinct temperature scales for the pairing (~6 K) and the condensation (~1 K)" are observed. T* is defined in the Fig. 1 caption only as "the onset temperature of the deviation from metallic behavior". At ν = 2.5 it is a change of a few per cent in slope on a plateau of about 4 kΩ (about 4% below the 3 K maximum, about 6% rise to 7.5 K) (Fig. 1b), with error bars of about ±1 K (Fig. 1d); at ν = 1.62 the same symbol marks the onset of superconductivity at about 0.35 K, a different event. The 6 K scale is then found again only in resistance data (Fig. 2a inset, Fig. 3e inset), and the coincidence is expected because all curves from 0 to 1 T converge on the same plateau and share a shallow minimum near 5 to 6 K (D-08). Nothing measures pairing: there is no fluctuation conductivity, tunnelling gap, Nernst or diamagnetic signal, or kinetic inductance. For comparable disordered films a pair amplitude above T_c is supported by such probes (C-001, C-004), and for the same material class the low-temperature features are read as 2D Anderson localization (C-003). The plateau value is also the zero-field resistance just above T_c, so a normal-state resistance with a weak temperature dependence gives the same curve. B-04 (that the T*/T_c separation "establishes" a phase-fluctuation premise) and B-05 (that pairing "sets in" at 6 K in a quantum critical regime) follow from B-03 and are Unsupported with it. The density-wave reading of the resistance hump (B-01, Minor) rests on a peak alone. *What would resolve it:* a direct probe of the pair amplitude above T_c at ν = 2.5 with an off-resonance filling for comparison, and a stated T* criterion applied identically at every filling.

**3.1.2 "Localized-pair Bose-insulating regime" is not distinguished from a fermionic insulator (D-09; D-05, D-07, E-03, F-02, F-04 and the Major findings in 3.2 bear on it).** The Conclusions say the near-linear R-ln T, the zero-bias anomaly, the suppressed Hall response and the large-bias convergence are "consistently explained" by a localized-pair Bose insulator. Each observation is real, and each has a fermionic reading that the paper does not test. (i) A logarithmic temperature dependence is the form of interaction corrections and of Coulomb effects in normal granular metals (C-002); ρ, σ and ln ρ are equally linear in ln T over 0.2 to 3 K (own check), and the size of the logarithmic term at 0.5 to 1 T (0.6 to 1.0 e²/h per e-fold) is of the order of the interaction scale e²/(2π²ħ) = 0.32 e²/h. (ii) The zero-bias peak has a Coulomb-anomaly reading for electrons (C-002) and a reading as bias dephasing of Anderson-localized electrons in the same material class (C-003). (iii) A small Hall trace does not select bosons; the bosonic theory itself predicts a finite universal Hall value at the transition (C-009, abstract). (iv) The large-bias value is the normal-state resistance (3.1.3). The model's insulating channel is the electron-tunnelling form of C-002, so its agreement with the data cannot discriminate. The one number that points to pairs, a low-temperature resistance of 6.5 to 6.9 kΩ near R_Q, is a local maximum of ρ(ν) at one filling (D-02). *What would resolve it:* a measurement that a fermionic insulator would fail (tunnelling spectroscopy for a gap on the insulating side, a Josephson or charge-2e signal), together with R_c/R_N and H_c/H_c2 across fillings.

**3.1.3 The large-bias "critical quantum fluctuation regime" is the normal-state resistance (E-09; E-10 depends on it; E-08 is Supported).** At 200 nA the superconducting and the 1 T insulating branches both give dV/dI of about 4 kΩ, independent of temperature to 2.5 K (E-08). The same 4 kΩ is the zero-field resistance above T_c (Fig. 1b), the value to which every B⊥ curve converges above about 3 K (Fig. 2a), the high-current value for every field in Figs. 3a and 3b, and R_c. It is therefore the resistance of a state that is neither superconducting nor localized, however it is reached. No scaling in bias or temperature is shown; the electron temperature at 200 nA (about 0.1 nW dissipated, own estimate) is not given and a heating control is absent, although the same-class study used T-independent crossing points in the dc current for that purpose (C-003). E-10 (that convergence means "the same paired microscopic degrees of freedom") is the expected outcome for any two states that go to a common normal value and carries no information about pairing. *What would resolve it:* an electron-temperature estimate at the bias used, and bias-temperature scaling.

**3.1.4 "Quantum phase fluctuations established as the organizing principle" (G-01).** What the paper shows is a superconducting dome with a BKT-like transition, a field-tuned transition crossing at about 4 kΩ with a collapse over under 0.6 decade, a log-like insulator with a zero-bias peak, and a common 4 kΩ resistance at large bias and above 3 K. Each link to phase fluctuations rests on a claim judged here as not established: the 6 K pairing scale (B-03), the localized-pair insulator (D-09), the critical large-bias regime (E-09) and the two-effect microscopic model (F-02). The word "establish" is not matched by a measurement of pair amplitude, of superfluid stiffness, or of a fermionic control. G-01 is Unsupported and blocked by B-03, D-09 and E-09. *What would resolve it:* the three items above, plus R_c/R_N and H_c/H_c2.

### 3.2 Major

- **Universality and bosonic character of the transition (C-03, C-05, C-08).** R_c ≈ 0.62 R_Q is seen at one filling, one displacement field, one field direction in one device (C-03, Partially Supported); the paper itself says it need not be universal, and R_c equals the normal-state plateau, whereas in disordered films a weak-disorder branch has R_c ≈ 4.1 kΩ near R_N and H_c near H_c2 (C-001), and critical resistances range from 1 to 30 kΩ (C-004). The claim of "compelling evidence of a bosonic" transition in both field directions (C-05, Partially Supported) is a field-driven SIT with scaling at one filling in perpendicular field; its bosonic character is suggested, not shown, since R_c/R_N, H_c/H_c2, a pairing probe and a heating control are absent. The reading of zν_B = 2.3 as "quantum-percolative collapse of the phase-coherent Cooper-pair network" (C-08, Unsupported) rests only on the closeness to 7/3; zν ≥ 2 follows in two dimensions from the dirty-boson bounds without percolation (C-008), the value 7/3 is tied to R_c → R_Q in C-001, and the same-class study reports a different exponent and classical percolation (C-003).
- **The exponent (C-07).** zν_B ≈ 2.3 is read from one collapse with no uncertainty or fit procedure (Partially Supported). Own refits of the reconstructed isotherms give a shallow minimum (best near 2.8 with B_c free; residual at 2.0 and 3.4 only 44% and 11% above), B_c and zν strongly correlated, and local slopes imply 1.8 to 2.9; the B_c used (0.345 T) is 8% below the isotherm crossing (0.375 T, C-01). An uncertainty of order ±0.5 is implied, and the window is 0.56 decade reaching T_BKT.
- **"Nearly quantized" resistance (D-02) and its mechanism (D-07).** The 6.8 kΩ is 1.05 R_Q at one filling, a local maximum of ρ(ν) (about 5.5 kΩ at ν = 3 and about 8 kΩ near ν = 3.7 in Fig. 1f), smaller (about 5.6 kΩ) in in-plane field, and the geometry factor is not given; quantization is not shown (D-02, Partially Supported; C-014 gives a critical, not an insulating, pair value). The logarithm is attributed to phase fluctuations through [67], which treats normal grains and gives a conductivity correction from electron tunnelling; it does not treat Cooper-pair phase fluctuations (D-07, Partially Supported, High).
- **The zero-bias peak (E-03).** That the peak is a phase-fluctuation anomaly of a localized-pair state is Partially Supported: the peak is real and soft; a pair precedent exists in granular films (C-011) and an electron one in C-002 and C-003; the paper's own model cannot tell them apart.
- **In-plane field and replications (E-06, E-07; C-09, C-10, E-04, F-03).** The claim of an identical transition and exponent in in-plane field (E-06) is evidenced only in Supplemental Note 7 and could not be evaluated; E-07 (same regime in both directions) is Unsupported and blocked by it, and the in-plane critical field of about 4.6 T is about twice the weak-coupling Pauli estimate (2.2 T), which the paper does not discuss. Replications across contacts and a second sample (C-09), the doping-driven exponent (C-10), the displacement-field dependence of the anomaly (E-04) and the fit of high-field spectra (F-03) are also in the Supplemental Material and could not be evaluated.
- **The microscopic picture (F-02, F-04).** That the field acts through weaker coherent coupling and weaker Andreev protection is a model assumption: no G_A, E_C or J is measured or fitted, the charging-energy formula is from a theory of islands on a normal film with a superconductor-metal transition (C-005), and the simulated peak is about twice the measured height. That the system is "an emergent moiré network of local paired puddles in a conducting background" has no spatial or spectroscopic probe behind it.
- **"Clean platform" (G-02).** No measure of disorder is given, and the interpretation (dirty-boson theory, puddles, percolation) presumes inhomogeneity.

## 4. Minor and cosmetic points

- The stated B_c = 0.345 T is 8% below the isotherm crossing at 0.375 T (C-01, Minor); at 0.345 T the isotherms differ by 0.21 kΩ; how B_c was defined is not stated.
- The text puts I_c at about 85 nA; the dV/dI peak is at about 58 nA (Figs. 3a, 3b, 3d) and has relaxed to 5 kΩ only at about 83 nA (E-01, Contradicted, Cosmetic). The peak position also moves little with field (53 to 58 nA), so "I_c suppressed" holds only for the zero-resistance range (E-02).
- The Fig. 2c axis label reads "T/K^2.3" where T^(1/2.3) is meant; the collapse scatter grows to 5% to 16% in the tails and no goodness-of-fit is given (C-06).
- The charging-energy formula is attributed to [71] but is in [72]; the unit of G_A is not stated (F-02).
- T* labels two different events (ν = 1.62 and ν = 2.5) (B-03); "T_Δ" and "T*" are the same minimum of the common plateau (D-08); the ln T form holds to about 3 K, not 6 K.
- "Half filling" at ν = 2.5 is not defined (A-06); "U/t ~ 1" has no source (A-07, Minor); "long-range" phase coherence is quasi-long-range in a BKT transition, and no α(T) is plotted (A-03).
- A thermally activated form is cited through [65], a flux-creep paper on a cuprate crystal (D-03); [47] is a placeholder URL for the Supplemental Material and the data availability statement names no repository.
- Figs. 3a and 4b are the same data (traces offset), with the reuse not stated; Fig. 4c is plotted against ε with no map to I_dc.
- The Hall trace is shown at one filling and temperature, and its antisymmetrisation is not stated (D-04, D-05).

## 5. Concerns raised at intake

None. This was a standard review, and no concerns were given.

## 6. References

Fourteen references were deep-read (`04_references/`); records for all 70 published or arXiv references were checked in Phase 1 and the matching of 24 outside sources is in Appendix B.

- **Support the paper's use, with limits.** [64] (C-003, full text) supports the statement that earlier moiré transitions were influenced by fermionic conduction (C-04) and is the closest comparison; it reads similar observables in the same material class as Anderson localization and uses a heating control the paper lacks. [63] (C-007, full text, partly skimmed) reports a field-driven transition near a correlated state. [34] and [62] (C-008, C-009) were read at abstract level only and are the right framework references for the dirty-boson transition, with the notes that [34] gives zν ≥ 2 without any percolation reading and [62] predicts a finite Hall value at the transition; [69] (C-010, abstract) concerns quantum Hall plateau transitions, a different system, so it supports only a numerical coincidence of exponents. [36] (C-011, abstract) is a pair Coulomb-blockade precedent for the zero-bias peak. [53] (C-012, abstract) is the V-I method, whose exponent plot is not shown here. [33] (C-014, abstract) gives a critical pair resistance, not a quantized insulating one.
- **Do not support the use made of them.** [67] (C-002, full text) gives a ln T conductivity correction for normal granular metals and cannot be applied to Cooper-pair phase fluctuations without a derivation (D-07); [71] (C-006, full text) does not contain the charging-energy formula attributed to it and its main result (Coulomb suppression of the Andreev channel) runs in the opposite direction to "field restores E_C*"; [72] (C-005, full text) is the source of the formula but describes a superconductor-metal, not a superconductor-insulator, transition; [68] (C-001, full text) is used for the exponent 7/3 but its weak-disorder branch (R_c near R_N) is the closer analogue of the 4 kΩ crossing, and its tests (R_c/R_N, H_c/H_c2, fixed-exponent comparison) are not applied; [40] (C-004, full text) shows that critical resistances scatter around R_Q and that the bosonic-fermionic dichotomy breaks down in real samples.
- **Not opened.** [1], [2], [30], [48] to [51], [55], [65], [66] (C-015 to C-024): records matched, content not read, statements resting on them are unverified (G-03, A-06, B-01, A-05, D-03, D-06; none carries a Critical or Contradicted verdict).

## 7. Methods

Nine topics were assessed (`05_methods.md`). Sound practice: the arithmetic of the resistance ratios, consistent resistance values across figures, raw isotherms shown beside the collapse, a qualitative model comparison with the qualification stated. Gaps: electron temperature and heating at large bias (Topic 1); the geometry factor and its uncertainty behind "close to R_Q" (Topic 2); the scaling fit without uncertainty or test against fixed exponents and without R_c/R_N, H_c/H_c2 (Topic 3); undefined T* criterion and no α(T) (Topic 4); no control separating a bosonic from a fermionic reading (Topic 5, the central gap); two text-figure mismatches (Topic 6); model parameters and fits not shown (Topic 7); Pauli limit and Supplemental Material (Topic 8); data and code availability (Topic 9). The close-out table for the 30 checklist items is at the end of `05_methods.md`.

## 8. What would settle the open questions

The smallest set that would resolve the Critical findings is (1) to (3):

1. A direct probe of pair amplitude above T_c and on the insulating side (tunnelling or Andreev spectroscopy for a gap, fluctuation conductivity with a field-dependent background, Nernst or kinetic inductance), with an off-resonance filling for comparison (B-03, D-09, G-01).
2. R_c/R_N and H_c/H_c2 across several fillings and displacement fields and in at least two devices, with the normal-state resistance measured independently, and the geometry factor and its uncertainty (C-03, C-05, D-02, D-09).
3. The electron temperature at 200 nA and bias-temperature scaling, with crossing points in |I_dc| or a thermometer (E-09, E-10, G-01).
4. The best-fit B_c and zν with confidence intervals, a test against 4/3 and 7/3, window dependence, and B_c defined once (C-01, C-07, C-08).
5. A test of the log-T insulator against fermionic forms: σ versus ρ, the slope compared with interaction-correction theory, low-field magnetoresistance, and the pair versus electron model fits of the zero-bias peak with extracted charging energy (D-03, D-06, D-07, E-03).
6. The Supplemental Material: in-plane isotherms and collapse with Pauli-limit discussion, second-device and contact-pair data, the doping-driven scaling and the displacement-field series (C-09, C-10, E-04, E-06, E-07, F-03).
7. α(T) from the V-I curves with the α = 3 crossing, a stated T* criterion, Hall resistance across fillings, a disorder measure (mean free path or a local probe), and a map or spectroscopic probe of puddles (A-03, B-03, D-05, F-04, G-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: superconductivity optimal near half filling, giving way to a density-wave-like resistance peak | established (as a description; "half" and "density-wave-like" are labels, not tests) |
| B-03: distinct pairing (~6 K) and condensation (~1 K) temperature scales | not established |
| C-03: universal critical resistivity R_c ≈ 0.62 R_Q | established in part |
| C-05: compelling evidence of a bosonic superconducting quantum phase transition in both field directions | established in part |
| C-07: finite-temperature scaling with zν_B ≈ 2.3 | established in part |
| D-02: nearly quantized R_Q resistivity of the bosonic insulator | established in part |
| D-09: observations consistently explained by a localized-pair Bose insulator | not established |
| E-06: identical transition, R_c and exponent in in-plane and out-of-plane field | not assessed (evidence only in the Supplemental Material, not supplied) |
| E-09: large bias drives both states into the same critical quantum fluctuation regime | not established |
| G-01: quantum phase fluctuations established as the organizing principle | not established |

No recommendation in a journal's terms was requested and none is given.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | zero resistance between ν = 2 and 3 at 60 mK | 1 | Supported | none | High |
| A-02 | Fermi-liquid metal at ν = 1.62, T² above T* | 1 | Supported | none | Medium |
| A-03 | T_c agrees with T_BKT = 1.05 K | 2 | Partially Supported | Minor | Medium |
| A-04 | overdoped side gives a superconductor-to-insulator transition | 1 | Supported | none | Medium |
| A-05 | ATTG bands and displacement-field-enhanced superconductivity | 1 | Supported | none | Medium |
| A-06 | superconductivity optimal near half filling, giving way to a density-wave-like resistance peak (headline) | 2 | Supported | none | Medium |
| A-07 | "U/t ~ 1" intermediate coupling | 1 | Unsupported | Minor | Medium |
| B-01 | a density wave state, shown as a resistance peak | 2 | Unsupported | Minor | Medium |
| B-02 | metallic above T* ~ 6 K, then a plateau, then superconductivity below 1.2 K | 1 | Supported | none | Medium |
| B-03 | distinct pairing (~6 K) and condensation (~1 K) scales (headline) | 3 | Unsupported | Critical | Medium |
| B-04 | the T*/T_c separation "establishes" a phase-fluctuation premise | 3 | Unsupported | Major | Medium |
| B-05 | pairing sets in at ~6 K in a quantum critical fluctuation regime | 3 | Unsupported | Major | Medium |
| C-01 | isotherms cross at one point, Bc = 0.345 T, Rc = 3980 Ω | 2 | Partially Supported | Minor | High |
| C-02 | Rc/RQ | 1 | Supported | none | Medium |
| C-03 | universal critical resistivity Rc ≈ 0.62 RQ (headline) | 3 | Partially Supported | Major | Medium |
| C-04 | earlier moiré SITs were obscured or fermionic | 1 | Supported | none | Medium |
| C-05 | compelling evidence of a bosonic SQPT, driven by both field directions (headline) | 3 | Partially Supported | Major | Medium |
| C-06 | all data collapse onto two branches | 2 | Partially Supported | Minor | Medium |
| C-07 | finite-temperature scaling of zνB ≈ 2.3 (headline) | 2 | Partially Supported | Major | Medium |
| C-08 | zνB = 2.3 reflects a quantum-percolative collapse | 3 | Unsupported | Major | Medium |
| C-09 | replication across contacts and a 1.26° sample (SM Note 3) | 2 | Cannot Evaluate | Major | Low |
| C-10 | doping-driven SIT with zνB = 1.5 and Rc ≈ 0.62 RQ | 2 | Cannot Evaluate | Minor | Low |
| D-01 | zero-bias resistance saturates near 6.8 kΩ, close to RQ | 2 | Supported | none | Medium |
| D-02 | a "nearly quantized" resistivity of RQ (headline) | 3 | Partially Supported | Major | Medium |
| D-03 | ρxx ∝ -ln T, unlike thermally activated behaviour | 1 | Supported | none | High |
| D-04 | Hall resistance is around zero through the transition | 1 | Supported | none | Medium |
| D-05 | zero Hall "further supports the scenario of localized bosons" | 2 | Partially Supported | Minor | Medium |
| D-06 | ln T persisting at 1 T rules out weak localization | 2 | Supported | none | Medium |
| D-07 | phase fluctuations logarithmically renormalize the inter-puddle tunnelling conductance [67] | 2 | Partially Supported | Major | High |
| D-08 | ln T persists to 6 K, matching T* | 2 | Partially Supported | Minor | Medium |
| D-09 | the observations are "consistently explained by a localized-pair Bose-insulating transport regime" (headline) | 3 | Unsupported | Critical | Medium |
| E-01 | critical current Ic ~ 85 nA at B = 0 | 1 | Contradicted | Cosmetic | High |
| E-02 | peak amplitude and Ic suppressed toward Bc, dV/dI at I > Ic unchanged | 1 | Partially Supported | Minor | Medium |
| E-03 | zero-bias peak as a phase-fluctuation zero-bias anomaly in a localized-pair state | 2 | Partially Supported | Major | Medium |
| E-04 | anomaly strongest near the D of highest T_c and Ic (SM Note 5) | 2 | Cannot Evaluate | Minor | Low |
| E-05 | insulating-state nonlinearity at B∥ > 4.6 T resembles that at B⊥ | 1 | Supported | none | Medium |
| E-06 | identical QPT for in-plane and out-of-plane fields: the same Rc and zνB = 2.3 (SM Note 7) (headline) | 3 | Cannot Evaluate | Major | Low |
| E-07 | identical scaling and nonlinear evolution, so both field directions flow to the same regime | 3 | Unsupported | Major | Medium |
| E-08 | dV/dI saturates at 0.62 RQ at large DC current, up to ~6 K | 2 | Supported | none | Medium |
| E-09 | both states driven into the same critical quantum fluctuation regime by a large bias (headline) | 3 | Unsupported | Critical | Medium |
| E-10 | convergence at large bias means the same paired degrees of freedom | 2 | Unsupported | Major | Medium |
| F-01 | simulation in qualitative agreement with experiment | 2 | Supported | none | Medium |
| F-02 | field acts through two cooperative effects (weaker J_coh and weaker Andreev protection G_A) | 3 | Unsupported | Major | Medium |
| F-03 | high-field spectra are well fitted by the insulating channel alone | 2 | Cannot Evaluate | Minor | Low |
| F-04 | an emergent moiré network of local paired puddles in a conducting background | 3 | Unsupported | Major | Medium |
| G-01 | quantum phase fluctuations established as the organizing principle (headline) | 3 | Unsupported | Critical | Medium |
| G-02 | moiré flatband as a clean platform | 2 | Unsupported | Major | Medium |
| G-03 | quantum fluctuations in superconductors | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Steiner, Breznay, Kapitulnik, The approach to a superconductor-to-Bose-insulator transition in disordered films, Phys. Rev. B 77, 212501 (2008) (doi:10.1103/physrevb.77.212501) | full_text | confirmed |
| C-002 | Efetov, Tschersich, Coulomb effects in granular materials at not very low temperatures, Phys. Rev. B 67, 174205 (2003) (doi:10.1103/physrevb.67.174205) | full_text | confirmed |
| C-003 | Mahapatra, Pan, Watanabe, Taniguchi, Pixley, Andrei, Quantum criticality and tunable Griffiths phase in superconducting twisted trilayer graphene, arXiv:2507.10687 (2025) (arXiv:2507.10687) | full_text | confirmed |
| C-004 | Sacépé, Feigel'man, Klapwijk, Quantum breakdown of superconductivity in low-dimensional materials, Nat. Phys. 16, 734 (2020) (doi:10.1038/s41567-020-0905-x) | full_text | confirmed |
| C-005 | Feigel'man, Larkin, Quantum superconductor-metal transition in a 2D proximity-coupled array, Chem. Phys. 235, 107 (1998) (doi:10.1016/s0301-0104(98)00075-5) | full_text | confirmed |
| C-006 | Feigel'man, Larkin, Skvortsov, Keldysh action for disordered superconductors, Phys. Rev. B 61, 12361 (2000) (doi:10.1103/physrevb.61.12361) | full_text | confirmed |
| C-007 | Cao et al., Nematicity and competing orders in superconducting magic-angle graphene, Science 372, 264 (2021) (doi:10.1126/science.abc2836) | full_text | confirmed |
| C-008 | Fisher, Weichman, Grinstein, Fisher, Boson localization and the superfluid-insulator transition, Phys. Rev. B 40, 546 (1989) (doi:10.1103/physrevb.40.546) | abstract | confirmed |
| C-009 | Fisher, Quantum phase transitions in disordered two-dimensional superconductors, Phys. Rev. Lett. 65, 923 (1990) (doi:10.1103/physrevlett.65.923) | abstract | confirmed |
| C-010 | Lee, Wang, Kivelson, Quantum percolation and plateau transitions in the quantum Hall effect, Phys. Rev. Lett. 70, 4130 (1993) (doi:10.1103/physrevlett.70.4130) | abstract | confirmed |
| C-011 | Kim, Lee, Magnetic-field-driven superconductor-insulator transition in granular In/InOx films, Phys. Rev. B 54, 13152 (1996) (doi:10.1103/physrevb.54.13152) | abstract | confirmed |
| C-012 | Hebard, Fiory, Critical-exponent measurements of a two-dimensional superconductor, Phys. Rev. Lett. 50, 1603 (1983) (doi:10.1103/physrevlett.50.1603) | abstract | confirmed |
| C-013 | Isobe, Yuan, Fu, Unconventional superconductivity and density waves in twisted bilayer graphene, Phys. Rev. X 8, 041041 (2018) (doi:10.1103/physrevx.8.041041) | abstract | confirmed |
| C-014 | Bollinger et al., Superconductor-insulator transition in La2-xSrxCuO4 at the pair quantum resistance, Nature 472, 458 (2011) (doi:10.1038/nature09998) | abstract | confirmed |
| C-015 | Doniach, Quantum fluctuations in two-dimensional superconductors, Phys. Rev. B 24, 5063 (1981) (doi:10.1103/physrevb.24.5063) | metadata | unverified |
| C-016 | Emery, Kivelson, Importance of phase fluctuations in superconductors with small superfluid density, Nature 374, 434 (1995) (doi:10.1038/374434a0) | metadata | unverified |
| C-017 | Arora et al., Superconductivity in metallic twisted bilayer graphene stabilized by WSe2, Nature 583, 379 (2020) (doi:10.1038/s41586-020-2473-8) | metadata | unverified |
| C-018 | Jiang et al., Charge order and broken rotational symmetry in magic-angle twisted bilayer graphene, Nature 573, 91 (2019) (doi:10.1038/s41586-019-1460-4) | metadata | unverified |
| C-019 | Khalaf et al., Magic angle hierarchy in twisted graphene multilayers, Phys. Rev. B 100, 085109 (2019) (doi:10.1103/physrevb.100.085109) | metadata | unverified |
| C-020 | Carr et al., Ultraheavy and ultrarelativistic Dirac quasiparticles in sandwiched graphenes, Nano Lett. 20, 3030 (2020) (doi:10.1021/acs.nanolett.9b04979) | metadata | unverified |
| C-021 | Xie et al., Twisted symmetric trilayer graphene. II. Projected Hartree-Fock study, Phys. Rev. B 104, 115167 (2021) (doi:10.1103/physrevb.104.115167) | metadata | unverified |
| C-022 | Christos et al., Correlated insulators, semimetals, and superconductivity in twisted trilayer graphene, Phys. Rev. X 12, 021018 (2022) (doi:10.1103/physrevx.12.021018) | metadata | unverified |
| C-023 | Palstra et al., Thermally activated dissipation in Bi2.2Sr2Ca0.8Cu2O8+δ, Phys. Rev. Lett. 61, 1662 (1988) (doi:10.1103/physrevlett.61.1662) | metadata | unverified |
| C-024 | Lee, Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287 (1985) (doi:10.1103/revmodphys.57.287) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material (Notes 1 to 7, including the in-plane scaling, the replications, the doping-driven scaling and the model fits) was not supplied; the five claims that rest on it are Cannot Evaluate (C-09, C-10, E-04, E-06, F-03).
- Ten outside sources (C-015 to C-024: [1], [2], [30], [48] to [51], [55], [65], [66]) were not opened; their records matched in Phase 1, but no statement about their content was checked. Citation verification is therefore partial.
- Seven sources were read at abstract level only (C-008 to C-014: [34], [62], [69], [36], [53], [54], [33]), and [63] (C-007) was read at the abstract, the Fig. 2 passage and its caption, with the remainder skimmed. The other full-text sources were not read in every section.
- The figure readings (isotherm crossing, scaling collapse, dV/dI peak positions, large-bias values, Hall bound) were digitised by the reviewer from the vector drawing of the PDF; they are approximate (about ±0.005 T, ±0.02 kΩ, ±2 nA) and are the reviewer's own checks, not the authors' data. The scaling refits use the reconstructed isotherms.
- The review was done by one agent in one context, without a sub-agent or a fresh-context verification; the defence pass was done by the same agent (see `07_verification.md`).
- No data or code were available; the paper's data statement names no repository.
- The run was interrupted once by a usage limit and resumed from the saved work files; no analysis was redone.
