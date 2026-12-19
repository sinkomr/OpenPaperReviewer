# Review of "A Solution-Processed Ti/Pt/NiOx/Ag RRAM Device with Multiple Forming-Free Non-Volatile Intermediate States"

| | |
|---|---|
| Paper | arXiv:2610.14322, v1 (submitted 9 Oct 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Of the outside sources used, 17 were opened (one in full text, sixteen at abstract level) and 2 were reached only as bibliographic records; most of the paper's own 63 references were record-checked but not read (Appendix C).

## 1. Summary

The paper reports a Ti/Pt/NiOx (≈ 17 nm, solution-processed)/Ag 50 µm device that, it says, switches between an HRS of ≈ 2.5 mS and an LRS of ≈ 67 mS without forming, shows pulse-driven potentiation and depression through "30 intermediate states (≈ 5-bit)" that are non-volatile for at least 10^3 s, carries XPS-confirmed oxygen vacancies, and supports simulated MNIST and CIFAR-10 inference. What holds is the core device behaviour: DC bipolar switching from the first plotted cycle below 1 V with no separate forming step (1000 cycles; HRS and LRS do not overlap), binary retention to 10^4 s, a gradual 30-pulse potentiation curve (≈ 3 to 27 mS) whose eight-cycle min–max band on the plateau is ≈ +17 to +24 / −12 to −17 %, and no visible decay of 15 selected states over 10^3 s. What does not hold as written is the count and the quality of the "states" and the way several claims are framed: no pulse train on a never-biased device and no measurement order are given, the negative-pulse "LTD" is a two-pulse drop with a slow tail, about 13–17 levels (≈ 4 bits, fewer if the observed bands must not overlap) are separable against the claimed 30/5-bit, the paper's own numbers contradict "very low device-to-device variation" (σ/μ ≈ 0.5–0.58), XPS of the unswitched surface does not "confirm" vacancy filaments in an Ag-capped device, and the simulation uses one device parameter and no variation. The single most important reason is that "forming-free non-volatile intermediate states" is demonstrated for LTP only, on a device whose history before the pulse trains is not stated, with the effective resolution about one bit or more below the headline.

**In plain language.** The authors made a small oxide memory cell that can be switched on and off at less than one volt, and can be nudged step by step to different conductance values with short pulses. The on/off switching and the step-by-step increase are well documented. But the "30 levels" are a count of pulses, not of levels one could reliably tell apart (about 13–17), the step-by-step decrease does not work the same way, the paper does not say whether the pulse tests were done on a fresh cell or on one already switched many times, and the claims about uniformity between cells and about the physical origin of the switching are stronger than the data allow.

## 2. What the paper establishes

- **Forming-free DC switching (B-01, B-02, B-06, B-07).** Fig. 2b shows bipolar switching from the first plotted cycle at |V| ≤ 1 V with no separate forming sweep, between ≈ 2.57 mS and ≈ 66.9 mS at 0.2 V over 1000 cycles of one device, with non-overlapping HRS/LRS histograms (mean ratio 26) and no visible decay of either state over 10^4 s. A scaling estimate (forming field of the 50 nm film in [13], 0.25 MV/cm, applied across 17 nm) puts a forming voltage near 0.43 V, inside the set-voltage range, which is why no distinct forming step appears (my calculation, assumption: forming voltage scales with thickness).
- **Gradual potentiation (D-01 in part, D-04 in part, D-06).** Thirty identical +0.3 V, 200 ns pulses move the conductance from ≈ 3 to ≈ 27 mS with an eight-cycle min–max band of ≈ +17 to +24 / −12 to −17 % on the plateau, and the fitted Ap = 0.35 reproduces the cycle plotted.
- **Short-term retention of selected states (D-05).** Fifteen selected states of one device show no gross decay over 10^3 s at room temperature, which is longer than the 100–400 s decay times of the volatile states the paper compares with.
- **Fabrication detail (Topic 8 of Phase 5).** Concentrations, temperatures, times and instruments for the film and the device are given in detail, which makes the film repeatable.
- **Ohmic conduction (C-02).** Slopes of 1 in the low-voltage and post-set regimes.
- **Simulation structure (E-03, E-04).** The accuracy heat maps follow from the stated αp and bit count (E-02 for the CIFAR-10 comparison).

## 3. Main problems

### 3.1 Critical

No finding is Critical: no headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: "Forming-free" pulse programming is not shown on a device of stated history (D-02)

Sec. 3.3 (p. 21) says the pulse data are from "the same device in Figure 2(a)". Fig. 2a is only the device schematic; the likely meaning is the device of Fig. 2b–e (1000 DC cycles to ±1 V, currents up to ≈ 40 mA), but the text does not say so, nor in which order DC cycling and pulse trains were applied. The relevant comparison with prior work is pulse programming of a never-biased device before any forming, which is not shown; compliance current, sweep rate and read scheme are also missing. Fig. 2b shows the first plotted DC sweep without a separate forming step (B-01, supported), the 0.3 V pulses lie below the 0.44 V mean set voltage and the pulse conductance range (≈ 3–27 mS) lies inside the DC window, so the claim is plausible; but as written it is established only for a device of unstated history, and as a headline claim that holds in a narrower form it stays Major. Would resolve it: pulse trains on several virgin devices with the measurement order and compliance stated.

#### I-2: The count and character of the "30 states" and of "LTD" (D-01, D-03)

Thirty is a count of potentiation pulses. The mean LTP trace runs from ≈ 3 to ≈ 27 mS (a factor 9, narrower than the DC window), most of the rise is in the first 5–10 pulses, and later steps (≈ 1.3 % per pulse) are smaller than the cycle-to-cycle min–max band (≈ +17 to +24 / −12 to −17 % on the plateau, re-measured in Phase 7), which spans about 25 pulses. A calculation with level separation s over the factor-9 span gives about 13–17 separable levels (3.7–4.1 bits) for s = 0.15–0.20, 24 (4.6 bits) for s = 0.10, 9 (3.2 bits) for s = 0.30 and about 8 (3 bits) for s = 0.35, which is what non-overlapping observed bands would need, for one device and open-loop programming; the paper's own Sec. 3.4 says "4–5 bits". The negative-pulse branch falls from ≈ 27 to ≈ 8 mS in two pulses and then relaxes slowly to ≈ 2.3 mS, equal to the HRS, with error bars of ±25–40 %, so "LTD … through 30 intermediate states" does not hold. The paper concedes the weakness only in passing (p. 23: "we hence use the LTP characteristic and not LTD" for the array, with αd = 5.69 against αp = 3.37), while the Abstract, Introduction and Conclusion still claim LTD through 30 states. The text's explanation that LTP is "more sudden" (D-07, Minor) is the opposite of what Fig. 4b and the fitted αd > αp show. Would resolve it: histograms of conductance at each pulse number over more cycles and devices, a distinguishability metric, and a gradual depression scheme or removal of LTD from the claim.

#### I-3: Oxygen-vacancy XPS evidence (A-05; the filament statement C-01 is Minor)

The XPS is of the as-deposited surface (before Ag), has a Vo component at ≈ 530.5 eV only ≈ 0.6 eV from a Ni(OH)2 component that holds ≈ 2.7 times the area (Table 3 omits it; the four listed components sum to 78.36 %), has no stated charge reference or fit constraints, and its assignment rests on one source concerning doped NiO photodetector films (C-007, abstract only). "Confirm" overstates a non-unique assignment. The introduction then states that the work "confirmed that filaments of oxygen vacancies do contribute" (C-01, Unsupported, rated Minor after the Phase 7 defence pass: the claim is only that they contribute, p. 15 itself says the role of Ag+ "along with oxygen vacancies … cannot be ignored", and neither the Abstract nor the Conclusion repeats it), citing four compact-model papers (C-014 to C-017); the positive-on-Ag set polarity is that of electrochemical metallization (C-008 describes the class). No measurement on a switched device, no inert-electrode control and no imaging are offered. Would resolve it: a Pt top-electrode control, cross-section TEM/EDS of an Ag-capped LRS device, and XPS/EELS of a switched device.

#### I-4: "Very low" device-to-device variation (B-05)

The paper's Fig. 2g gives σ/μ = 0.58 (Gmax) and 0.50 (Gmin) over 15 devices, and p. 18 calls this "noticeable variation"; the Introduction says "very low" and the Conclusion "low". The data are a contradiction, not a close call, and the paper's Conclusion repeats "low … device-to-device variation", so the caveat it states on p. 18 does not reach its conclusions. Would resolve it: correcting the wording; the variation also matters for the simulation (I-6).

#### I-5: Prior-art comparison and the benefits of avoiding forming (F-01, F-02)

"Most prior … reports (including … sputtering-based RRAM devices) require forming" is scoped to NiOx in the Introduction (p. 3) and rests on a table of nine NiOx stacks, six marked "Yes" and three "not clearly mentioned"; so the claim holds for NiOx, not for "RRAM devices" as the Abstract words it. Table 1 has wrong entries (the Kannan et al. stack is the Park et al. one; HRS/LRS columns for Ahn and Ma look interchanged), Hadiyal's source states that no electroforming was needed (C-005 full text), and forming-free analog operation before forming is reported for NiO in several of the paper's own references (C-001, C-004, C-005). "Avoiding forming reduces variability … and makes the crossbar array design simpler" is stated in the paper's own voice (Abstract, Conclusion) with no formed-device comparison and no array; the device-to-device spread the paper does measure is 50–58 % (Fig. 2g), only "no high-voltage forming pulse" is shown for this device, and the rationale is taken from [22], [23] (C-006 supports the general motivation in HfO2 at abstract level; [23] reached as a record only). Would resolve it: a scoped (NiOx) comparison with inclusion criteria and corrected rows, a measurement of variability with and without forming, and a circuit-level or small-array analysis.

#### I-6: The neural-network results are an idealized simulation (E-01)

Only one scalar from one cycle (αp = 3.37) and a bit count enter the simulation. No floating-point test baseline (only training accuracies, 99.16 % and 92.23 %), no repeated runs (neighbouring heat-map cells are non-monotonic), no device-to-device variation (σ/μ ≈ 0.5, Fig. 2g), no cycle-to-cycle spread, read noise or drift, no stated on/off ratio and no negative-weight scheme. The same-bit-row loss from non-linearity alone is 4.7 (MNIST 5-bit), 7.4 (MNIST 4-bit), 7.0 (CIFAR 5-bit) and 17.7 points (CIFAR 4-bit). The abstract also speaks of "weight updates" being calibrated, which an inference-only simulation does not have. Would resolve it: baseline, repeated runs and a variation-aware simulation.

## 4. Minor and cosmetic points

- C-01: "confirmed that filaments of oxygen vacancies do contribute" rests on XPS of the unswitched film; the paper's own p. 15 says the Ag+ role cannot be ignored (rated Major in the first draft; lowered in Phase 7).
- A-01: plotted XRD peak positions (≈ 35.5°, 44.5°, 61.6°, ±0.3°) differ from the text (37.23°, 43.28°, 62.84°); the (220) line is narrow, not "broadened".
- A-02, A-03: nanocrystalline/strain interpretation and the 17 nm XRR thickness have no analysis or uncertainty.
- A-04, A-06: Table 3 omits the Ni(OH)2 component; an area ratio is not an "extent of oxygen vacancies".
- B-03, B-04: set/reset σ/μ of 0.22 and 0.15 and conductance σ/μ of 0.35 and 0.19 are "moderate", not "very narrow"/"low".
- B-08: the thickness explanation of forming-free behaviour is untested (no thickness series).
- B-09: "≈ 23 times" should read ≈ 26 from the paper's own means.
- B-10: low voltage is shown; energy is not: 0.3 V across 3–27 mS is 0.27–2.4 mW, 54–486 pJ per 200 ns pulse, and a 0.2 V read of the LRS is 13 mA (my calculation).
- C-03, C-04: the Schottky test (linear ln I–V^1/2 over a factor 1.8) cannot distinguish a V^1.2 power law, and the slope-3 "T-SCLC" region is the set/reset jump.
- D-04, D-08, E-02: "minimal" variation, "4–5 bits (16–32 states)" and "high" MNIST accuracy at 4 bits (89.1 % against 96.5 % at αp = 0.05) are over-stated by small amounts.
- F-03 to F-08, F-10: "2–3 states" are 3–4 in Table 2 and count different things; F-04's weak-filament mechanism is not what the sources say; F-05, F-06 could not be checked (abstract or metadata only); F-07 has no circuit analysis; Table 1 has wrong rows and a duplicated caption.
- Presentation: Fig. 2 caption labels panels (f) then (h); Fig. S4a shows a ±0.2 V, 200 ns condition missing from Table ST4; the Supporting Information refers to "Fig. 3" for LTP–LTD; the Conclusion's citation list repeats entries; the C 1s scan said to be in Section S3 is absent; XRR plotted to 8° but stated 0.3–5.0°; the retention HRS level of Fig. 2f (≈ 7–8 mS) is above the HRS histogram of Fig. 2d (≤ 6 mS).

## 5. Concerns raised at intake

Standard review; none given. The intake question was not asked because the run is automated.

## 6. References

Deep-dives (Phase 4) of 15 references, at the access level reached: [14] was read in full text and supports the paper's use in part (forming-free analog NiO operation is reported; no weak-filament mechanism found); [13], [16], [18], [20], [22], [27], [31], [32] were read at abstract level and support in part or support what they are cited for in Tables 1–2 (the Table 1 stack for [16] is wrong); [24]–[26], [23], [39] and [42] could not be judged (abstract did not settle the point, or metadata only). No record mismatch of substance (two author-name spellings) and no correction or retraction notice was found among the 59 references with DOI that were checked. [53] (Lampert) had its abstract read in Phase 7 (C-019). References [9], [10], [19], [21] and [40], [41], [43]–[47] were not opened.

## 7. Methods

Phase 5 covered eight topics. Sound: detailed film fabrication description; 1000-cycle and 15-device data sets; the heat-map approach to non-linearity and bit count; histogram statistics that recompute. Gaps: compliance, virgin-device history and read scheme; one device for pulse and retention data; the 3D retention plot; XPS fit documentation; discriminating power of the conduction analysis; simulation baseline, repeats and variation; no data or code statement.

## 8. What would settle the open questions

Most decisive first; the first three would resolve the largest Major findings (no Critical finding).

1. Conductance histograms at each pulse number over ≥ 20 cycles and several devices, with an explicit distinguishability analysis and a gradual depression branch (I-2).
2. Pulse programming on several never-biased devices with stated compliance, read scheme and measurement order (I-1).
3. An inert top-electrode control and cross-section TEM/EDS of an Ag-capped LRS device, with a second defect technique for the XPS (I-3, C-01).
4. Floating-point baseline, repeated runs and a variation-aware network simulation (I-6).
5. Thickness series (for example 5, 10, 17, 30, 50 nm) with first-sweep set voltage (B-08).
6. Temperature-dependent I–V and a 2D retention plot with all states and drift values (C-03, D-05).
7. Corrected prior-art tables with inclusion criteria, variability with and without forming, and the full XPS area table with fit constraints (I-5, A-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: XPS confirms oxygen vacancies | established in part |
| B-01: forming-free binary switching | established |
| D-01: pulse-driven LTP and LTD through 30 states | established in part |
| D-02: forming-free pulse-driven modulation | established in part |
| D-03: 30 states, ≈ 5-bit resolution | established in part |
| D-05: states stable for 10^3 s | established |
| E-01: successful MNIST/CIFAR-10 classification | established in part |
| F-01: most prior reports require forming | established in part |
| F-02: avoiding forming reduces variability and simplifies arrays | established in part |

## Appendix A: Verdict for every claim

Counts: 10 Supported, 23 Partially Supported, 6 Unsupported, 3 Contradicted, 0 Cannot Evaluate (42 claims); severities: 8 Major, 24 Minor.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD phase and peak positions | 1 | Partially Supported | Minor | Medium |
| A-02 | Nanocrystalline and strain interpretation | 1 | Partially Supported | Minor | Medium |
| A-03 | Film thickness ≈ 17 nm | 2 | Partially Supported | Minor | Medium |
| A-04 | O 1s component areas | 1 | Partially Supported | Minor | Medium |
| A-05 | XPS confirms oxygen vacancies | 2 | Partially Supported | Major | Medium |
| A-06 | Extent of oxygen vacancies | 1 | Unsupported | Minor | Medium |
| B-01 | Forming-free binary switching | 2 | Supported | none | Medium |
| B-02 | Bipolar polarity | 1 | Supported | none | High |
| B-03 | Set and reset voltages | 1 | Partially Supported | Minor | High |
| B-04 | Low cycle-to-cycle variability | 2 | Partially Supported | Minor | Medium |
| B-05 | Very low device-to-device variation | 2 | Contradicted | Major | High |
| B-06 | Separated states and memory window | 1 | Supported | none | Medium |
| B-07 | Binary retention 10^4 s | 2 | Supported | none | Medium |
| B-08 | Thickness as the reason for forming-free behaviour | 1 | Unsupported | Minor | Medium |
| B-09 | LRS/HRS ratio | 1 | Contradicted | Minor | High |
| B-10 | Low voltage and low energy | 1 | Partially Supported | Minor | Medium |
| C-01 | Filaments of oxygen vacancies "confirmed" | 2 | Unsupported | Minor | High |
| C-02 | Ohmic regimes I and IV | 1 | Supported | none | High |
| C-03 | Schottky emission in regime II | 1 | Unsupported | Minor | Medium |
| C-04 | T-SCLC in regime III | 1 | Unsupported | Minor | Medium |
| D-01 | Pulse-driven LTP and LTD through 30 states | 2 | Partially Supported | Major | High |
| D-02 | Forming-free pulse-driven modulation | 2 | Partially Supported | Major | Medium |
| D-03 | 30 states, ≈ 5-bit resolution | 2 | Partially Supported | Major | Medium |
| D-04 | Cycle-to-cycle variation is minimal | 2 | Partially Supported | Minor | Medium |
| D-05 | States stable for 10^3 s | 2 | Supported | none | Medium |
| D-06 | Fit parameters | 1 | Supported | none | Medium |
| D-07 | Which of LTP and LTD is more sudden | 1 | Contradicted | Minor | High |
| D-08 | 4–5 bits, 16–32 states | 2 | Partially Supported | Minor | Medium |
| E-01 | Successful classification of MNIST and CIFAR-10 | 2 | Partially Supported | Major | High |
| E-02 | Bit requirements | 2 | Partially Supported | Minor | Medium |
| E-03 | αp ≈ 3.35 | 1 | Supported | none | High |
| E-04 | Simulation method | 1 | Supported | none | Medium |
| F-01 | "Most prior … reports require forming" | 2 | Partially Supported | Major | Medium |
| F-02 | Benefits of avoiding forming | 2 | Partially Supported | Major | Medium |
| F-03 | Number of states in prior work | 1 | Partially Supported | Minor | Medium |
| F-04 | "Volatile before forming because of weak filaments" | 1 | Partially Supported | Minor | Medium |
| F-05 | Forming needs complicated peripheral circuitry | 1 | Partially Supported | Minor | Low |
| F-06 | "One of the few reports" | 2 | Partially Supported | Minor | Low |
| F-07 | Identical-pulse programming simplifies peripherals | 1 | Unsupported | Minor | Medium |
| F-08 | Table 1 accuracy | 1 | Partially Supported | Minor | High |
| F-09 | Energy efficiency of crossbar ANNs | 1 | Supported | none | Medium |
| F-10 | Suitability of solution-processed oxides | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Li, J. Chu, W. Duan, G. Cai, X. Fan, X. Wang, G. Wang, Y. Pei, Analog and digital bipolar resistive switching in solution-combustion-processed NiOx memristor, ACS Applied Materials & Interfaces 10, 24598 (2018) (doi:10.1021/acsami.8b05749) | abstract | confirmed |
| C-002 | J. Chu, Y. Li, X. Fan, H. Shao, W. Duan, Y. Pei, Multistate data storage in solution-processed NiO-based resistive switching memory, Semiconductor Science and Technology 33, 115007 (2018) (doi:10.1088/1361-6641/aae06c) | abstract | confirmed |
| C-003 | V. Kannan, V. Senthilkumar, J. K. Rhee, Multi-level conduction in NiO resistive memory device prepared by solution route, Journal of Physics D: Applied Physics 46, 095301 (2013) (doi:10.1088/0022-3727/46/9/095301) | abstract | confirmed |
| C-004 | Y. R. Park, H. Cho, G. Wang, Multiple switching modes of NiOx memristors for memory-driven multifunctional device applications, ACS Applied Electronic Materials 4, 3739 (2022) (doi:10.1021/acsaelm.2c00780) | abstract | confirmed |
| C-005 | K. Hadiyal, R. Ganesan, A. Rastogi, R. Thamankar, Bio-inspired artificial synapse for neuromorphic computing based on NiO nanoparticle thin film, Scientific Reports 13, 7481 (2023) (doi:10.1038/s41598-023-33752-5) | full_text | confirmed |
| C-006 | S. Ricci, P. Mannocci, M. Farronato, S. Hashemkhani, D. Ielmini, Forming-free resistive switching memory crosspoint arrays for in-memory machine learning, Advanced Intelligent Systems 4, 2200053 (2022) (doi:10.1002/aisy.202200053) | abstract | confirmed |
| C-007 | K. Haunsbhavi, K. D. A. Kumar, M. Ubaidullah, S. F. Shaikh, R. Venkatesh, D. Alagarasan, P. Murahari, B. Angadi, The effect of rare-earth element (Gd, Nd, La) doping of NiO films on UV photodetector, Physica Scripta 97, 055815 (2022) (doi:10.1088/1402-4896/ac64d4) | abstract | confirmed |
| C-008 | R. Waser, R. Dittmann, G. Staikov, K. Szot, Redox-based resistive switching memories - nanoionic mechanisms, prospects, and challenges, Advanced Materials 21, 2632 (2009) (doi:10.1002/adma.200900375) | abstract | confirmed |
| C-009 | R. Dittmann, S. Menzel, R. Waser, Nanoionic memristive phenomena in metal oxides: the valence change mechanism, Advances in Physics 70, 155 (2021) (doi:10.1080/00018732.2022.2084006) | abstract | confirmed |
| C-010 | P. Y. Chen, X. Peng, S. Yu, NeuroSim: A circuit-level macro model for benchmarking neuro-inspired architectures in online learning, IEEE Transactions on CAD of Integrated Circuits and Systems 37, 3067 (2018) (doi:10.1109/tcad.2018.2789723) | abstract | confirmed |
| C-011 | A. P. Grosvenor, M. C. Biesinger, R. St. C. Smart, N. S. McIntyre, New interpretations of XPS spectra of nickel metal and oxides, Surface Science 600, 1771 (2006) (doi:10.1016/j.susc.2006.01.041) | metadata | unverified |
| C-012 | D. Ielmini, Resistive switching memories based on metal oxides: mechanisms, reliability and scaling, Semiconductor Science and Technology 31, 063002 (2016) (doi:10.1088/0268-1242/31/6/063002) | abstract | confirmed |
| C-013 | C.-T. Chou, B. Hudec, C.-W. Hsu, W.-L. Lai, C.-C. Chang, T.-H. Hou, Crossbar array of selector-less TaOx/TiO2 bilayer RRAM, Microelectronics Reliability 55, 2220 (2015) (doi:10.1016/j.microrel.2015.04.002) | metadata | unverified |
| C-014 | J. Reuben, D. Fey, C. Wenger, A modeling methodology for resistive RAM based on Stanford-PKU model with extended multilevel capability, IEEE Transactions on Nanotechnology 18, 647 (2019) (doi:10.1109/tnano.2019.2922838) | abstract | confirmed |
| C-015 | X. Guan, S. Yu, H.-S. P. Wong, A SPICE compact model of metal oxide resistive switching memory with variations, IEEE Electron Device Letters 33, 1405 (2012) (doi:10.1109/led.2012.2210856) | abstract | confirmed |
| C-016 | Z. Jiang, S. Yu, Y. Wu, J. H. Engel, X. Guan, H.-S. P. Wong, Verilog-A compact model for oxide-based resistive random access memory (RRAM), SISPAD, 41 (2014) (doi:10.1109/sispad.2014.6931558) | abstract | confirmed |
| C-017 | S. Yu, H.-S. P. Wong, A phenomenological model of oxygen ion transport for metal oxide resistive switching memory, IEEE International Memory Workshop (2010) (doi:10.1109/imw.2010.5488321) | abstract | confirmed |
| C-018 | Y. Luo, X. Peng, S. Yu, MLP+NeuroSimV3.0: Improving on-chip learning performance with device to algorithm optimizations, International Conference on Neuromorphic Systems (2019) (doi:10.1145/3354265.3354266) | abstract | confirmed |
| C-019 | M. A. Lampert, Simplified theory of space-charge-limited currents in an insulator with traps, Physical Review 103, 1648 (1956) (doi:10.1103/PhysRev.103.1648) | abstract | confirmed |

## Appendix C: Limits of this review

- Of 63 main-text references, 59 have a DOI found by title search and were record-checked; none was read in full except [14]. Sixteen were read at abstract level (including [53] in Phase 7) and two at metadata level; the remaining references (including [9], [10], [19], [21], [40], [41], [43]–[47], [33]–[37] and the ANN references) were not opened. Verdicts F-01, F-04, F-05 and F-08 lean on abstracts and one full text; no Contradicted verdict or Major severity rests on an unopened source: B-05, B-09 and D-07 rest on the paper's own figures, A-05, D-01, D-02, D-03, E-01 and F-02 on the paper's own text and figures, and F-01 on the paper's tables with C-003/C-005 as corroboration.
- Values read off plots (Fig. 1b, 1c, 2b, 3c, 4a, 4d) are reading estimates (±0.3° in 2θ; ±5–15 % on log axes) from enlarged crops; the underlying data were not available.
- JCPDS 78-0643, the NeuroSim mapping table and the paper's XPS fit parameters were not available; the Ap→αp mapping could not be reproduced.
- The "recollection" statements (typical NiO ε∞, O 1s assignments) are marked as unverified (the Child's-law slope of 2 was confirmed from C-019 in Phase 7) and carry no verdict.
- The C 1s scan said to be in Section S3 is not in the supplied material; no claim depends on it.
- No code or data were supplied, so the simulations and fits could not be rerun.
- Phase 7 was run by a fresh sub-agent started with default settings; the sub-agent reported its model as claude-sonnet-5-5 but its reasoning effort could not be read from any tool, so run.json lists only the main run's model entry for all phases.
