# Review of "Ferroelectric-tunable quantum nonlinearity of chiral Bloch electrons in a moiré system"

| | |
|---|---|
| Paper | arXiv:2606.03497v1 |
| Notices on the paper | none found on the arXiv abstract page (the listing says the paper is in press at Nano Letters; the published version was not opened) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a dual-gated hBN/twisted-double-bilayer-graphene/hBN device with a switchable polarization on the top-gate side, uses pulses to study switching times, and shows that a second-harmonic Hall voltage follows the switching. The switch itself, the near constancy of its hysteresis width from 1.7 to 200 K, and the toggling and short-term retention of the second-harmonic signal are supported. The kinetic result is not: the top gate is pulsed through 100 MΩ, the gate voltage is never recorded, the example traces disagree with the summary plot by up to a factor of about seven or more, and the fitted prefactor does not follow an activation law. The attribution of the Hall signal to chiral scattering is not tested against the alternative the paper itself names. The single most important reason for doubt about the kinetics is that gate charging through 100 MΩ can produce millisecond delays that fall with pulse amplitude with no ferroelectric nucleation time at all.

**In plain language.** The device does behave like a small electrically set memory, and the memory state changes an electrical signal. The paper's statements about how long switching takes may mostly measure how slowly the voltage reaches the device. The explanation offered for the signal is one possibility among several that were not told apart.

## 2. What the paper establishes

- A twisted double bilayer graphene device with twist angle 2.23° (A-01) and a switching step at a fixed top-gate voltage near ±5.7 V, seen in both scan directions (A-03), with hysteresis tied to the top-gate side (A-05). SHG shows broken inversion at the top-hBN position (A-02).
- A hysteresis width of 0.22 V that stays constant to about 10% from 1.7 to 200 K (B-01), in line with earlier bilayer-BN work.
- A hysteretic second-harmonic Hall voltage (C-01), toggled by gate pulses (C-03) and distinct in both states for about 7 h at 1.7 K (C-06). The switching mainly offsets the gate voltage (C-07), and the mechanisms the text lists are the standard candidates (C-09).
- Sound practice: both scan directions are shown; the second-harmonic signal is checked for quadratic dependence and reversal on exchanging contacts; the raw pulse traces and the pulse circuit are shown, which is what makes Issue I-1 checkable.

## 3. Main problems

### 3.1 Critical

#### I-1: The switching times are not shown to be nucleation times (B-05, B-06, B-07, B-08, B-09, B-10, B-11)

**Circuit (paper, Fig. S1).** Source → 10 kΩ → oscilloscope node → **100 MΩ** → top gate. The plotted "Vt" is the source side. With τ = RC, a gate stepping from VL to VH reaches a threshold Vc after tc = τ ln[(VH − VL)/(VH − Vc)] (calculation). τ is 10 ms for C = 100 pF and 100 ms for 1 nF; the line capacitance is not stated.

**The paper's own example traces (Fig. 2b).** Levels 5.690, 6.090 and 6.577 V from a base of 5.59-5.60 V; resistance jumps at 60.5, 8.75 and 4.55 ms. The charging expression with τ = 65-90 ms and Vc = 5.64-5.65 V (the range reflects the choice of baseline) reproduces them (implied C ≈ 0.65-0.9 nF). This is two parameters for three points, so it shows that charging is possible, not that it occurs.

Two features of the traces matter more (inference from Figs. 2a and 2b):

- At 5.69 and 6.09 V the resistance after the jump stays at about 135 and 127 kΩ when the source steps back to 5.59 V. Fig. 2a's switched branch changes several-fold to about 40-fold between those voltages, so the gate apparently does not follow the plotted Vt. This assumes that Fig. 2b was taken under the conditions of Fig. 2a.
- At 6.58 V the jump coincides, within one 0.7 ms sample, with the end of the pulse. The 4.55 ms is then the pulse width, not a resolved delay.

**Conflict with Fig. 2c.** At 1.7 K, Fig. 2c needs 450 ms at 5.75 V, yet Fig. 2b switches in 60 ms at the lower level of 5.69 V. The other two traces switch in about half the time Fig. 2c requires (pulses of 9.5 and about 4.5 ms). The conditions of Fig. 2b are not stated, so a different temperature or history could explain it; either way the two panels cannot be read as one data set.

![Pulse level against time to switch: Fig. 2c points, Fig. 2b traces and an RC charging curve](figures/pulse_times.png)

*The squares (example traces; the open one is an upper bound) lie far below the circles (summary data). A charging curve fitted to the squares alone passes through them. Redrawn by the reviewer from points extracted from the vector graphics of Figs. 2a-c of Pan et al., arXiv:2606.03497v1 (CC BY-NC-ND 4.0 as shown on the listing); the RC curve is added.*

**Temperature.** Thermally activated nucleation means a time ∝ exp(Eb/kB T). The fitted t0 runs 6.3, 3.2, 2.7, 2.9, 1.4, 1.1, 1.0, 1.25, 1.4 ms from 1.7 to 100 K: the implied Eb/kB is about 2 K at the cold end, about 34 K between 20 and 35 K, and the trend reverses above 65 K. The refitted exponent a does not fall as 1/T. t0 is also the infinite-overdrive prefactor of the fit, not a waiting time set by the barrier (B-05). "Decreasing with temperature" survives only as a non-monotonic fall of that prefactor (B-07).

**What follows.** The identification of "process I" as nucleation (B-08), the priority claim for a direct measurement (B-09), the "interfacial locking" argument (B-10) and the protocol explanation for faster published switching (B-11) all rest on it. Nanosecond switching is reported for a bilayer-BN transistor at room temperature [C-002, abstract]; this circuit could not deliver such a step.

**The authors' best reply.** At equal pulse level tc falls on warming, and the fitted threshold drops by about 0.6 V, as thermal assistance would give. The baselines for Fig. S6 are not stated and the gate voltage is unknown, while the DC hysteresis does not move with temperature (Fig. S7), so this does not show activated nucleation.

**What remains open.** Charging is not proven. At most temperatures the charging form fits Figs. 2c and S6 as well as the Merz form, but often with parameters that are not a physical single RC; the fitted threshold also moves by about 0.6 V with temperature, and the high-voltage floor changes between 20 and 35 K, neither of which a fixed RC with a fixed baseline explains. Nor does a single slow RC obviously explain a jump exactly at the falling edge.

**Resolution.** Probe the gate node, and repeat with the series resistor at 1 kΩ and 100 MΩ. An intrinsic time stays put; an RC time scales with R.

#### I-2: Chiral scattering is not identified (C-08)

The abstract assigns the signal to chiral scattering, and the title refers to chiral Bloch electrons. No scaling with conductivity, temperature series or symmetry analysis is shown, and the text (p. 5) allows a Berry curvature dipole in the same system. The two scale differently with disorder [C-003], and in TDBG that separation has been used [C-004]. The authors could reply that C3 symmetry forbids a dipole, leaving chiral scattering; but the text itself (p. 5) allows strain to break C3, dipole responses are reported in TDBG [C-004, C-011], and the device's symmetry was not measured. Supported reading: a second-order Hall signal of undetermined mechanism. Resolution: E2ω/E² against σ² across temperature at fixed n and D, with angle dependence.

### 3.2 Major

#### I-3: Rhombohedral stacking is not confirmed (A-07)

SHG cannot select it (the paper notes that odd-layer AA' hBN also gives SHG). The polarization, about 3 pC/m, is close to that of a single BN interface (2.25 ± 0.37 pC/m [C-001]), while rhombohedral stacks accumulate polarization with each interface [C-008]. A single faulted or polar interface near the top hBN fits as well. Narrower statement: a switchable interfacial polarization on the top-gate side.

#### I-4: "Quantum" and "intrinsic" nonlinearity, and direct coupling to quantum geometry (C-02, D-01, D-02, D-03)

Quadratic dependence and exchange reversal are shown, but a rectifying contact passes both tests. No frequency series or contact I-V curves are given [C-005]. By the paper's own account the switching is a carrier-density shift without symmetry change, which is electrostatic gating, not a direct coupling to quantum geometry; Berry curvature is neither measured nor changed at fixed n and D. Supported reading: polarization switching offsets the gate voltage at which a second-order Hall signal, plausibly of the known TDBG kind, appears.

#### I-5: "Outstanding" fatigue resistance (C-05)

About 1300 stable cycles are shown. Published sliding devices report above 1e11 [C-002] and no substantial fatigue after 1e6 [C-009] (abstracts). The narrower statement, stable over 1300 cycles, stands.

## 4. Minor and cosmetic points

- A-04: Fig. S5 shows one map at 2 T and no test of the switching against field. (Minor)
- A-06: two sweep rates a factor of two apart cannot exclude trapping [C-006]. The sweep sense in Fig. 1f (forward peak at higher Vt) is a better argument that the paper does not make, assuming traps exchange charge with the graphene. (Minor)
- B-02: P2D has no uncertainty or stated capacitance, and Fig. 1f (peaks about 0.35 V apart) disagrees with Fig. S7d (0.22 V). (Minor)
- B-03: the jump is about 50-fold, not 100-fold. (Cosmetic)
- B-04: the printed exponent should be positive; as written tc would rise with VH. (Minor)
- C-04: the assignment of the random jumps in the second-harmonic signal to domain dynamics is untested. (Minor)
- Not separate claims: the neutrality point at Vb = 0 is near -0.43/-0.65 V in Fig. 3a and near -1.0/-1.35 V in Fig. 1f; the switching steps sit at ±5.7 V while loops are plotted over windows inside that range, so sweep ranges and histories need stating; which Hall bar each figure uses is not given.

## 6. References

- Ref. 11 (bilayer BN ferroelectricity): supports its use [C-001, preprint].
- Ref. 70 (chiral skew scattering theory): supports the mechanism as a possibility [C-003, preprint].
- Ref. 30 (TDBG nonlinear Hall): supports; it also reports hysteretic nonlinear Hall responses from polarization switching in TDBG, which the paper does not mention [C-004, preprint].
- Ref. 59 (hysteresis in graphene): supports only in part the use made of it [C-006].
- Ref. 67 (superlubric walls): a simulation; supports the wall-motion point only [C-007].
- Ref. 60: abstract supports nanosecond switching; whether it reports millisecond pulses could not be checked [C-002].
- Ref. 24: could not be read [C-012].

## 7. Methods

Dual-scan transport and the quadratic and reversal checks of the second-harmonic signal are sound. Gaps: the pulse drive and unrecorded gate voltage; incomplete reporting of tc extraction and fit parameters; unstated sweep ranges; no stacking-sensitive probe; no frequency, contact or scaling checks; one device and no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Gate-node waveform and tc against series resistance (I-1).
2. σ² scaling of E2ω/E² at fixed n, D (I-2).

Then:

3. Conditions of Fig. 2b; tabulated t0, a, V0; tc at fixed overdrive against T.
4. Frequency series and contact I-V at the measurement gate points.
5. Stacking-resolved characterization of the top hBN.
6. Sweep-rate (several decades) and sweep-range series.
7. Longer cycling and a second device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: rhombohedral top hBN, confirmed by transport and SHG | established in part |
| B-01: polarization independent of temperature | established |
| B-06: nucleation time thermally activated | not established |
| B-07: decreasing with temperature | established in part |
| C-03: ferroelectric-switchable nonlinear Hall effect | established |
| C-05: fatigue resistance | established in part |
| C-06: nonvolatility | established |
| C-08: chiral scattering from Berry curvature | not established |
| D-01: control over quantum nonlinear transport | established in part |
| D-02: direct coupling to quantum geometry | established in part |
| D-03: platform for programmable Berry curvature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | twist angle | 1 | Supported | none | Medium |
| A-02 | SHG from the top hBN only | 1 | Supported | none | Medium |
| A-03 | step in the neutrality line at constant top-gate voltage | 2 | Supported | none | High |
| A-04 | switching unchanged in a magnetic field | 1 | Unsupported | Minor | High |
| A-05 | hysteresis follows the top gate | 2 | Supported | none | Medium |
| A-06 | sweep rate excludes charge trapping | 2 | Partially Supported | Minor | Medium |
| A-07 | rhombohedral stacking in the top hBN | 2 | Partially Supported | Major | Medium |
| B-01 | polarization independent of temperature | 2 | Supported | none | High |
| B-02 | value of P2D | 2 | Partially Supported | Minor | Medium |
| B-03 | size of the resistance jump | 1 | Partially Supported | Cosmetic | High |
| B-04 | the fitted law for tc | 2 | Contradicted | Minor | High |
| B-05 | meaning of t0 | 2 | Unsupported | Major | High |
| B-06 | thermally activated nucleation | 2 | Unsupported | Critical | High |
| B-07 | nucleation time decreases with temperature | 2 | Partially Supported | Major | Medium |
| B-08 | the three processes in a pulse | 2 | Unsupported | Major | High |
| B-09 | first direct measurement of nucleation time | 2 | Unsupported | Major | Medium |
| B-10 | interfacial locking mechanism | 2 | Unsupported | Major | Medium |
| B-11 | why faster switching is reported elsewhere | 2 | Unsupported | Major | High |
| C-01 | gate dependence and hysteresis of the 2ω Hall voltage | 2 | Supported | none | High |
| C-02 | intrinsic second-order nature | 2 | Partially Supported | Major | Medium |
| C-03 | switchable nonlinear Hall response | 2 | Supported | none | Medium |
| C-04 | random jumps and domain dynamics | 1 | Unsupported | Minor | Medium |
| C-05 | fatigue resistance | 2 | Partially Supported | Major | High |
| C-06 | retention | 2 | Supported | none | High |
| C-07 | switching is a carrier-density offset | 2 | Supported | none | Medium |
| C-08 | chiral scattering | 2 | Unsupported | Critical | High |
| C-09 | mechanisms allowed by theory | 1 | Supported | none | Medium |
| D-01 | ferroelectric control of quantum nonlinear transport | 2 | Partially Supported | Major | Medium |
| D-02 | direct coupling to quantum geometry | 2 | Partially Supported | Major | High |
| D-03 | platform for programmable Berry curvature physics | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yasuda et al., Science 2021 (preprint) | full_text | confirmed |
| C-002 | Yasuda et al., Science 2024 | abstract | confirmed |
| C-003 | Isobe, Xu, Fu, Sci. Adv. 2020 (preprint) | full_text | confirmed |
| C-004 | Sinha et al., Nat. Phys. 2022 (preprint) | full_text | confirmed |
| C-005 | Du, Lu, Xie, Nonlinear Hall Effects (preprint) | full_text | confirmed |
| C-006 | Wang et al., ACS Nano 2010 (preprint) | full_text | confirmed |
| C-007 | Ke, Liu, Liu, PRL 2025 (preprint) | full_text | confirmed |
| C-008 | Deb et al., Nature 2022 (preprint) | full_text | confirmed |
| C-009 | Bian et al., Science 2024 | abstract | confirmed |
| C-010 | Kang et al., Nat. Nanotechnol. 2023 | abstract | confirmed |
| C-011 | Zhong et al., Nano Lett. 2024 (preprint) | full_text | confirmed |
| C-012 | He et al., Nat. Nanotechnol. 2022 | metadata | unverified |
| C-013 | Ko et al., Nat. Mater. 2023 | metadata | unverified |
| C-014 | Xiao et al., Nat. Phys. 2020 (preprint) | full_text | confirmed |
| C-015 | Cornelissen et al., PRB 2020 | abstract | confirmed |

## Appendix C: Limits of this review

- One device's data, seen only as figures; points were extracted from vector graphics by the reviewer and no raw data were available.
- The published Nano Letters version was not opened; it may differ.
- Refs. 24 and 10 could not be read (publisher login; no open copy found). Ref. 60 was read as an abstract only: its repository copy was refused by this session's network. Refs. 18, 7 and the WTe2/WSe2 study were read as abstracts.
- Sources read as preprints: refs. 11, 30, 59, 67, 70, 19, 28, the Du-Lu-Xie review and Deb et al.
- The line capacitance is unknown; the RC explanation is a hypothesis, falsified if tc does not change with series resistance.
- The literature search for earlier nucleation-time measurements was brief.
- The core checklist benchmark sources were not opened and no verdict rests on them.
