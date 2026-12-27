# Review of "Two-dimensional Thyristor"

| | |
|---|---|
| Paper | arXiv:2611.30748v1 |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-22) |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a lateral, bilayer WSe2/MoSe2 p-n-p-n device whose current-sourced I-V curves snap back, and calls it a two-dimensional thyristor with 183 V blocking, a 175 V drop, a critical field of 1 MV/cm, an avalanche ionization index n = 32, gate latching and optical triggering. The snapback itself is shown in many traces, and breakover voltage falls with gate voltage, light and temperature (at +2 V gate) in statistics over several devices. The thyristor interpretation and several headline numbers are not established. The single most important problem is that what would make the device a thyristor is not demonstrated: the curve with no gate pulse switches on and stays on like the gated ones while the source forces the current, and no control or measurement isolates regenerative avalanche switching. The n = 32 fit also uses data that break down near 20 V although it is said to describe the 183 V curve, and the same five on-state curves appear as a gate-voltage series (Fig. 2a), a current-ramp series (Fig. 2f) and a temperature series (Fig. 3a).

**In plain language.** The authors built a tiny switch out of two atom-thin semiconductors and show that its voltage suddenly drops as the current through it is raised. That behaviour is visible. The evidence does not show that it works as a thyristor (a switch that a brief signal turns on and that then stays on), and the largest quoted voltage comes from one measurement far outside the rest. Parts of some graphs that are said to show different experiments are the same curves, which needs to be explained.

## 2. What the paper establishes

- **Material.** A multijunction MoSe2/WSe2 lateral crystal grown by an established gas-switching route (A-01), with a coherent, abrupt lateral boundary seen by STEM (A-02).
- **Forward snapback.** Current-sourced I-V curves of the multijunction devices are S-shaped: a higher-voltage branch at low current, then a lower-voltage branch (B-01). It appears in many traces and in statistics at zero gate (Fig. 2d).
- **Tunability, as trends across devices.** Breakover voltage is lower at higher gate voltage (D-01) and faster current ramp (D-08); at CG = +2 V both breakover and ON voltage fall with temperature (E-04); at CG = 0 one device shows breakover rising with temperature (E-01). The turn-back current does not visibly move with gate voltage (D-02).
- **Light.** Illumination lowers breakover by about 70 percent at 70 uW in the example trace and in six-point statistics (F-02).

Reporting box plots over several devices for the gate, ramp, temperature and light trends is the strongest part of the measurement.

## 3. Main problems

### 3.1 Critical

#### I-1: The ionization index n = 32 and the claimed superiority (C-01, C-02)

Fig. 1f plots ln(1-1/M) against ln V from ln V = 2.845 to 3.18, which is 17 to 24 V, and the fit covers 17.2 to 18.8 V. The plotted M diverges near 19-20 V. The caption says these are the data of Fig. 1d, whose snapback is at 183 V and whose forward trace starts at about 31 V, so it has no blocking data in the fitted range. M is not defined. The slope of the drawn line is indeed about 32, but it describes some other, unidentified curve over a factor 1.09 in voltage. The conclusion that the device "outperforms" conventional semiconductors has no comparison behind it, and a larger Miller exponent is not by itself better performance. Resolution: the raw sweep and definition of M, and a fit to the curve named.

#### I-2: Regenerative and avalanche mechanism not demonstrated (C-03, C-07, C-04, C-09, D-13)

No control without four layers, no gain or lifetime measurement and no potential profile is reported. The photocurrent map stops at 3.9 V, below every breakover voltage plotted in the paper, so it cannot show multiplication. The rise of breakover with temperature at CG = 0 (29 to 71 V) is compatible with avalanche but not diagnostic, and reverses at CG = +2 V. ON voltages of 17-28 V in the zero-gate statistics (about 32 V in the dark trace of Fig. 4b) argue against a fully flooded ON state, although the traces of Figs. 1d and 2c reach 4-6 V. An order-of-magnitude estimate (assumed values): with base widths of about 4-7 um read from the Fig. 1d inset, a low-voltage ON state from two transistor gains needs diffusion lengths of several um, or lifetimes of order 100 ns at a mobility of 30 cm2/Vs; drift would relax this, and neither lifetime nor diffusion length is given. Ordinary alternatives (trap or defect ionization, contact barriers, capacitive charging under current sourcing) are not tested. The gate-gain explanation is a schematic only. None of this shows that thyristor action is absent. Resolution: single-junction and three-segment controls, gate-pulse transients, carrier-lifetime measurement, operando potential profile.

#### I-3: Latching is not shown (D-04, D-06)

In Fig. 2c the curves for CG = 0, 1 and 2 V nearly coincide; breakover moves only from about 18.9 to 18.2 and 17.4 V. The CG = 0 curve has no gate pulse and switches on and stays on just the same, and the current is forced by the source during the reading window. The timing inset gives a 0.2 uA pulse, 100 times the largest current plotted. The latching current (5 nA) and holding current (3.2 nA) are horizontal lines drawn on one rising sweep (Fig. 2h); neither was measured by removing a trigger or by a falling sweep. Resolution: a gate pulse applied to a voltage-biased, blocking device, removed, with and without the pulse as control.

### 3.2 Major

#### I-4: The same on-state curves under three different labels (D-03, D-12)

Digitized at nine currents, the five high-current branches of Fig. 2a (CG = 0-8 V), Fig. 2f (five current-ramp rates) and the first five of Fig. 3a (21-100 C at CG = +2 V) agree pairwise to within 0.3 V, about the reading precision: 19.1, 15.8, 10.8, 7.5 and 5.5 V at 0.45 uA, with matching curvature. Their forward branches differ. Independent measurements would not be expected to coincide in this way, so at least two of the three sets of labels do not describe the on-state data shown; the paper does not allow one to tell which. The holding-voltage dependences on gate voltage and ramp rate rest only on these curves. The gate, ramp and temperature trends of breakover voltage also have box-plot support (Figs. 2e, 2g, 3e). In addition, at CG = 8 V the ON voltage (5.5 V) lies below the gate voltage, which needs the gate current and connections to be explained. Resolution: the raw sweep files with settings and timestamps, and a corrected figure.

#### I-5: Headline voltages come from one outlying trace (B-02, B-04, B-07)

183 V and the 175 V drop come from Fig. 1d alone. The device statistics at the same zero gate (Fig. 2d) give a breakover of 45-86 V (median 68 V) and a drop of 19-66 V (median 46 V); other zero-gate traces give 19, 29, 54 and 72 V. Its breakover current, 15 uA, is about 600 to 150,000 times that of other traces. The holding voltage called ultralow has a median of 23 V in the same statistics. The voltage is dropped laterally over micrometres (about 19 um between outer electrodes), not across the 1.2 nm thickness named in the abstract. What stands: typical breakover of about 70 V, with one trace at 183 V. Resolution: repeated sweeps of that device and its place in the statistics.

#### I-6: The critical field does not follow from the stated inputs (B-03, B-05)

183 V / 1 um = 1.8 MV/cm, not 1 MV/cm; the median 68 V gives 0.68 MV/cm; over the electrode spacing the average is 0.1 MV/cm. The 1 um width is attributed to KPFM data that are not shown. Resolution: a measured potential profile under bias.

#### I-7: What current-sourced DC sweeps can show (B-06, D-07)

With the current set by the instrument, a "current surge" cannot be observed; the data show a voltage collapse. Hysteresis is shown for one sweep at CG = 8 V (breakover about 50 V, against 7-23 V for that gate voltage elsewhere), with no zero-gate comparison or retention test. The stated sweep settings (1 nA start, about 99 nA steps) cannot have produced the curves with breakover at about 0.1-25 nA, so the procedure used for most figures is not described. Resolution: per-figure source settings, a capacitance check, voltage-pulse transients, repeated loops.

#### I-8: Basic device characterisation is not shown (A-04, A-05)

Doping type, ohmic contacts, on/off ratio and junction rectification are asserted without any curve. The p-n-p-n reading rests on them. The paper mentions supplementary files; they were not available.

#### I-9: Optical triggering and its mechanism (F-01, F-04, F-05)

Light lowers the breakover voltage of a current sweep; switching a blocking device with a light pulse is not shown. The threefold change of the ionization index has no data. Field screening and depletion narrowing are not tested against photoconduction, photogating or heating. The spot is 0.1 um in the caption, below the diffraction limit at 532 nm, and about 1 um in the Methods.

#### I-10: Stability to 160 C (E-05)

Snapback is seen up to 160 C with breakover reduced to about a fifth of the room-temperature median. No cycling, hold time or recovery is reported.

#### I-11: Device identity, applications and benchmarks (G-02, G-03, G-04, G-05, G-06)

What is shown is a multijunction device with electrically and optically tunable forward snapback. Thyristor operation is not established (I-2, I-3). No ESD pulse test, current-to-failure, standby-power figure or logic function is reported, and currents do not exceed 100 uA. The material comparison referred to on p. 9 is absent, and references 39-45 are never cited.

## 4. Minor and cosmetic points

- The KPFM step of 70 mV (A-03), the layer-number comparison (A-06), negative-gate behaviour (D-10) and gate-current injection (D-11) are stated without data.
- Scalability and reproducibility are not quantified (A-07).
- The photocurrent map does not label its junctions, and its line spacing differs from the stripe widths of the device pictured (C-05); low photocurrent does not show forward bias (C-06).
- Screening and 1D confinement as the reason for a large n is unsupported; reference 37 is a theory of exciton transport (C-08).
- The sentence that a lower current ramp minimizes the voltage drop is contradicted by Fig. 2f, which shows the opposite (D-09).
- The straight lines of Fig. 3c do not identify space-charge-limited conduction, which is normally superlinear [C-007]; Fig. 3c currents are also ten times below those of Fig. 3a-b (E-03).
- The leakage explanation for the fall of VBO with temperature is not measured (E-02); precise temperature tuning is not shown (E-06); the ON-voltage change under light has an untested cause (F-03); the post-trigger independence of VH is shown only as identical curves (D-05).
- The priority claim that 2D thyristors were unexplored could not be refuted or confirmed by a limited search (G-01).
- The arXiv listing abstract differs from the one in the PDF (no n = 32, no 70 percent, no 1.2 nm).

## 6. References

- [36] Verma et al. (full text) supplies the fitting formula, reports n = 6-16 in bilayer MoS2 transistors and a defect-mediated mechanism; it supports the method only in part [C-001].
- [37] Rosati et al. (full text of the preprint) is a theory of exciton transport and does not support the statement about avalanche multiplication [C-003].
- [38] Baliga (abstract only) concerns field-controlled silicon thyristors; its abstract says nothing about space-charge-limited conduction, and the full text was not read [C-002].
- [34] Vandoolaeghe et al. (full text) supports a type-II offset at the interface, not thyristor function; the title of the current record differs from the one cited [C-004].
- [33] Sahoo et al. (full text of the preprint) supports the growth route [C-005].
- References 39-45 are listed and never cited. All records checked match, apart from a year difference for reference 10 and the title of reference 34; reference 19 was not checked. No retraction or correction notice was found.

## 7. Methods

- **Growth and structure:** sound for growth and interface; no channel dimensions, no device maps, and an electrode on the n1 stripe is unexplained.
- **Electrical method:** current-sourced sweeps suit a negative-resistance device, but the stated settings do not match the data, and settling and capacitance are not addressed.
- **Consistency:** the weakest point (I-4, and differing values of VBO, breakover current and spot size between figures).
- **Avalanche analysis:** not usable as presented (I-1).
- **Controls:** none for the four-layer action; no reverse characteristics or transients.
- **Optics:** the power dependence of breakover is shown; position controls and time response are missing.
- **Statistics and availability:** box plots over devices are a strength; the unit of a point is not stated, and no data are available.

## 8. What would settle the open questions

The smallest set that would resolve the Critical findings is items 1-4.

1. Raw sweep files for Figs. 1d, 1f, 2a, 2f and 3a, with device identifiers, source settings and timestamps.
2. The definition of M and a Miller analysis of the breakover curve itself, on several devices.
3. Gate-pulse (and light-pulse) turn-on transients under voltage bias through a load, with no-pulse controls; descending sweeps for IH.
4. Single-junction and three-segment controls from the same growth.
5. Transfer, output and junction I-V of each segment; KPFM profiles under bias; gate current in every sweep.
6. Repeated sweeps of the 183 V device; temperature cycling and recovery.
7. Transmission-line-pulse tests if ESD protection is to be claimed.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: forward blocking and snapback | established |
| B-02: 183 V blocking across 1.2 nm | established in part |
| B-03: critical field of 1 MV/cm | established in part |
| B-04: 175 V drop | established in part |
| B-06: current surge | established in part |
| B-07: ultralow holding voltage | established in part |
| C-01: n = 32 | contradicted |
| C-03: regenerative feedback | not established |
| C-07: avalanche at J2 triggers switching | not established |
| D-01: gate lowers breakover | established |
| D-04: latching | not established |
| D-07: hysteresis and bistability | established in part |
| F-01: laser triggering | established in part |
| F-02: about 70 percent optical reduction | established |
| G-01: thyristors unexplored in 2D | not established |
| G-02: a 2D electro-optical thyristor | established in part |
| G-04: latching, ultralow standby power, adaptive logic | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | multijunction growth | 1 | Supported | none | Medium |
| A-02 | sharp lateral interface | 1 | Supported | none | Medium |
| A-03 | KPFM potential step | 2 | Cannot Evaluate | Minor | High |
| A-04 | FET polarity and contacts | 2 | Cannot Evaluate | Major | High |
| A-05 | junction rectification | 2 | Cannot Evaluate | Major | High |
| A-06 | bilayer performs best | 2 | Cannot Evaluate | Minor | High |
| A-07 | scalable, reproducible process | 2 | Partially Supported | Minor | Medium |
| B-01 | forward blocking and snapback | 2 | Supported | none | Medium |
| B-02 | 183 V blocking voltage | 3 | Partially Supported | Major | High |
| B-03 | 1 MV/cm critical field | 2 | Partially Supported | Major | High |
| B-04 | 175 V voltage drop | 3 | Partially Supported | Major | High |
| B-05 | depletion width of 1 um | 2 | Cannot Evaluate | Major | High |
| B-06 | current surge | 2 | Partially Supported | Major | High |
| B-07 | ultralow holding voltage | 2 | Partially Supported | Major | High |
| C-01 | ionization index n = 32 | 3 | Contradicted | Critical | High |
| C-02 | outperforms conventional semiconductors | 3 | Unsupported | Major | High |
| C-03 | regenerative p-n-p-n feedback | 2 | Unsupported | Critical | Medium |
| C-04 | flooded ON state | 2 | Unsupported | Major | Medium |
| C-05 | photocurrent peaks at J2 | 1 | Partially Supported | Minor | Medium |
| C-06 | J1 and J3 forward-biased | 2 | Unsupported | Minor | Medium |
| C-07 | avalanche at J2 triggers switching | 2 | Unsupported | Critical | Medium |
| C-08 | screening and 1D confinement | 2 | Unsupported | Minor | High |
| C-09 | temperature rise indicates avalanche | 2 | Partially Supported | Major | Medium |
| D-01 | gate lowers breakover voltage | 2 | Supported | none | Medium |
| D-02 | snapback current unaffected | 2 | Supported | none | Medium |
| D-03 | gate lowers holding voltage | 2 | Unsupported | Major | High |
| D-04 | latching after gate removal | 2 | Unsupported | Critical | High |
| D-05 | VH independent of CG after trigger removal | 2 | Partially Supported | Minor | High |
| D-06 | latching current above holding current | 2 | Unsupported | Major | High |
| D-07 | hysteresis and bistability | 2 | Partially Supported | Major | Medium |
| D-08 | VBO falls with faster current ramp | 2 | Supported | none | Medium |
| D-09 | low ramp rate minimizes voltage drop | 2 | Contradicted | Minor | High |
| D-10 | negative gate raises VBO and VH | 2 | Cannot Evaluate | Minor | High |
| D-11 | gate current injection | 2 | Cannot Evaluate | Minor | High |
| D-12 | VH falls with faster ramp | 2 | Unsupported | Major | High |
| D-13 | gate raises n-p-n gain | 2 | Unsupported | Major | Medium |
| E-01 | VBO rises with temperature at CG = 0 | 2 | Supported | none | Medium |
| E-02 | VBO falls with temperature at CG > 0 through leakage | 2 | Partially Supported | Minor | Medium |
| E-03 | linear VBO and space-charge-limited conduction | 2 | Contradicted | Minor | Medium |
| E-04 | ON voltage and VBO fall with temperature | 2 | Supported | none | Medium |
| E-05 | stable operation to 160 C | 2 | Partially Supported | Major | Medium |
| E-06 | precise temperature tuning | 2 | Unsupported | Minor | Medium |
| F-01 | laser triggers switching | 2 | Partially Supported | Major | High |
| F-02 | about 70 percent reduction | 2 | Supported | none | Medium |
| F-03 | ON voltage falls with power | 2 | Partially Supported | Minor | High |
| F-04 | threefold drop of ionization index | 2 | Cannot Evaluate | Major | High |
| F-05 | screening narrows the depletion region | 2 | Unsupported | Major | Medium |
| G-01 | thyristors unexplored on 2D platforms | 2 | Cannot Evaluate | Minor | Low |
| G-02 | a reconfigurable electro-optical thyristor | 3 | Partially Supported | Major | Medium |
| G-03 | intrinsic ESD protection | 3 | Unsupported | Major | High |
| G-04 | route to latching, ultralow standby power and logic | 2 | Partially Supported | Major | High |
| G-05 | high current handling | 2 | Unsupported | Major | High |
| G-06 | material comparison | 3 | Cannot Evaluate | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Verma et al., npj 2D Mater. Appl. 9, 23 (2025) | full_text | confirmed |
| C-002 | Baliga, IEEE Trans. Electron Devices 28, 257 (1981) | abstract | confirmed |
| C-003 | Rosati et al., Nano Lett. 25, 11319 (2025), arXiv:2503.01833 | full_text | confirmed |
| C-004 | Vandoolaeghe et al., arXiv:2509.24465 | full_text | confirmed |
| C-005 | Sahoo et al., Nature 553, 63 (2018), preprint arXiv:1706.07014 | full_text | confirmed |
| C-006 | Miller, Phys. Rev. 99, 1234 (1955) | abstract | corrected |
| C-007 | Ghatak and Ghosh, arXiv:1308.4858 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary files mentioned on p. 12 were not available (arXiv has no ancillary files); claims whose evidence may be there are Cannot Evaluate.
- No raw data. Values read from figures carry pixel-reading uncertainty; the curve comparison used the figure images embedded in the PDF (Figs. 2a, 2f) and, for Fig. 3a, a 300 dpi rendering, repeated in verification on the vector paths.
- Domain widths and electrode spacing were measured on a small inset image and are approximate.
- Reference 38 was read as abstract only. Silicon's avalanche temperature coefficient is quoted from recollection and marked as such in C-09.
- Prior-art searches were limited, and no search can show that no earlier 2D thyristor exists.
