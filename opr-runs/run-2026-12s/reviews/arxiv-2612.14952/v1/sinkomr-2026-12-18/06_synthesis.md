# Review of "Engineering Edge and Bulk Robustness in Quantum Spin Hall Insulators toward Higher-Temperature Operation"

| | |
|---|---|
| Paper | arXiv:2612.14952, v1 (9 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page, opened 2026-12-18; no comments, journal reference or ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6); Phase 7 sub-agent: claude-sonnet-5-5, effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares two Hall bars with different gate dielectrics (SiO₂/Si₃N₄ and HfO₂) and a Corbino disk, all InAs/GaInSb/InAs trilayer quantum wells, and reports that HfO₂ gives longer fitted edge backscattering lengths, that gate training lengthens them further (to 7.8 µm in HfO₂), and that training raises the maximum bulk resistivity of a Corbino disk by up to a factor of four at 4.2 K and 1.6 at 80 K, at an "unchanged" activation gap. The measured trends hold up when recomputed from the figures: λ and the percentage gains reproduce, the ρb ratios reproduce, and the hopping numbers reproduce from the stated inputs. What does not hold is the way they are combined and extended: the dielectric effect rests on one device per stack that also differs in thickness and processing; the dielectric is never shown to change the bulk; the edge and bulk gains are on different wafers and devices; the edge is measured only at 4.2 K; and "an unchanged gap" is read from error bars wide enough to hide a gap change that could account for much of the gain at 80–95 K. The main reason for caution is that the abstract's thesis ("dielectric engineering and electrostatic control ... simultaneously strengthen edge transport and bulk insulation") and its outlook toward 77 K are not measured together or at that temperature in this paper.

**In plain language.** The authors tested whether the insulating material that separates a metal gate from a thin semiconductor sandwich, and an electrical "training" routine for the gate, make the edge currents of a topological insulator travel further without scattering and make the bulk interior a better insulator. Training clearly helped both, in the devices they measured. The claim that the new gate material helps rests on a single device for each material that also differ in thickness. The claim that the approach points toward operation at liquid-nitrogen temperature was not tested for the edge currents, and the bulk data they do have at that temperature show only a modest benefit.

## 2. What the paper establishes

- Gate training changes the fitted edge conductance of both Hall bars in the same way (rise, plateau or maximum, slow fall), with hysteresis growing as Vg,min goes more negative (B-02, B-03, B-06 in part). The λ values and the 100 % and 77 % gains follow from the quoted numbers and from Fig. 2 (B-03; the HfO₂ gain carries ± 40 percentage points that the paper does not state).
- At the CNP the fit finds bulk conductance below its stated sensitivity (≲ 1 % of the edge) in both Hall bars (A-02), and the fitted edge conductance reproduces λ = 5.0 and 7.4 µm at Vg,min = −5 V from the Fig. S1 values (A-03).
- In a Corbino disk, which measures the bulk without edge channels, training raises the maximum bulk resistivity by factors 4.0 (4.2 K), 2.2 (60 K), 1.6 (80 K) and 1.3 (95 K) relative to the first down-sweep, with training repeated at each temperature (C-01 to C-04). This is the paper's most direct measurement.
- Low-temperature ρb,max follows variable-range-hopping laws, with Mott and Efros–Shklovskii both acceptable (D-03, D-04); TM and ρ0 change with training as stated (D-05); the localization lengths quoted for the Mott case reproduce from the stated inputs (D-07); and the prefactor ρ0 contributes most of the 4.2 K gain (D-06).
- Wafer-A bars (30 meV calculated gap) show a bulk resistivity at or above that of the wafer-B devices (39 meV), a limit set by the fit floor, so a larger calculated gap alone did not give better bulk insulation in these samples (E-05).
- The statements the paper takes from other work are consistent with the sources opened (F-01 to F-04).
- Methods done well: the training procedure and the multiprobe analysis are described in the SI; the sensitivity floor of the bulk fit is stated; Corbino geometry removes edge conduction by construction; the quantities that overlap between the Corbino cooldowns and between Hall bar and disk agree (Fig. 5a with Fig. 4a at 4.2 K; Table S1, 3.3 and 2.9 MΩ/□); and limits such as hysteresis, the Mott/ES ambiguity and the single-device comparison of gap size are stated by the paper.

## 3. Main problems

### 3.1 Critical

No finding in this review reaches Critical.

### 3.2 Major

#### I-1: The dielectric attribution of the longer edge backscattering length is not isolated (B-04)

The comparison is one HfO₂ against one SiO₂/Si₃N₄ Hall bar. SI S1 shows that the stacks also differ in thickness (≈ 75 against ≈ 100 nm), and the bars were fitted with different configuration sets (eight against four, SI S3), so the size of the fit uncertainties and the "homogeneous/inhomogeneous" contrast are not comparable. The training states are matched in nominal Vg,min, not in induced charge or field; a rough series-capacitance estimate puts the same Vg,min at ≈ 2.7 times the charge for HfO₂ (charge taken as C·|Vg,min|, ignoring the shift of the CNP with training) and places the two λ maxima at comparable induced charge (within ≈ 1.4×), which suggests that the Vg,min axes of Fig. 2 are not equivalent states. The quoted errors are fit errors only; Ref. [12] reports bulk resistivities of about 2 and more than 100 MΩ/sq (a factor above 50) for two bars of different length from the same material family, and attributes differences between devices to device-to-device variation, so device variation can be large. Finally, the fitted edge conductance is treated as entirely helical, but the same group's Ref. [46] reads a sudden jump of the fitted edge conductance (λ from about 6 to 8 µm) at one back-gate voltage as "more simply" the onset of "an additional parasitic edge conduction channel" (an analogy, in a different device and regime, not a finding about these bars), and Gedges in Fig. S1 rises five- to eightfold within 1–2 V of the CNP, where the bulk turns on and the fit can trade edge against bulk. What stands: in this pair of bars the HfO₂ device had the larger fitted edge conductance at all stages (B-05 for the numbers). What would settle it: several bars per stack with matched thickness, or the same bar re-gated, plus a length- or field-dependent test of the edge.

#### I-2: The headline thesis combines effects measured on different devices and omits the dielectric–bulk link (E-01, E-02)

The abstract claims that dielectric engineering and electrostatic control "simultaneously strengthen edge transport and bulk insulation", and the conclusion says the results "establish" this "even at elevated temperatures". The edge results are on two wafer-A Hall bars at 4.2 K only; the bulk results are on one wafer-B Corbino disk with an HfO₂ dielectric. The text discloses that the Corbino disk is from a different wafer (p. 5), but the abstract and conclusion go on to "simultaneously". The dielectric is never varied for the bulk: Table S1 gives 5.9 and 5.8 MΩ/□ for the SiO₂/Si₃N₄ and HfO₂ wafer-A bars, indistinguishable and at the multiprobe sensitivity floor. No device shows an edge and a bulk gain together. The narrower statement that survives: training raises λ (4.2 K, two bars) and ρb,max (to 95 K, one disk), and in one pair the HfO₂ bar had a larger λ. What would settle it: bulk and edge measured on matched devices that differ only in dielectric.

#### I-3: "An unchanged bulk gap" is not established at the precision needed (D-01)

Fig. 4c shows activation gaps of 35.6–38.9 meV from 80–110 K fits, with error bars that are window-shift spreads of 1–6 meV, not fit uncertainties. Because ρ ∝ exp(Eg/2kT), a change of 6.5 meV (80 K) or 4.3 meV (95 K) would by itself give the observed ratios 1.6 and 1.3; the trained points sit 1.9–3.3 meV above the untrained point whose bar extends 4.7 meV lower. The factor of two between activation energy and gap is not stated (the 6.5 and 4.3 meV assume Egap = 2 × the activation energy; if Egap is the slope itself, the required changes are 3.2 and 2.1 meV and the observed +1.9 to +3.3 meV would account for most or all of the gain), and Ref. [36] says that only the highest-temperature regime reflects the gap. The decline of the ratio between 80 and 95 K corresponds to an activation-energy difference of about 9 ± 4 meV, which the paper does not reconcile with Fig. 4c (against 1–1.6 meV expected from the Fig. 4c half-gap differences, ≈ 2σ; 1.9–3.3 meV and ≈ 1.3–1.7σ if Egap is the slope itself). What stands: the 80–110 K slopes are equal within broad errors and close to 39 meV. What would settle it: fit uncertainties, a labelled untrained point and a wider window.

#### I-4: The 77 K outlook has no edge data behind it (E-03)

The abstract ends with "a promising route toward robust operation at 77 K and above". No edge or Hall-bar measurement exists above 4.2 K. The Corbino disk gives ρb,max ≈ 0.020 MΩ/□ at 80 K against 4.9 MΩ/□ at 4.2 K, so the thermal drop (≈ 245×) dwarfs the training gain (1.6×). With the paper's own numbers (σb ≈ 50 µS/□ at 80 K, Ge = 201–302 µS·µm) the bulk would carry 1.7–2.5 times the edge conductance in a 20 µm wide bar, independent of length; narrower bars, higher λ or better material change that. That is not a contradiction of an outlook, but the evidence shown is the 1.3–1.6× bulk gain at 80–95 K. The conclusion (p. 11) qualifies the outlook with "continued improvements in material quality" and "this material system"; the abstract sentence does not. What would settle it: λ(T) and σb(T) of a trained HfO₂ Hall bar to 77–95 K.

## 4. Minor and cosmetic points

- A-01: SI S1 discloses that the stacks differ in thickness, but the main text says "differing only in their gate dielectrics".
- A-04, A-05: only four configurations for the SiO₂/Si₃N₄ fit; the HfO₂ edge inhomogeneity explanation is asserted.
- B-06, B-07, B-08: the λ–hysteresis correlation is clear for SiO₂/Si₃N₄ but loose for HfO₂ (λ flat while ΔV grows fivefold); the "two competing processes" and permittivity mechanisms are hedged, with no estimate or independent probe of the trapped charge.
- B-02/B-03: the HfO₂ "maximum" of 7.8 µm is a single point above a plateau at ≈ 7.2 µm with ± 0.8 µm bands; the ± 0.1 µm on 5.2 µm is smaller than the point-to-point scatter.
- C-04: "persisting" means retrained at each temperature; the thermal history before each "untrained" reference is not stated.
- D-02, D-09, D-10, D-11: hedged interpretations (trapped-charge rearrangement, puddle picture, reduced localization length, suppressed disorder-assisted conduction) that depend on the Mott model; ρ0, not TM, carries two thirds to three quarters of the 4.2 K gain, and no fit uncertainties on TM, ρ0 are given (D-05, D-06).
- D-04: Mott is chosen over ES on a "slightly better fit" over ≈ 3–11 K; the caption of Fig. 5 says 2–10 K while the plotted data start near 3 K.
- D-08: the ES localization length (250–350 nm) cannot be reproduced: κ and TES are not given. A rough estimate suggests κ ≈ 6–8.5, not the 17.4 used for Mott.
- E-04, E-06, E-07, E-08: the inference that electrostatic disorder limits both channels, the SI statement that material quality is the main limit, the Hall-bar/Corbino agreement (one pair near the floor) and the outlook of further gains from passivation are not supported by direct measurements in this paper.
- Fig. 4c has an unlabelled point at Vg,min ≈ 0; the SI units in S5 are Gaussian but unstated; Ref. [62] duplicates Ref. [25]; Ref. [46] is cited without volume or page; there is no data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

- Opened in full text and supporting their use in this paper: [12] (C-001; also bears on I-4 and I-1), [46] (C-002; supports F-02 and supplies the alternative reading of λ, I-1), [44] (C-004), [55] (C-005).
- [36] (C-003) supports the puddle-hopping picture and the disorder statements, and also states that the activation energy reflects the gap only in the highest-temperature regime (I-3).
- Not read beyond the record (unverified): [19] (the multiprobe method, C-006), [21] (C-007), [43] (C-008), [50] (C-009). Statements that rest on them are marked Medium confidence.
- The remaining references were not opened; none was found with a record problem except the duplicate [62] of [25] and an unlocated identifier for [45].

## 7. Methods

Topics in brief (full text in `05_methods.md`): the multiprobe fit is well described but uses 4 or 8 configurations against 45 earlier and two devices were fitted differently; the helical identification of the fitted edge conduction is inherited, not tested here; the dielectric comparison has one device per stack and unmatched thickness; gate training is clearly described and its limits stated, but the "optimum" is chosen after the fact; the Corbino measurement is direct and sound, with an unstated thermal history; the activation-gap extraction lacks fit uncertainties and a stated factor of two; the hopping analysis reproduces from its inputs but does not distinguish Mott from ES; replication and device-to-device variation are not reported; no data or code statement.

## 8. What would settle the open questions

1. (Smallest set for I-1 and I-2) Several Hall bars per gate stack on one wafer, matched in thickness and processing, with edge λ from the same configuration set, and a Corbino or resolved-bulk measurement on each stack; plus a length-, field- or temperature-dependent test that the fitted edge is helical.
2. (I-4) λ(T) and σb(T) for a trained HfO₂ Hall bar from 4.2 K to 77–95 K, with training repeated at each temperature.
3. (I-3) Arrhenius fits with fit uncertainties, a labelled untrained point, a stated factor of two and a wider window; or a direct measure of the gap.
4. Fit uncertainties on TM and ρ0, the local activation energy W(T), and the ES inputs (κ, TES).
5. Stated thermal history of the Corbino disk; a second disk; contact resistance at 80–95 K.
6. A data and code availability statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Gate training increases λ by about 100 % and 77 %, reaching 7.8 µm | established (numbers reproduce; HfO₂ gain ± 40 percentage points) |
| B-04: HfO₂ gives longer edge backscattering lengths than SiO₂/Si₃N₄ | established in part (one pair of devices, dielectric not isolated) |
| C-04: Fourfold bulk gain at 4.2 K, gains to at least 80 K | established (one disk, best cycle, retrained at each temperature) |
| D-01: Bulk gap approximately unchanged | established in part (equal within 1–6 meV bars) |
| D-03: Low-temperature data consistent with VRH | established |
| E-01: Dielectric engineering and electrostatic control are complementary routes to simultaneously strengthen edge and bulk | established in part |
| E-02: The same, "even at elevated temperatures" | established in part |
| E-03: A promising route toward robust operation at 77 K and above | established in part (bulk gain shown; edge not measured above 4.2 K) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we compare in Figure 1 two six-probe Hall bars fabricated from the… | 2 | Partially Supported | Minor | High |
| A-02 | We first verify that bulk conduction is negligible near the charge… | 2 | Supported | none | Medium |
| A-03 | For diffusive helical edges, the backscattering length follows as λ… | 1 | Supported | none | Medium |
| A-04 | For the SiO₂/Si₃N₄ device, a single Ge reproduces all configuration… | 1 | Partially Supported | Minor | Medium |
| A-05 | The larger uncertainties for the HfO₂ device in Fig. 2(b) reflect a… | 1 | Unsupported | Minor | Medium |
| B-01 | Notably, the HfO₂ device exhibits a consistently lower peak resista… | 1 | Supported | none | High |
| B-02 | With successive training cycles, λ increases from (3.0 ± 0.4) to (5… | 2 | Supported | none | Medium |
| B-03 | Gate training increases these lengths by about 100 % for SiO₂/Si₃N₄… | 2 | Supported | none | Medium |
| B-04 | Replacing SiO₂/Si₃N₄ with HfO₂ as the gate dielectric yields longer… | 2 | Partially Supported | Major | Medium |
| B-05 | Importantly, HfO₂ exhibits longer backscattering lengths than SiO₂/… | 2 | Supported | none | Medium |
| B-06 | The nonmonotonic evolution of λ correlates closely with the hystere… | 2 | Partially Supported | Minor | Medium |
| B-07 | This common behavior points to two competing processes: one that im… | 2 | Unsupported | Minor | Medium |
| B-08 | For a given electrostatic disorder, a higher oxide permittivity, as… | 2 | Unsupported | Minor | Medium |
| C-01 | As can be seen, gate training increases the maximum bulk resistivit… | 2 | Supported | none | Medium |
| C-02 | At 4.2 K, the maximum bulk resistivity increases by approximately a… | 2 | Supported | none | Medium |
| C-03 | Gate training increases the maximum bulk resistivity by approximate… | 2 | Supported | none | Medium |
| C-04 | Corbino measurements reveal a fourfold higher maximum bulk resistiv… | 2 | Supported | none | Medium |
| D-01 | Importantly, the extracted bulk gap energy remains approximately un… | 2 | Partially Supported | Major | Medium |
| D-02 | These observations are consistent with a rearrangement of trapped c… | 2 | Partially Supported | Minor | Medium |
| D-03 | Low-temperature data are consistent with variable-range hopping | 2 | Supported | none | Medium |
| D-04 | well described by two-dimensional Mott variable-range hopping | 2 | Partially Supported | Minor | High |
| D-05 | Compared with the untrained down-sweep (TM ≈ 97 K, ρ₀ ≈ 2.1 h/e²),… | 2 | Supported | none | Medium |
| D-06 | The increase in the resistivity prefactor ρ₀ further contributes to… | 1 | Supported | none | Medium |
| D-07 | For Mott hopping, assuming that the density of localized states nea… | 2 | Supported | none | Medium |
| D-08 | For ES hopping, assuming a given effective dielectric constant yiel… | 1 | Cannot Evaluate | Minor | Low |
| D-09 | This comparison may favor a picture of charge-carrier hopping betwe… | 2 | Partially Supported | Minor | Medium |
| D-10 | the observed increase may reflect a reduction of the localization l… | 2 | Partially Supported | Minor | Medium |
| D-11 | without a corresponding change in the extracted gap, consistent wit… | 2 | Partially Supported | Minor | Medium |
| E-01 | We demonstrate that dielectric engineering and electrostatic contro… | 2 | Partially Supported | Major | High |
| E-02 | Our results establish dielectric engineering and electrostatic gate… | 2 | Partially Supported | Major | High |
| E-03 | offering a promising route toward robust operation at 77 K and above. | 3 | Partially Supported | Major | Medium |
| E-04 | electrostatic disorder plays an important role in limiting both tra… | 2 | Partially Supported | Minor | Medium |
| E-05 | The sample with the smaller calculated inverted gap of 30 meV exhib… | 1 | Supported | none | Medium |
| E-06 | the main limiting factor to at least achieve the quantum spin Hall… | 2 | Unsupported | Minor | Medium |
| E-07 | On the same wafer, the multiprobe analysis of the Hall bar agrees w… | 1 | Partially Supported | Minor | Medium |
| E-08 | suggesting that further gains may be achievable through improved di… | 1 | Unsupported | Minor | Medium |
| F-01 | Previous studies have demonstrated that gate training can enhance e… | 1 | Supported | none | Medium |
| F-02 | Dual-gate electric-field tuning has also been shown to suppress par… | 1 | Supported | none | High |
| F-03 | Similarly, dielectric screening can weaken electron–electron intera… | 1 | Supported | none | Medium |
| F-04 | Residual bulk conduction and finite edge backscattering lengths lim… | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [12] M. Meyer et al., Quantum spin Hall effect in III-V semiconductors at elevated temperatures, Sci. Adv. 11, eadz2408 (2025); arXiv:2509.22185 | full_text | confirmed |
| C-002 | [46] M. Meyer et al., Electrostatic control enables robust helical edge-channel transport in III-V quantum spin Hall insulators, Phys. Rev. B (2026); arXiv:2607.19051 | full_text | confirmed |
| C-003 | [36] Y. Huang et al., Conductivity of two-dimensional narrow gap semiconductors subjected to strong Coulomb disorder, Phys. Rev. B 105, 054206 (2022) | full_text | confirmed |
| C-004 | [44] M. Meyer et al., Voltage control of the quantum scattering time in InAs/GaSb/InAs trilayer quantum wells, New J. Phys. 25, 023035 (2023); arXiv:2205.04828 | full_text | confirmed |
| C-005 | [55] J. Jia et al., Tuning the many-body interactions in a helical Luttinger liquid, Nat. Commun. 13, 6046 (2022); arXiv:2209.10422 | full_text | confirmed |
| C-006 | [19] S. Benlemqwanssa et al., Multiprobe analysis ..., Phys. Rev. Appl. 22, 064059 (2024) | metadata | unverified |
| C-007 | [21] L. Lunczer et al., Approaching Quantization ... through Gate Training, Phys. Rev. Lett. 123, 047701 (2019) | metadata | unverified |
| C-008 | [43] P. Shekhar et al., Low-Temperature Atomic Layer Deposition of Hafnium Oxide for Gating Applications, ACS Appl. Mater. Interfaces 14, 33960 (2022) | metadata | unverified |
| C-009 | [50] K. F. Albertin and I. Pereyra, Study of PECVD SiOxNy films ..., Microelectron. Eng. 77, 144 (2005) | metadata | unverified |

## Appendix C: Limits of this review

- References [19], [21], [43], [50] could not be read beyond their bibliographic records (paywalled; no open copy found), so the original description of the multiprobe method and the permittivity values used in the paper are unchecked; statements resting on them are marked Medium confidence. Other cited works ([1]–[11], [13]–[18], [20], [22]–[35], [37]–[42], [45], [47]–[49], [51]–[54], [56]–[63]) were not opened.
- No raw data or fitting code were available; values were read from figures rendered at 300 dpi with the reading uncertainties stated, and quantities derived from them are labelled as my calculations.
- The estimates of induced charge, bulk-to-edge conductance and screening factors are order-of-magnitude calculations from the paper's own numbers with stated assumptions, not measurements.
- The review covers arXiv v1 only; the Supporting Information is part of that file.
