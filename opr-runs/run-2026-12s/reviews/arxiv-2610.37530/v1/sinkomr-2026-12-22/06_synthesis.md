# Review of "Back-End-Of-Line Integration of 2-Terminal Ferroelectric Hafnia Synaptic Weights on Commercial CMOS Process"

| | |
|---|---|
| Paper | arXiv:2610.37530v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two-terminal HfO2-ZrO2 / WOx resistive weights built above as-delivered 180 nm XFAB CMOS dies, with NMOS transistors still working after anneals up to 500 °C, analog potentiation and depression, and a simulated MNIST comparison of 450 and 500 °C devices. The integration and the transistor survival stand. The main limits are that only the PUND test speaks specifically to ferroelectricity and nothing ties it quantitatively to the conductance change; and that the reported linearity and accuracy advantage of 500 °C depends on how the voltage windows were chosen.

**In plain language.** The authors added adjustable memory elements on top of finished computer chips without breaking the chips' transistors. The elements can be tuned gradually. It is less certain why they change resistance, and the claim that the hotter process trains neural networks better rests on a simulation that a different, equally reasonable choice of voltages might change.

## 2. What the paper establishes

- Devices were fabricated on as-delivered dies and switch (A-01). The tested NMOS transistors work afterwards, with saturation current within about 6 % of a reference die (A-03, A-04).
- After wake-up the dynamic range grows about threefold (B-03), conduction is distributed over the device area (C-01), and variation at 450 °C is within 3 % (D-02).
- The 500 °C chip has a broader, more gradual transition (D-05) and operates within about ±1.2 V at 500 µs (D-08); 450 °C devices are programmed below 1.8 V with 500 µs pulses (D-01).
- The MP-SGD simulation gives 97 % for both chips (E-01), and the simulations described were run and tabulated (E-04).
- Well done: a reference die for the transistor test, four pulse widths spanning three decades, a PUND measurement, and an explicit statement that noise parameters were held equal in the simulation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism evidence does not isolate ferroelectric switching as the cause (C-04, C-05)

Area scaling also occurs with interface-type ionic or trapping switching [C-004], and in this review's judgement so can a four-point Merz-like trend. PUND (one device, waveform unstated) shows switchable charge, but no measurement compares switched charge with conductance change under the same pulses, and no diffraction data are shown. The text's "likely paired with charge trapping and ionic redistribution" is appropriate hedging; the three "independent observations" wording is stronger than the data. Resolution: switched charge and conductance after identical partial-switching pulses, and phase identification.

#### I-2: The 500 °C advantage depends on the voltage window (D-07, E-02, E-03)

The 450 °C sweep has a long range where nothing changes, which counts against it in the pulse-number plot and in the fitted simulation curve. Cutting each branch of Fig. 6(a) to its own 5-95 % range (read from the figure's vector data) gives maximum deviations from linear of 0.10 and 0.20 at 450 °C against 0.16 and 0.24 at 500 °C; other trimming levels give no clear advantage either way. The 13-point accuracy gain follows from the tabulated simulation but not yet from the materials difference: noise values are equal for both chips and not traced to data, and there is one chip per temperature. The broader 500 °C transition is real and useful. Resolution: windows set by one rule, per-chip noise, several chips.

## 4. Minor and cosmetic points

- A-02: the "first time" claim cannot be checked; a 2025 paper reports two-terminal FTJs in the BEOL of a 180 nm CMOS chip with a 1T1C connection [C-003] (abstract read; not stated to be an as-delivered die) and is not cited.
- A-05: Table I swing of the 2/2 transistor changes by 13-14 %, not at most 6 %.
- A-06: processed die 1 reads about 30-40 pA at Vg = 0 in Fig. 2, above the stated 20 pA.
- A-07: BEOL compatibility is shown for NMOS only.
- B-01: novelty of the stack is not argued.
- B-02: the W-electrode failure rests on one trace.
- D-01: the Abstract's 1.8 V applies to 500 µs pulses (stated in Sec. III); at 500 ns the peak is near −1.95 V and the sweep reaches about −3 V.
- D-07: the 500 °C curves in Fig. 6(a) have about 0.1 V spacing out to ±1.25 V, against the stated 25 mV steps and ±1.2 V window.
- B-04: the variability statistic behind 5 % to 1.5 % is undefined.
- C-02: 2Pr = 22.1 µC/cm² is not reproducible without the waveform; the plot gives 15-18 µC/cm² for a symmetric triangle.
- C-03: Fig. 5(b) exchanges the potentiation and depression series and axis labels relative to Figs. 3(a) and 5(a).
- C-06: the offset is −0.40 V for 5-500 µs and about −0.49 V at 500 ns.
- D-03: the summary's "below 1.5 %" omits the 2.3 % at 500 °C; 1.8 % applies only to 5000 µm² devices.
- D-04: the ±0.4 and ±0.6 % are far narrower than the plotted bands and are not defined.
- D-06: half-height midpoints give offsets of −0.46 and −0.21 V, against −0.4 and −0.1 V.
- F-01, F-02: two descriptions of prior work could not be checked from abstracts.
- Text and caption disagree on four against five cycles for Fig. 6 (noted under D-05).

## 6. References

[12], [14] and [15] support their use as far as read; [13], [17], [18], [21], [22] in part. [8], [9], [10], [11], [16], [20] could not be judged from what was reachable. No reference was found to contradict its use. All 22 records resolve; [2] has a published correction, and nothing rests on it.

## 7. Methods

The transistor control, area scaling and PUND are sensible choices. Gaps: no data or code statement; undefined variability and error values; unstated PUND waveform; one chip per anneal temperature; window-dependent linearity measure; untraced simulation parameters.

## 8. What would settle the open questions

1. Refit and resimulate with voltage windows set by one rule and per-chip measured noise (I-2).
2. Switched charge against conductance change under identical pulses, plus GIXRD (I-1).
3. Define variability and ±, give device counts, and correct Fig. 5(b) and the swing statement.

There are no Critical findings, so no minimal set for them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Weights built on XP018 dies | established |
| A-02: Priority claim | not established |
| A-03: NMOS survive the process | established |
| C-04: Three observations | established in part |
| C-05: Origin of the weight update | established in part |
| D-01: Programming voltage | established |
| D-02: Cycle-to-cycle variation at 450 °C | established |
| D-05: More gradual updates | established |
| D-07: Linearity improvement | established in part |
| E-02: Simulated accuracy gain | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Weights built on XP018 dies | 2 | Supported | none | Medium |
| A-02 | Priority claim | 2 | Cannot Evaluate | Minor | Low |
| A-03 | NMOS survive the process | 1 | Supported | none | High |
| A-04 | Current and threshold shifts | 1 | Supported | none | High |
| A-05 | Subthreshold swing variation | 1 | Contradicted | Minor | High |
| A-06 | Off-state current level | 1 | Contradicted | Minor | Medium |
| A-07 | BEOL compatibility | 2 | Partially Supported | Minor | Medium |
| B-01 | Novelty of the stack | 2 | Cannot Evaluate | Minor | Low |
| B-02 | W electrode failure | 2 | Partially Supported | Minor | Medium |
| B-03 | Wake-up gain | 1 | Supported | none | Medium |
| B-04 | Wake-up and repeatability | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Area scaling | 2 | Supported | none | Medium |
| C-02 | Remanent polarisation | 2 | Partially Supported | Minor | Low |
| C-03 | Merz-like kinetics | 2 | Partially Supported | Minor | High |
| C-04 | Three observations | 2 | Partially Supported | Major | Medium |
| C-05 | Origin of the weight update | 2 | Partially Supported | Major | Medium |
| C-06 | Voltage offset | 2 | Partially Supported | Minor | Medium |
| D-01 | Programming voltage | 2 | Supported | none | High |
| D-02 | Cycle-to-cycle variation at 450 °C | 1 | Supported | none | Medium |
| D-03 | Summary variability figures | 2 | Partially Supported | Minor | Medium |
| D-04 | Relaxation drift | 2 | Partially Supported | Minor | Medium |
| D-05 | More gradual updates | 2 | Supported | none | Medium |
| D-06 | Offset and window at 500 °C | 2 | Partially Supported | Minor | Medium |
| D-07 | Linearity improvement | 2 | Partially Supported | Major | Medium |
| D-08 | 1.2 V operation at 500 °C | 2 | Supported | none | Medium |
| E-01 | MP-SGD accuracy | 1 | Supported | none | Medium |
| E-02 | Simulated accuracy gain | 2 | Partially Supported | Major | Medium |
| E-03 | Processing to system performance | 2 | Partially Supported | Major | Medium |
| E-04 | Trade-off illustrated | 1 | Supported | none | High |
| F-01 | Description of [9] | 1 | Cannot Evaluate | Minor | Low |
| F-02 | Capacitor integration references | 1 | Cannot Evaluate | Minor | Low |
| F-03 | WOx role from [18] | 1 | Supported | none | High |
| F-04 | W and TiN capping | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bégon-Lours et al., Back-End-of-Line Integration of Synaptic Weights using HfO2/ZrO2 Nanolaminates, Adv. Electron. Mater. 10, 2300649 (2024) | abstract | corrected |
| C-002 | Bégon-Lours et al., Effect of cycling on ultra-thin HfZrO4, ferroelectric synaptic weights, Neuromorph. Comput. Eng. 2, 024001 (2022) | full_text | confirmed |
| C-003 | Nair et al., CMOS back-end-of-line integration of bilayer ferroelectric tunnel junction in 1-transistor-1-capacitor circuit, Solid-State Electronics (2025) | abstract | confirmed |
| C-004 | Broyles et al., Resistive Switching and Neuromorphic Computing in Metal/Nb:SrTiO3: Mechanisms, Interface Physics, and Charge Transport, arXiv:2608.23430v2 (2026) | full_text | corrected |
| C-005 | Scott, Ferroelectrics go bananas, J. Phys.: Condens. Matter 20, 021001 (2007) | abstract | confirmed |
| C-006 | Rasch et al., A flexible and fast PyTorch toolkit for simulating training and inference on analog crossbar arrays, AICAS (2021) | full_text | confirmed |
| C-007 | Park et al., Evolution of phases and ferroelectric properties of thin Hf0.5Zr0.5O2 films according to the thickness and annealing temperature, Appl. Phys. Lett. 102, 242905 (2013) | abstract | confirmed |
| C-008 | Teng et al., BEOL-Compatible Ferroelectric Capacitor of 5 nm Ultrathin HZO With High Remanent Polarization and Excellent Endurance, IEEE Trans. Nanotechnol. 23, 474 (2024) | abstract | confirmed |
| C-009 | Chen et al., Improvement on Ferroelectricity and Endurance of Ultra-Thin HfZrO2 Capacitor with Molybdenum Capping Electrode, EDTM (2019) | abstract | confirmed |
| C-010 | Goh et al., Ultra-thin Hf0.5Zr0.5O2 thin-film-based ferroelectric tunnel junction via stress induced crystallization, Appl. Phys. Lett. 117, 242901 (2020) | abstract | confirmed |
| C-011 | Lenox et al., Electrode Elastic Modulus as the Dominant Factor in the Capping Effect in Ferroelectric Hafnium Zirconium Oxide Thin Films, ACS Appl. Mater. Interfaces 16, 69588 (2024) | abstract | confirmed |
| C-012 | Yang et al., Wake-up-mitigated giant ferroelectricity in Hf0.5Zr0.5O2 thin films through oxygen-providing, surface-oxidized W electrode, Mater. Sci. Semicond. Process. 164, 107565 (2023) | metadata | unverified |
| C-013 | Chen et al., Probing Hf0.5Zr0.5O2 Ferroelectricity: Neutron Reflectivity Reveals Critical Interface Effects, ACS Appl. Mater. Interfaces 17, 16102 (2025) | abstract | confirmed |
| C-014 | Merz, Domain Formation and Domain Wall Motions in Ferroelectric BaTiO3 Single Crystals, Phys. Rev. 95, 690 (1954) | abstract | confirmed |
| C-015 | Scott et al., Switching kinetics of lead zirconate titanate submicron thin-film memories, J. Appl. Phys. 64, 787 (1988) | abstract | confirmed |
| C-016 | Zhu et al., A BEOL Ferroelectric FET-based Computing Unit for Digital Computing-in-Memory, ISCAS (2026) | abstract | confirmed |
| C-017 | Kashir et al., Large Remnant Polarization in a Wake-Up Free Hf0.5Zr0.5O2 Ferroelectric Film through Bulk and Interface Engineering, ACS Appl. Electron. Mater. 3, 629 (2021) | abstract | confirmed |
| C-018 | Wang et al., Enhanced ferroelectric polarization with less wake-up effect and improved endurance of Hf0.5Zr0.5O2 thin films by implementing W electrode, J. Mater. Sci. Technol. 104, 1 (2022) | metadata | unverified |
| C-019 | Grenouillet et al., Nanosecond Laser Anneal (NLA) for Si-Implanted HfO2 Ferroelectric Memories Integrated in Back-End of Line (BEOL), Symp. VLSI Technol. (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- Full text of [9] and of most other references was not reachable; only abstracts were read for them, and only records for [11] and [16].
- No raw data: values from figures were digitised or read from 350 dpi renders, with the stated uncertainties.
- Figure 6(a) values were taken from the PDF's vector coordinates; other figure values from 350 dpi renders.
- The PUND charge estimate assumes a waveform the paper does not give.
- The simulations were not rerun.
- The priority search was two keyword searches plus database queries, not a systematic review.
