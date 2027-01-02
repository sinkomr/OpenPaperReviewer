# Review of "Universal logic circuit for gate-controlled superconductor-based switches operating at liquid-helium temperatures"

| | |
|---|---|
| Paper | arXiv:2607.00769v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a layout of three NbTiN nanowires with side gates, operated in liquid helium, and reports AND, OR, NOT and COPY operation on two of the wires, with further gates and a half adder as schemes. The nanowire transport, gate suppression with accompanying leakage, volt-level normal-state voltage and four single-gate time traces are shown, and the deposited data reproduce the wire parameters. Three things limit the conclusions. Several tabulated bias currents cannot give the reported output voltages with the measured wire characteristics. The NOT gate's switching is not explained by the measured switching current. And the claims of universality, scalability and building-block suitability go beyond single gates whose outputs cannot drive another gate. The most important single point is the first: the operating conditions of three of the four gates, as tabulated, do not reproduce the data.

**In plain language.** The authors made tiny superconducting wires that can be switched off by a voltage on a nearby electrode, and used them to act as simple logic elements. The switching is real, but the table of settings does not add up for several of the demonstrations. The elements also cannot yet be chained together into a computer circuit.

## 2. What the paper establishes

- The NbTiN wires are superconducting at 4 K and switch at a few hundred microamps with kilo-ohm normal resistance (A-01, A-02, A-03, A-04, A-05, A-06).
- A side-gate voltage suppresses the switching current, with leakage rising over the same range (B-02, D-01); the leakage is measured on every gate.
- The single-wire normal-state voltage is about 2 V for NW1 (C-01).
- The NOT operating values agree with its output (D-12).
- The leakage origin of the effect is stated in line with recent work (F-01).
- Measured data are deposited openly and include the logic traces.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Tabulated bias currents do not reproduce the outputs (D-08, D-09, D-10)

| Gate (table) | Stated Ib (uA) | Stated output (V) | Most the wires can give at that Ib (V) | Ib needed for the output (uA), from deposited V-I |
|---|---|---|---|---|
| AND (5) | 175 | 0.47 | 0.40 | about 270 |
| OR, main (7) | 210 | 0.86 | 0.77 (0.57 in raw sweep) | about 235-240 |
| COPY (9) | 200 | 1.72 | 1.17 | about 295 |
| NOT (8) | 260 | 0.16 | consistent | 260 |

The bound is Ib times the normal resistance from SI Table 2 (parallel combination for AND). For COPY the swept switching current at the high input level, about 240 uA (SFig. 3), is also above the 200 uA bias, though the NOT data show switching can occur below the swept value. The bias settings in the deposited file names match the AND and OR tables, so the conflict may lie in the source calibration, the series resistor or a change in the wires between runs; the paper does not allow these to be told apart. The traces themselves are not in question here; the stated operating points are. Confidence is High.

![Deposited V-I curves against tabulated bias and reported output](figures/iv_vs_tabulated_bias.png)

*At the dotted line (tabulated bias) neither wire reaches the red line (reported output). Redrawn from the deposited data of Berke et al. (doi:10.5281/zenodo.21066259, CC BY 4.0); the negative sweep is sign-flipped to show the retrapping branch.*

#### I-2: The NOT switching is not explained by the measured switching current (D-06)

From the 0.16 V output across the 1 kOhm shunt, the first wire carries about 100 uA, while its swept switching current at the pulse voltage is about 150-170 uA. The output does fall, so something switches it that the quasi-static curves do not capture, unless the resistor arm has more than about 0.45-0.8 kOhm extra series resistance. Also, the second wire recovers by dropping below its retrapping current, not its critical current. Branch currents measured during the sequence would settle it. Confidence is Medium.

#### I-3: Universality, building-block and scalability claims exceed the demonstration (E-01, E-02, E-03, E-08, C-04)

Gate outputs are 0.16-1.72 V, while each input is a 5 V step (1.69 V for COPY) on a DC offset of 8-58 V, so no output can drive another gate (implied gain for NOT about 0.03). The four gates are realised one at a time, so the functionally complete set is never composed. NOR, NAND, XOR and the half adder are not measured; their calculated curves use 15 and 4 kOhm, 200 Ohm and 43 uA, unlike the device. Speed is borrowed from an Al/InAs switch [C-003], and scaling is not tested: gate onsets are about 9, 30 and 59 V on three gates. Comparable work states that the output/gate mismatch is what blocks fan-out [C-002]. Two cascaded gates, a measured composed function and pulsed timing on these wires would settle it.

## 4. Minor and cosmetic points

- D-02 to D-05: the wires latch, and the bias reset the paper says is needed (Sec. 3B; SI p. 4) is not plotted or timed. The truth tables are those of a clocked circuit, run as nanowire cryotron logic has been [C-001]. The OR traces show brief drops to zero, and the NOT file has a column, identified as the bias from its value, that goes to zero at each high-to-low input step [C-005]. Plot the bias with each trace and count errors.
- D-07: one input amplitude, chosen about equal to the output level, is matched. The output is set by bias current and wire resistance, so arbitrary analogue values are not copied.
- B-01: offset is 37.8 V (Table 3) to a floor of 37.5 uA, not about 40 V to zero.
- B-03: isolated dips of up to about 100 uA are attributed to thermal fluctuations without statistics.
- B-04: the "saturation" equals the retrapping current.
- C-02: other superconducting devices are not all limited to millivolts; ref. [31] reports volts [C-001].
- C-03: the comparison list includes theory papers [C-004]; [8], [12] and [17] appear to be theory from their titles (unverified).
- D-11: the series OR needs both wires to switch, not one; Table 6 says 0.47 V, SFig. 4 shows 0.71 V.
- D-13: data for the other characterised devices are not shown (Cannot Evaluate).
- E-04: the SFig. 6 bias current is not stated.
- E-05: the measured NOT gain cannot sustain a ring oscillator.
- E-06: a proposed half adder is compared with measured ones.
- E-07: changing gate also needs new bias and offsets, not only connections.
- E-09: gate leakage and the resistive output state dissipate power.
- Cosmetic: two SFig. 2 panels labelled c; SFig. 3 labelled (b); NAND text says inputs on NW1 and NW2 where the figure shows NW1 and NW3; year of [40] differs from its record; several typos.

## 6. References

[35] supports its use. [31] supports the half-adder comparison in part and shows volt-level output in another superconducting device. [26] supports fast switching in a different device only. [13], listed among devices, is theory; from their titles alone (not opened, unverified), so are [8], [12] and [17] [C-006, C-007, C-008]. Recent-work citations on leakage [18-25] were not individually opened. All DOIs matched by lookup except year differences for [33] and [40]; [32] was not checked.

## 7. Methods

Fabrication recipe, leakage monitoring, thresholds and open data are sound. Gaps: device geometry and statistics; no bias/reset waveform or error counts; operating tables inconsistent with the wire curves; calculations made with other parameters and without code.

## 8. What would settle the open questions

1. Applied bias current per logic run, with source and series-resistor calibration (I-1; there are no Critical findings).
2. Branch currents during NOT (I-2).
3. One gate driving another, or a CMOS receiver (I-3).
4. A measured composed function or half adder; pulsed timing on these wires (I-3).
5. Logic traces replotted with the bias waveform, plus error counts (D-02 to D-05).
6. COPY output versus input amplitude (D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: liquid-helium operation | established |
| C-01: about 2 V output for NW1 | established |
| D-01: gate-controlled two-state switch | established |
| C-04: no amplification, simpler CMOS interfacing | established in part |
| E-01: universal logic circuit as building block | established in part |
| E-02: functionally complete set demonstrated | established in part |
| E-03: all gates and half adder with three wires | established in part |
| E-08: layout, scalability, speed make it a candidate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | NbTiN keeps the device superconducting in liquid He | 1 | Supported | none | High |
| A-02 | Tc about 12 K | 1 | Supported | none | Medium |
| A-03 | Long, resistive wires give high Rn | 1 | Supported | none | Medium |
| A-04 | NW1 V-I parameters | 1 | Supported | none | High |
| A-05 | Hysteresis indicates Joule heating | 1 | Supported | none | High |
| A-06 | NW2 behaves like NW1 | 1 | Supported | none | High |
| B-01 | Gate suppression window of NW1 | 2 | Partially Supported | Minor | High |
| B-02 | Leakage rises where Isw is suppressed | 1 | Supported | none | High |
| B-03 | Plateau scatter attributed to thermal fluctuations | 2 | Unsupported | Minor | Medium |
| B-04 | Suppression floor attributed to He cooling | 2 | Unsupported | Minor | Medium |
| C-01 | About 2 V output just above switching | 1 | Supported | none | High |
| C-02 | Other superconducting devices limited to mV | 2 | Partially Supported | Minor | High |
| C-03 | Much higher N-state voltage than listed devices | 2 | Partially Supported | Minor | Medium |
| C-04 | Volt-level output removes need for amplification and eases CMOS interfacing | 2 | Partially Supported | Major | Medium |
| D-01 | Gate voltage switches the wire between two states | 1 | Supported | none | High |
| D-02 | AND truth table reproduced | 2 | Partially Supported | Minor | High |
| D-03 | OR truth table reproduced | 2 | Partially Supported | Minor | High |
| D-04 | NOT truth table reproduced | 2 | Partially Supported | Minor | High |
| D-05 | COPY truth table reproduced | 2 | Partially Supported | Minor | High |
| D-06 | Mechanism of the NOT gate | 2 | Partially Supported | Major | Medium |
| D-07 | COPY can reproduce analogue values | 2 | Partially Supported | Minor | High |
| D-08 | COPY operating values | 1 | Contradicted | Major | High |
| D-09 | Main-text OR operating values | 1 | Contradicted | Major | High |
| D-10 | AND operating values | 1 | Contradicted | Major | High |
| D-11 | Second OR realisation: values and explanation | 2 | Partially Supported | Minor | High |
| D-12 | NOT operating values | 1 | Supported | none | Medium |
| D-13 | Only two devices used for logic | 1 | Cannot Evaluate | Minor | High |
| E-01 | A universal logic circuit is introduced as a building block | 2 | Partially Supported | Major | Medium |
| E-02 | Functionally complete set demonstrated | 2 | Partially Supported | Major | High |
| E-03 | All gates and half adder with at most three wires | 2 | Partially Supported | Major | High |
| E-04 | Calculated outputs for NOR, NAND, XOR, half adder | 2 | Partially Supported | Minor | High |
| E-05 | Ring oscillator can be built | 2 | Unsupported | Minor | High |
| E-06 | Same functionality with three wires as many devices elsewhere | 2 | Unsupported | Minor | High |
| E-07 | Gates are switched by choosing connections | 1 | Partially Supported | Minor | High |
| E-08 | Layout, scalability and speed make it a candidate | 2 | Partially Supported | Major | Medium |
| E-09 | Dissipationless operation and scalable architecture | 2 | Partially Supported | Minor | High |
| F-01 | GCS origin is likely leakage at high gate voltage | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McCaughan and Berggren 2014 | full_text (arXiv) | confirmed |
| C-002 | Ruf et al. 2024 | full_text (arXiv) | confirmed |
| C-003 | Scherübl et al. 2025 | full_text (arXiv) | confirmed |
| C-004 | Solinas et al. 2021 | full_text (arXiv) | confirmed |
| C-005 | Berke, source data, Zenodo 2026 | full_text | confirmed |
| C-006 | Amoretti et al. 2022 ([8]) | metadata | unverified |
| C-007 | Mercaldo et al. 2020 ([12]) | metadata | unverified |
| C-008 | Mercaldo et al. 2021 ([17]) | metadata | unverified |

The checklist cards' own benchmark sources are not relied on by any finding.

## Appendix C: Limits of this review

- [31], [35], [26], [13] were read as arXiv preprints; published versions not opened.
- [1], [8]-[12], [14]-[25], [32], [40] and others were not opened; statements about them rest on records or titles and are marked so.
- The deposited files' columns beyond those in the README were identified by inspection; the NOT bias column is such an identification. Raw logic files contain no bias current for the other gates.
- The V-I sweeps and logic runs may differ in cooldown or wiring; I-1 and I-2 assume the wires did not change.
- No measurement of branch currents exists, so I-2 is an inference.
