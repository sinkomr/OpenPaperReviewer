# Review of "Transition Metal Dichalcogenide 1T'-MoTe₂ Nanoscale Films as Spin Pumping Platforms"

| | |
|---|---|
| Paper | arXiv:2512.01743v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports room-temperature FMR and spin-pumping voltages for CVD-grown 1T'-MoTe2 under Co-based stacks, and concludes that the films have a spin-mixing conductance up to about 1.6·10²⁰ m⁻² and a spin Hall angle of 1.7% (1.6% in the text). The measurements show that the stacks with MoTe2 are much more damped than the references and give a larger symmetric voltage. Neither headline number is established. The conductance is about 6 to 13 times the calculated value for a gold interface that the spin current has to cross, so most of the extra damping is probably not spin pumping, and no measurement separates it. The spin Hall angle inherits that quantity, leaves the reference signal in, and recomputes to 1.5% from the paper's own inputs (1.0% after subtracting the reference).

**In plain language.** The authors placed a thin layered crystal next to a magnet and saw that the magnet's motion dies out faster and produces a larger voltage. Those observations are real in the data shown. The step from them to how strongly the crystal absorbs and converts spin is not secured, and some numbers in the tables and text disagree with each other.

## 2. What the paper establishes

- A layered, continuous MoTe2 film with Raman peaks expected of the 1T' phase, for the films imaged (A-05, A-08).
- All stacks have effective magnetization well below bulk Co (B-01).
- Damping is several times larger in MoTe2-containing stacks than in the references, measured over a broad frequency range with data shown for each point (C-01).
- A resonant, mostly symmetric charge signal about 2.5–3 times the reference appears with MoTe2 (E-02, in part). Both field directions and a reference device were measured.
- The WTe2 spin diffusion length quoted matches the cited abstract (D-05), and the Td transition is correctly cited (F-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The mixing conductance is not shown to be one (C-02, C-03, C-07, F-02)

Eq. 3 assigns all of the extra damping to spin pumping. With the Au spacer the spin current crosses a Au interface whose calculated mixing conductance is near its Sharvin value, about 1.2·10¹⁹ m⁻² bare and about 2.4·10¹⁹ after the Sharvin correction for a diffusive stack [C-001, C-002]; the paper reports 1.55·10²⁰ m⁻² (Table 1). The calculation is for ideal interfaces with Fe and Cu/Co, so an exact bound for this rough Co/Au interface is not claimed, but roughness would have to add a factor of six or more. Two-magnon scattering, Co morphology on a different surface from the reference, and intermixing are not tested. An earlier Au-spacer study cited by the paper found 2.1·10¹⁹ m⁻² after identifying two-magnon damping without the spacer [C-003]. The conclusions that the spacer raises transparency and that MoTe2 outperforms heavy metals as a sink rest on the same number. What would resolve it: a Co-thickness series with and without MoTe2 on identical substrates, with out-of-plane FMR.

#### I-2: The spin Hall angle is not established, nor the comparisons built on it (E-04, E-05, E-06, E-03, D-01, F-01, F-03)

θ from Eq. 6 uses J_S ∝ g/α² and λ from a three-thickness fit (I-1, I-4). With the stated inputs it is 1.5%, not 1.6% (text) or 1.7% (abstract). The reference without MoTe2 gives a third of the signal (0.014 of 0.042 mA/m·Oe); subtracting it gives 1.0%. Bulk spin Hall conversion is assumed from a damping plateau, which does not identify a conversion mechanism, and the voltage was measured at one thickness. "Competitive" and "comparable" therefore have no established number behind them. What would resolve it: corrected g and λ, control subtraction, and voltage against angle, power and thickness.

### 3.2 Major

#### I-3: Voltage not separated from other sources (E-01, E-02)

A symmetric line does not exclude symmetric anisotropic-magnetoresistance rectification or field-odd thermal voltages. The reference signal differs by a factor of two between field directions (Fig. 4). The reference is on a different surface.

#### I-4: The thickness fit (D-02)

The thickness fit gives λ ≈ 6 nm (about 3–15 nm) in this refit, against 8.5 nm quoted without uncertainty, and λ about doubles if the usual e^(−2t/λ) backflow form is used [C-001]. The damping uncertainties that feed it are too small (B-04, section 4).

#### I-5: Films in the devices not characterized (A-06)

No thickness, Raman or roughness data are shown for the 6, 10 and 22 nm device films, although "comparable quality" is stated.

#### I-6: The paper disagrees with itself on the comparison with earlier MoTe2 work (F-04)

The introduction says g is almost ten times that of Refs. 14 and 15; Sec. 3 says twice Ref. 15; Sec. 4 says comparable.

## 4. Minor and cosmetic points

- Linear fits to the plotted linewidths give α = (110 ± 12)·10⁻³ for the 10 nm film against 99.8 ± 1 in Table 1, whose own ΔH0 = 115 ± 106 Oe implies a similar spread; the enhancement over the references survives the larger uncertainty (B-04).
- A topological origin or preservation is suggested in hedged words with no probe of the Td phase or surface states; the conclusions do not rely on it. The cited routes to Td are doping in flakes [C-004] and strain on InAs [C-013] (E-07, E-08).
- Fig. 2A assigns the Meff of the two references opposite to Table 1 (about 978 and 548 emu/cc read from the figure; B-02).
- Table 2 gives α = 99.8 for the 22 nm film; Fig. 3B and 3C give about 91 (B-06).
- Raman labels E1g and A1g do not exist in monoclinic 1T', Au is not Raman active there, and the listed 178 cm⁻¹ peak is not in Fig. 1C while a peak near 190 cm⁻¹ is unlisted (A-03).
- Methods describes powder-precursor growth; the protocol cited for it is Mo-film tellurization by its abstract (A-07).
- The 66% enhancement in α is 74% (or 97% in Δα) from Table 1 (C-04).
- The 1–20 nm range attributed to Ref. 31 was an assumption of that fit (D-04).
- One TEM area shown; RMS below 2 nm is not "notably low" for 7 nm; whole-wafer phase purity rests on nine spots (A-01, A-02, A-04).
- Linear ΔH(f) does not identify spin pumping; the large ΔH0 reflects scatter (B-03, B-05).
- Agreement of the two g values is not independent (D-03); the explanations for differences from Ref. 15 are untested (D-06, D-07, F-06).
- Interface thermochemistry is not shown (C-05, C-06); the heavy-metal comparison holds only for the lowest reported values (F-05).
- Also: Fig. 2 caption says "right y-axis" for both axes; the formula for J_c^SP on p. 8 writes V_Asym(−H) where V_Sym(−H) is meant; Eq. S1 is numbered 6; Eq. 4 omits α_ref.

## 6. References

Supported as used: Ref. 3 (transition), Ref. 14 (λ for WTe2). Supported in part: Refs. 6, 7 (interlayers, in Sb2Te3), 11, 36 (Td by other routes), 19 (g values bracket 2.25), 22, 26, 34, 35, 37. Not supported: Ref. 31, for a λ estimate (preprint read). Could not be judged: Refs. 5, 15, 18, 28, and the data books 24, 25; Refs. 27, 29 were not read.

## 7. Methods

Sound: broadband FMR with Au-capped references; TEM and EDX cross-sections; both field polarities and a reference device in SP-FMR. Gaps: no separation of extrinsic damping; substrate-mismatched references; linewidth definition not stated; no control subtraction, angle or power dependence for the voltage; uncertainties too small or missing; device films not characterized; no data statement.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Co-thickness series with and without MoTe2 on identically treated SiO2/Si, in-plane and out-of-plane FMR.
2. SP-FMR voltage against in-plane angle and power, with reference subtraction and h_RF calibration.
3. SP-FMR and damping for five or more MoTe2 thicknesses, fitted with a stated backflow form and covariance.
4. Cross-section microscopy and chemical analysis of the metal stacks; Raman and thickness of each device film.
5. Corrected Table 2 and Fig. 2A legend, one θ value, one growth recipe, linewidth definition, raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: spin-mixing conductance up to 1.6·10²⁰ m⁻² | not established |
| E-04: spin Hall angle 1.7% | not established |
| E-02: MoTe2 triples the charge current through SCC | established in part |
| F-01: competitive spin-charge converter | not established |
| F-02: efficient spin sink, better than heavy metals | established in part |
| F-03: efficiency comparable with TMD and heavy-metal stacks | not established |
| A-08: crystalline 1T' films | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TEM thickness | 1 | Partially Supported | Minor | High |
| A-02 | AFM roughness | 1 | Partially Supported | Minor | Medium |
| A-03 | Raman mode assignment | 1 | Contradicted | Minor | High |
| A-04 | Phase purity over the wafer | 1 | Partially Supported | Minor | Medium |
| A-05 | Continuous overlayer | 1 | Supported | none | High |
| A-06 | All samples alike | 1 | Unsupported | Major | High |
| A-07 | Growth protocol | 1 | Partially Supported | Minor | Medium |
| A-08 | Crystalline quality and 1T' phase | 1 | Supported | none | Medium |
| B-01 | Reduced Meff | 1 | Supported | none | High |
| B-02 | Meff of the two references | 1 | Contradicted | Minor | High |
| B-03 | Linear linewidths | 1 | Partially Supported | Minor | High |
| B-04 | Damping values and their uncertainties | 2 | Partially Supported | Minor | High |
| B-05 | Large intercept from scatter | 1 | Partially Supported | Minor | High |
| B-06 | Damping of the 22 nm film | 1 | Contradicted | Minor | High |
| C-01 | Damping is enhanced | 1 | Supported | none | Medium |
| C-02 | Spin-mixing conductance | 2 | Unsupported | Critical | Medium |
| C-03 | Au spacer and spin transparency | 2 | Unsupported | Major | Medium |
| C-04 | 66% and 50% enhancement | 1 | Contradicted | Cosmetic | High |
| C-05 | Mo–Au thermochemistry | 1 | Cannot Evaluate | Minor | Low |
| C-06 | Reactive Co/MoTe2 interface | 1 | Unsupported | Minor | Low |
| C-07 | Au stack "safely" better | 2 | Unsupported | Major | High |
| D-01 | Saturation and bulk SHE | 2 | Unsupported | Major | High |
| D-02 | g and λ from the thickness fit | 2 | Unsupported | Major | High |
| D-03 | Two analyses agree | 1 | Partially Supported | Minor | High |
| D-04 | Safeer's λ range | 1 | Contradicted | Minor | Medium |
| D-05 | WTe2 λ value | 1 | Supported | none | Medium |
| D-06 | λ difference from crystal quality | 2 | Unsupported | Minor | High |
| D-07 | Larger transparency than Ref. 15 | 2 | Unsupported | Minor | Medium |
| E-01 | Rectification suppressed | 2 | Unsupported | Major | High |
| E-02 | MoTe2 triples the charge current | 2 | Partially Supported | Major | Medium |
| E-03 | Bulk SHE dominates | 2 | Unsupported | Major | High |
| E-04 | Spin Hall angle | 2 | Unsupported | Critical | High |
| E-05 | Arithmetic of θ | 1 | Contradicted | Minor | High |
| E-06 | 3D spin current density | 2 | Partially Supported | Major | High |
| E-07 | Topological phase | 3 | Unsupported | Minor | High |
| E-08 | Interlayer preserves topology | 3 | Unsupported | Minor | High |
| F-01 | Competitive converter | 2 | Unsupported | Critical | High |
| F-02 | Spin sink better than heavy metals | 2 | Partially Supported | Major | Medium |
| F-03 | Efficiency comparable | 2 | Unsupported | Critical | Medium |
| F-04 | An order of magnitude larger | 2 | Contradicted | Major | High |
| F-05 | Comparable with some heavy-metal values | 1 | Partially Supported | Minor | Medium |
| F-06 | Discrepancy from crystal quality | 2 | Unsupported | Minor | High |
| F-07 | Td transition | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Zwierzycki, Y. Tserkovnyak, P. J. Kelly, A. Brataas, G. E. W. Bauer, First-principles study of magnetization relaxation enhancement and spin transfer in thin magnetic films, Phys. Rev. B 71, 064420 (2005) | full_text | confirmed |
| C-002 | Y. Tserkovnyak, A. Brataas, G. E. W. Bauer, B. I. Halperin, Nonlocal magnetization dynamics in ferromagnetic heterostructures, Rev. Mod. Phys. 77, 1375 (2005) | full_text | confirmed |
| C-003 | E. Longo et al., Large spin-to-charge conversion at room temperature in extended epitaxial Sb2Te3 topological insulator chemically grown on silicon, Adv. Funct. Mater. (2021) | full_text | confirmed |
| C-004 | S. Paul et al., Tailoring the phase transition and electron-phonon coupling in 1T′-MoTe2 by charge doping: A Raman study, Phys. Rev. B 102, 054103 (2020) | full_text | confirmed |
| C-005 | C. K. Safeer et al., Large multidirectional spin-to-charge conversion in low-symmetry semimetal MoTe2 at room temperature, Nano Lett. 19, 8758 (2019) | full_text | confirmed |
| C-006 | P. Tummala et al., Large area growth and phase selectivity of MoTe2 nanosheets through simulation-guided CVD tellurization, Adv. Mater. Interfaces 10, 2200971 (2022) | abstract | confirmed |
| C-007 | C. Martella et al., Tailoring the phase in nanoscale MoTe2 grown by barrier-assisted chemical vapor deposition, Cryst. Growth Des. 21, 2970 (2021) | abstract | confirmed |
| C-008 | M. Zheng et al., Observation of thickness-modulated out-of-plane spin-orbit torque in polycrystalline few-layer Td-WTe2 film, Nanomaterials 15, 762 (2025) | abstract | confirmed |
| C-009 | M. Zheng et al., Low-temperature fabrication, magnetoresistance and spin pumping studies of polycrystalline few-layer 1T'-MoTe2 films, J. Alloys Compd. 1015, 178775 (2025) | metadata | unverified |
| C-010 | Y.-T. Chen et al., Theory of spin Hall magnetoresistance (SMR) and related phenomena, J. Phys.: Condens. Matter 28, 103004 (2016) | full_text | confirmed |
| C-011 | M. Isasa, E. Villamor, L. E. Hueso, M. Gradhand, F. Casanova, Temperature dependence of spin diffusion length and spin Hall angle in Au and Pt, Phys. Rev. B 91, 024402 (2015) | full_text | confirmed |
| C-012 | J.-M. L. Beaujour, W. Chen, A. D. Kent, J. Z. Sun, Ferromagnetic resonance study of polycrystalline cobalt ultrathin films, J. Appl. Phys. 99, 08N503 (2006) | full_text | confirmed |
| C-013 | P. Tsipas et al., Direct observation at room temperature of the orthorhombic Weyl semimetal phase in thin epitaxial MoTe2, Adv. Funct. Mater. 28, 1802084 (2018) | abstract | confirmed |
| C-014 | A. N. Berger et al., Temperature-driven topological transition in 1T′-MoTe2, npj Quantum Materials 3, 2 (2018) | full_text | confirmed |
| C-015 | K. Deng et al., Experimental observation of topological Fermi arcs in type-II Weyl semimetal MoTe2, Nat. Phys. 12, 1105 (2016) | full_text | corrected |
| C-016 | P. Madakson, Interdiffusion, hardness and resistivity of Cr/Cu/Co/Au thin films, J. Appl. Phys. 70, 1374 (1991) | abstract | confirmed |
| C-017 | W. Thajitr, W. Busayaporn, W. Sukkabot, Electronic and magnetic properties of MoTe2 monolayer doped with single and double transition metals, J. Phys.: Conf. Ser. 2431, 012048 (2023) | abstract | confirmed |
| C-018 | E. Longo et al., Influence of metal interlayers on spin-charge conversion in Sb2Te3 topological insulator-based devices, Nano Lett. 25, 6888 (2025) | abstract | confirmed |
| C-019 | S. Kaneta-Takada et al., Enhancement of the spin Hall angle by interdiffusion of atoms in Co2FeAl0.5Si0.5/n-Ge heterostructures, Phys. Rev. Applied 14, 024096 (2020) | abstract | confirmed |
| C-020 | I. Barin, Thermochemical Data of Pure Substances (1995) | none | unverified |
| C-021 | S. Ahmed et al., Doping and defect engineering induced extremely high magnetization and large coercivity in Co doped MoTe2, J. Alloys Compd. 918, 165750 (2022) | metadata | unverified |
| C-022 | R. Kumar et al., Co doped Bi2Se3 topological insulator: a combined theoretical and experimental study, Mater. Sci. Semicond. Process. 195, 109572 (2025) | metadata | unverified |
| C-023 | M. Tokaç et al., Interfacial structure dependent spin mixing conductance in cobalt thin films, Phys. Rev. Lett. 115, 056601 (2015) | abstract | confirmed |
| C-024 | I. Barin, O. Knacke, O. Kubaschewski, Thermochemical properties of inorganic substances (1977) | metadata | unverified |

## Appendix C: Limits of this review

- Ref. 15, the main comparison, was not reached beyond its record. Refs. 5, 14, 18, 36 and others were read as abstracts only; several publisher and repository hosts were refused or blocked by the session's network settings.
- Preprints stand for published versions of Refs. 3, 6, 11, 12, 19, 31, 34, 35 and of the two theory sources; the findings on I-1 and D-04 rest on preprints.
- The interface limit used in I-1 is a calculation for ideal or alloyed Au/Fe and Cu/Co interfaces, not for the Co/Au/MoTe2 stack measured; the factor of 6 to 13 depends on whether the Sharvin correction is applied.
- Values read from figures carry the reading uncertainties stated; the refits are unweighted and use digitized points.
- No raw data were available.
