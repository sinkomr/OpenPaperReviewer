# Review of "Designing Magnetic Topological Insulator Trilayers for Highly-Efficient Spin-Orbit Torque Switching"

| | |
|---|---|
| Paper | arXiv:2605.21297v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of the published version) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material is not with arXiv v1. It was read from the open-access published version (Nano Lett. 26, 7833; PMC13281699); it may differ from what v1 referred to.

## 1. Summary

The paper reports current-pulse switching in four Cr-doped (Bi,Sb)2Te3 heterostructures, (043), (343), (342) and (340), on SrTiO3, and concludes that substrate charging makes the chemical potential unequal on the two surfaces and that this is the origin of the large switching ratio. The switching itself is well shown: it vanishes at zero in-plane field, reverses with current and field, and changes sign between stacks, with ratios of about 70, 68, 16 and 29 %. Charging on pulsing is shown for a (343) device and is nearly absent in one InP-grown control. The mechanism is not isolated: the InP control switches as well, no surface chemical potential is measured, and the argument against a growth-order origin rests on two loops said to be nearly identical that differ visibly. The single most important reason for narrowing the conclusions is that nothing tunes the top-bottom asymmetry independently and follows the switching with it.

**In plain language.** Electric pulses can flip the magnetization of these very thin films, and the paper shows that convincingly at 2 kelvin. It says the reason is electric charge that builds up in the supporting crystal and affects the bottom of the film more than the top. That is a reasonable idea, but the measurements do not prove it. A control film on a different crystal also flipped.

## 2. What the paper establishes

- Trilayers (343) and (342) show the quantum anomalous Hall regime at 2 K, close to quantization; bilayers do not (A-04, A-06).
- Pulsed-current switching that is zero without in-plane field, odd in current and field, and of opposite polarity between the two groups of stacks (B-04, B-05, B-07), with the four reported ratios for the devices measured (B-03, C-10).
- Pulsing changes the electrostatic state of the STO-grown (343) device strongly, and of the InP-grown control very little (C-01).
- The torque picture and symmetries used are standard (B-08, B-09), and the protocol is clear (B-01, B-10).

Done well: field dependence mapped finely for all four stacks, an inverted bilayer pair, a substrate control, and an open data deposit.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Substrate charging and chemical-potential asymmetry are not isolated as the cause (E-01, E-02, C-05, C-09)

The InP-grown (343) control, which does not charge, switches with plateaus of about +/-3 to +/-5 kOhm against 20.8 kOhm (SI Fig. S3b), a fraction near 0.2; the STO-grown (343) device at the same kind of gate setting reaches about 0.4-0.5 and 0.68 at -20 V. This fits "charging enhances", not "charging governs", and the comparison is unmatched (top gate, smaller pulses, different field). No surface Fermi level is measured; the paper says the charging is difficult to characterize directly (p.9). Fig. 4b-e compare two films under a static back gate, which does not measure pulse-induced charge. Yasuda et al. switched a Cr-doped TI bilayer on InP with a fraction near 0.4 [C-007]. A dual-gate sweep of the asymmetry, including through zero, would decide it.

#### I-2: The growth-order alternative is set aside on loops that differ (C-08)

At Vg0 the (043) and (340) loops saturate at about 3.1 and 4.0 kOhm, have coercive fields of about 0.027 and 0.036 T, and (340) has a kink that (043) lacks (Fig. 4b-e). They are not nearly identical. The gaps are smaller than at -100 V and the coercive-field order reverses there, so a fixed offset is unlikely to be the whole story. Still, growth-order differences, reported for such bilayers on InP [C-004], are not excluded.

#### I-3: Charging of all four stacks toward holes is not shown (C-03)

Direct before-and-after data exist only for (343), started at Vg0 (SI Figs. S1, S2). Post-pulse values in Fig. 2 lie below equilibrium values at the same gate for (043), (343) and (342), but above for (340) (SI Figs. S4-S7, read approximately). The statement also covers electron-doped starts and later stability, for which nothing is shown.

#### I-4: The trends with doping are small and unreplicated, and gate tuning is not displayed (C-12, E-03)

Fig. 4f-i give one value per state, no gate voltages and no spread. For (340), Fig. 2 gives 28.9 % at 215.7 Ohm and Fig. 4i about 25 % at about 210 Ohm, a difference equal to the whole (340) trend. No switching ratio is plotted against gate voltage, although the abstract says gate voltage tunes polarity and efficiency; polarity is never changed by gate. The text implies that gating set the Fig. 4 states (p.9-10) without giving values. Tuning by stack design and in-plane field is shown.

#### I-5: Interlayer coupling is not measured (D-01)

The explanation rests on the switching results it explains. No minor loop or spacer series is shown, and unequal opposite torques acting on independently switching layers could give the same pattern.

#### I-6: Chirality switching is shown as sign reversal short of quantization (E-04)

One (343) device goes from +22.9 kOhm to -16.3 kOhm (0.63 h/e2, rho_xx about 14.5 kOhm) after pulses and a gate cycle (SI Fig. S2). The main switching data sit at 0.2-2.6 kOhm, outside the quantum anomalous Hall regime. The authors' earlier work shows near-quantized reversed states at 20 mK [C-001], which supports the capability, not these devices at 2 K.

## 4. Minor and cosmetic points

- No structural evidence for "precisely controlled layer thicknesses" (A-01).
- The (043) Hall angle is 11.6 deg from the stated resistivities, not 11.3 deg (A-05, cosmetic).
- The (342) kink is attributed to anisotropy without measurement; (340) shows a similar one (A-07).
- Weakened anisotropy of the 2 QL layer is not measured; the (342) coercive field is not below that of (343), and 16.0 % and 28.9 % differ by a factor of 1.8 (D-02).
- Stability "after the first current pulse" is not shown (B-02).
- The high-field decline attributed to tilting is not tested (B-06).
- "Ferromagnetism enhanced" holds for coercivity; Hall amplitude falls (C-06). The (340) coercive field does not saturate (C-07).
- Lower rho_yx(0) means lower Fermi level only on the hole side (C-11). InP control is one device (C-04). Current shunting in (340) is not tested (C-13).
- "Remain elusive" omits that the cited earlier work proposed post-pulse asymmetry [C-001] (E-05).
- No current density, torque efficiency or energy figure supports "energy-efficient" devices (E-06).
- The SI gives a Curie temperature of about 35 K against loops whose hysteresis is gone by about 14 K (Methods, Topic 1).
- Reference 7 swaps given and family names (reference triage).

## 6. References

Reference 6 supports the demonstration it is cited for and already proposes the asymmetry mechanism (ref_6). References 36, 42 and 44 support their use (ref_36, ref_42, ref_44). Reference 35 supports STO back-gating, not a pulse-induced asymmetry (ref_35). Reference 43 could be read only as an abstract and could not be judged (ref_43). Relevant work not cited in v1: Yasuda et al. [C-007] and Fan et al. [C-008].

## 7. Methods

The switching protocol and symmetry tests are sound (Topic 1). The reference state used for normalization is only partly defined (Topic 2). The controls are well chosen but not matched (Topic 3). There is no replication or uncertainty (Topic 4). Data are openly deposited [C-011] (Topic 5).

## 8. What would settle the open questions

1. Dual-gate devices: switching ratio against top-bottom potential difference at fixed density, through zero. (Smallest set for I-1, with item 2.)
2. Matched STO and InP (343) devices, same gating, pulse range and field optimization, several of each.
3. Before-and-after gate traces for all four stacks, from neutral and electron-doped starts.
4. Repeat loops with spread, reporting Delta rho_yx, rho_yx(0) and gate voltage.
5. Several (043) and (340) devices, to size growth-order and device-to-device variation.
6. Anisotropy fields of 2 QL and 3 QL layers; a spacer-thickness series.
7. Quantization of both chiralities after switching in these devices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: four switching ratios | established |
| B-07: SOT drives the switching | established |
| E-01: charging governs switching and chirality reversal | established in part |
| E-02: asymmetry is the origin of the large ratio | established in part |
| E-03: tuned by design, gate and in-plane field | established in part |
| E-04: asymmetry enhances ratio, enabling chirality switching | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth quality and thickness control | 1 | Partially Supported | Minor | Medium |
| A-02 | Heavily doped layers are trivial insulators | 1 | Supported | none | Medium |
| A-03 | Composition set near neutrality | 1 | Supported | none | High |
| A-04 | QAH state in the trilayers at 2 K | 1 | Supported | none | High |
| A-05 | Bilayer Hall values | 1 | Partially Supported | Cosmetic | High |
| A-06 | Reduced Hall signal from the ungapped surface | 1 | Supported | none | Medium |
| A-07 | Kink attributed to weaker anisotropy | 2 | Unsupported | Minor | Medium |
| B-01 | Pulse and read protocol | 1 | Supported | none | High |
| B-02 | Charged and stable after the first pulse | 2 | Unsupported | Minor | High |
| B-03 | Four switching ratios | 2 | Supported | none | Medium |
| B-04 | Polarity reversal between stacks | 1 | Supported | none | High |
| B-05 | Field dependence of the ratio | 1 | Supported | none | High |
| B-06 | Decline attributed to tilting | 2 | Unsupported | Minor | Medium |
| B-07 | SOT drives the switching | 1 | Supported | none | High |
| B-08 | Interfacial spin accumulation | 1 | Supported | none | Medium |
| B-09 | Torque symmetries | 1 | Supported | none | High |
| B-10 | Measurement circuit | 1 | Supported | none | High |
| C-01 | Charging originates from STO | 2 | Supported | none | Medium |
| C-02 | Same effect causes gate hysteresis | 1 | Supported | none | Medium |
| C-03 | All stacks charge toward holes and stay | 2 | Partially Supported | Major | Medium |
| C-04 | No charging on InP | 2 | Partially Supported | Minor | High |
| C-05 | Bottom layer charges more strongly | 2 | Unsupported | Major | Medium |
| C-06 | Gate control of ferromagnetism | 1 | Partially Supported | Minor | Medium |
| C-07 | Coercive field saturation values | 1 | Partially Supported | Minor | High |
| C-08 | Loops nearly identical, so not growth | 2 | Contradicted | Major | Medium |
| C-09 | Bottom layer more charged, larger ratio | 2 | Unsupported | Major | Medium |
| C-10 | Inverted bilayers switch unequally | 1 | Supported | none | Medium |
| C-11 | Hall value as a doping proxy | 1 | Partially Supported | Minor | High |
| C-12 | Ratio trends with doping | 2 | Partially Supported | Major | Medium |
| C-13 | Current shunting in (340) | 2 | Unsupported | Minor | Medium |
| D-01 | Interlayer coupling explains the pattern | 2 | Unsupported | Major | Medium |
| D-02 | Top layer dominates in (342) | 2 | Unsupported | Minor | Medium |
| E-01 | Charging governs the switching | 2 | Partially Supported | Major | Medium |
| E-02 | Asymmetry is the origin of the large ratio | 2 | Partially Supported | Major | Medium |
| E-03 | Tuning by design, gate and field | 2 | Partially Supported | Major | Medium |
| E-04 | Enhanced ratio enables chirality switching | 2 | Partially Supported | Major | High |
| E-05 | Mechanism remained elusive | 2 | Partially Supported | Minor | Medium |
| E-06 | Path to efficient QAH logic and memory | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. Yuan et al., Electrical switching of the edge current chirality in quantum anomalous Hall insulators, Nature Materials 23, 58 (2024) | full_text | confirmed |
| C-002 | Y.-F. Zhao et al., Tuning the Chern number in quantum anomalous Hall insulators, Nature 588, 419 (2020) | full_text | confirmed |
| C-003 | C.-Z. Chang et al., Observation of the quantum anomalous Hall insulator to Anderson insulator quantum phase transition and its scaling behavior, Physical Review Letters 117, 126802 (2016) | full_text | confirmed |
| C-004 | R. Yoshimi et al., Quantum Hall states stabilized in semi-magnetic bilayers of topological insulators, Nature Communications 6, 8530 (2015) | full_text | confirmed |
| C-005 | X. Kou et al., Manipulating surface-related ferromagnetism in modulation-doped topological insulators, Nano Letters 13, 4587 (2013) | abstract | confirmed |
| C-006 | J. Chen et al., Gate-voltage control of chemical potential and weak antilocalization in Bi2Se3, Physical Review Letters 105, 176602 (2010) | full_text | confirmed |
| C-007 | K. Yasuda et al., Current-nonlinear Hall effect and spin-orbit torque magnetization switching in a magnetic topological insulator, Physical Review Letters 119, 137204 (2017) | full_text | confirmed |
| C-008 | Y. Fan et al., Electric-field control of spin-orbit torque in a magnetically doped topological insulator, Nature Nanotechnology 11, 352 (2016) | full_text | confirmed |
| C-009 | A. Manchon et al., Current-induced spin-orbit torques in ferromagnetic and antiferromagnetic systems, Reviews of Modern Physics 91, 035004 (2019) | full_text | confirmed |
| C-010 | L.-J. Zhou et al., Designing Magnetic Topological Insulator Trilayers for Highly Efficient Spin-Orbit Torque Switching, Nano Letters 26, 7833 (2026), with Supporting Information | full_text | confirmed |
| C-011 | L. Zhou, Dataset for Designing Magnetic Topological Insulator Trilayers for Highly-Efficient Spin-Orbit Torque Switching, Zenodo (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- SI read from the published version, not a v1 attachment.
- References 6, 35, 36, 42, 44, and Yasuda, Fan and Manchon, read as arXiv preprints; reference 43 as abstract only.
- The Zenodo .opju data were not opened; Maintext.zip was rate-limited on download. Values come from figures, with the reading uncertainty stated.
- Most other references were checked for their record only.
- No person has checked this review.
