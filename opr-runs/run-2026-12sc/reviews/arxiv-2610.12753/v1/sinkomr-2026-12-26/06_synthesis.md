# Review of "Nonlocal Josephson coupling and current redistribution in a large-area graphene multiterminal Josephson junction"

| | |
|---|---|
| Paper | arXiv:2610.12753v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a six-terminal graphene Hall bar with superconducting contacts (3 µm × 6 µm) in which the voltage between the two inner probes falls with rising current just after switching: a negative differential longitudinal resistance (NDLR). That observation is well established, by ac and dc data and against gate, temperature and field. A resistor-and-junction network reproduces it, and the review's own reimplementation confirms that the non-neighbour normal conductances are what make it appear. The account of which regions switch when is not right as written: the paper's own Fig. 1(e,f) shows the drain-side 3–4 region resistive from the first switching current, where the text and model say it stays superconducting. The model favours non-neighbour Josephson coupling, but does not reproduce the measured switching order. Data for the control devices and the other five devices are not available.

**In plain language.** A small graphene chip with several superconducting contacts shows an unusual effect: pushing more current through it makes one internal voltage go down. The effect is real in the data. The explanation is broadly plausible but its detailed step-by-step picture disagrees with one of the measured voltages. Some supporting experiments are mentioned but not shown.

## 2. What the paper establishes

- A multiterminal graphene junction carrying supercurrent across 6 µm with sequential switching of its regions (A-01, A-02, E-05).
- A pronounced NDLR in the inner four-probe voltage and none in the 1–4 voltage, seen in dV/dI and dc V (A-03, A-04, A-07), on both doping sides and smoothly with density (B-02, B-04).
- The NDLR onset follows the source-side (1–2) switching, at zero field and against field (D-03, D-04; A-05 in part).
- An RSJ network reproduces the NDLR qualitatively (C-05).
- In that network the non-neighbour normal conductances redistribute current and produce the NDLR; a strictly neighbour-only network does not (C-08, C-10, C-11).
- A conductance matrix whose largest element is 1–4 and smallest 2–3 and 5–6, as expected for near-ballistic transport (C-02, C-03).
- No interference period matching the full device area (D-01).

Showing dc voltages for all three series segments is a strength: it is what allows the switching order to be checked.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The drain-side region is resistive where the text says it is superconducting (C-07, D-10, D-02)

In Fig. 1(d,f) the voltages V23, V34 and V14 leave zero together at 0.53–0.54 µA. V34 is 2.3, 3.1 and 7.3 µV at 0.54, 0.55 and 0.59 µA, while V12 stays near zero until about 0.58 µA; From 0.55 µA up, V12+V23+V34 equals V14 within 0.3 µV. The text says that just above the first switching current the junctions near both ends remain superconducting, and that V12 and V34 remain zero. That is the behaviour of the symmetric model, not of the device. It also removes the argument that the inner zero-resistance boundary reflects the central region alone. The measured order is 2–3 with 3–4, then 1–2.

![Voltages against bias current near switching](figures/fig1_switching_order.png)

*V34 (drain side) rises together with V23 at about 0.53 µA; V12 only near 0.59 µA. Redrawn from the plot paths of Fig. 1(d,f) of Zhang et al., arXiv:2610.12753v1, CC BY 4.0; V23 divided by the plotted factor 3, zero offsets removed, range cropped.*

Resolution: an asymmetric network compared with all four voltages, and a V34 field map.

#### I-2: What the model shows about nonlocal Josephson coupling is narrower than the abstract says (C-06, C-04)

The reimplementation reproduces the sign and position of the simulated NDLR, so that claim stands as a qualitative one (C-05). It also shows: between first switching and about 0.6 µA the model forces V23 = V14, while the data differ by up to about 10 µV; the model's high-bias dV14 is 0.080 kΩ against 0.057 measured; with non-neighbour critical currents set to zero, the best-fitting networks lose V23 altogether above 0.62 µA, unlike the data, and fit worse (rms 5.9 against 3.5 µV); yet quite different critical-current sets fit (one reaches 2.2 µV), so individual couplings are not determined. Established: non-neighbour supercurrents improve an RSJ description. Not established: that the modelled switching sequence is the real one, or that every pair of terminals is Josephson coupled. The paper says a complete quantitative model is missing (Sec. III); the abstract's statement that nonlocal Josephson coupling determines the sequence does not carry that limit.

Resolution: fit all four voltages with an asymmetric network, or measure supercurrent between chosen non-adjacent pairs.

#### I-3: Controls and replication are described but not shown (C-13, C-14, C-15, B-10)

The segmented-channel device, the long-lead device and five further devices are said to be in an SI that is neither in the PDF nor on arXiv. These are the most direct tests of the network origin and of generality. They may well show what is stated.

Resolution: post the SI with traces for all seven devices mentioned beyond the main one.

#### I-4: The two-mode decomposition of the field dependence is not determined by the data (D-07, D-09)

One Gaussian fits the central lobe of Fig. 4(e) as well as the plotted 0.2 sinc + 0.8 Gaussian (rms 0.026 and 0.025 of Ic(0)); refitting the Gaussian width, any mode-1 weight from 0 to 0.5 describes the data to 3 % or better. The two boundaries in Fig. 4(b,c) do have different shapes, but two distinct effective areas are not shown: both first nodes are near 0.35 mT.

Resolution: state the fit forms and criterion, give intervals on w1, and test against one-component forms.

## 4. Minor and cosmetic points

- "∼8 µV at ∼0.5 µA" (A-08): the device is superconducting at 0.5 µA; the window is 0.58–0.70 µA.
- The NDLR onset is about 35 nA below the dV14 peak it is said to coincide with (A-05).
- The source/drain asymmetry is put down to inhomogeneity without a test (A-06).
- Onset density: switching features are visible below 0.3×10¹² cm⁻² (B-01).
- No sweep direction or reverse sweep for the hysteresis statement (B-05).
- At 0.6 K the NDLR is at the colour resolution (B-06).
- Fig. 2(f): neither curve's formula is given; the short-ballistic curve ends at 0.60 K and lies below the data (B-07, B-08).
- The 0.64 K estimate drops a prefactor that would lower it about fourfold, and is an impurity-limited formula (B-09).
- The plotted conductance matrix overestimates measured resistances by 20–40 % (C-01).
- "Redistributes away from 2–3" holds for the 1–2 switching (C-09).
- The fit criterion for Ic is not given (C-12).
- A Fraunhofer node does not test the need for several coupled pairs (D-05).
- Cited junctions reach about 2 µm, not 6 µm (E-02); non-adjacent coupling in compact graphene junctions was already reported [C-001] (E-01).
- Outlook claims about applications and correlated states are untested (E-03, E-04).
- Other devices' environments are not shown (B-11).
- Not cited: Kedves et al. on self-heating in a graphene multiterminal junction [C-012].

## 6. References

Eleven cited works and one uncited work were read as arXiv copies. Pedersen, Jang, Draelos, Bobkov and Polevoy support their use. Borzenets and Calado support micron-scale but not 6 µm supercurrent; Courtois and Shcherbakova bear on self-heating but do not show that missing hysteresis excludes it; Beenakker supports the minigap scaling only as an order of magnitude; Chiodi's Gaussian decay is for diffusive narrow wires. The remaining references were checked for their record only.

## 7. Methods

Transport data are presented with both ac and dc voltages and are internally consistent. Gaps: sweep direction, excitation and Fig. 1 density unstated; conductance matrix not tabulated; model compared with two of four voltages and not with simpler networks; fit forms for Fig. 2(f) and 4(e) unstated; SI, data and code absent.

## 8. What would settle the open questions

1. SI data for the control devices and the other devices (smallest set for I-3).
2. Network fit to V14, V12, V23 and V34 with asymmetric parameters, with and without non-neighbour Ic (I-1, I-2).
3. Reverse source and drain to test the asymmetry.
4. Field maps of V34; model comparison for Ic(B) (I-4).
5. Up/down sweeps and stated formulas for Ic(T).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: pronounced NDLR in the four-probe response | established |
| A-04: none in two-terminal measurements | established |
| C-04: nonlocal coupling between all pairs | established in part |
| C-05: network reproduces the NDLR | established (qualitatively) |
| C-06: nonlocal Josephson coupling determines switching sequence | established in part |
| C-08: nonlocal normal conductance redistributes current | established |
| D-03: NDLR follows source-side switching | established |
| D-09: multiple interference modes with distinct areas | established in part |
| E-05: coupled multiterminal Josephson network | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The Josephson Hall bar device consists of a six-terminal monolayer gra… | 1 | Supported |  | High |
| A-02 | The evolution of the measured voltage reveals multiple switching featu… | 1 | Supported |  | High |
| A-03 | Our key observation is a pronounced negative differential longitudinal… | 2 | Supported |  | High |
| A-04 | while no such feature appears in two-terminal measurements. | 1 | Supported |  | High |
| A-05 | The onset of NDLR in dV23 /dI14 coincides with the switching of the so… | 1 | Partially Supported | Minor | High |
| A-06 | The slight difference between the source-side and drain-side switching… | 1 | Unsupported | Minor | Medium |
| A-07 | The four-probe differential resistance becomes negative over a finite … | 1 | Supported |  | High |
| A-08 | The associated voltage scale is small (∼8 µV at ∼0.5 µA) and dissipate… | 1 | Partially Supported | Minor | High |
| B-01 | On the electron-doped side, supercurrent emerges above a carrier densi… | 1 | Partially Supported | Minor | Medium |
| B-02 | On the hole-doped side, the NDLR is likewise observed, although the ov… | 1 | Supported |  | High |
| B-03 | due to the presence of p–n barriers in the graphene near the contacts | 1 | Supported |  | Medium |
| B-04 | Across the full gate range, the NDLR evolves smoothly with carrier den… | 1 | Supported |  | Medium |
| B-05 | The I–V characteristics exhibit no measurable hysteresis, indicating t… | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | Moreover, the effect persists up to 0.6 K, exceeding half of the super… | 1 | Partially Supported | Minor | Medium |
| B-07 | The observed dependence is most consistent with a junction in or near … | 2 | Partially Supported | Minor | Medium |
| B-08 | This interpretation further suggests that the induced minigap is compa… | 2 | Unsupported | Minor | Medium |
| B-09 | In that case, the characteristic minigap may be estimated as Egap = ℏv… | 1 | Partially Supported | Minor | High |
| B-10 | Despite device-to-device variations in superconducting contact materia… | 2 | Cannot Evaluate | Major | High |
| B-11 | this mechanism is unlikely here, as we have fabricated devices with di… | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | we built a conductance-network model that reveals substantial nonlocal… | 2 | Partially Supported | Minor | Medium |
| C-02 | the strongest conduction channel corresponds to nonlocal coupling betw… | 1 | Supported |  | Medium |
| C-03 | This is consistent with a predominantly ballistic transport picture, i… | 1 | Supported |  | Medium |
| C-04 | We show that this enlarged structure supports nonlocal coupling betwee… | 2 | Partially Supported | Major | Medium |
| C-05 | We reproduce the NDLR response with a network containing the interplay… | 2 | Supported |  | High |
| C-06 | nonlocal Josephson coupling, which determines the switching sequence o… | 2 | Partially Supported | Major | Medium |
| C-07 | Just above Isw , the central junction along the 2–3 link switches to a… | 2 | Contradicted | Major | High |
| C-08 | nonlocal normal-state conductance, which redistributes current after d… | 2 | Supported |  | Medium |
| C-09 | This additional switching redistributes the current away from the 2–3 … | 2 | Partially Supported | Minor | Medium |
| C-10 | the NDLR is inconsistent with a nearest-neighbor-only connectivity mod… | 2 | Supported |  | Medium |
| C-11 | The simulations qualitatively reproduce the essential experimental fea… | 1 | Supported |  | High |
| C-12 | The critical currents in each link Ic,ij were chosen to best reproduce… | 1 | Cannot Evaluate | Minor | Medium |
| C-13 | the graphene channel is fully segmented by two intermediate supercondu… | 2 | Cannot Evaluate | Major | High |
| C-14 | we increased the distance of the source and drain electrodes from the … | 2 | Cannot Evaluate | Major | High |
| C-15 | These results support the interpretation that the observed NDLR origin… | 2 | Cannot Evaluate | Major | High |
| D-01 | No Fraunhofer periodicity corresponding to the full lithographic area … | 1 | Supported |  | High |
| D-02 | reveals a zero-resistance contour that coincides with the zero-resista… | 2 | Partially Supported | Major | High |
| D-03 | the onset and evolution of the negative differential longitudinal resi… | 2 | Supported |  | High |
| D-04 | the NDLR vanishes at the Fraunhofer node, where the supercurrent of th… | 1 | Supported |  | Medium |
| D-05 | This further supports that supercurrent-carrying channels between mult… | 2 | Unsupported | Minor | Medium |
| D-06 | Mode 1 (Ic,1 (B)) exhibits a conventional sinc-like Fraunhofer depende… | 1 | Supported |  | Medium |
| D-07 | with w1 = 0.2 and w2 = 0.8, indicating that the inner/global switching… | 2 | Unsupported | Major | High |
| D-08 | Such a response can arise from ensemble averaging over long Andreev tr… | 1 | Supported |  | Medium |
| D-09 | The magnetic-field dependence further reveals multiple interference mo… | 2 | Partially Supported | Major | Medium |
| D-10 | In contrast, V12 and V34 remain zero, indicating that the 1−2 and 3−4 … | 2 | Contradicted | Major | High |
| E-01 | in conventional MTJJs, superconducting transport is often dominated by… | 1 | Partially Supported | Minor | Medium |
| E-02 | The monolayer graphene normal region, with its long mean free path, ca… | 1 | Partially Supported | Minor | High |
| E-03 | Our results highlight the potential of the emergent NDLR for character… | 1 | Unsupported | Minor | Medium |
| E-04 | Further, this Josephson Hall bar geometry provides a platform for expl… | 1 | Unsupported | Minor | Low |
| E-05 | we demonstrated that a large graphene Hall bar can operate as a multit… | 1 | Supported |  | High |
| E-06 | Multiterminal Josephson junctions (MTJJs) extend conventional two-term… | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. W. Draelos et al., Supercurrent flow in multiterminal graphene Josephson junctions, Nano Lett. 19, 1039 (2019) | full_text | confirmed |
| C-002 | C. W. J. Beenakker, Andreev billiards, Lect. Notes Phys. 667, 131 (2005) | full_text | confirmed |
| C-003 | F. Chiodi et al., Geometry-related magnetic interference patterns in long SNS Josephson junctions, Phys. Rev. B 86, 064510 (2012) | full_text | confirmed |
| C-004 | I. V. Borzenets et al., Ballistic graphene Josephson junctions from the short to the long junction regimes, Phys. Rev. Lett. 117, 237002 (2016) | full_text | confirmed |
| C-005 | V. E. Calado et al., Ballistic Josephson junctions in edge-contacted graphene, Nat. Nanotechnol. 10, 761 (2015) | full_text | confirmed |
| C-006 | S. Jang et al., Engineering superconducting contacts transparent to a bipolar graphene, Nano Lett. 24, 15582 (2024) | full_text | confirmed |
| C-007 | H. Courtois et al., Origin of hysteresis in a proximity Josephson junction, Phys. Rev. Lett. 101, 067002 (2008) | full_text | confirmed |
| C-008 | N. F. Pedersen et al., Negative differential resistance in Josephson junctions coupled to a cavity, Physica C 503, 178 (2014) | full_text | confirmed |
| C-009 | K. B. Polevoy et al., Multiterminal quasi-ballistic Josephson effect in monocrystalline gold, Phys. Rev. Lett. (2026) | full_text | confirmed |
| C-010 | G. A. Bobkov et al., Theory of planar quasiballistic Josephson junctions, Phys. Rev. B (2026) | full_text | confirmed |
| C-011 | A. V. Shcherbakova et al., Fabrication and measurements of hybrid Nb/Al Josephson junctions and flux qubits with pi-shifters, Supercond. Sci. Technol. 28, 025009 (2015) | full_text | confirmed |
| C-012 | M. Kedves, T. Pápai, G. Fülöp et al., Self-heating effects and switching dynamics in graphene multiterminal Josephson junctions, arXiv:2402.07831 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary information was not available (not in the PDF, no arXiv ancillary files; no published version found).
- Cited sources were read as arXiv copies; published versions were not opened. References not listed in Appendix B were checked for record only; [25] was not found by the lookup and [46] has no identifier.
- The test that removes nonlocal conductances from the model is crude (no refit), and the local-only parameter grid is coarse.
- Values from line plots come from vector paths; map values from embedded images and colour bars.
- The network calculation is the review's own, uses conductances read from line widths, omits noise, capacitance and heating, and its parameter search does not guarantee a global optimum.
- No raw data or code are available.
