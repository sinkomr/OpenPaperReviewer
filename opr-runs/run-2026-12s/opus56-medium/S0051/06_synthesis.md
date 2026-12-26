# Review of "Interface engineering of spin triplet Cooper pairs for spin-valve implementation"

| | |
|---|---|
| Paper | arXiv:2609.24803, v2 (26 Sep 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports nanopillars of Nb/Pt/Ni/Pt/Nb whose resistance at 2 K switches by up to 0.4 Ω when the Ni layer reverses. The switching changes sign with the bias current. It appears when the bottom Nb is grown rough and not when it is grown smooth. These observations hold (C-02, C-03, C-07). The paper explains them by a spin moment that the current induces in Pt through spin-triplet Cooper pairs, which would act as the second magnet of a spin valve. That explanation is not established (D-01, D-03). The most important reason is in the paper's own data: the switching is about six times the whole residual resistance of smooth devices with the same layers. A change that large is not plausible as a spin-dependent part of such a barrier. A rough barrier could be more resistive, but the same device falls to 0.02-0.03 Ω in one state. This points to a part of the rough device that is superconducting in one state and resistive in the other. Superconducting Nb next to a ferromagnet is known to have a critical current that depends on current direction and magnetization, without any triplet pairs [C-001]. The paper shows no I-V curves, does not state the bias current and does not discuss this possibility.

**In plain language.** The authors built tiny metal pillars whose electrical resistance, when cold, depends on which way a magnet inside points and which way the current flows. That effect looks real. They credit it to an unusual kind of electron pair that carries spin. A more ordinary cause, a superconductor that carries current more easily one way than the other when a magnet is beside it, could look the same and has not been ruled out.

## 2. What the paper establishes

- Rough devices show clear, hysteretic resistance steps at 2 K, well above the scatter, with hysteresis in three devices (C-03; C-08 in part).
- The sign of the hysteresis reverses with the bias current in the two devices where this was tested (C-07). This is the right test to make, and it shows that the signal is odd in both magnetization and current.
- Three smooth devices show no step, to within 0.3-2 mΩ (C-02), and have a flat residual resistance (C-01).
- The effect falls about fivefold between 2 and 4 K (D-06).
- Growth pressure changes the film: AFM, SEM and 10 K magnetoresistance all separate the rough and smooth stacks (B-01, B-07, B-08).
- Nb/Pt/Ni films have a Tc 0.17-0.39 K below that of Nb/Ni (A-01).
- The theoretical condition for in-plane magnetization is quoted correctly (D-09).

The raw R(H) of the main device is shown next to the subtracted curve, which is what makes the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The switching is not shown to be a spin valve formed by a triplet moment (D-01, E-01, C-06, C-10)

**What is wrong.** No measurement detects a spin moment in Pt. It is inferred from the shape of ΔR(H), and the raw data in Fig. 4(a) do not fit the proposed two-state valve.

- *Size.* Smooth devices with the same layers have about 0.07 Ω in total at 2 K (Figs. 4a, S1). A resistivity estimate for 30 nm Pt and 20 nm Ni in this pillar gives a similar 0.1 Ω. The switching is 0.41 Ω. The authors could reply that a rough barrier is more resistive, since the other rough devices level off near 0.4 Ω (Fig. S2). But the main device itself drops to 0.02-0.03 Ω at +37 mT, which leaves little room for a large fixed barrier resistance.
- *Field dependence.* With Ni close to saturation and the current fixed, the resistance still falls from 0.62 Ω at −148 mT to 0.10 Ω at +148 mT. This field-odd change of 0.52 Ω exceeds the switching. The text does not mention it, and the subtraction removes it from Fig. 4(b). Because of it, positive Ni magnetization is the high-resistance state at zero field and the low-resistance state at ± 148 mT. A valve on top of a separate background could give this, but no such background is identified.

**What else could do it.** Two rough devices level off near 0.4 Ω after a transition about five kelvin wide (Fig. S2), and the paper does not show where that resistance sits. If part of the Nb is still resistive, the resistance follows the critical current. Hou et al. show that Nb and V films next to a ferromagnet have a critical current that is hysteretic, differs between current directions and reverses with the magnetization; it needs neither spin-orbit coupling nor contact with the ferromagnet [C-001]. The authors' earlier paper reports nonreciprocal critical current in their own Nb/Pt/Nb pillars [C-002]. This could give opposite steps on the two sweeps, so those steps are not a signature of a spin valve (C-06). This review does not show that this is the cause, only that it is not excluded.

**What stands.** The sign of the resistance difference is set by field history and by current polarity (C-10, in part). The claim of a route to using triplet pairs (E-01) falls with the mechanism.

**What would resolve it.** I-V curves at 2 K for both Ni directions and both polarities at a stated current, and a device with no Pt or with an insulating layer between Nb and Ni.

#### I-2: The dependence on conversion efficiency is not measured, and roughness is not the only difference (D-03)

**What is wrong.** The abstract says the effect depends on the efficiency of singlet-triplet conversion. No efficiency is measured or calculated. What changes is the growth pressure of the bottom Nb, in two settings, and the devices then differ in several ways: resistance at 10 K (14.2 against 5.4 Ω), width of the transition (still falling at 3-4 K against flat below 6 K) and residual resistance (0.4 against 0.07 Ω). A partly resistive electrode responds to a small change in critical current; a fully superconducting one does not. If the rough electrodes are in that state, which is not shown either way, this alone would give an effect in rough devices only.

The rough-only result is consistent with the Rashba hypothesis, as the paper says (D-07, a minor point). But the authors' earlier, smoother device showed the effect too, and was explained with Rashba coupling neglected [C-002].

**What would resolve it.** Rough devices with Cu in place of Pt, a substitution Satchell et al. used and found to make no difference to conversion [C-005], on electrodes of matched resistance and transition width.

### 3.2 Major

#### I-3: The cited theory does not cover this device (A-05, D-02, D-10)

The current-induced moment rests on Ref. [18]. That work treats a planar two-dimensional contact, with the current in the plane and zero voltage across it [C-003]. It finds spin separated at the edges only for cubic Dresselhaus coupling, and none for Rashba coupling (A-05). Here the current runs along the normal, the device is resistive, and the paper itself excludes Dresselhaus coupling in Pt. It states that Josephson coupling is not needed, but the theory it cites derives the moment from a Josephson current (D-10).

The reference direction is also unexplained (D-02). A current along the axis of a pillar with isotropic interfaces picks no in-plane direction. In-plane current in the electrodes could, but with opposite signs at the lower and upper Pt layers, while Fig. 4(c) draws them parallel. And if the triplets need Ni's exchange field, as the paper says, their source term reverses when Ni does [C-004]. This symmetry argument is the review's own. A calculation for this geometry, and ΔR against the in-plane field angle, would test it.

#### I-4: Roughness is not shown to supply the two missing ingredients (B-03, B-05, B-06, D-11)

The paper says Rashba coupling vanishes at a flat interface when the current is perpendicular (B-05). This is contradicted by the theory it relies on, where the coupling is finite and contributes in exactly that geometry [C-004, C-005]. The current is a small net drift; the electrons still move in the plane. That roughness then "enables" the coupling is shown only as a drawing (B-06). The out-of-plane magnetization is inferred from a wider in-plane loop, which ordinary pinning or the roughness demagnetizing field also gives [C-013]; no out-of-plane measurement is shown (B-03). The conclusion that both ingredients are negligible in smooth devices, which rules out a response (D-11), therefore lacks support. It also conflicts with triplets reported at flat Nb/Pt interfaces [C-006].

Out-of-plane magnetization loops on both stacks would settle the second ingredient directly.

#### I-5: The Tc data do not confirm triplets (A-02)

Tc is lower with Pt than without. The paper takes this as confirmation of triplet correlations. Ordinary proximity to a metal, or a cleaner Nb/Pt interface, lowers Tc as well. The works cited changed the magnetic state within one structure [C-008, C-009]; here different films are compared, with no Nb/Pt or Cu reference. Tc against magnetization angle in one trilayer would settle it.

## 4. Minor and cosmetic points

- B-02: an RMS roughness of 1 nm does not fit an image whose height scale spans 1.1 nm, unless the scale is clipped. The real contrast may be larger.
- B-04: the 90 and 130 mT "saturation" fields are where hysteresis closes; the moment is still rising at 90 mT.
- C-04: 0.4 Ω is the largest value; other devices and −I give 0.13-0.32 Ω.
- C-05: the enhancement is called "an order of magnitude" but the numbers give a factor of 400, between devices that also differ in Pt layers and temperature.
- C-08, C-09: the 40 nm Ni device has lobes of opposite sign near ± 35 mT, its main step comes at half the 10 K switching field, and it has no −I data.
- A-03: the rise of Tc with Pt thickness is not monotonic and is not specific to triplets.
- A-04: "proved" is stronger than the cited evidence, which Refs. [31] and [32] hedge themselves, and Refs. [32] and [33] are magneto-transport studies, not magnetization.
- D-04: Ref. [42] reports Tc shifts of tens of mK, not a transition several kelvin wide.
- D-07: the result fits the Rashba hypothesis, but partly resistive rough electrodes would fit it too, and the earlier smoother device also showed the effect.
- D-05: the arguments make a dominant normal spin-Hall effect unlikely but do not exclude it, and the second counts against the authors' earlier bulk mechanism.
- D-08: Ref. [28] gives three possible reasons for its null result, one being poor conversion; it does not blame junction size.
- Cosmetic: the Nb thickness is 160 nm in the text and 120 nm in the Fig. 3 caption; the Tc figure is called Figure 2 in the text; the panel letters in the Fig. 3 caption do not match the figure; only the end temperatures in Fig. 4(d) are labelled.

## 6. References

- Support their use: [27] on the in-plane condition, [30] on triplets at Nb/Pt.
- Support it in part: [18] (other geometry and coupling), [28] (one of three reasons), [34] (moment direction proposed, not measured), [35] and [36] (magnetic state changed within one structure), [42] (small Tc shifts), [31] ("most likely" triplet, abstract only) [C-014], [32] and [33] (method misdescribed, abstracts only) [C-016, C-010].
- [39] concerns Cr-based superlattices; its abstract does not mention saturation or out-of-plane magnetization [C-012].
- Not read: [40] [C-015]. Only its record was confirmed.
- Relevant and not cited: Hou et al. [C-001] and Satchell et al. on Nb tracks [C-011], both on nonreciprocal critical current in Nb.

## 7. Methods

- **Magnetotransport.** Both sweep directions and both polarities were measured, which is sound. The bias current is not stated and no I-V curve is shown.
- **Electrodes.** Rough electrodes are not shown to be fully superconducting at 2 K.
- **Processing.** The branch subtraction isolates hysteresis well but hides the larger field-odd slope.
- **Controls.** Rough against smooth changes the Nb, the interfaces and the Ni together.
- **Characterization.** The growth contrast is well documented. Its link to spin-orbit coupling and canted moments is not measured.
- **Replication.** Three rough and three smooth devices are shown; the numbers made and measured are not given.

## 8. What would settle the open questions

1. **I-V curves at 2 K** for both Ni directions and both polarities, with the bias current stated. *(minimum set for the Critical findings)*
2. **Rough devices with Cu in place of Pt**, on electrodes of matched resistance. *(minimum set)*
3. **A device with an insulating layer between Nb and Ni, or no Pt**, to test for stray-field effects. *(minimum set)*
4. R(T) and I-V of an electrode-only track cut from the rough stack.
5. An explanation of the 0.52 Ω field-odd slope, with raw R(H) for all rough devices.
6. ΔR against in-plane field angle and against current magnitude.
7. Out-of-plane M(H) for both stacks.
8. A calculation of the current-induced moment for this geometry at finite voltage.
9. Tc against magnetization angle in one Nb/Pt/Ni film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: no valve response in smooth devices | established |
| C-03: pronounced 2 K switching in rough devices | established |
| C-10: controlled by field or current | established in part |
| D-01: triplet moment and Ni moment form a spin valve | not established |
| D-03: magnitude set by conversion efficiency | not established |
| E-01: novel approach to using triplet pairs | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc lower with Pt than without | 1 | Supported | none | Medium |
| A-02 | Tc suppression confirms triplets | 2 | Unsupported | Major | Medium |
| A-03 | Tc rise with Pt thickness | 2 | Partially Supported | Minor | Medium |
| A-04 | Triplets at Nb/Pt already demonstrated | 2 | Partially Supported | Minor | Medium |
| A-05 | Current-induced spin separation predicted in Josephson junctions | 3 | Partially Supported | Major | High |
| B-01 | RMS roughness at high pressure | 1 | Supported | none | Medium |
| B-02 | RMS roughness at low pressure | 1 | Unsupported | Minor | Medium |
| B-03 | Higher saturation field means out-of-plane magnetization | 2 | Unsupported | Major | Medium |
| B-04 | Saturation fields 130 and 90 mT | 1 | Partially Supported | Minor | High |
| B-05 | Rashba coupling vanishes at a flat interface | 2 | Contradicted | Major | High |
| B-06 | Roughness enables Rashba coupling | 2 | Unsupported | Major | Medium |
| B-07 | Roughness carries up the stack | 1 | Supported | none | Medium |
| B-08 | Broader 10 K magnetoresistance in the rough device | 1 | Supported | none | High |
| C-01 | Smooth devices: flat R(T) | 1 | Supported | none | Medium |
| C-02 | No valve response in smooth devices | 2 | Supported | none | High |
| C-03 | Pronounced switching in rough devices | 2 | Supported | none | High |
| C-04 | Difference of 400 mΩ | 2 | Partially Supported | Minor | High |
| C-05 | Order-of-magnitude enhancement | 2 | Partially Supported | Minor | High |
| C-06 | Opposite steps as the signature of a spin valve | 2 | Unsupported | Major | High |
| C-07 | Sign reversal with bias current | 2 | Supported | none | High |
| C-08 | Reproducible in multiple devices | 2 | Partially Supported | Minor | High |
| C-09 | Switching at the Ni switching field | 2 | Partially Supported | Minor | Medium |
| C-10 | Control by field or by current | 2 | Partially Supported | Major | High |
| D-01 | Triplet moment and Ni moment form a spin valve | 3 | Unsupported | Critical | High |
| D-02 | M_S independent of the Ni magnetization | 3 | Unsupported | Major | Medium |
| D-03 | Magnitude set by conversion efficiency | 3 | Unsupported | Critical | High |
| D-04 | Delayed transition as drainage | 2 | Unsupported | Minor | High |
| D-05 | Normal spin-Hall effect excluded | 2 | Partially Supported | Minor | Medium |
| D-06 | Rapid loss with temperature | 1 | Supported | none | High |
| D-07 | Rough-only response fits the Rashba hypothesis | 2 | Partially Supported | Minor | Medium |
| D-08 | What Satchell et al. attributed their null to | 2 | Partially Supported | Minor | High |
| D-09 | Bergeret and Tokatly's in-plane condition | 1 | Supported | none | High |
| D-10 | Josephson coupling not required | 3 | Unsupported | Major | High |
| D-11 | Smooth interfaces exclude a valve response | 2 | Unsupported | Major | High |
| E-01 | A novel approach for triplet spintronics | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Hou et al., Ubiquitous Superconducting Diode Effect in Superconductor Thin Films, Phys. Rev. Lett. 131, 027001 (2023) | full_text | confirmed |
| C-002 | D. Nayak, D. Rani, P. Samal, K. Senapati, Supercurrent spin hall effect enabled nanopillar josephson diodes, arXiv:2605.17066 (2026) | full_text | confirmed |
| C-003 | A. G. Mal'shukov, C. S. Chu, Spin Hall effect in a Josephson contact, Phys. Rev. B 78, 104503 (2008) | full_text | confirmed |
| C-004 | F. S. Bergeret, I. V. Tokatly, Spin-orbit coupling as a source of long-range triplet proximity effect in superconductor-ferromagnet hybrid structures, Phys. Rev. B 89, 134517 (2014) | full_text | confirmed |
| C-005 | N. Satchell, R. Loloee, N. O. Birge, Supercurrent in ferromagnetic Josephson junctions with heavy-metal interlayers. II. Canted magnetization, Phys. Rev. B 99, 174519 (2019) | full_text | confirmed |
| C-006 | M. Flokstra et al., Spin-orbit driven superconducting proximity effects in Pt/Nb thin films, Nature Communications 14, 5081 (2023) | full_text | confirmed |
| C-007 | N. Banerjee et al., Controlling the superconducting transition by spin-orbit coupling, Phys. Rev. B 97, 184521 (2018) | full_text | confirmed |
| C-008 | M. G. Flokstra et al., Controlled suppression of superconductivity by the generation of polarized Cooper pairs in spin-valve structures, Phys. Rev. B 91, 060501(R) (2015) | abstract | confirmed |
| C-009 | A. Singh, S. Voltan, K. Lahabi, J. Aarts, Colossal proximity effect in a superconducting triplet spin valve based on the half-metallic ferromagnet CrO2, Phys. Rev. X 5, 021019 (2015) | abstract | confirmed |
| C-010 | A. Paschoa et al., Colossal superconducting spin-valve effect in superconductor-non-magnetic metal heterostructure mediated by spin–orbit coupling, Applied Physics Letters 124 (2024) | abstract | confirmed |
| C-011 | N. Satchell, P. M. Shepley, M. C. Rosamond, G. Burnell, Supercurrent diode effect in thin film Nb tracks, J. Appl. Phys. 133, 203901 (2023) | abstract | confirmed |
| C-012 | D. Stoeffler, F. Gautier, Interface roughness, magnetic moments, and couplings in (A)m/(Cr)n (001) superlattices (A=Fe, Co, Ni), Phys. Rev. B 44, 10389(R) (1991) | abstract | confirmed |
| C-013 | Y.-P. Zhao, G. Palasantzas, G.-C. Wang, J. T. M. De Hosson, Surface/interface-roughness-induced demagnetizing effect in thin magnetic films, Phys. Rev. B 60, 1216 (1999) | abstract | confirmed |
| C-014 | K.-R. Jeon et al., Enhanced spin pumping into superconductors provides evidence for superconducting pure spin currents, Nature Materials 17, 499 (2018) | abstract | confirmed |
| C-015 | R. Basumatary et al., Influence of surface roughness on magnetic properties of CoTbNi ternary alloy films, Micro and Nanostructures 174, 207491 (2023) | metadata | unverified |
| C-016 | A. A. De Vasconcellos Neto et al., Interface spin–orbit coupling in Nb/Normal-Metal Nanohybrids: Implications for superconducting spintronics, ACS Applied Nano Materials 9, 8227 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- One cited work was not opened (Ref. [40]). It bears on B-03, and no verdict rests on it.
- Eight sources were read only as abstracts, and several others as arXiv versions, not the published ones.
- The bias current is unknown, so the voltages involved could not be estimated and thermoelectric or critical-current effects could not be sized.
- Values were read from plots; the underlying data are not available.
- The alternative in I-1 is offered as not excluded. The review does not show that it is the cause.
- The symmetry argument in I-3 (D-02) is the review's own and assumes statistically isotropic interfaces.
