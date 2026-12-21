# Review of "Two-dimensional Thyristor"

| | |
|---|---|
| Paper | arXiv:2611.30748, version v1 (23 November 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-20) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary files the paper mentions were not available (they are not on the arXiv record), so nine claims whose evidence is only there received Cannot Evaluate.

## 1. Summary

The paper reports a lateral WSe2-MoSe2-WSe2-MoSe2 device, grown by sequential edge epitaxy, and calls it a two-dimensional thyristor. What the figures establish is a reproducible current-controlled snapback: a blocking branch, a fall in voltage and a conducting branch, with a breakover voltage that a gate, temperature, sweep rate and light all shift, and that reached 183 V in one device. What they do not establish is that the device works as a thyristor. Latching is claimed from pulsed-gate traces that are the same with and without a gate pulse (D-06). No device with fewer junctions was measured, the conducting state holds 17 to 32 V in most panels where two forward-biased junctions could drop about 3 V, and the quantitative evidence for avalanche (the fit giving n = 32) covers 17 to 19 V while the trace it is attributed to starts at 31 V. The conducting branches of three main panels, labelled as gate, sweep-rate and temperature series, coincide within 0.2 V. The single most important reason for the assessment is that every curve is taken by forcing the current, a method that traces the S-shaped characteristic well and cannot show latching or bistable switching.

**In plain language.** A thyristor is a switch that, once triggered, stays on by itself until the current is cut. The paper shows a very thin device whose voltage collapses once the current passes a threshold, and shows that a gate, heat and light move that threshold; these results look solid. It does not show the device being triggered and then staying on, and it does not rule out simpler reasons for the collapse. Several figures also disagree with each other or with the text in ways that only the original data can resolve.

## 2. What the paper establishes

- **Snapback switching (B-01, Supported).** A blocking branch followed by a fall to a low-voltage conducting branch is shown in Fig. 1d and reproduced in seven further panels and in the statistics.
- **A 183 V breakover in one device (B-02, B-03, Supported).** Fig. 1d reads 184 ± 2 V with a drop of 175 to 180 V. The text labels it the maximum; the other devices at CG = 0 V span 45 to 86 V (Fig. 2d).
- **Gate control of the breakover voltage (D-01, Supported).** Breakover falls from 53.8 to 24.5 V in one device for gate voltages of 0 to 8 V, and from a median of 68 V to 12 V across about 15 to 20 points per setting. The snapback current stays at 0.022 to 0.030 µA (D-02), which shows the trigger is a current threshold and, at about 1 µW, not self-heating.
- **Sweep-rate, temperature and optical control (D-10, E-01, C-06, F-01, Supported).** Faster sweeps lower the breakover voltage (medians 55 to 18 V). At CG = +2 V it falls with temperature (57 to 10 V between 21 and 160 °C); at CG = 0 V it rises (29 to 71 V in one device). Light at 70 µW lowers it by 75% in the medians (70 to 17.5 V), close to the "approximately 70%" of the abstract, with non-overlapping distributions at each power. Heating raises the breakover voltage at CG = 0 V, so the optical effect is not laser heating.
- **Material (A-03, C-01, Supported; A-01, A-02, Partially Supported).** A multi-band lateral flake, a lattice-continuous boundary with a Z-contrast change, a single diffraction pattern, and a photocurrent maximum at one junction are shown. The growth recipe is specific enough to repeat.
- **Presentation.** Most trends are given as a representative curve together with a distribution over devices or sweeps, and the best device is labelled as the maximum in the text.

A limited search found no earlier four-layer thyristor made from two-dimensional semiconductors (G-03, Supported with low confidence).

## 3. Main problems

### 3.1 Critical

#### I-1: Latching is not demonstrated (D-06, D-07, D-09)

The paper defines the test: turn the device on with the gate, remove the gate, and see that it stays on (p. 7). In Fig. 2c the gate pulse ends before the measurement window, and the trace for a 0 V pulse (no gate pulse) is the same as for 1 V and 2 V: the same blocking branch, breakover at 18.7, 18.0 and 17.5 V, the same conducting branch at 3.7 V. At no anode current does the measured state differ between pulse and no pulse. Fig. 2h, offered for the latching and holding currents, is one trace with two levels marked on it (5 nA and 3.2 nA); the gate-removal and downward-sweep measurements the text describes are not shown (D-07). Fig. 2i, offered as dual-sweep hysteresis, shows a single S-shaped trace in one colour, and its 50 V breakover at CG = 8 V disagrees with Fig. 2a (24.5 V) and Fig. 2e (7 to 23 V) (D-09). No voltage or current against time appears anywhere. Because all curves are current-forced, the device being "on" above the snapback current follows from the forced current, with or without a gate.

What would resolve it: a time trace at fixed anode voltage and load, off before a single gate pulse, on after it, and off only when the current is brought below a holding value; then the same with a light pulse.

### 3.2 Major

#### I-2: Thyristor action is not separated from other causes of S-shaped switching (G-01, G-02, C-08, C-09, D-08)

Regeneration between the inner layers is inferred from the snapback alone (C-08). The abstract contrasts the device with single-junction diodes, but no single junction, single band or three-layer segment was swept under the same conditions (G-02), although the device of Fig. 1d has a fourth electrode on the inner n-type band. A source the paper itself cites reports thyristor-like voltage-current characteristics "as a bulk phenomenon" in a material with no junctions [C-004], so the curve shape does not identify the structure responsible. The conducting state is also not that of a latched four-layer device: two forward-biased junctions of these materials can drop about 3 V (band-gap energies of 1.53 and 1.6 eV [C-002]), while the on-state sits at 19.1 V in Fig. 2a, at a median of 23 V in Fig. 2d and at 32.3 V in Fig. 4b, on a vertical branch that is not a series resistance (C-09). Bistability is shown only as a curve shape: two branches share a voltage range, but two stable states at one bias and switching between them are not shown (D-08). The identification as a thyristor therefore stands only in the narrower form of a multijunction device with thyristor-like, tunable snapback (G-01).

What would resolve it: the same sweeps on the p1-n1-p2 and n1-p2-n2 segments and on one junction of the same flake; the potential profile along the channel in the on-state.

#### I-3: The evidence for avalanche does not reach the device or the voltage it is claimed for (C-10, C-02, C-03, C-04)

The fit that gives n = 32 is said in the caption to be for the trace of Fig. 1d. Its points span 17.2 to 18.7 V and saturate from 20 V, while Fig. 1d has no data below about 31 V and breaks over at 183 V (C-03). M and its baseline current are not defined, although the cited source defines them [C-001]. The photocurrent map offered as evidence of multiplication stops at 3.9 V and shows collection at a junction, not gain; no exponential dependence is plotted (C-02). The conclusion that the avalanche "outperforms that of conventional semiconductors" has no comparison values in the main text, and in the fitted model a larger n means a sharper onset and less multiplication below breakdown (M = 2.9 for n = 4 and 1.04 for n = 32 at nine tenths of the breakdown voltage), not more (C-04). What remains is that the field is concentrated at one junction and that, at CG = 0 V, breakover rises with temperature in one device, the sign impact ionization would give (C-07). Avalanche is a reasonable candidate and is not validated (C-10).

What would resolve it: photocurrent gain against bias up to breakover; the fit redone on a stated device with the baseline and range shown; a reversible temperature series in vacuum.

#### I-4: The same conducting branches appear in three panels under different labels (D-03, D-11, E-03)

At 0.45 µA the conducting branches of Fig. 2a (gate voltage 0 to 8 V) are at 19.1, 15.8, 10.8, 7.5 and 5.6 V; those of Fig. 2f (sweep rate) at 19.05, 15.7, 10.8, 7.4 and 5.5 V; the first five of Fig. 3a (temperature, RT to 100 °C at CG = +2 V) at 19.2, 15.9, 10.9, 7.6 and 5.6 V. They agree within the reading uncertainty of 0.1 to 0.2 V along the branch down to 0.06 µA, while the blocking branches differ. The labels conflict with one another (Fig. 3a puts CG = +2 V at 19.2 V, Fig. 2a at 15.8 V), and between devices the holding voltage scatters over 17 to 28 V (Fig. 2d). The paper does not say that any panel is replotted. Fig. 3d agrees within 0.2 V with the curves of Fig. 3a when the on-state voltage is read at the foot of the branch (0.028 µA), so its points coincide with those curves, and device statistics separate from them are not evident; on the same reading the ΔV values in the inset of Fig. 2f are within 2 V of the curves beside them for four rates and 7 V below them at the lowest rate. Neither panel states its definition. The review cannot tell which labels are right; until the source of each curve is given, the dependence of the holding voltage on gate voltage, sweep rate and temperature is not independently evidenced.

What would resolve it: the data file behind every curve of Fig. 2a, 2f and 3a with device and conditions, and the definition of on-state voltage used in Fig. 3d.

#### I-5: The critical field of about 1 MV/cm does not follow from the inputs (B-05)

The paper divides the breakover voltage by a depletion width of about 1 µm from KPFM. With its own numbers that is 183 V / 1 µm = 1.8 MV/cm, not 1. The width was measured without bias and its data are not shown. In a two-dimensional junction the width grows linearly with the potential across it [C-003], so 1 µm at about 1.6 V or less becomes about 110 µm at 183 V, and about 11 µm even on the square-root law of a bulk junction; the anode-to-cathode spacing is about 15 µm. The mean field over the channel is then of order 0.1 MV/cm, and breakover may be set by the depletion region reaching the next junction. The estimate ignores screening by the substrate, whose bias is not stated.

What would resolve it: potential profiles of J2 under reverse bias up to breakover.

#### I-6: Current handling and ESD protection are claimed without a measurement (G-04)

The introduction states "high current-handling capability" and "intrinsic ESD protection". The largest current shown is 100 µA in one device; every other panel stops at 0.5 µA or less with 5 to 32 V across the device. No discharge test, failure current or current per width is reported.

What would resolve it: a pulsed high-current characteristic to failure, normalized to channel width.

## 4. Minor and cosmetic points

- B-04: the conclusion gives 183 V and 175 V as typical of "such" thyristors; the paper's medians are 68 V and 46 V.
- B-06: "ultralow holding voltage" has no benchmark; the median at CG = 0 V is 23 V.
- C-05: the causes offered for the large n are untested; reference 37 concerns excitons.
- C-07: the positive temperature coefficient at CG = 0 V (a factor of 2.4 over 99 K) is shown for one device heated in air with no return sweep.
- D-04, D-12: the mechanisms offered for the constant snapback current and for the sweep-rate dependence are untested; an estimate puts the junction's response about three hundred times faster than the shortest step.
- D-05: the post-pulse holding voltage is the same for all gate pulses, as stated; the cause is not measured.
- D-13 (Contradicted): the text says a lower sweep rate minimizes the voltage drop; the inset of Fig. 2f shows the largest drop at the lowest rate.
- D-14, E-06: the number of devices is never stated; "precisely tuned" is not supported by the spread.
- E-02: the sign reversal of the temperature trend between CG = 0 V and +2 V is not explained or shown in one device; the current axis of Fig. 3c is a factor of ten below Fig. 3a and 3b.
- E-04: a linear blocking characteristic is attributed to space-charge-limited conduction, which is quadratic in voltage [C-006]; reference 38 could not be read [C-009].
- E-05, F-05, G-05, G-06, G-08: stability, fast switching, standby power, scalability and platform claims have no measurement behind them.
- F-02, F-03: light is said to act by avalanche photomultiplication on p. 9 and by suppressing avalanche on p. 11; no gain is measured; added photocurrent reaching a fixed threshold would explain the shift.
- F-04: Fig. 4b and 4d differ by up to 4 V in on-state voltage.
- A-04 to A-10, G-07: thickness, KPFM, transistor, rectification, layer-number and benchmark data are stated without a figure in the main text.
- Cosmetic: "open gate" and "CG=0V" are used for the same data; the laser spot is 0.1 µm in the Fig. 4 caption and about 1 µm in the Methods; the thickness is 1.2 nm in the abstract and "sub-nm" on p. 9; the cathode is "(C)" in the Fig. 1 caption and "(K)" in the figure; the inset of Fig. 1g is labelled logarithmic but is linear; Fig. 2c labels the current in nA and its inset in µA; the Fig. 2g caption gives impossible step values; p. 5 cites Fig. 2c where Fig. 2b seems meant; the stated sweep recipe cannot produce the nanoampere panels; references 39 to 45 are never cited; reference 22 is cited as a conventional thyristor but is an organic salt; reference 34 is cited for thyristor functionality but concerns excitons; the arXiv listing of the abstract omits the thickness, n = 32 and the optical result.

## 5. Concerns raised at intake

None: this is a standard review.

## 6. References

- [33] Sahoo et al. (C-002, abstract and captions): supports in part. It establishes the growth route and diode-like junctions for monolayers; bilayers and scalability are this paper's claims.
- [36] Verma et al. (C-001, full text): supports in part. It supplies the fit and the reading of n for a single-channel MoS2 transistor, with M defined; it does not cover a four-layer device.
- [22] Sawano et al. (C-004, abstract): does not support its use as a conventional Si, GaAs or SiC thyristor; it reports thyristor-like characteristics in a bulk organic salt.
- [37] Rosati et al. (C-008, full text of the preprint): does not support the attribution of efficient avalanche to confinement; it is a theory of exciton transport.
- [34] Vandoolaeghe et al. (C-007, full text): supports in part; a band offset at the junction, nothing on thyristors. The record's title has changed.
- [38] Baliga (C-009): could not be read; record only.
- All nineteen references with identifiers matched their records; none carries a notice. References 39 to 45 are listed but not cited.
- Brought in by the review: Ilatikhameneh et al. (C-003, full text) for the bias dependence of a two-dimensional depletion width; Kumar et al. (C-005, full text) for Joule-heating-driven current-controlled negative resistance; Garner et al. (C-006, full text) for the Mott-Gurney law.

## 7. Methods

- Current-forced sweeps (Topic 1): right for tracing the S-shaped curve, unable to show latching or bistable switching. Gap.
- Devices and statistics (Topic 2): distributions are shown beside representative curves, which is a strength; the number of devices and what a point represents are not stated, and the 183 V device is outside every distribution.
- Identity of data across panels (Topic 3): the gap that touches the most claims (I-4, and the mismatches of Fig. 1f, 2i, 3c, 4d).
- Avalanche evidence (Topic 4): field localization shown; fit and photocurrent map do not reach the device or voltage. Gap.
- Controls (Topic 5): none for the four-layer mechanism; the data do exclude self-heating for the nanoampere devices.
- KPFM and field (Topic 6): data not shown; the field estimate does not follow. Gap.
- Environment and drift (Topic 7): measurements in air with no return sweeps. Gap.
- Growth and structure (Topic 8): sound as far as shown.
- Availability (Topic 9): supplementary files not obtainable; no data statement.

## 8. What would settle the open questions

1. **(Smallest set for the Critical finding.)** A time-domain latching test at fixed anode voltage and load: one gate pulse, the state before and after, and turn-off on reducing the current (I-1).
2. Sweeps of the three-layer segments and of a single junction on the same flake, using the existing fourth electrode, under the same current-forced conditions (I-2).
3. The source data and conditions for every curve of Fig. 2a, 2f and 3a, and the definitions behind Fig. 3d and the Fig. 2f inset (I-4).
4. The fitted trace of Fig. 1f with its device, baseline and range; photocurrent gain against bias up to breakover (I-3).
5. Potential profiles of J2 under bias, and of the channel in the on-state (I-5, I-2).
6. A table of all devices with VBO, VH and snapback current, and the panel each appears in.
7. Return sweeps after each temperature, power and sweep-rate series, and one series in vacuum.
8. The supplementary files, as ancillary files on the preprint record.
9. A pulsed high-current test if ESD protection is to be claimed (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: forward blocking and abrupt snapback | established |
| B-02: forward-blocking voltage of ~183 V | established (one device, stated as the maximum) |
| B-03: forward-voltage drop of 175 V | established (same device) |
| C-10: the avalanche mechanism is validated | established in part |
| D-01: the gate lowers the breakover voltage | established |
| D-06: the device latches | not established |
| D-08: bistability, triggered by gate, heat and light | established in part |
| F-01: light lowers the turn-on voltage by about 70% | established |
| G-01: the device is an atomically thin thyristor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bilayer multijunction heterostructure grown by CVD | 1 | Partially Supported | Minor | Medium |
| A-02 | Sharp one-dimensional interface with Z-contrast | 1 | Partially Supported | Minor | Medium |
| A-03 | Diffraction shows lattice coherence | 1 | Supported | none | Medium |
| A-04 | Active-material thickness of about 1.2 nm | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Surface-potential difference of about 70 mV by KPFM | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Depletion width of about 1 µm at J2 | 2 | Cannot Evaluate | Minor | Medium |
| A-07 | MoSe2 n-type and WSe2 p-type | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | On/off ratio of a million and electronic-grade quality | 1 | Cannot Evaluate | Minor | Medium |
| A-09 | Rectification across a single junction | 1 | Cannot Evaluate | Minor | Medium |
| A-10 | Bilayer devices perform better than monolayer and trilayer | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | Forward blocking and snapback | 2 | Supported | none | High |
| B-02 | Forward-blocking voltage of about 183 V | 2 | Supported | none | Medium |
| B-03 | Forward-voltage drop of 175 V | 2 | Supported | none | Medium |
| B-04 | "Such thyristors show VBO = 183 V and ΔV = 175 V" | 2 | Partially Supported | Minor | High |
| B-05 | Critical electric field of about 1 MV/cm | 2 | Unsupported | Major | Medium |
| B-06 | "Ultralow holding voltage" | 2 | Unsupported | Minor | High |
| C-01 | Photocurrent maximum at one junction | 1 | Supported | none | Medium |
| C-02 | Avalanche shown by an exponential rise of photocurrent | 2 | Unsupported | Major | High |
| C-03 | Fit giving an ionization index n = 32 | 2 | Unsupported | Major | High |
| C-04 | Avalanche that outperforms conventional semiconductors | 3 | Unsupported | Major | Medium |
| C-05 | Causes of the large n | 2 | Unsupported | Minor | Medium |
| C-06 | VBO rises with temperature at CG = 0 V | 1 | Supported | none | High |
| C-07 | The positive temperature coefficient indicates avalanche | 2 | Partially Supported | Minor | Medium |
| C-08 | Switching driven by a regenerative process | 2 | Unsupported | Major | Medium |
| C-09 | On-state conduction through two forward-biased junctions | 2 | Unsupported | Major | Medium |
| C-10 | The avalanche mechanism is validated | 2 | Partially Supported | Major | Medium |
| D-01 | The gate lowers the breakover voltage | 2 | Supported | none | Medium |
| D-02 | The snapback current is unaffected by the gate | 1 | Supported | none | Medium |
| D-03 | The gate lowers the holding voltage | 2 | Unsupported | Major | Medium |
| D-04 | Constant snapback current confirms space-charge modulation | 2 | Unsupported | Minor | Medium |
| D-05 | VH is independent of the gate pulse once it is removed | 2 | Partially Supported | Minor | High |
| D-06 | The device latches | 2 | Unsupported | Critical | Medium |
| D-07 | The latching current exceeds the holding current | 2 | Unsupported | Major | High |
| D-08 | Bistability | 2 | Partially Supported | Major | Medium |
| D-09 | Dual-sweep hysteresis at positive gate voltage | 2 | Unsupported | Major | Medium |
| D-10 | Faster sweeps lower the breakover voltage | 2 | Supported | none | Medium |
| D-11 | Faster sweeps lower ΔV and the holding voltage | 2 | Partially Supported | Major | Medium |
| D-12 | The depletion region cannot keep up with fast sweeps | 2 | Unsupported | Minor | Medium |
| D-13 | A lower sweep rate minimizes the voltage drop | 1 | Contradicted | Minor | High |
| D-14 | Device-to-device statistics at CG = 0 V | 1 | Partially Supported | Minor | Medium |
| E-01 | VBO falls with temperature at CG = +2 V | 1 | Supported | none | Medium |
| E-02 | The fall is caused by thermally induced leakage | 2 | Partially Supported | Minor | Medium |
| E-03 | The on-state voltage falls with temperature | 2 | Partially Supported | Major | Medium |
| E-04 | Linear blocking characteristic from space-charge-limited conduction | 2 | Unsupported | Minor | Medium |
| E-05 | Stable operation up to 160 °C | 2 | Partially Supported | Minor | High |
| E-06 | VBO can be precisely tuned by temperature | 1 | Partially Supported | Minor | High |
| F-01 | Light lowers the turn-on voltage by about 70% | 2 | Supported | none | Medium |
| F-02 | Light triggers switching by avalanche photomultiplication | 2 | Unsupported | Minor | Medium |
| F-03 | Threefold fall of the ionization coefficient under light | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | The on-state voltage falls with optical power | 1 | Partially Supported | Minor | Medium |
| F-05 | Contactless, isolated, fast switching | 2 | Unsupported | Minor | High |
| G-01 | The device is an atomically thin thyristor | 3 | Partially Supported | Major | Medium |
| G-02 | Unlike single-junction diodes | 2 | Unsupported | Major | Medium |
| G-03 | Thyristors are unexplored on atomically thin platforms | 2 | Supported | none | Low |
| G-04 | High current handling and intrinsic ESD protection | 2 | Unsupported | Major | High |
| G-05 | Route to latching, ultralow standby power and adaptive logic | 2 | Unsupported | Minor | High |
| G-06 | Scalable, reproducible growth | 2 | Unsupported | Minor | High |
| G-07 | Comparison with other thyristors | 2 | Cannot Evaluate | Minor | Medium |
| G-08 | A viable platform for protection and power control | 2 | Unsupported | Minor | Medium |

Counts: 12 Supported, 15 Partially Supported, 22 Unsupported, 1 Contradicted, 9 Cannot Evaluate (59 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Verma et al., Impact ionization and the paradox of defects in transition metal dichalcogenide FETs, npj 2D Mater. Appl. 9, 23 (2025), doi:10.1038/s41699-024-00521-5 (the paper's ref. 36) | full_text | confirmed |
| C-002 | Sahoo et al., One-pot growth of two-dimensional lateral heterostructures via sequential edge-epitaxy, Nature 553, 63 (2018), doi:10.1038/nature25155 (ref. 33) | abstract | confirmed |
| C-003 | Ilatikhameneh et al., Dramatic Impact of Dimensionality on the Electrostatics of PN Junctions, arXiv:1704.05488 (2017); IEEE Trans. Nanotechnol. 17, 293 (2018) | full_text | confirmed |
| C-004 | Sawano et al., An organic thyristor, Nature 437, 522 (2005), doi:10.1038/nature04087 (ref. 22) | abstract | confirmed |
| C-005 | Kumar et al., Physical origins of current and temperature controlled negative differential resistances in NbO2, Nat. Commun. 8, 658 (2017), doi:10.1038/s41467-017-00773-4 | full_text | confirmed |
| C-006 | Garner, Sree Harsha and Loveless, Extending the Mott-Gurney law to one-dimensional nonplanar diodes using point transformations, arXiv:2504.13138 (2025); J. Appl. Phys. 137, 234501 (2025) | full_text | confirmed |
| C-007 | Vandoolaeghe et al., Dipolar excitonic quantum wires at atomically sharp lateral interfaces, arXiv:2509.24465 (2025) (ref. 34, cited under an earlier title) | full_text | confirmed |
| C-008 | Rosati et al., Impact of Charge-Transfer Excitons on Unidirectional Exciton Transport in Lateral TMD Heterostructures, Nano Lett. 25, 11319 (2025), doi:10.1021/acs.nanolett.5c02447; read as arXiv:2503.01833 (ref. 37) | full_text | confirmed |
| C-009 | Baliga, Temperature dependence of field-controlled thyristor characteristics, IEEE Trans. Electron Devices 28, 257 (1981), doi:10.1109/T-ED.1981.20324 (ref. 38) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary files the paper mentions were not available: they are not among the arXiv ancillary files and there is no published version. Nine claims (A-04 to A-10, F-03, G-07) could not be evaluated, and the user could not be asked for the files because the run was automated.
- Reference 38 could not be read (record only); nothing in the review rests on it. Reference 33 was read at the level of its abstract and figure captions. References 39 to 45, which the main text does not cite, were not read beyond four records and one abstract.
- Values read from figures carry the stated reading uncertainties. The finding that panels share conducting branches (I-4) rests on such readings from the published images, not on the underlying data; the readings were repeated independently in verification and agreed within 0.1 V.
- Order-of-magnitude estimates in B-05, D-04 and D-12 use stated assumptions (no substrate screening; textbook values for the oxide's permittivity and thermal conductivity that were not re-checked in this run). They support Unsupported verdicts together with evidence from the paper and do not stand alone.
- The search for earlier two-dimensional thyristors was limited to three queries (G-03).
- No person has checked this review.
