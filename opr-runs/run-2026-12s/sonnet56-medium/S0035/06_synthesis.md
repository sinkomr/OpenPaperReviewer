# Review of "Two-dimensional Thyristor"

| | |
|---|---|
| Paper | arXiv:2611.30748, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary files the paper mentions were not available.

## 1. Summary

The paper reports a lateral WSe2-MoSe2 multijunction device that it presents as a 2D p-n-p-n thyristor with a 183 V breakover, a 175 V voltage drop, an ionization index of 32, latching, bistability and optical triggering. The data do show a snapback (S-shaped) current-voltage curve under current sourcing that shifts with control-gate voltage, temperature and light. They do not show that the snapback is regenerative p-n-p-n thyristor action or avalanche, and no measurement shows latching once the trigger is removed; hysteresis appears in one dual current sweep at CG = 8 V. The headline numbers come from one curve far above the paper's own device statistics (median about 68 V), and the n = 32 fit covers 17-24 V, so it cannot describe that 183 V curve. The most important reason is that the mechanism in the title is not separated from other sources of snapback by any control or triggering test.

**In plain language.** The authors made a very thin electronic switch whose resistance drops suddenly once the voltage gets high enough, and light or an extra electrode can change when that happens. The measurements do not yet show that it works the way a thyristor works, or that it stays switched on after the trigger is removed. The largest voltage quoted is from one unusual measurement; most devices switch at much lower voltages.

## 2. What the paper establishes

- Alternating-domain lateral flakes were grown, and one MoSe2-WSe2 interface is sharp and coherent in STEM (A-01, A-02).
- Devices show reproducible current-controlled snapback (B-03).
- The turn-over voltage falls with positive control-gate voltage (D-01), with the turn-over current unchanged and the on-state voltage lower in the device shown (D-02).
- It rises with temperature at CG = 0 (C-05) and falls with temperature at CG = 2 V, as does the on-state voltage (E-01).
- It falls with faster current ramps (D-07).
- At CG = 8 V one dual sweep shows hysteresis, with the on state kept at low current (part of D-05).
- 532 nm light at 70 uW near J2 lowers it by about 70% (F-01); at low bias the photocurrent is concentrated at one junction (C-07).
- Box plots with individual points are shown for several conditions, which is what allows the headline values to be compared with typical ones.

## 3. Main problems

### 3.1 Critical

#### I-1: Thyristor mechanism not separated from other snapback (C-01, C-02)

No single-junction, three-layer or uniform-channel control, junction polarity data, transistor gain or gate current is given. Turn-over currents range from about 0.1 nA to 15 uA. Self-heating (2.7 mW at the Fig. 1d turn-over), trap charging, contact breakdown and capacitive charging are not tested; bulk mechanisms can give thyristor-like curves [C-001]. The three lines offered for avalanche (the Fig. 1f fit, a photocurrent map at 0-4 V, temperature trends) do not isolate it. Same-flake controls and a gate-current trigger study would resolve this.

#### I-2: The n = 32 fit does not belong to the 183 V curve (C-03)

The caption says the fit is for Fig. 1d. Its x axis, ln(V) = 2.84-3.18, is 17-24 V and its line crosses zero near 19 V; Fig. 1d turns over at 183 V. Fig. 1d has no data below about 30 V. The slope recomputes to 32, but which data it is, and how M is defined, is not stated. The raw data behind Fig. 1f would settle it.

#### I-3: Latching not measured; bistability shown only narrowly (D-04, D-05, D-06)

D-04 is Critical: the gate-pulse curves for 0, 1 and 2 V nearly coincide, including the case with no trigger, and no time record shows a state persisting after a pulse. D-05 is Major: Fig. 2i shows hysteresis in a current-sourced dual sweep at CG = 8 V, with the gate applied; directions are unlabelled, and no other gate voltage, repeat, retention time or voltage-biased sweep is given. D-06 is Major: I_L and I_H are lines drawn on one rising curve (Fig. 2h), with neither a pulse-and-release test nor a down-sweep. V(t) around a gate pulse and loaded voltage sweeps would settle this.

### 3.2 Major

#### I-4: Headline voltages come from one curve (B-01, B-02)

183 V and the 175 V drop are 2.1 times the highest of about 20 devices in Fig. 2d (86 V) and 2.7 times their median; the median drop is about 46 V. Other figures give 17-72 V; Fig. 2d is at CG = 0 rather than open gate, but the open-gate dark values of Fig. 4 are also about 70 V. Quoting the distribution and repeating the Fig. 1d sweep would resolve it.

#### I-5: Holding voltage is not ultralow in the statistics (B-04)

Fig. 2d gives a median of about 23 V, Fig. 3d 26 V on state at 21 C and Fig. 4b 32 V in the dark, against about 5 V in Fig. 1d.

#### I-6: Critical field (B-06)

183 V over the stated 1 um is 1.8 MV/cm, not about 1 (p.5 refers the estimate to CG = 0 V, where no data reach the 100 V it would need); the typical 68 V gives 0.7 MV/cm; the width comes from KPFM that is not shown.

#### I-7: Proposed mechanisms without tests (C-06, C-08, D-03, F-02)

A positive temperature coefficient, a low-bias photocurrent map, gate-driven gain and photomultiplication are asserted. None is isolated: gate current, multiplication gain and heating tests are absent, and the laser spot is given as both 0.1 um and about 1 um.

#### I-8: Junction polarity data missing (A-03)

The transfer, output and junction curves that define p-n-p-n are not shown.

#### I-9: Comparisons and coefficients without data (C-04, F-03)

The claim to outperform conventional semiconductors and the threefold change of the ionization coefficient have no data.

#### I-10: Application claims without measurements (G-02, G-03, E-05, A-04)

No ESD pulse test, standby power, switching time, logic function or stress cycling is reported. At 160 C the breakover has fallen by about 80%. Growth at 750-800 C exceeds the below-400 C back-end limit [C-008].

## 4. Minor and cosmetic points

- Voltage is applied laterally, not across the 1.2 nm thickness (B-07).
- The source imposes the current, so there is no measured current surge (B-05).
- Fig. 3c current is ten times lower than Figs. 3a,b for the same voltages (E-03).
- Linear I-V is not the signature of space-charge-limited conduction [C-004] (E-04).
- The ramp-rate effect is put down to a depletion-width transient although the ramps last seconds or more; no transient is measured (D-08).
- 'Lower dI/dt minimizes voltage drop' is opposite to the Fig. 2f inset (D-09).
- No data for the layer-number comparison, KPFM, negative-gate behaviour or material comparison (A-05, A-06, D-10, G-05).
- On-state flooding and confinement explanations are untested (C-09, C-10); barrier narrowing with temperature is not measured (E-02).
- Process scalability is not quantified (G-04). A 2D TMD device called a thyristor was reported in 2020, of a different, rectifying kind [C-007] (G-01).
- Fig. 1g inset axis says log but repeats linear values; the Fig. 2g caption's dt range does not match the five rates.
- Methods give 99 nA current steps, which cannot resolve the nA-scale features plotted; the settings used for those figures are needed.

## 6. References

Ref. 33 supports the growth method [C-002]. Ref. 36 supports the form of the multiplication fit but not the 1D-confinement explanation [C-003]. Ref. 34 supports gate tuning of a lateral junction only [C-009]. Ref. 37 is exciton theory and does not support the multiplication explanation [C-005]. Ref. 22, on an organic bulk thyristor, supports only in part a sentence about Si, GaAs and SiC devices [C-001]. Ref. 38 could not be judged from its abstract [C-006]. Refs. 39-45 are listed but not cited in the main text. Refs. 12 and 13 carry publisher corrections according to their Crossref records; the notices were not read [C-011, C-012]. Both are background.

## 7. Methods

Current sourcing traces the S-shaped curve but cannot by itself show bistability, and the stated step size does not fit the plotted data. Values differ widely between figures with no device map. There are no junction controls. The multiplication analysis is not traceable. The optical power series is clear, but heating is not separated. Showing individual points in box plots is sound; counts, selection and data availability are missing.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1-3.
1. Voltage-biased up and down sweeps with a series resistor, and V(t) before, during and after a gate pulse, with a no-pulse control.
2. Same-flake one-, two- and three-junction and uniform-channel controls, with gate current recorded.
3. The raw data and M definition for Fig. 1f.
4. A device table: geometry, which device is in which figure, repeat sweeps of the 183 V device.
5. Sweep settings and capacitance; thermal estimate or pulsed measurement.
6. The supplementary data; spot-size calibration and position-dependent illumination.
7. ESD pulse, leakage, switching-time and cycling measurements for the application claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Breakover voltage about 183 V | established in part |
| B-02: Forward-voltage drop of 175 V | established in part |
| B-03: Snapback in the current-sourced I-V | established |
| B-04: Ultralow holding voltage | established in part |
| B-06: Critical field about 1 MV/cm | established in part |
| C-01: Regenerative p-n-p-n thyristor switching | not established |
| C-02: Avalanche at J2 triggers switching | not established |
| C-03: Impact-ionization index n = 32 for the switching device | contradicted |
| D-04: Latching after the gate pulse | not established |
| D-05: Bistability and hysteresis | established in part |
| F-01: Light lowers turn-on voltage about 70% | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Multijunction lateral heterostructure grown | 1 | Supported | none | Medium |
| A-02 | Sharp coherent lateral interface | 1 | Supported | none | Medium |
| A-03 | Transistor polarity, contacts and junction rectification | 2 | Cannot Evaluate | Major | High |
| A-04 | CMOS-compatible integration | 2 | Partially Supported | Major | Medium |
| A-05 | Bilayer devices perform best | 2 | Cannot Evaluate | Minor | High |
| A-06 | KPFM built-in potential | 2 | Cannot Evaluate | Minor | High |
| B-01 | Breakover voltage about 183 V | 3 | Partially Supported | Major | High |
| B-02 | Forward-voltage drop of 175 V | 3 | Partially Supported | Major | High |
| B-03 | Snapback in the current-sourced I-V | 2 | Supported | none | High |
| B-04 | Ultralow holding voltage | 3 | Partially Supported | Major | High |
| B-05 | Pronounced current surge | 1 | Partially Supported | Minor | High |
| B-06 | Critical field about 1 MV/cm | 2 | Partially Supported | Major | High |
| B-07 | Voltage across the thickness | 1 | Contradicted | Minor | High |
| C-01 | Regenerative p-n-p-n thyristor switching | 3 | Unsupported | Critical | Medium |
| C-02 | Avalanche at J2 triggers switching | 3 | Unsupported | Critical | Medium |
| C-03 | Impact-ionization index n = 32 for the switching device | 3 | Contradicted | Critical | High |
| C-04 | Outperforms conventional semiconductors | 3 | Unsupported | Major | Medium |
| C-05 | Breakover voltage rises with temperature at CG = 0 | 2 | Supported | none | High |
| C-06 | Temperature trend indicates avalanche | 2 | Partially Supported | Major | Medium |
| C-07 | Photocurrent localized at J2 | 1 | Supported | none | Medium |
| C-08 | Photocurrent corroborates avalanche triggering | 3 | Unsupported | Major | High |
| C-09 | On state floods the inner bases | 2 | Unsupported | Minor | Medium |
| C-10 | Confinement and screening explain multiplication | 2 | Unsupported | Minor | Medium |
| D-01 | Control-gate voltage lowers V_BO | 2 | Supported | none | High |
| D-02 | Snapback current fixed, holding voltage falls | 2 | Supported | none | Medium |
| D-03 | Gate raises n-p-n gain | 2 | Unsupported | Major | Medium |
| D-04 | Latching after the gate pulse | 3 | Unsupported | Critical | High |
| D-05 | Bistability and hysteresis | 3 | Partially Supported | Major | Medium |
| D-06 | Latching current exceeds holding current | 2 | Unsupported | Major | High |
| D-07 | V_BO and V_H fall with current ramp rate | 2 | Supported | none | High |
| D-08 | Ramp-rate effect from depletion-width transient | 3 | Unsupported | Minor | Medium |
| D-09 | Low ramp rate reduces voltage drop and heating | 1 | Contradicted | Minor | High |
| D-10 | Negative gate raises V_BO and photocurrent | 2 | Cannot Evaluate | Minor | High |
| E-01 | V_BO falls with temperature at CG = 2 V | 2 | Supported | none | High |
| E-02 | Thermal carriers lower the barrier | 2 | Partially Supported | Minor | Medium |
| E-03 | Blocking-current linearity and its axis | 1 | Partially Supported | Minor | High |
| E-04 | Linearity from space-charge-limited conduction | 2 | Contradicted | Minor | Medium |
| E-05 | Stable operation to 160 C | 2 | Partially Supported | Major | High |
| F-01 | Light lowers turn-on voltage about 70% | 2 | Supported | none | High |
| F-02 | Photomultiplication and screening mechanism | 3 | Unsupported | Major | Medium |
| F-03 | Threefold drop of the ionization coefficient | 3 | Cannot Evaluate | Major | High |
| G-01 | Thyristors unexplored on 2D platforms | 3 | Partially Supported | Minor | Medium |
| G-02 | Intrinsic ESD protection | 3 | Unsupported | Major | High |
| G-03 | Standby power, adaptive logic, high speed | 3 | Unsupported | Major | High |
| G-04 | Scalable, reproducible process | 2 | Unsupported | Minor | Medium |
| G-05 | Performance comparison with other materials | 3 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Sawano, I. Terasaki, H. Mori, T. Mori, M. Watanabe, N. Ikeda, Y. Nogami, Y. Noda, An organic thyristor, Nature 437, 522-524 (2005) | abstract | confirmed |
| C-002 | P. K. Sahoo, S. Memaran, Y. Xin, L. Balicas, H. R. Gutiérrez, One-pot growth of two-dimensional lateral heterostructures via sequential edge-epitaxy, Nature 553, 63-67 (2018) | abstract | confirmed |
| C-003 | R. Verma, U. Patbhaje, A. A. Shah, A. B. Dar, M. Shrivastava, Impact ionization and the paradox of defects in transition metal dichalcogenide FETs, npj 2D Materials and Applications 9, 23 (2025) | full_text | confirmed |
| C-004 | A. Rose, Space-Charge-Limited Currents in Solids, Physical Review 97, 1538 (1955) | abstract | confirmed |
| C-005 | R. Rosati et al., Impact of Charge-Transfer Excitons on Unidirectional Exciton Transport in Lateral TMD Heterostructures, Nano Letters 25, 11319-11324 (2025) | full_text | confirmed |
| C-006 | B. J. Baliga, Temperature dependence of field-controlled thyristor characteristics, IEEE Transactions on Electron Devices 28, 257-264 (1981) | abstract | confirmed |
| C-007 | G. Wang et al., Transition metal dichalcogenides thyristor realized by solid ionic conductor gate induced doping, Applied Physics Letters 117, 053102 (2020) | abstract | confirmed |
| C-008 | J. Zhu et al., Low-thermal-budget synthesis of monolayer molybdenum disulfide for silicon back-end-of-line integration on a 200 mm platform, Nature Nanotechnology 18, 456-463 (2023) | abstract | confirmed |
| C-009 | E. Vandoolaeghe et al., Dipolar Interfacial Excitons in Lateral Semiconductor Heterostructures, arXiv:2509.24465v1 (2025) | full_text | confirmed |
| C-010 | S. L. Miller, Avalanche Breakdown in Germanium, Physical Review 99, 1234-1241 (1955) | abstract | confirmed |
| C-011 | G. Migliato Marega et al., A large-scale integrated vector-matrix multiplication processor based on monolayer molybdenum disulfide memories, Nature Electronics 6, 991-998 (2023) | metadata | unverified |
| C-012 | G. Iannaccone, F. Bonaccorso, L. Colombo, G. Fiori, Quantum engineering of transistors based on 2D materials heterostructures, Nature Nanotechnology 13, 183-191 (2018) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary files were not supplied and arXiv has no ancillary files, so claims resting on them were not evaluated.
- No raw data are available; values read from plots carry the reading uncertainty of the axes.
- Ref. 35 and several sources were reached only as records or abstracts; ref. 38 could not be judged.
- The publisher corrections to refs. 12 and 13 (C-011, C-012) were seen only as record entries, which is why citation verification is partial.
- Core checklist benchmark sources were not opened; no finding rests on them.
- The literature search on earlier 2D thyristors was limited and is not a priority search.
