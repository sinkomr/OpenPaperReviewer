# Review of "Initialization-free ultralow-power programmable spin-orbit torque logic devices enabled by chirally asymmetric switching"

| | |
|---|---|
| Paper | arXiv:2609.04594v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports initialization-free Boolean logic in a Ta/FeCoB Hall cross, claims all 16 functions with three inputs and under 1 fJ/bit, and proposes adders built from such elements. The measured switching thresholds do support deterministic, initialization-free writing, and fourteen functions are shown consistently. The IMP and RIMP traces in Fig. 4 contradict the device's own switching behaviour, the sub-fJ figure is an extrapolation that does not apply to the demonstrated gate inputs, and the two-level full adder wires two incompatible current encodings to the same lines. The most important single problem is that two of the sixteen demonstrations are not shown by the data as plotted.

**In plain language.** A tiny magnet is flipped by electric current to act as a logic gate that needs no reset between uses. That basic behaviour is shown. Two of the sixteen claimed logic operations are not shown correctly, the very low energy use has not been measured, and the larger adding circuits exist only as drawings.

## 2. What the paper establishes

- A perpendicularly magnetized Ta/FeCoB Hall cross switches deterministically by current at ±600 Oe, with thresholds near +3.1 and -1.2 mA whose sense reverses with the field (A-01, A-02).
- The coercivity is even and a small loop shift odd in the in-plane field (A-03, A-04).
- Writing with +4, -2 or -8 mA sets the state regardless of history (B-03), using only two current values and one field magnitude (B-07).
- AND, NAND, OR, NOR, XOR, XNOR, the two transfers, the two NOTs, Null, Identity, NIMP and RNIMP follow from and appear in the data, read by Hall resistance (part of B-01). XOR and XNOR take the field as one operand.
- Field-free operation and junction readout are reasonable prospects (B-08, B-09), and the sense current is negligible (A-06).

## 3. Main problems

### 3.1 Critical

No finding is rated Critical.

### 3.2 Major

#### I-1: IMP and RIMP traces contradict the device's switching (B-01, B-04, B-05)

At -600 Oe, Fig. 1c, NAND (Fig. 2c), OR (Fig. 3c) and the other panels give "1" for -2 and -8 mA and "0" for +4 mA. The lower traces of Fig. 4 give "0" for -8 mA and "1" for +4 mA. Each of the two matches the response expected for the other panel's current sequence, so an interchange of traces would account for it, but the paper does not say so. The text's definitions of IMP and RIMP are also exchanged (B-06, Minor), and the plotted traces agree with those exchanged definitions, so one mix-up may explain both. Until corrected, fourteen functions are shown. Replotting the two sequences from raw data would resolve it.

#### I-2: The sub-fJ figure is not a demonstrated property (C-01, C-02)

Nothing was measured below 50 µs or on a 50 x 100 nm cell. The energies imply a resistance of about 621 Ω that the paper does not state. Time-resolved work finds a separate short-pulse regime where the threshold rises as 1/τ [C-004], and [32], cited for the law, uses a 1/τ form for short pulses [C-005]. With the paper's own scaling, the gate input of -8 mA costs about 4 fJ, +4 mA about 1 fJ, and -2 mA falls below the 1 ns threshold (20 µA against 24 µA), so that gate state would not switch. The quoted Δ values also disagree with Fig. 1d (A-07, Minor). Nanosecond measurements of the logic on a scaled cell would settle it.

#### I-3: "Three inputs" omits the choice of encoding (B-02)

The device computes one function: whether A + B is positive, inverted by the field sign. The sixteen operations come from changing which current value means "1" for each input, set outside the device. The paper states these encodings openly, but its comparison of "three inputs" with four-input devices does not count the choice (B-02, Medium confidence).

#### I-4: The asymmetry and its DMI origin are not shown to be what enables the logic (E-06, E-07)

Because every input sum is +4, -2 or -8 mA, symmetric thresholds below 2 mA would give the same truth tables; the offset comes from the unequal input values. The loop shift is 5 to 10 Oe (±3) at 600 Oe against a coercivity near 180 Oe, while the two current thresholds differ by a factor of 2.6. No calculation links them, and a field misalignment of 0.5 to 1 degree would give a shift of the same size, although the non-monotonic field dependence argues against that being all of it. A symmetric control device and calibrated field alignment would settle it.

#### I-5: The adders are sketches with unresolved interfaces (D-03, D-05)

No means turns one stage's junction state into the next stage's current (also D-02, Minor). In the two-level adder, inputs A and B feed both the selector (Fig. 5d: (1+η)I0 or -I0) and the Sum and Carry devices (Fig. 5c: I0 or -(1+η)I0); one line cannot carry both, so extra drivers are needed. Several input rows give a current exactly at I0. Compactness and scalability are not shown. A circuit simulation with drivers and sensing would settle it.

#### I-6: Priority and system-level claims are wider than the evidence (D-07, E-01, E-03)

The paper's own Fig. 5e lists an initialization-free 16-function SOT gate [30] with four inputs [C-001 for the gate; the input count is the paper's], so priority rests on the three-input count (I-3) and the energy (I-2). A current-driven spin-torque full adder without spin-to-electrical conversion was proposed and simulated in 2012 [C-006]; that it needs no initialization is my reading. No circuit comparison supports simpler computing circuits than CMOS, although one element does take many gate functions.

## 4. Minor and cosmetic points

- A-05 (Cosmetic): H_DMI^z = (H↑+H↓)/2 has the opposite sign from Fig. 1e and 1f.
- A-07: fitted Δ is about 100 upward and 30 downward from Fig. 1d, not 20 and 13; downward I_c0 about -2.7 mA.
- B-06: IMP and RIMP definitions exchanged.
- D-02: the three-level adder is a gate netlist with no stage interface; the abstract of [36] shows none [C-012].
- E-04: cascadability and scalability are untested; the sentence speaks of potential.
- The Fig. 1 caption's panel letters (b) to (e) are shifted by one from the letters on the figure and in the text.
- D-01: half adder needs I0 above the critical current.
- D-04: the magnet must switch below ηI0, not merely below I0.
- D-06: cited junction currents are not compared with a matched logic bit [C-005, C-008].
- E-02: "first initialization-free spintronic full adder" is not established by Fig. 5e, which omits the two-device adder of [26] [C-003].
- E-05: the outlook sentence is not testable as written.
- E-08: parts of the stated challenge had been met before [C-001, C-009].

## 6. References

[31] proposes the mechanism but does not show it accounts for this device's asymmetry [C-002]. [32] applies the logarithmic law to slow (ramp) switching and a 1/τ law to short pulses [C-005]. [30] supports the table entry's initialization-free logic (abstract read) [C-001]. [26] has a two-device adder with initialization and is left out of the comparison [C-003]. [14] is printed with volume and page exchanged (volume 565, page 35). Most background references were checked at record level only or not at all; none of the review's statements rests on them.

## 7. Methods

Current and Hall measurements show deterministic switching clearly (Topic 1). The pulse-width extrapolation is not adequate for the energy claim (Topic 2). The loop-shift analysis lacks alignment and control checks (Topic 3). Logic data lack pulse width, error rates and two-source operation (Topic 4). The adders are not simulated (Topic 5). Only plotted data are available (Topic 6).

## 8. What would settle the open questions

1. Raw sequences for IMP and RIMP, with corrected traces and definitions.
2. Logic truth tables with nanosecond pulses on a scaled cell, with resistance, from two sources, with error rates.
3. Fit parameters and raw data for Fig. 1d.
4. A symmetric-threshold control and calibrated field alignment.
5. A circuit-level adder design with interfaces and simulation.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: all 16 operations in one device | established in part |
| B-02: with only three inputs | established in part |
| B-03: initialization-free | established |
| C-02: ultralow power below 1 fJ/bit | established in part |
| D-05: compact and scalable devices | established in part |
| D-07: first such cascading devices proposed | established in part |
| E-01: first initialization-free 16-function SOT device | established in part |
| E-06: enabled by chirally asymmetric switching | established in part |
| E-07: asymmetry due to the DMI field | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A Ta (5nm)/FeCoB (1.3nm) bilayer (FeCoB=Fe60Co20B20) with perpendicular magnetic anisotropy… | 1 | Supported | none | High |
| A-02 | the Ta/FeCoB device requires a total current (A + B)… | 2 | Supported | none | High |
| A-03 | which suggests that H_DMI^z favors “0” (“1”) states | 2 | Supported | none | Medium |
| A-04 | the coercivity (Hc = /H↑-H↓//2) varies symmetrically with Hx while… | 1 | Supported | none | Medium |
| A-05 | the values of H_DMI^z for the Ta/FeCoB device are measured… | 1 | Partially Supported | Cosmetic | High |
| A-06 | only a small in-plane current (0.1 mA) was applied for… | 1 | Supported | none | Low |
| A-07 | yields a thermal stability factor Δ of 20 (13) and… | 2 | Contradicted | Minor | High |
| B-01 | We experimentally demonstrate all the 16 logic gate operations in… | 2 | Partially Supported | Major | High |
| B-02 | capable of the complete set of 16 Boolean logic operations… | 2 | Partially Supported | Major | Medium |
| B-03 | These results represent the demonstration of the initialization-free complete 16… | 2 | Supported | none | Medium |
| B-04 | the device can achieve the functions of … IMP for… | 2 | Contradicted | Major | High |
| B-05 | the device can achieve the functions of … RIMP for… | 2 | Contradicted | Major | High |
| B-06 | IMP returns “0” only if A = “0” and B… | 1 | Contradicted | Minor | High |
| B-07 | the operation of the programmable logic device in this work… | 1 | Supported | none | High |
| B-08 | Such devices have the potential for field-free operation because the… | 2 | Supported | none | Medium |
| B-09 | The simple architecture also allows for high-sensitivity readout using TMR… | 1 | Supported | none | Low |
| C-01 | This result suggests an ultralow power of 0.85 (0.36) fJ/bit… | 3 | Partially Supported | Major | Medium |
| C-02 | demonstrate an initialization-free, low-power, programmable spin-orbit torque logic device that… | 3 | Partially Supported | Major | High |
| D-01 | the half adder outputs Carry of “1” and Sum of… | 2 | Partially Supported | Minor | Medium |
| D-02 | we first propose a three-input full adder design by cascading… | 2 | Partially Supported | Minor | Medium |
| D-03 | we further propose a simplified two-level three-device full adder architecture. | 2 | Partially Supported | Major | High |
| D-04 | The selector functions as a NOT gate for A=B=“0” and… | 2 | Partially Supported | Minor | Medium |
| D-05 | These compact and scalable computing devices are enabled by the… | 2 | Partially Supported | Major | High |
| D-06 | the in-plane magnet is supposed to have a switching current… | 2 | Partially Supported | Minor | Medium |
| D-07 | We also propose the first initialization-free, all-electrical spin-based cascading computing… | 3 | Partially Supported | Major | Medium |
| E-01 | we have developed the first initialization-free programmable SOT logic device… | 3 | Partially Supported | Major | High |
| E-02 | As compared in Fig. 5e, the two-level three-device full adder… | 3 | Unsupported | Minor | Medium |
| E-03 | Such programmable SOT logic devices can remarkably simplify the computing… | 3 | Partially Supported | Major | High |
| E-04 | Such logic devices are advantageous also for the potential of… | 2 | Partially Supported | Minor | High |
| E-05 | These results pave an intriguing way for the development of… | 3 | Unsupported | Minor | Medium |
| E-06 | These compact and scalable computing devices are enabled by the… | 2 | Partially Supported | Major | High |
| E-07 | Such excellent programmability is enabled by the chirally asymmetric SOT… | 2 | Partially Supported | Major | Medium |
| E-08 | So far, this has remained a major challenge. | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lin et al. 2025 [30] | abstract | confirmed |
| C-002 | Liu et al. 2024 [31] | full text | confirmed |
| C-003 | Zhao et al. 2025 [26] | full text | confirmed |
| C-004 | Garello et al. 2014 | full text | confirmed |
| C-005 | Zhu et al. 2020 [32] | full text | confirmed |
| C-006 | Nikonov et al. 2012 | full text | confirmed |
| C-007 | Wang et al. 2018 [29] | abstract | confirmed |
| C-008 | Zhu et al. 2019 [35] | abstract | confirmed |
| C-009 | Zhao et al. 2021 [28] | abstract | confirmed |
| C-011 | Pai et al. 2016 | abstract | confirmed |
| C-012 | Jung et al. 2022 [36] | abstract | confirmed |
| C-013 | Manipatruni et al. 2019 [14] | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; values read from plots carry about ±0.05 mA and ±3 Oe.
- [30] and [36] were read as abstracts only.
- The prior-work search was short and cannot show that no earlier work exists.
- The checklist benchmarks of the core cards were not reopened.
- P-14's standard is unverified judgement.
