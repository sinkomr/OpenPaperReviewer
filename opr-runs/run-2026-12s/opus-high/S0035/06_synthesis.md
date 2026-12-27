# Review of "Two-dimensional Thyristor"

| | |
|---|---|
| Paper | arXiv:2611.30748, version v1 (23 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Several textbook-level sources the review mentions as standard practice (paper refs [18], [19], [26], [28], [35], [39]) and ref. [38] were not opened and are marked unverified; no verdict of Contradicted or severity of Critical rests on them, and where a Major finding mentions them (B-03, C-01, D-01) it is only for a textbook definition, while its argument rests on the paper's own data. Phase 7 verification was done by a separate agent in a fresh context (`07_verification.md`).

## 1. Summary

The paper reports a lateral WSe2–MoSe2–WSe2–MoSe2 (PNPN) device grown by sequential edge epitaxy that shows thyristor-like S-shaped current–voltage curves, with a forward blocking voltage up to ≈ 183 V, gate-, temperature- and light-controlled breakover, and avalanche-initiated switching with a Miller exponent n = 32. What holds: the heterostructure exists (A-01), the devices reproducibly show forward blocking and snapback with the bistable S-shaped characteristic (B-01, B-02), and positive gate bias, temperature (at positive gate bias) and illumination lower the breakover voltage across devices (D-01 in part, E-02, F-01, F-02). What does not hold as written: the 183 V figure is a single-device maximum far above the paper's own device statistics (45–86 V), and the "~1 MV/cm across 1.2 nm" links voltage to thickness when the field the paper actually computes is lateral (B-04, B-05); the n = 32 fit cannot come from the 183 V device and its meaning is overstated (C-03–C-05); latching is inferred from a current-forced test rather than demonstrated (B-03); and the ON-state curves of three panels attributed to gate voltage, slew rate and temperature coincide within about 0.2 V (D-01, D-04, E-01). The most important reason the headline is narrowed rather than confirmed is that the measurements needed to separate PNPN regenerative switching from other S-type mechanisms — single-junction controls, voltage-biased switching, and an avalanche signature in the headline device — are not shown.

**In plain language.** The authors grew a one-molecule-thick strip of alternating semiconductor materials and made a switch from it that behaves like a thyristor, a component that blocks current until a threshold and then switches on. The switching is real and repeatable, and light, heat and a control electrode all shift the threshold. But the most impressive number (183 V) comes from one exceptional device, the claim that the switch "latches" was tested in a way that cannot show latching, the analysis said to prove an avalanche mechanism uses data from a different voltage range, and three figures that should show different experiments share the same curves.

## 2. What the paper establishes

- **The material.** Lateral MoSe2/WSe2 multijunction crystals grown by the cited one-pot water-assisted route, with lattice-continuous interfaces in HAADF-STEM, and devices patterned across four alternating domains (A-01, A-02; [C-004]).
- **Thyristor-like S-curves.** Forward blocking, a negative-resistance branch and a low-voltage ON branch appear in many panels and in device statistics over roughly 5–20 devices per condition (B-01). Current-source tracing of the S-curve is the right way to measure it.
- **Bistable characteristic.** Blocking and ON branches of positive slope overlap in voltage (for example Fig. 2c), which is the bistable characteristic of a thyristor (B-02); switching between the two states under voltage drive is not shown, which is a note, not a defect of the claim.
- **Gate control of breakover.** Across devices, VBO falls from a median of ≈ 68 V at CG = 0 V to ≈ 12 V at CG = 8 V (Figs. 2d, 2e; D-01 in part), at a roughly constant breakover current in the device shown.
- **Temperature.** At CG = 0 V, VBO of one device rises from ≈ 29 to ≈ 71 V between 21 and 120 °C (C-06); at positive CG, VBO falls monotonically with temperature across devices, from ≈ 57 to ≈ 11 V between 21 and 160 °C, as does the ON-state voltage (E-02, E-03).
- **Light.** Focused 532 nm illumination lowers VBO monotonically with power across devices, by ≈ 76% at 70 µW, consistent with the abstract's "approximately 70%" (F-01, F-02); since heating raises VBO at CG = 0 (Fig. 1g), the reduction is unlikely to be purely photothermal.
- **Photocurrent localisation.** At low bias the photocurrent is concentrated at the reverse-biased centre junction J2, as the PNPN picture requires (C-02 in part).
- **Slew rate.** VBO falls with increasing current slew rate across devices (Fig. 2g; D-04 in part).
- **Device statistics.** Providing box plots for VBO under each control variable is a strength: they carry the trends independently of the single-device panels.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: ON-state curves coincide across panels attributed to gate voltage, slew rate and temperature (D-01, D-04, E-01)

Measured from 400 dpi crops at eight anode currents from 0.45 to 0.04 µA, the five ON-state branches of Fig. 2a (CG = 0–8 V), Fig. 2f (dIAK/dt = 1E-3–1E-1 µA/s) and the first five of Fig. 3a (RT–100 °C at CG = +2 V) agree within ≤ 0.21 V at all forty points compared, and within ≤ 0.16 V above 0.04 µA, including through the knee where voltage changes by 2–3 V (table in `05_methods.md`, Topic 5). Their blocking branches differ. Fig. 3a's RT curve, labelled CG = +2 V, matches Fig. 2a's CG = 0 V curve rather than its CG = 2 V curve (E-01, Contradicted; Minor in its own right, because the temperature conclusions rest on the box plots of Figs. 3d and 3e). Whatever the explanation, these panels are not independent evidence for three separate dependences, so the dependence of VH on CG (D-01) and on slew rate (D-04), and the ON-state temperature curves of Fig. 3a, rest on no data that can be attributed uniquely. The VBO trends survive on the box plots (Figs. 2e, 2g, 3e). Resolution: the raw data files and device identities behind Figs. 2a, 2f and 3a, or a statement of which panels are replotted.

#### I-2: The headline blocking voltage and field (B-04, B-05)

183 ± 2 V is read correctly from Fig. 1d and is called the "(maximum)" on p. 4, but the paper's CG = 0 V statistics over about 20 devices give VBO = 45–86 V (Fig. 2d), so the abstract's "The device exhibits a forward-blocking voltage of ~183 V" describes one exceptional device whose geometry, layer number and place in the distribution are not given (B-04). The abstract then puts this voltage "across an active-material thickness of ~1.2 nm, corresponding to a critical electric field of ~1 MV cm-1"; the paper's own calculation (p. 5) divides by a lateral depletion width of ≈ 1 µm from unshown zero-bias KPFM, giving 183 V / 1 µm ≈ 1.8 MV/cm, and thickness plays no role (183 V / 1.2 nm would be 1.5 × 10^9 V/cm) (B-05). The zero-bias width also understates the width under 183 V reverse bias and says nothing about the peak field. At these voltages the Si+ substrate under 285 nm SiO2 (≈ 6.4 MV/cm across the oxide if at cathode potential) and surface leakage in air are possible parallel paths whose state is not reported. Resolution: the VBO distribution under open gate with the 183 V device in it, the device geometry, the potential profile across J2 at several reverse biases, and the substrate potential and current.

#### I-3: The avalanche evidence (C-01, C-03, C-04, C-05, C-07)

Three lines of evidence support avalanche-initiated switching, and each is weaker than presented. The Miller fit of Fig. 1f spans VAK ≈ 17–24 V and saturates near 20 V, so it does not describe the 30–183 V blocking branch of Fig. 1d that its caption names (C-04, Contradicted); M's definition and reference current are not given and n has no uncertainty (C-03). Reading a large Miller exponent as "efficient avalanche multiplication which outperforms that of conventional semiconductors" is unsupported: n measures how abruptly current rises near VB, no comparison is shown, and the cited method paper itself offers its high n only as "possibly due to" confinement and screening in MoS2 FETs [C-001] (C-05). The positive temperature coefficient has the avalanche sign [C-002], but at ≈ 1.5 %/K it is about fourteen times that of a Si avalanche junction with a similar breakdown voltage (0.10 %/K; [C-003]), with one device, in air, and no thermal cycling (C-07). The photocurrent map is at ≤ 3.8 V and locates the reverse-biased junction, not an avalanche (C-02). Trap- and adsorbate-controlled breakdown, which the cited MoS2 study finds to govern TMD impact ionization and its slew-rate dependence [C-001], is not tested (C-01). Resolution: M(V) and the photocurrent gain measured up to breakover on the headline device, and VBO(T) at CG = 0 in vacuum on several devices.

#### I-4: Latching shown only under forced current (B-03)

All data are current-source sweeps. The S-curves establish the bistable characteristic (B-02, Supported), but the "dual-sweep hysteresis" of Fig. 2i is the shape of a single S-curve (B-09, Minor). The latching test (Fig. 2c) forces 0.2 µA, above the ≈ 0.1 µA breakover current, so the device must be on its ON branch after the gate pulse whether or not it latched; the three CG curves coincide because all are measured at CG = 0 (B-03, D-03). Resolution: voltage-biased switching through a load resistor with a gate pulse applied at VAK below VBO(CG = 0).

#### I-5: No control device separating PNPN regeneration from single-junction mechanisms (B-07)

"Unlike single-junction 2D diodes" is asserted without a single-junction or single-domain device from the same crystals swept the same way. Thyristor-like I–V can arise without p-n-p-n junctions (a bulk organic salt shows "voltage-current characteristics ... essentially the same as those of a conventional thyristor" [C-005]), and avalanche with current instability occurs in single-channel TMD FETs [C-001]. The gate-controlled breakover is the strongest evidence for PNPN action; a control would make it decisive. Supplementary material, which may contain diode data, was not available.

#### I-6: Current handling and ESD protection stated beyond the data (G-02)

"High current-handling capability" and "intrinsic ESD protection" (p. 2) rest on DC currents of at most 100 µA and millisecond pulses; no pulsed, failure-current or turn-on-time measurement is reported (G-02).

## 4. Minor and cosmetic points

- "Ultralow holding voltage" (abstract) has no benchmark, and the paper's statistics give VH ≈ 17–28 V at CG = 0 V (Fig. 2d; ON-state ≈ 31–37 V in Fig. 4d); no conclusion rests on the adjective (B-06).
- KPFM, FET, diode, layer-number, negative-gate, low-temperature SCLC, optical n and comparison-table results are stated without data in the main text (A-03, A-04, A-05, A-06, D-07, E-06, F-05, G-04).
- "A lower dI/dt minimizes voltage drop" contradicts the preceding sentence and the Fig. 2f inset (D-06).
- Fig. 4a gives a 0.1 µm laser spot; the Methods give ~1 µm; 0.1 µm is below the 532 nm diffraction limit (F-07).
- Fig. 3c, "(as in panel a)", reaches 2.45 nA where Fig. 3a/3b break over near 20–25 nA (E-04).
- The stated sweep step (~99 nA) exceeds the full current range of Figs. 1g, 2h and 3c (Topic 1).
- IL and IH are marked on one S-curve; the traces used to extract them are not shown (B-08).
- The constant snapback current does not single out the space-charge mechanism (D-02); the slew-rate mechanism (transient depletion narrowing) is implausible at the 0.2–20 s sweep times and slow trap processes are not tested (D-05).
- Optical triggering "via avalanche photomultiplication" is not measured; photocarrier gate action explains the data (F-03); the cause of the ON-state drop under light is untested (F-04); "fast" or "high-speed" switching has no time-domain data (F-06).
- "Exponential increase of IAK with photo-illumination" has no figure (C-08); the attribution of high n to screening and confinement cites a tentative remark in [36] and an exciton-transport theory paper [37] (C-09).
- "Operate stably up to 160 °C": switching persists, stability is not measured (E-05). "Scalable, reproducible CVD": growth statistics not shown (G-05). "Ultralow standby power, and adaptive logic": not reported or demonstrated (G-03). Priority ("remain unexplored") could not be established by this review's search (G-01).
- Fig. 1g inset axis "log IAK (nA)" spans 4–8 with linear values; Fig. 1c caption labels the cathode "C" while the figure uses "K"; Fig. 4b caption calls VBO the "forward voltage drop"; Fig. 2g caption "0.01s to 1s in steps of 0.5s" does not give the five levels plotted; "sub-nm regime" (p. 9) conflicts with 1.2 nm; "open gate" and "CG = 0 V" are used interchangeably.
- Citation form: ref. [22] (organic salt) is cited among "conventional thyristors based on Si, GaAs, and SiC" [C-005]; ref. [34] (interfacial excitons) is cited for carrier injection and thyristor functionality [C-006]; refs [39]–[45] are listed but not cited in the text; the arXiv listing abstract differs from the PDF abstract (it omits the 1.2 nm, n = 32 and 70% statements).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- [36] Verma et al. 2025 (full text): supports the empirical multiplication model as used; offers screening/confinement only as a possibility for high n in MoS2 FETs, and attributes TMD impact ionization and its slew-rate dependence to defect states (Supports in part) [C-001].
- [33] Sahoo et al. 2018 (abstract): supports the growth route (monolayers in the source) [C-004].
- [34] Vandoolaeghe et al. (abstract): about interfacial excitons; does not support the carrier-injection sentence it is attached to; its current arXiv title differs from the one cited [C-006].
- [37] Rosati et al. 2025 (abstract): exciton-transport theory; does not support the impact-ionization attribution [C-007].
- [22] Sawano et al. 2005 (abstract): an organic, bulk thyristor-like conductor; does not support its citation as a Si/GaAs/SiC thyristor [C-005].
- [38] Baliga 1981: only the record reached; could not access [C-009].
- Review's own benchmarks: Crowell & Sze 1966 (abstract) for the sign of the avalanche temperature coefficient [C-002]; Avgitas et al. (full text) for its size in Si, 31.2 ± 0.3 mV/°C at Vbd ≈ 31 V [C-003].

## 7. Methods

Sound: current-source tracing of the S-curve; device-to-device statistics for each control variable; HAADF-STEM of the interface; growth by an established route. Gaps: latching and bistability not tested under voltage bias (Topic 1); unstated sweep settings, extraction criteria and substrate potential (Topic 1); Miller fit undefined and on the wrong data (Topic 2); temperature coefficient not compared with avalanche expectations, measurements in air (Topic 3); optical spot and power calibration and off-junction control missing (Topic 4); three panels not independent (Topic 5); device counts and selection rule not stated (Topic 6); no control devices or leakage-path checks (Topic 7); layer number and KPFM data not shown (Topic 8); supplementary material and data unavailable (Topic 9).

## 8. What would settle the open questions

1. Raw data files and device identities for Figs. 2a, 2f and 3a (I-1). *(Smallest set: items 1–7 together address every Major issue; there are no Critical findings.)*
2. Voltage-biased switching through a load resistor, with a gate pulse below VBO(CG = 0) and the anode current recorded after the pulse (I-4).
3. Single-junction and single-domain control devices from the same crystals swept to ≥ 200 V, with substrate current recorded (I-5, I-2).
4. For the 183 V device: its geometry and layer number, its rank among all open-gate devices, the Miller fit on its own sweep with M defined, and the potential profile across J2 at several reverse biases (I-2, I-3).
5. VBO(T) at CG = 0 on several devices in vacuum, heating and cooling, compared with an avalanche model (I-3).
6. Photocurrent gain vs bias up to breakover, dark and illuminated (I-3, F-03).
7. Pulsed (TLP) I–V with failure current and turn-on time if ESD or current-handling claims are kept (I-6).
8. The supplementary material (KPFM, FET, diode, layer-number, comparison table).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: PNPN lateral heterostructure grown by sequential edge epitaxy | established |
| B-01: forward blocking and abrupt snapback | established |
| B-02: bistability | established |
| B-03: electrical latching | established in part |
| B-04: VBO ≈ 183 V, ΔV ≈ 175 V | established in part |
| B-05: 183 V across 1.2 nm, ~1 MV/cm | established in part |
| B-07: switching unlike single-junction diodes | not established |
| C-01: avalanche-assisted regenerative switching | established in part |
| C-03: impact-ionization index n = 32 | established in part |
| C-07: positive temperature coefficient indicates avalanche | established in part |
| D-01: CG lowers VBO, leaves trigger current, lowers VH | established in part |
| E-02: VBO falls with temperature at CG > 0 | established |
| F-01: illumination at J2 triggers switching and lowers VBO | established |
| F-02: ≈ 70% reduction of turn-on voltage | established |
| G-01: thyristors unexplored on atomically thin platforms | not established |

(B-07 and G-01 are "not established" because the evidence was not available to this review, verdict Cannot Evaluate, not because it was found wanting.)

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PNPN lateral heterostructure by edge epitaxy | 2 | Supported | none | Medium |
| A-02 | Sharp interface in HAADF-STEM | 1 | Supported | none | Medium |
| A-03 | KPFM ~70 mV | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | FET polarities, Ion/Ioff 10^6 | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Junction rectification | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Bilayer devices perform best | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | Forward blocking and snapback | 2 | Supported | none | High |
| B-02 | Bistability | 2 | Supported | none | Medium |
| B-03 | Electrical latching | 2 | Partially Supported | Major | Medium |
| B-04 | VBO ≈ 183 V, ΔV 175 V | 2 | Partially Supported | Major | High |
| B-05 | 183 V across 1.2 nm, ~1 MV/cm | 2 | Partially Supported | Major | High |
| B-06 | Ultralow holding voltage | 2 | Unsupported | Minor | High |
| B-07 | Unlike single-junction diodes | 2 | Cannot Evaluate | Major | Medium |
| B-08 | IL > IH | 1 | Partially Supported | Minor | Medium |
| B-09 | Dual-sweep hysteresis at CG = 8 V | 2 | Unsupported | Minor | Medium |
| C-01 | Avalanche-assisted regenerative switching | 2 | Partially Supported | Major | Medium |
| C-02 | Photocurrent map corroborates avalanche | 2 | Partially Supported | Minor | High |
| C-03 | n = 32 from Miller fit | 2 | Partially Supported | Major | High |
| C-04 | Fit is for Fig. 1d | 1 | Contradicted | Major | High |
| C-05 | n outperforms conventional semiconductors | 3 | Unsupported | Major | Medium |
| C-06 | VBO rises with T at CG = 0 | 1 | Supported | none | High |
| C-07 | Positive T coefficient indicates avalanche | 2 | Partially Supported | Major | Medium |
| C-08 | Exponential IAK rise with light | 2 | Unsupported | Minor | Medium |
| C-09 | High n from screening and confinement | 2 | Unsupported | Minor | High |
| D-01 | CG lowers VBO and VH | 2 | Partially Supported | Major | High |
| D-02 | Constant snapback current confirms mechanism | 2 | Unsupported | Minor | Medium |
| D-03 | VH independent of CG after trigger removal | 1 | Supported | none | Medium |
| D-04 | VBO, VH fall with dIAK/dt | 2 | Partially Supported | Major | High |
| D-05 | Transient depletion narrowing | 2 | Unsupported | Minor | Medium |
| D-06 | Lower dI/dt minimizes voltage drop | 1 | Contradicted | Minor | High |
| D-07 | Negative CG raises VBO, VH | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Fig. 3a at fixed CG = +2 V | 1 | Contradicted | Minor | High |
| E-02 | VBO falls with T at CG > 0 | 2 | Supported | none | Medium |
| E-03 | ON-state voltage and VBO fall with T | 1 | Supported | none | Medium |
| E-04 | Linear blocking current to 40 °C | 1 | Partially Supported | Minor | Medium |
| E-05 | Stable operation to 160 °C | 2 | Partially Supported | Minor | High |
| E-06 | Low-T SCLC linear VBO | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | Light at J2 lowers VBO | 2 | Supported | none | High |
| F-02 | ≈ 70% turn-on reduction | 2 | Supported | none | High |
| F-03 | Avalanche photomultiplication mechanism | 2 | Unsupported | Minor | Medium |
| F-04 | ON-state voltage falls with power | 1 | Partially Supported | Minor | Medium |
| F-05 | Threefold decrease of ionization coefficient | 2 | Cannot Evaluate | Minor | Medium |
| F-06 | Contactless, fast switching | 2 | Unsupported | Minor | High |
| F-07 | Spot size 0.1 µm | 1 | Contradicted | Minor | High |
| G-01 | Thyristors unexplored on 2D platforms | 3 | Cannot Evaluate | Minor | Low |
| G-02 | High current handling, ESD protection | 2 | Unsupported | Major | High |
| G-03 | Ultralow standby power, adaptive logic | 2 | Unsupported | Minor | High |
| G-04 | Comparison: excellent blocking, sub-nm | 2 | Cannot Evaluate | Minor | Medium |
| G-05 | Scalable, reproducible CVD | 2 | Partially Supported | Minor | Medium |

Counts: 10 Supported, 14 Partially Supported, 11 Unsupported, 4 Contradicted, 10 Cannot Evaluate. Severities: 12 Major, 27 Minor, none Critical.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Verma et al., npj 2D Mater. Appl. 9, 23 (2025), doi:10.1038/s41699-024-00521-5 (paper ref [36]) | full_text | confirmed |
| C-002 | Crowell & Sze, Appl. Phys. Lett. 9, 242 (1966), doi:10.1063/1.1754731 | abstract | confirmed |
| C-003 | Avgitas et al., arXiv:2608.19156 (NUV-MT SiPM characterisation) | full_text | confirmed |
| C-004 | Sahoo et al., Nature 553, 63 (2018), doi:10.1038/nature25155 (ref [33]) | abstract | confirmed |
| C-005 | Sawano et al., Nature 437, 522 (2005), doi:10.1038/nature04087 (ref [22]) | abstract | confirmed |
| C-006 | Vandoolaeghe et al., arXiv:2509.24465 (ref [34]) | abstract | confirmed |
| C-007 | Rosati et al., Nano Lett. 25, 11319 (2025), doi:10.1021/acs.nanolett.5c02447 (ref [37]) | abstract | confirmed |
| C-008 | Kim et al., ACS Nano 16, 5376 (2022), doi:10.1021/acsnano.1c08104 (ref [45]) | abstract | confirmed |
| C-009 | Baliga, IEEE Trans. Electron Devices 28, 257 (1981), doi:10.1109/T-ED.1981.20324 (ref [38]) | metadata | unverified |
| C-010 | Mueller & Hilibrand, IRE Trans. Electron Devices 5, 2 (1958), doi:10.1109/T-ED.1958.14318 (ref [18]) | metadata | unverified |
| C-011 | Blicher, Thyristor Physics (Springer) (ref [19]) | metadata | unverified |
| C-012 | Ramshaw, Power Electronics (1973), doi:10.1007/978-94-011-6916-5 (ref [35]) | metadata | unverified |
| C-013 | Hur et al., IEEE Trans. Electron Devices 37, 2520 (1990) (ref [28]) | none | unverified |
| C-014 | Agamy et al., IEEE Trans. Ind. Appl. 57, 3812 (2021), doi:10.1109/TIA.2021.3069717 (ref [26]) | metadata | unverified |
| C-015 | Miller, Phys. Rev. 105, 1246 (1957), doi:10.1103/PhysRev.105.1246 (ref [39]) | metadata | unverified |
| C-016 | Dery et al., Nature 447, 573 (2007), doi:10.1038/nature05833 (ref [23]; reference triage only) | metadata | unverified |
| C-017 | Sze & Gibbons, in Semiconductor Devices: Pioneering Papers, 141 (1991), doi:10.1142/9789814503464_0011 (ref [40]; triage only) | metadata | unverified |
| C-018 | Miller, Phys. Rev. 99, 1234 (1955), doi:10.1103/PhysRev.99.1234 (ref [41]; triage only) | metadata | unverified |
| C-019 | Logan et al., Phys. Rev. 128, 2518 (1962), doi:10.1103/PhysRev.128.2518 (ref [42]; triage only) | metadata | unverified |
| C-020 | van Opdorp & Vrakking, J. Appl. Phys. 40, 2320 (1969) (ref [43]; triage only) | none | unverified |
| C-021 | Li et al., Jpn. J. Appl. Phys. 52, 08JN05 (2013), doi:10.7567/JJAP.52.08JN05 (ref [44]; triage only) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material referred to on p. 12 was not supplied and is not on arXiv; ten claims are Cannot Evaluate or partly so because of it.
- No raw data; all values were read from figures at 300–400 dpi, with the reading uncertainties stated in `00_extraction.md`. The panel comparison of Topic 5 was made from the published raster images.
- References [18], [19], [26], [35], [38], [39] were reached only as bibliographic records and [28] not at all (Crossref returned only a 1990 conference paper of similar title); none was opened. The review uses them only for standard textbook statements and no adverse verdict rests on them.
- Five sources were read only as abstracts (C-002, C-004–C-008); the Nature full texts of [22] and [33] were not reached.
- The priority claim was checked with one web search only.
- No author information was sought or used.
