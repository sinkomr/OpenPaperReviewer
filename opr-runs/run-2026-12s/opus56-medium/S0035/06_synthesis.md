# Review of "Two-dimensional Thyristor"

| | |
|---|---|
| Paper | arXiv:2611.30748v1 (23 November 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a thyristor made from a bilayer WSe2-MoSe2-WSe2-MoSe2 lateral heterostructure, with 183 V forward blocking, avalanche breakdown with an ionization index of 32, regenerative feedback, latching, and control by gate, temperature and light. The switching itself is well shown: forward blocking and snapback in many devices, a breakover voltage that falls with gate voltage, temperature (under gate bias) and light, and two states at one current in one device. The explanation and several headline numbers are not. The most important reason is that key figures do not show what they are said to show. The fit behind n = 32 covers 17-24 V, while the 183 V curve it is attributed to begins near 30 V. The latching figure looks the same with and without a gate pulse. The on-state curves given as gate, slew-rate and temperature dependence are the same curves within reading error. No transistor gain, single-junction control or time trace is shown, so the regenerative mechanism is plausible but untested.

**In plain language.** The authors grew a very thin strip of two alternating semiconductors and found that it blocks voltage and then suddenly conducts, as a thyristor switch does. That behaviour is real in their data, and a gate, heat or light can change when it happens. What is not yet shown is why it happens, or that a short gate pulse can switch the device on and leave it on. Some graphs also need to be checked against the raw data, because curves with different labels coincide.

## 2. What the paper establishes

- **The structure (A-01, A-02).** Alternating MoSe2 and WSe2 domains grown side by side, with a continuous lattice at the interface imaged. The growth recipe is given in useful detail.
- **Snapback (B-01).** One device blocks to 183 V and falls by about 175 V.
- **Gate control of breakover (D-01).** Shown in one device and in statistics over about 15 devices.
- **Bistability (D-07).** An up-and-down sweep at gate 8 V shows two voltages at one current, in one device.
- **Heat and light (E-01, F-01).** Breakover falls from about 57 to 11 V between 21 and 160 °C at gate +2 V, and by 70-75% under 70 µW at 532 nm.
- **Photocurrent at the middle junction (C-05).** The map places it there clearly.
- **Novelty (G-02).** Searches in this run found no earlier 2D thyristor. This is weak support, at low confidence.

Two practices deserve credit: the box plots show every device as a point, and the current-driven sweep is the right way to trace a snapback curve.

## 3. Main problems

### 3.1 Critical

#### I-1: The index n = 32 was not measured on the 183 V device (C-01, C-02)

The caption of Fig. 1f gives n = 32 "for Fig. d". The axis of Fig. 1f runs from ln V = 2.84 to 3.18, which is 17-24 V. Fig. 1d starts at about 30 V and breaks over at 183 V, where ln V = 5.21. In the formula used, ln(1-1/M) reaches zero at the breakdown voltage [C-001]; in Fig. 1f that is about 19-20 V, and points continue beyond it. The slope of 32 is drawn correctly, but for a curve that is not identified. The conclusion that the avalanche "outperforms that of conventional semiconductors" rests on this number and on no comparison. It also misreads n: at 0.9 of the breakdown voltage, n = 32 gives a gain of 1.04 and n = 4 gives 2.9. A large n means an abrupt onset, not more gain, although the cited reference makes the same link.

*Would resolve it:* the fit on the Fig. 1d data, with the reference current stated.

#### I-2: Latching after a gate pulse is not shown (D-06, D-08)

Fig. 2c is read after the gate pulse has ended. Its traces for 0, 1 and 2 V nearly coincide: breakover shifts only from 19 to 17.5 V, at the same current. The device therefore switches in the same way without a pulse. The anode current, not the gate, puts it in the low-voltage state. For the holding current, the text describes a downward sweep, but the inset of Fig. 2h repeats the points of the upward curve in the main panel, and both currents are marked on that one curve. The hysteresis in Fig. 2i is separate evidence and stands: the device is bistable at constant gate voltage.

*Would resolve it:* voltage against time at an anode current below breakover, with and without a gate pulse, and the downward sweep.

### 3.2 Major

#### I-3: The same on-state curves appear under three labels (D-02, D-03, E-04)

The five on-state branches of Fig. 2a (gate 0-8 V), the five of Fig. 2f (five slew rates) and five of the eight in Fig. 3a (room temperature to 100 °C) coincide at eight current levels to within 0.11 V, about one pixel, over a range of 5.5-21 V. The parts of the curves below breakover differ. Within Fig. 3a, neighbouring on-state branches are also the same curve moved sideways by a fixed voltage, constant to 0.04 V, in six of seven steps; the paper does not mention this. At most one of the labels can describe the on-state branches unless there is an explanation the paper does not give. The effect of gate, slew rate and temperature on the holding or on-state voltage is therefore not established from these curves. The breakover trends have their own statistics (Figs 2e, 2g, 3e) and stand. The review describes what the figures show and does not say how it came about.

*Would resolve it:* the raw data files for the three panels.

#### I-4: Avalanche and regeneration are inferred, not tested (C-03, C-04, C-06, C-07, F-02)

- The photocurrent map stops at 4 V and gives no gain.
- The rise of breakover with temperature has the sign avalanche would give, but the on-state voltage rises with it, and the trend reverses at gate +2 V, which the paper assigns to thermal leakage.
- No gain of either equivalent transistor is given. At gate +2 V, at 21 and 40 °C, the blocking current is linear in voltage up to breakover.
- S-type curves occur in WSe2 without any junction, in vertical devices 20-40 nm thick [C-002], and in trap-rich double-injection diodes [C-003]. Estimated Joule heating excludes the first cause for the nA devices (below 0.03 K) but not for the 183 V device (3-56 K).
- Typical on-state voltages are 17-33 V and nearly independent of current. Two forward junctions in these materials could drop only a few volts. The paper mentions series resistance, but a fixed resistance would not give a constant voltage; where the rest drops is not measured.
- Light is applied steadily during sweeps, so it lowers the breakover voltage; it is not shown to trigger switching.

*Would resolve it:* transistor gains up to breakover, the same sweep on p-n and p-n-p devices, and photocurrent gain at J2 up to breakover.

#### I-5: The headline electrical values describe one unusual device (B-02, B-03, B-04, A-05)

Fig. 1d is called representative. The device statistics run from 45 to 86 V with a median of 68 V, so 183 V is about twice the largest value shown. Its breakover current is about a thousand times that of the other devices. The "ultralow" holding voltage of about 5 V belongs to this device; the statistics give 17-28 V. The field of ~1 MV/cm is 1.83 MV/cm by the paper's own inputs, and it rests on a KPFM width of about 1 µm with no data shown and no bias stated, although the width of a 2D junction grows with voltage [C-004].

*Would resolve it:* open-gate statistics that include this device, and a potential profile under bias.

#### I-6: The wider claims go beyond the measurements (G-01, G-03, G-04, G-05, E-05)

No single-junction control is shown for the contrast with diodes. No ESD pulse test, standby power, logic operation or switching time is reported. Operation to 160 °C is shown, but with about 80% of the blocking voltage lost and no cycling test.

*Would resolve it:* the missing tests, or narrower wording.

## 4. Minor and cosmetic points

- **Data not available (A-03, A-04, A-06, F-03, G-06):** transfer curves, KPFM map, layer comparison, optical fits of n and the comparison table.
- **Sweep settings (A-07):** 99 nA steps cannot give curves that break over at 0.1-25 nA.
- **Current scale (E-02):** Figs 3a and 3c differ tenfold, though said to be the same data.
- **Wording against figure (D-05):** the text says a lower dI/dt minimizes the voltage drop; the inset of Fig. 2f shows the opposite.
- **Mechanisms asserted (D-04, D-09, E-03):** depletion-edge lag, collapse at a threshold current density, and space-charge-limited conduction have no test behind them.
- **Unexplained value:** Fig. 2i shows breakover at 50 V at gate 8 V; the largest value in Fig. 2e is 23 V.
- **Laser spot:** 0.1 µm in the Fig. 4 caption, ~1 µm in the Methods.
- **Labels:** the inset axis of Fig. 1g says "log" but is linear; "sub-nm" is used for a 1.2 nm layer; the Fig. 2g caption gives 0.01 to 1 s "in steps of 0.5s".
- **References:** 39-45 are not cited in the text; the title of 34 differs from its current record.

## 6. References

- **Support their use:** 33 (growth).
- **Support in part:** 36. It supplies the fitting method and the same reading of n, in MoS2 transistors without a p-n junction.
- **Could not be settled from the abstract:** 37 (exciton theory; the abstract does not mention impact ionization) and 38 (field-controlled thyristors; the abstract does not mention space-charge-limited conduction).
- **Not cited in the text:** 39-45, of which 41 and 45 were read at abstract level.

## 7. Methods

- **Sound:** the growth recipe, the interface imaging, the choice of current drive, and the display of individual devices.
- **Gaps:** the substrate potential is not stated, and at 183 V across 285 nm of oxide it could induce up to 1.4 × 10^13 carriers per cm²; sweep settings are unreported for most figures; multiplication is not tied to a reference current; there is no control device; and there are no time traces.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. The n fit repeated on the Fig. 1d data, with the reference current.
2. A voltage-time trace at fixed anode bias below breakover, with and without a gate pulse.

Then, most decisive first:

3. Raw data for Figs 2a, 2f, 2h, 3a and 3c.
4. Gains of both equivalent transistors, and the same sweep on single-junction and two-junction devices.
5. Photocurrent gain at J2 up to breakover.
6. Potential profile along the channel in the blocking and on states, with the substrate potential stated.
7. Switching transients and pulsed high-current tests.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 183 V breakover, 175 V drop | established |
| B-02: Critical field | established in part |
| B-03: Ultralow holding voltage | established in part |
| C-01: Ionization index of 32 | contradicted |
| C-03: Temperature trend as avalanche evidence | established in part |
| C-06: Regenerative switching | established in part |
| D-01: Gate lowers breakover voltage | established |
| D-06: Latching after a gate pulse | not established |
| D-07: Bistability under constant gate | established |
| F-01: Light lowers turn-on voltage by 70% | established |
| G-01: Multijunction thyristor behaviour unlike a diode | established in part |
| G-02: No earlier 2D thyristor | established |
| G-04: New route to switching, latching, low standby power and logic | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Laterally grown multijunction | 1 | Supported | none | High |
| A-02 | Sharp lateral interface | 1 | Supported | none | Medium |
| A-03 | Polarity of the two materials | 2 | Cannot Evaluate | Minor | High |
| A-04 | KPFM potential step | 2 | Cannot Evaluate | Minor | High |
| A-05 | Depletion width | 2 | Cannot Evaluate | Major | High |
| A-06 | Bilayer best | 2 | Cannot Evaluate | Minor | High |
| A-07 | Stated sweep settings | 1 | Contradicted | Minor | High |
| B-01 | 183 V breakover, 175 V drop | 2 | Supported | none | High |
| B-02 | Critical field | 2 | Partially Supported | Major | High |
| B-03 | Ultralow holding voltage | 2 | Partially Supported | Major | High |
| B-04 | Representative curve | 2 | Contradicted | Major | High |
| C-01 | Ionization index of 32 | 3 | Contradicted | Critical | High |
| C-02 | More efficient than conventional semiconductors | 3 | Unsupported | Major | Medium |
| C-03 | Temperature trend as avalanche evidence | 2 | Partially Supported | Major | Medium |
| C-04 | Photocurrent as avalanche evidence | 2 | Unsupported | Major | High |
| C-05 | Photocurrent peaks at J2 | 1 | Supported | none | High |
| C-06 | Regenerative switching | 3 | Partially Supported | Major | Medium |
| C-07 | On-state carried by two forward junctions | 2 | Unsupported | Major | Medium |
| D-01 | Gate lowers breakover voltage | 2 | Supported | none | Medium |
| D-02 | Gate lowers holding voltage | 2 | Unsupported | Major | High |
| D-03 | Slew-rate dependence | 2 | Partially Supported | Major | High |
| D-04 | Cause of the slew-rate effect | 2 | Unsupported | Minor | Medium |
| D-05 | Slow ramps minimize the drop | 1 | Contradicted | Minor | High |
| D-06 | Latching after a gate pulse | 2 | Unsupported | Critical | Medium |
| D-07 | Bistability under constant gate | 2 | Supported | none | Medium |
| D-08 | Latching current exceeds holding current | 2 | Unsupported | Major | High |
| D-09 | Constant snapback current as evidence | 2 | Unsupported | Minor | Medium |
| E-01 | Breakover falls with temperature under gate bias | 2 | Supported | none | Medium |
| E-02 | Linear blocking current | 1 | Partially Supported | Minor | High |
| E-03 | Space-charge-limited conduction | 2 | Unsupported | Minor | Medium |
| E-04 | On-state voltage falls with temperature | 2 | Partially Supported | Major | High |
| E-05 | Stable operation to 160 °C | 2 | Partially Supported | Major | High |
| F-01 | Light lowers turn-on voltage by 70% | 2 | Supported | none | High |
| F-02 | Light triggers switching by photomultiplication | 2 | Unsupported | Major | High |
| F-03 | Threefold fall in ionization coefficient | 2 | Cannot Evaluate | Minor | High |
| G-01 | Multijunction thyristor behaviour unlike a diode | 3 | Partially Supported | Major | High |
| G-02 | No earlier 2D thyristor | 2 | Supported | none | Low |
| G-03 | Intrinsic ESD protection | 3 | Unsupported | Major | High |
| G-04 | New route to switching, latching, low standby power and logic | 2 | Partially Supported | Major | High |
| G-05 | Fast switching | 2 | Unsupported | Major | High |
| G-06 | Benchmark against other thyristors | 2 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Verma, U. Patbhaje, A. A. Shah, A. B. Dar, M. Shrivastava, Impact ionization and the paradox of defects in transition metal dichalcogenide FETs, npj 2D Materials and Applications 9 (2025) | full_text | confirmed |
| C-002 | M. Wang et al., S-type Negative Differential Resistance in Semiconducting Transition-Metal Dichalcogenides, arXiv (2019) | full_text | confirmed |
| C-003 | A. K. Kapoor, H. T. Henderson, Variable N-type negative resistance in an injection-gated double-injection diode, IEEE Transactions on Electron Devices 28, 275-280 (1981) | abstract | confirmed |
| C-004 | H. Ilatikhameneh et al., Impact of Dimensionality on PN Junctions, arXiv (2016) | full_text | confirmed |
| C-005 | P. K. Sahoo et al., One-pot growth of two-dimensional lateral heterostructures via sequential edge-epitaxy, Nature 553, 63-67 (2018) | full_text | confirmed |
| C-006 | J. Kim et al., Channel-Length-Modulated Avalanche Multiplication in Ambipolar WSe2 Field-Effect Transistors, ACS Nano 16, 5376-5383 (2022) | abstract | confirmed |
| C-007 | B. J. Baliga, Temperature dependence of field-controlled thyristor characteristics, IEEE Transactions on Electron Devices 28, 257-264 (1981) | abstract | confirmed |
| C-008 | S. L. Miller, Avalanche Breakdown in Germanium, Physical Review 99, 1234-1241 (1955) | abstract | confirmed |
| C-009 | R. Rosati et al., Impact of Charge-Transfer Excitons on Unidirectional Exciton Transport in Lateral TMD Heterostructures, Nano Letters 25, 11319-11324 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary files the paper mentions were not on arXiv, so six claims could not be evaluated, among them the KPFM width used in the critical field.
- C-003, C-006, C-007, C-008 and C-009 were read as abstracts only.
- Values were read from the published figures at 400 dpi. The coincidence in I-3 was measured on the published figures (images for Figs 2a and 2f, vector paths for Fig. 3a), not on data.
- The heating estimate assumes one-dimensional heat flow through the oxide with k = 1.4 W/m/K, a textbook value. The two-junction voltage limit uses optical emission energies.
- The square law for space-charge-limited current and standard practice for ESD tests are from general knowledge and were not checked.
- No person has checked this review.
