# Review of "Competing Chern states revealed by quasiparticle charging in moiré rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2607.08710, v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper asks whether the extended quantum anomalous Hall (QAH) background that replaces fractional Chern insulator (FCI) features on cooling in moiré rhombohedral graphene comes from unequilibrated edges or from a change of the bulk state. A gate-defined antidot shows Coulomb oscillations and Laughlin pumping at ν ≈ 1 and ν = 2/3 with nearly equal gate periods (9.5 and 9.7 mV). That central measurement holds: at 12 mK the excitations charging the antidot near 2/3 carry charge about e, not 2e/3 or e/3, and the field dispersion gives a slope C ≈ 1. What is established is narrower than some of the conclusions. The 2/3 charge result comes from one device, and in another device the paper's Hall data at 2/3 stay near 1.25 h/e² at the lowest temperature. In the main device they still read 1.18-1.24 h/e² at 51-104 mK, so a C = 1 insulator "below ≈100mK" is not shown. A thermodynamic transition and a crystalline ground state are not shown either: the evidence is a smooth, shallow resistance minimum and no probe of charge order.

**In plain language.** The authors put a tiny controllable island into a two-dimensional electron system and counted the charge that enters it. At very low temperature it enters in whole electrons even where fractions were expected at higher temperature, which is good evidence that the material's state has changed near the island. The data do not yet show what the new state is, or that the change is a true phase transition.

## 2. What the paper establishes

- A working gate-defined antidot in moiré rhombohedral graphene, with regular Coulomb oscillations, Coulomb diamonds, positive-slope pumping stripes and a consistent area (B-03 to B-07, B-10). Pumping is also seen in two further devices near ν = 1.
- The gate period near ν = 2/3 matches that at ν = 1 (C-02, C-03, C-04) and hence e* ≈ e if the gate capacitance is unchanged (C-06). Known fractional antidots give 2e/3 at ν = 2/3 [C-001, C-002], which would correspond to about 6.3 mV here.
- The antidot reports the charge of the fluid around it (B-02).
- A quantized QAH state at ν = 1 (A-03), partially developed FCI features at 0.2-0.4 K (D-06, D-07), and on cooling a plateau near h/e² from about 0.5 to 1 (A-05, E-04), in agreement with earlier work [C-003].
- A grounded-contact geometry giving a quasi-bulk resistance (D-01), with a large resistance around 2/3 below about 100 mK and a minimum in temperature near 150 mK (D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: How far the C = 1 result near 2/3 reaches (C-07, C-09)

Device 1 gives three consistent signs of C = 1 at 12 mK: charge e at the antidot, Rxy ≈ 1.03 h/e², and a dispersion slope C ≈ 1 (ED Figs. 5b, 6b). The limits: at 2/3 the Hall bar also shows Rxx ≈ 0.125 h/e² (a local maximum), R_D of 1.12-1.19 h/e² and a local minimum of R_bulk, which the paper reads as residual competition (p. 6). Only device 1 has antidot data at 2/3. In device 3 the Hall resistance at 2/3 does not reach h/e²:

![Rxx and Rxy against filling in device 3](figures/ed_fig9cd.png)

*Device 3: Rxy at 2/3 is about 1.25 h/e² on the 12 mK curve, while it is quantized from about 0.7 to 1. From ED Fig. 9c,d of Li et al., arXiv:2607.08710v2; cropped, legend in panel c. (The figure caption gives 7 mK as the default temperature; the legend says 12 mK.)*

So "C = 1" and "edge equilibration excluded" are supported for device 1 near base temperature, not for this state in general. Resolution: charge measurement at 2/3 in a second device.

#### I-2: The stated temperature range of the C = 1 state (C-08)

![Rxx and Rxy against filling at several temperatures](figures/fig1ij.png)

*Device 1: at 2/3, Rxy (right) stays well above h/e² at 51 and 104 mK and comes close only at 12 mK. From Fig. 1i,j of Li et al., arXiv:2607.08710v2; cropped, legend in panel i applies to both.*

Read from Fig. 1j (±0.03 h/e²): 1.30 at 200-400 mK, 1.24 at 104 mK, 1.18 at 51 mK, 1.03 at 12 mK. The text states a C = 1 insulator below about 100 mK. The best support is the antidot: its charge-e Fourier line persists, weakened, up to 100 mK (Fig. 3e), and Hall-bar data are edge-sensitive. That shows charge-e charging near the antidot, not an integer insulator: a broad crossover, a mixed state or a difference between regions would all fit. Resolution: both measured on one dense temperature grid with a stated criterion.

#### I-3: Thermodynamic transition (D-05)

The claim rests on a shallow minimum of a two-terminal resistance (about 17 → 14.5 → 30 h/e²) and smooth Rxx and Rxy. No hysteresis, discontinuity, scaling or thermodynamic quantity is shown; electron temperature and excitation are not reported; Rxy, the antidot and R_bulk give different temperature scales and were taken at two displacement fields. The dispersion slope changes from 2/3 at 400 mK to 1 at 12 mK (ED Figs. 5, 6), which shows two regimes but not how one becomes the other. A crossover or percolation in a mixed state would look the same. An edge-entropy mechanism has been proposed as an alternative to a bulk transition [C-005], and phase coexistence has been reported at field-driven transitions in related devices [C-024]. What stands is a temperature-driven change of regime. Resolution: compressibility or entropy measurement, or a sharp or hysteretic anomaly.

#### I-4: Crystal ground state (D-09)

No measurement probes translation symmetry breaking. The C = 1 response spans incommensurate fillings, and R_bulk at exactly 2/3 is lower than at its flanks. Localized or crystallized holes doped into the ν = 1 insulator would give the same integer Hall response [C-005] and, on general grounds, the same charge e. The body calls the crystal a candidate; the abstract and introduction name it as the state the transition leads to. Resolution: imaging of charge order, or a depinning signature that separates a crystal from localized holes.

## 4. Minor and cosmetic points

- B-01: constriction filling is mapped only near ν = 1 at another D; the small V_CG leakage (about 0.005 in ν per volt, ED Fig. 3) and the 0.63-0.69 sweep (Fig. 3c) make a large offset near 2/3 unlikely. A direct map would close it.
- D-08: the Coulomb-driven localization mechanism is a suggestion that no measurement isolates.
- C-01: R_D background at 2/3 is 1.12-1.19 h/e², not "nearly quantized".
- C-05: no ν = 1 temperature series to separate thermal smearing from a change of state.
- B-09: p-i-n periods of 22 and 21 mV against 9.5 mV mean the n-n capacitance is about 2.3 times the other two, not similar to them.
- B-08: the electrostatic simulation treats the mRG as a uniform metal.
- A-01: no yield data for the NO2 method.
- A-02: n_M = 0.73e12 cm⁻² implies a_M = 12.6 nm, not 12.7 (cosmetic).
- A-04: field dispersion is shown for 2/3 only.
- A-06, A-07: causes of imperfect quantization and of device dependence are untested.
- D-02: Rxx does not vanish at 2/3 itself.
- D-03: the dip is visible from about 100 mK, not demonstrably at 200 mK.
- D-10, D-11: no gap is measured.
- E-03: "not required" rests on theory; Ref. 11 was not opened.
- E-05: no fractional charge has yet been resolved in this platform.
- Fig. 4d labels 10 mK where the text says 12 mK; ED Fig. 9 says 7 mK with a 12 mK legend. No data or code availability statement.

## 6. References

All 64 reference records were checked; one first-author form differs and one background reference carries a correction. The sources read support their use, except that Ref. 22 supports only a theoretical, model-specific version, Ref. 11 could not be accessed, and the abstract of Ref. 36 does not describe the lithography it is cited for. Refs. 37 and 39 are cited for method but their 2e/3 values at ν = 2/3, which sharpen the paper's own argument, are not compared with the data. Refs. 51 and 52 are general conductance theory and were read as abstracts only.

## 7. Methods

Antidot period comparison: sound design; no replication at 2/3, and no direct constriction-filling map there (minor). Quasi-bulk resistance: sound geometry; no linearity check. Temperature: lattice values only. Calibration: sound; simulation simplified. Processing: raw traces shown; no processing parameters, uncertainties or data statement.

## 8. What would settle the open questions

1. Antidot charge at 2/3 in a second device, ideally also a fractional period from the same antidot when the bulk is an FCI (smallest step for the headline charge result).
2. Rxy, R_bulk and antidot amplitude on one temperature grid at one D, with electron thermometry and I-V linearity.
3. The ν = 1 temperature series of the oscillations.
4. A constriction-filling map at D = -0.93 V/nm around 2/3.
5. A thermodynamic probe and a charge-order probe.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: antidot charging is bulk-sensitive | established |
| D-01: two-terminal proxy for bulk resistance | established |
| C-06: charge e at ν = 1 and 2/3 | established (for the antidot region, at base temperature) |
| C-07: 2/3 is a C = 1 insulator | established in part (device 1, near base temperature) |
| C-09: edge equilibration excluded | established in part |
| D-05: thermodynamic transition near 150 mK | established in part (change of regime only) |
| D-09: generalized anomalous Hall crystal | established in part (C = 1 state only; crystal untested) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | NO2 adsorption and fabrication yield | 2 | Unsupported | Minor | High |
| A-02 | Moiré period and density | 1 | Partially Supported | Cosmetic | High |
| A-03 | Integer QAH near ν = 1 | 1 | Supported |  | High |
| A-04 | FCI features at 400 mK and their field dispersion | 2 | Partially Supported | Minor | High |
| A-05 | Extended QAH plateau at 12 mK | 2 | Supported |  | High |
| A-06 | Cause of imperfect fractional quantization | 2 | Unsupported | Minor | Medium |
| A-07 | Device dependence of quantization | 1 | Partially Supported | Minor | High |
| B-01 | Constriction filling equals bulk filling | 2 | Partially Supported | Minor | High |
| B-02 | Antidot charging is a bulk-sensitive probe | 1 | Supported |  | Medium |
| B-03 | Coulomb oscillations near ν = 1 | 1 | Supported |  | High |
| B-04 | Level spacing from Coulomb diamonds | 1 | Supported |  | Medium |
| B-05 | Antidot, not parasitic dots | 2 | Supported |  | Medium |
| B-06 | Laughlin pumping near ν = 1 | 2 | Supported |  | High |
| B-07 | Antidot size and depletion length | 2 | Supported |  | Medium |
| B-08 | e* = e at ν = 1 and the electrostatics | 2 | Partially Supported | Minor | Medium |
| B-09 | Gate capacitances in the p-i-n and n-n regimes | 2 | Partially Supported | Minor | High |
| B-10 | Edge and centre dots in the p-i-n regime | 2 | Supported |  | Medium |
| C-01 | Coulomb oscillations near ν = 2/3 | 2 | Partially Supported | Minor | High |
| C-02 | Gate period at 2/3 equals that at 1 | 2 | Supported |  | High |
| C-03 | Fourier amplitude peaks near 2/3 | 1 | Supported |  | Medium |
| C-04 | Field period at 2/3 | 2 | Supported |  | Medium |
| C-05 | Why the oscillations vanish above 100 mK | 2 | Unsupported | Minor | Medium |
| C-06 | Quasiparticle charge e at both fillings | 3 | Supported |  | Medium |
| C-07 | The 2/3 state is a C = 1 insulator | 3 | Partially Supported | Major | Medium |
| C-08 | The C = 1 state exists up to about 100 mK | 2 | Partially Supported | Major | Medium |
| C-09 | Edge non-equilibration is excluded | 3 | Partially Supported | Major | Medium |
| D-01 | Two-terminal geometry as a bulk-resistance proxy | 1 | Supported |  | Medium |
| D-02 | Large bulk resistance near 1 and 2/3 | 1 | Partially Supported | Minor | High |
| D-03 | Peak evolves into a dip | 2 | Partially Supported | Minor | Medium |
| D-04 | Resistance minimum near 150 mK | 2 | Supported |  | High |
| D-05 | Thermodynamic phase transition at 150 mK | 3 | Partially Supported | Major | Medium |
| D-06 | The high-temperature state is an FCI | 2 | Supported |  | Medium |
| D-07 | Středa slopes at 400 and 12 mK | 2 | Supported |  | Medium |
| D-08 | Commensurability and Coulomb-driven localization | 3 | Unsupported | Minor | Medium |
| D-09 | Generalized anomalous Hall crystal | 3 | Partially Supported | Major | Medium |
| D-10 | Gap closure at a continuous transition | 3 | Unsupported | Minor | Medium |
| D-11 | Residual competition and a smaller gap at 2/3 | 2 | Partially Supported | Minor | Medium |
| E-01 | Prior observation of the extended QAH background | 1 | Supported |  | High |
| E-02 | Edge non-equilibration as a prior explanation | 1 | Supported |  | Medium |
| E-03 | What FCIs do not require | 2 | Partially Supported | Minor | Medium |
| E-04 | Consistency with the reported extended QAH | 1 | Supported |  | High |
| E-05 | Mesoscopic probes and fractional excitations | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kou, A., Marcus, C., Pfeiffer, L. & West, K. Coulomb oscillations in antidots in the integer and fractional quantum Hall regimes. Physical review letters 108, 256803 (2012). | full_text | confirmed |
| C-002 | Di Luca, M. et al. Quantum Hall Antidot as a Fractional Coulombmeter. arXiv preprint arXiv:2509.04209 (2025). | full_text | confirmed |
| C-003 | Lu, Z. et al. Extended quantum anomalous Hall states in graphene/hBN moiré superlattices. Nature 637, 1090-1095 (2025). | full_text | confirmed |
| C-004 | Patri, A. S., Dong, Z. & Senthil, T. Extended quantum anomalous Hall effect in moiré structures: Phase transitions and transport. Physical Review B 110, 245115 (2024). | abstract | confirmed |
| C-005 | Wei, Z., Wu, A.-K., Gonçalves, M. & Lin, S.-Z. Edge-driven transition between extended quantum anomalous Hall crystal and fractional Chern insulator in rhombohedral graphene multilayers. Physical Review B 111, 035116 (2025). | abstract | confirmed |
| C-006 | Grivnin, A. et al. Nonequilibrated counterpropagating edge modes in the fractional quantum Hall regime. Physical review letters 113, 266803 (2014). | abstract | confirmed |
| C-007 | Kane, C. L., Fisher, M. P. & Polchinski, J. Randomness at the edge: Theory of quantum Hall transport at filling ν= 2/3. Physical review letters 72, 4129 (1994). | abstract | confirmed |
| C-008 | Kane, C. & Fisher, M. P. Contacts and edge-state equilibration in the fractional quantum Hall effect. Physical Review B 52, 17393 (1995). | abstract | confirmed |
| C-009 | Goldman, V. & Su, B. Resonant tunneling in the quantum Hall regime: measurement of fractional charge. Science 267, 1010-1012 (1995). | abstract | confirmed |
| C-010 | Ghosh, B. et al. Anyonic braiding in a chiral Mach–Zehnder interferometer. Nature Physics 21, 1392-1397 (2025). | full_text | confirmed |
| C-011 | Levy Schreier, S., Stern, A., Rosenow, B. & Halperin, B. I. Thermodynamic properties of a quantum Hall anti-dot interferometer. Physica E: Low-dimensional Systems and Nanostructures 76, 82-87 (2016). | full_text | corrected |
| C-012 | Halperin, B. I., Stern, A., Neder, I. & Rosenow, B. Theory of the Fabry-Pérot quantum Hall interferometer. Physical Review B—Condensed Matter and Materials Physics 83, 155440 (2011). | abstract | confirmed |
| C-013 | Ihnatsenka, S., Zozoulenko, I. & Kirczenow, G. Electron-electron interactions in antidot-based Aharonov-Bohm interferometers. Physical Review B—Condensed Matter and Materials Physics 80, 115303 (2009). | abstract | confirmed |
| C-014 | Li, H. et al. Global control of stacking-order phase transition by doping and electric field in fewlayer graphene. Nano Letters 20, 3106-3112 (2020). | abstract | confirmed |
| C-015 | Li, H. et al. Electrode-free anodic oxidation nanolithography of low-dimensional materials. Nano letters 18, 8011-8015 (2018). | abstract | confirmed |
| C-016 | Fei, Z. et al. Edge conduction in monolayer WTe2. Nature Physics 13, 677-682 (2017). | full_text | confirmed |
| C-017 | Büttiker, M. Four-terminal phase-coherent conductance. Physical review letters 57, 1761 (1986). | abstract | confirmed |
| C-018 | Landauer, R. Spatial variation of currents and fields due to localized scatterers in metallic conduction. IBM Journal of research and development 1, 223-231 (1957). | abstract | confirmed |
| C-019 | Lin, Z., Lu, H., Yang, W., Zhai, D. & Yao, W. Fractional Chern insulator states in an isolated flat band of zero Chern number. Newton 2 (2026). | abstract | confirmed |
| C-020 | Bernevig, B. et al. Fractional quantization in insulators from Hall to Chern. Nature Physics, 1-12 (2025). | metadata | unverified |
| C-021 | Mills, S. M., Averin, D. V. & Du, X. Localizing fractional quasiparticles on graphene quantum Hall antidots. Physical Review Letters 125, 227701 (2020). | abstract | confirmed |
| C-022 | Xu, F. et al. Signatures of unconventional superconductivity near reentrant and fractional quantum anomalous Hall insulators. arXiv preprint arXiv:2504.06972 (2025). | abstract | confirmed |
| C-023 | Samuelson, N. L. et al. Slow quasiparticle dynamics and anyonic statistics in a fractional quantum Hall Fabry-Pérot interferometer. Physical Review X 16, 011062 (2026). | abstract | unverified |
| C-024 | Z. Hadjri et al., Quantum Phase Transitions and Fractional Quantized Anomalous Hall Insulators in Rhombohedral Graphene, arXiv (2026) | full_text | confirmed |
| C-025 | Zhou, H. et al. Half-and quarter-metals in rhombohedral trilayer graphene. Nature 598, 429-433 (2021). | metadata | unverified |
| C-026 | Lu, Z. et al. Fractional quantum anomalous Hall effect in multilayer graphene. Nature 626, 759-764 (2024). | full_text | confirmed |
| C-027 | Su, R. et al. Generalized anomalous Hall crystals in twisted bilayer-trilayer graphene. arXiv:2406.17766 (2024) | metadata | unverified |

## Appendix C: Limits of this review

- References were read as arXiv versions or abstracts; published versions were not opened. Ref. 11 was not reached.
- Values read from plots carry the stated reading uncertainties; no raw data are available.
- The arXiv abstract page was the only place checked for notices; no published version was looked for beyond the record.
- No person has checked this review.
