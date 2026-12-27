# Review of "Wafer-scale MoS2 and HZO-based Ferroelectric Field Effect Transistors with 4.4 V Memory Window for Back-End Compatible Multibit Memory"

| | |
|---|---|
| Paper | arXiv:2611.12968v1 |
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

The paper reports back-gated p-type FeFETs made from transferred few-layer MoS2 on 20 nm HZO, with a memory window near 4.4 V, sixteen programmable states, 1e7-cycle endurance and 100 ns writes. A large, reproducible gate hysteresis at VDS = 2 V across 45 devices, and clear ferroelectric switching in the gate stack, are shown. What is not shown is that the window is a ferroelectric memory window of the kind the title implies: it nearly vanishes in the sweeps shown at VDS = 1.5 V and below, is at or slightly above the ideal polarization-only limit for this film, and the proposed Schottky-barrier mechanism is not measured. Several numbers also disagree with their own figures (ON/OFF at zero gate bias, a histogram with more counts than devices, the plotted ON conductivity), and the annealing phase explanation is not shown. The most important single point is the unexplained drain-bias dependence of the window.

**In plain language.** The transistors do remember a voltage setting, at least for some minutes. Why they do so is less settled than the paper says. Some of the quoted performance figures do not match the plots, and longer and wider tests would be needed to judge them as memory cells.

## 2. What the paper establishes

- The HZO stack is ferroelectric, with larger polarization after wake-up (A-03); XPS and Raman show a few-layer film containing Mo-O (A-01, A-02).
- Devices show hole conduction, superlinear output curves and a large abrupt loop in the output characteristics (B-01, B-02, B-04).
- At VDS = 2 V the hysteresis widens with sweep range and after wake-up (B-06, B-07), with a median near 4.4 V over 45 devices (D-05) and maximum ON/OFF of order 1e5 (D-03).
- Zero-gate-bias reading does not erase the state over several hundred seconds (E-03); threshold distributions over ten sweeps are separated by sweep range (E-08).
- Device-side processing temperatures fit back-end budgets, given a transfer route (F-03).
- Showing raw curves and per-device distributions for 45 devices is a strength of the data presentation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The window is not shown to be ferroelectric, and is shown only at VDS = 2 V (C-03, F-02)

At VDS ≤ 1.5 V there is almost no hysteresis in the sweeps shown (±4 V before annealing, ±3 V after; Fig. 4a,b,d,e), while at 2 V a large loop appears. Coercive voltages near ±2 V (Fig. 1e,f) put the ideal polarization-only window near 4.0-4.1 V [C-001]; Fig. 5e reaches 4.55 V and Fig. 6d about 4.3-4.4 V. Pulse-written states do differ when read at 0.5 V (Fig. 7b,f), but the write drain bias is not stated. The hole-screening explanation is not tested, and the scan-rate data offered against trapping are not supplied. Window versus VDS and sweep rate, with a non-ferroelectric control, would settle it.

#### I-2: The barrier-width mechanism is proposed, not demonstrated (C-02)

Fig. 3 is schematic and Eq. 1 is never evaluated; no barrier is measured. Barrier extraction in both memory states, with contact-varied controls, would settle it.

#### I-3: The annealing explanation is not shown (A-05)

Page 10-11 says annealing raises the orthorhombic fraction. No diffraction or pre-anneal loop is shown; page 24 reports for similar stacks only a slight monoclinic rise with orthorhombic phase remaining. GIXRD and P-V before and after would settle it.

#### I-4: Plotted ON conductivity cannot be reproduced (D-07)

With L = 5 µm, VDS = 2 V and about 1.95 nm thickness, the best current in Fig. 6a (about 4 µA/µm) gives about 5e3 S/m, against about 2.2e4 S/m plotted. A typical device gives about 1.3e3 S/m, mid-range among the plotted points.

#### I-5: Memory metrics rest on narrow tests (E-01, E-02, E-04, E-06)

Sixteen levels and retention come from one device over some hundreds of seconds, with neighbours about 1.2 times apart. Endurance ends at 1e7, where the zero-bias read ratio is about 12 times below its 1e6 value (4 times below its 1e2 value), so "beyond" 1e7 is not measured. After 100 ns pulses at -3.8 and -4 V, reads at 0.5 V (0.08 to 0.2 µA/µm) exceed the zero-gate currents of the transfer curves at 2 V, unexplained; the gate waveform is not in the main text (S7 not supplied).

#### I-6: Wafer-scale device claim (F-01)

The oxide precursor is deposited on 6-inch wafers, then diced and the film transferred; no spatial map or yield shows wafer-scale devices.

## 4. Minor and cosmetic points

- MFSM Pr is about 6.7, not 8 µC/cm2 (A-04).
- The Fig. 6b median is about 2e5, not 5e5 (D-02).
- The zero-gate-bias ratio is not "above 1e3": Fig. 6c reaches about 3.5e2, and its bars sum to 70 for 45 devices (44 if the count labels are offset by 2) (D-04).
- Oxygen doping as a cause of p-type transport has no control; one work cited for it [C-005] reports reduced n-type doping (C-01).
- The trapping sentence cannot be checked without S4 (C-04).
- "Higher at each VGS" after annealing fails on part of the negative-VDS side (B-03); the 1.8 V criterion is unstated (B-05); the SS minimum reads near 70 mV/dec (B-08).
- Device overlap is good in threshold, less in current (D-01).
- Normalized window is below ref 16's, which is omitted from Fig. 6f (D-06); Table 1 gives that work ON/OFF 1e5 against a reported 1e7 (D-08).
- Fatigue attribution rests on unsupplied S6 (E-05); full erase takes longer but most of the change occurs within 100 ns (E-07).
- "First" claim: no counterexample found, and MoS2 is converted from ALD MoO3 (F-04).
- Earlier reports did not all use monolayers (F-05); array-level advantages and superiority to Si FeFETs are not tested (F-06, F-07).
- Also: Fig. 1c caption says S 2s for an S 2p spectrum; Methods heading says monolayer; refs 39 and 43 are incomplete.

## 6. References

Toprasertpong et al. (not cited by the paper) gives the window bound used here. Refs 59 supports its use; 16, 58, 60 and 61 support theirs in part; ref 88 supports its table entry; the abstracts of refs 87 and 91 do not show the specific statements they are used for and the full texts were not read.

## 7. Methods

Sound: direct P-V evidence of switching, 45-device distributions, reset-before-write pulse protocol, gate current shown. Gaps: no non-ferroelectric control, unstated sweep rate and terminal assignment, gate waveform not in the main text, no uncertainties, no data statement, Methods/Results disagreement on endurance.

## 8. What would settle the open questions

1. Window versus VDS and sweep rate, with pulsed threshold readout and a dielectric-only control (smallest set for I-1).
2. Per-device values behind Fig. 6, corrected histograms, and inputs for the conductivity point.
3. GIXRD and P-V before and after annealing on one stack.
4. Barrier extraction in both states; oxygen and contact controls.
5. Level distributions over cycles and devices; retention to 1e5 s; window versus cycles.
6. Gate-pulse waveforms and read conditions for the speed test.
7. Wafer map and yield.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: wafer-scale p-type FeFETs | established in part |
| F-02: 4.4 V memory window | established in part |
| D-05: median 4.4 V across 45 devices | established |
| D-03: ION/IOFF of 1e5 | established |
| C-02: barrier-width modulation controls transport | established in part |
| C-03: ferroelectric-dominated hysteresis | established in part |
| E-01: 16 states | established in part |
| E-02: retention | established in part |
| E-04: endurance beyond 1e7 | established in part |
| E-06: 100 ns programming | established in part |
| F-03: BEOL-compatible potential | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film thickness from Raman | 1 | Supported | none | Medium |
| A-02 | MoOx species in the film | 1 | Supported | none | Medium |
| A-03 | Ferroelectric switching and wake-up in capacitors | 1 | Supported | none | High |
| A-04 | Pr reduction with MoS2 in the stack | 1 | Contradicted | Minor | High |
| A-05 | Annealing raises the orthorhombic fraction | 2 | Unsupported | Major | Medium |
| B-01 | Non-linear output curves and Schottky barrier | 1 | Supported | none | Medium |
| B-02 | Jump and hysteresis reversal before annealing | 2 | Supported | none | High |
| B-03 | Annealing raises output current and hysteresis | 1 | Partially Supported | Minor | High |
| B-04 | Ambipolar weak modulation before annealing | 1 | Supported | none | High |
| B-05 | Window of 1.8 V before annealing at VDS = 2 V | 1 | Partially Supported | Minor | Medium |
| B-06 | Sweep-range dependence and 4 V window after annealing | 2 | Supported | none | Medium |
| B-07 | Wake-up improves window and ratio | 1 | Supported | none | High |
| B-08 | Subthreshold swing after wake-up | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | Origin of p-type transport | 2 | Partially Supported | Minor | Medium |
| C-02 | Schottky-width modulation controls transport and memory | 3 | Partially Supported | Major | Medium |
| C-03 | Hysteresis is ferroelectric-dominated; drain bias screens depolarization | 3 | Partially Supported | Major | Medium |
| C-04 | Trapping contributes little | 2 | Cannot Evaluate | Minor | High |
| D-01 | 45 devices overlap | 2 | Partially Supported | Minor | Medium |
| D-02 | Median maximum ON/OFF 5e5 | 1 | Contradicted | Minor | High |
| D-03 | ON/OFF of 1e5 | 1 | Supported | none | Medium |
| D-04 | Ratio at zero gate bias above 1e3 | 2 | Contradicted | Minor | High |
| D-05 | Median window 4.4 V across devices | 2 | Supported | none | Medium |
| D-06 | Highest-class normalized window | 2 | Partially Supported | Minor | Medium |
| D-07 | Highest-class ON conductivity | 2 | Contradicted | Major | Medium |
| D-08 | Table comparison | 2 | Partially Supported | Minor | Medium |
| E-01 | 16 states with separation | 2 | Partially Supported | Major | High |
| E-02 | Retention of states | 2 | Partially Supported | Major | High |
| E-03 | Nondestructive readout | 1 | Supported | none | Medium |
| E-04 | Endurance beyond 1e7 | 2 | Partially Supported | Major | High |
| E-05 | Fatigue assigned to the HZO stack | 2 | Cannot Evaluate | Minor | High |
| E-06 | Programming with 100 ns pulses | 2 | Partially Supported | Major | Medium |
| E-07 | Erase slower than programming | 1 | Partially Supported | Minor | Medium |
| E-08 | Cycle-to-cycle threshold distributions | 1 | Supported | none | High |
| F-01 | Wafer-scale p-type FeFETs | 2 | Partially Supported | Major | Medium |
| F-02 | Window of 4.4 V as the device property | 3 | Partially Supported | Major | High |
| F-03 | BEOL compatibility | 2 | Supported | none | Medium |
| F-04 | First wafer-scale p-type MoS2 FeFET with ALD films | 2 | Partially Supported | Minor | Low |
| F-05 | Prior work all monolayer n-type | 1 | Contradicted | Minor | High |
| F-06 | Array-level advantages | 2 | Unsupported | Minor | High |
| F-07 | Better stress stability than Si FeFETs | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Toprasertpong, M. Takenaka, S. Takagi, Memory Window in Ferroelectric Field-Effect Transistors: Analytical Approach (2022) | full_text | confirmed |
| C-002 | Lee, J. et al., Interface-Engineered Hafnia-MoS2 Ferroelectric Field-Effect Transistors Enabling a Nearly Ideal Memory Window with Back-End-of-Line Compatibility, ACS Nano 20, 24857 (2026) | full_text | confirmed |
| C-003 | Zhang, S. et al., Low voltage operating 2D MoS2 ferroelectric memory transistor with Hf1-xZrxO2 gate structure, Nanoscale Research Letters 15, 157 (2020) | full_text | confirmed |
| C-004 | Neal, A. T.; Pachter, R.; Mou, S., P-type conduction in two-dimensional MoS2 via oxygen incorporation, Applied Physics Letters 110, 193103 (2017) | abstract | confirmed |
| C-005 | Shen, P. C. et al., Healing of donor defect states in monolayer molybdenum disulfide using oxygen-incorporated chemical vapour deposition, Nature Electronics 5, 28 (2022) | abstract | confirmed |
| C-006 | Yap, W. C. et al., Ferroelectric transistors with monolayer molybdenum disulfide and ultra-thin aluminum-doped hafnium oxide, Applied Physics Letters 111, 013103 (2017) | abstract | confirmed |
| C-007 | Nan, H. et al., Strong Photoluminescence Enhancement of MoS2 through Defect Engineering and Oxygen Bonding, ACS Nano 8, 5738 (2014) | abstract | confirmed |
| C-008 | Srivari, P. et al., Effect of Thermal Engineering on the Reliability of Analog States in Ferroelectric Hf0.5Zr0.5O2 Memory, IEEE IIRW (2025) | abstract | confirmed |
| C-009 | Li, X. et al., Understanding fatigue and recovery mechanisms in Hf0.5Zr0.5O2 capacitors for designing high endurance ferroelectric memory and neuromorphic hardware, Nanoscale 17, 6058 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

Supplementary Figs S1-S12 were not available. Refs 4-57 and 62-86 other than those listed were not checked. Values read from figures carry the reading uncertainties stated. Some sources were read as abstracts only. The prior-art search for the "first" claim was brief. No raw data were available.
