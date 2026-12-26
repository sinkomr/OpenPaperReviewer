# Review of "A self-compliant selector-free memory with functional bismuth ferrite"

| | |
|---|---|
| Paper | arXiv:2609.15732v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Supplementary material was not available.

## 1. Summary

The paper reports 10x10 crossbars of sputtered BiFeO3 (about 26-28 nm) with Ti/Pt electrodes that switch in two states without an applied current compliance, and claims self-compliance from a TiOx interface, selector-free operation, 16-level (4-bit) storage by pulse programming, low noise and in-device computing. The data show bipolar switching across most of 100 crosspoints, about 1e5 s retention on one device, and 16 levels that stay apart for 160 s, apparently on one device (Fig. 4a). They do not show the TiOx layer or that it limits current, do not test array read without selectors, and do not show separable levels across devices or cycles (Fig. 3c, d). No pulse-programmed multilevel set is shown: that headline claim does not stand. The computing demonstration ends in a current set by the last pulse (Fig. 5a).

**In plain language.** The device works as a simple on/off memory cell. One device can be put into 16 different current levels for a few minutes, but across devices and repeats the levels blur into each other, and the paper does not show that short electrical pulses can set them. The reason given for why the device protects itself from too much current was not tested.

## 2. What the paper establishes

- Lithographically complete 10x10 arrays were made (A-05 in narrowed form), with a Bi 4f spectrum consistent with Bi3+ (A-03).
- Crosspoints switch bipolarly, at about +1.4 and -2.1 V on average (C-05), with no applied compliance reported (B-02).
- About 97 of 100 crosspoints show some ON/OFF contrast, about 90 a factor of 2 or more (C-01, the second figure from a reading of Fig. 2e, f).
- One device keeps two states for about 1e5 s (C-08) and shows two resistance states at sampled points up to 1e5 pulses (C-07); quoted retention averages match the traces (C-09).
- Low-frequency spectra are broadly 1/f-like (E-01).
- One set of 16 levels stays separated for 160 s (D-01, narrowed form; Fig. 4a).
- On 20 devices the reads after each pulse identify each 4-bit input word (F-01, narrowed form).
- All 100 positions are mapped and plotted, with failures marked, which allows the checks above.

## 3. Main problems

### 3.1 Critical

#### I-1: No 4-bit pulse programming is shown (D-02)

The 16 states of Fig. 3 were produced by sub-threshold voltage sweeps, not pulses (p. 11). The pulse experiment shown (Fig. 5a) uses one write and one erase amplitude and gives two levels. Supplementary Figs. 19 and 20 were not available. Resolution: program 16 targets by pulses in random order with verify on several devices and show the distributions [C-001].

### 3.2 Major

#### I-2: Self-compliance is attributed to a TiOx layer that is neither observed nor tested (B-03, A-01)

No image, spectrum or profile of the interface, and no device without Ti, is shown; line, film and electrode-barrier resistance are not excluded. The observation that devices switch without an applied compliance stands. Resolution: STEM-EELS or depth profile, and matched control devices.

#### I-3: Array practicality and scalability are asserted beyond the evidence (B-09, G-01)

Compliance-free switching of single crosspoints is shown, but no read-margin, sneak-path or disturb measurement, no multibit array operation and no scaling study. Resolution: array write/read-back with error rates.

#### I-4: The 16 levels are not separable across devices or cycles, and the computing output is two-level (D-01, F-01)

Fig. 3c (ten devices) and Fig. 3d (18 cycles, one device) show heavily overlapping states, at currents some hundreds of times below the OFF currents of Fig. 2. Fig. 4a does show 16 separated levels for 160 s, at yet another conductance range and with the programming not stated. In Fig. 5a the reads after each pulse identify the input word, but the final current, which the text defines as the output, depends only on the last bit. Resolution: distributions of verified levels on several devices, with retention.

#### I-5: Selector-free operation is not tested at array level (B-08)

Crosspoints switch without series selectors, but ON-state nonlinearity read from Fig. 2a is only about 3 between 0.35 and 0.7 V, and unselected-line bias is not stated.

#### I-6: Yield and variability are stated more favourably than the data support (C-01, C-02)

The yield criterion is ON/OFF > 1. SET voltage CV is 34% and currents span more than a decade; only minima are quoted for cycle-to-cycle spread.

#### I-7: Endurance and retention rest on single devices (C-07, C-08)

Endurance shows about 30 points on one device with ON/OFF 1.4 to 2; one point per cycle and several devices are recommended [C-004]. Array-wide retention data are in the missing supplement.

#### I-8: The literature comparison is not correct (C-11, C-12, A-07)

A cited passive array reports 1e5 cycles and 1e5 s [C-001]; a cited hBN work reports millions of cycles [C-002]; a TaOx device above 1e12 cycles is reported [C-003]. The radar plots give no values or protocol. "At par" with leading platforms is contradicted by the level overlap, and no ferroic function is used.

#### I-9: The phase and forming-free basis cannot be checked (A-06, B-01)

Both rest on supplementary items that were not available.

#### I-10: Noise is called minimal and stable without amplitude statistics (E-02, E-03)

Several traces show telegraph-like switching; records are 160 s, only two time-lag plots are shown, and the level range differs from the other figures.

#### I-11: Pulse energies cannot be checked against the pulse experiment (F-03)

For the 1 ms pulses of Fig. 5 at the plotted currents, read energy would be about 40 to 300 nJ, not 12.6 nJ (calculation: 0.7 to 1 V x 55-290 uA x 1 ms). The quoted values probably come from shorter pulses in the unavailable Supplementary Fig. 20. Resolution: waveforms and integration window.

#### I-12: Digit display and "in-memory computing" show storage, not computation (F-04, F-05)

The digits are chosen inputs replotted from read currents; each pulse overwrites the state.

#### I-13: Reproducibility of levels over cycles is overstated (D-04)

Fig. 3d whiskers reach about 0.1 uS, above the step between levels.

## 4. Minor and cosmetic points

- F-02 (Contradicted): The "1" state is written with -3 V, opposite to the SET polarity of Figs. 2a, h; the sign convention needs correcting.
- A-02 (Partially Supported): Methods give about 26 nm against 28 nm here; no thickness measurement is shown.
- A-04 (Unsupported): Components sit about 1.5 to 2 eV above usual Fe2+/Fe3+ energies; no charge reference or constraints are given.
- A-05 (Partially Supported): Top-view SEM shows continuous lines; it cannot show conformality or roughness.
- B-02 (Partially Supported): Fig. 2a shows switching to about 4e-4 A; the analyzer range and limit are not stated.
- B-04 (Contradicted): Three devices are reported failed and several show inverted or very different currents.
- B-05 (Unsupported): No comparison of current or energy with a non-self-compliant device.
- B-06 (Cannot Evaluate): Evidence is supplementary only.
- C-03 (Cannot Evaluate): Per-device data are not shown; a minimum is the best device, not typical.
- C-04 (Contradicted): The SET histogram has a second shoulder and its curve peaks near 1.1 V, not the stated 1.44 V.
- C-06 (Partially Supported): Currents agree with the bars; the mean ratio 4.56 is not reproduced from them.
- C-10 (Cannot Evaluate): Evidence not supplied.
- D-03 (Contradicted): The plotted curves are strongly nonlinear within 0.7 V.
- D-05 (Cannot Evaluate): No exhaustive literature search was possible; the multilevel data here cover ten devices, not the array.
- E-04 (Unsupported): An exponent does not measure RTN amplitude; a Lorentzian is flat below its corner and 1/f2 only above it.
- E-05 (Contradicted): Methods give 30 ms; 160 s with 4096 points and the 12.5 Hz upper frequency imply about 40 ms.
- E-06 (Cannot Evaluate): The source full text was not accessible; its abstract does not say this.
- Also: Fig. 2c is green but the caption says blue; a stray "10 nm" mark overlies Fig. 1d; "Instensity", "Coloumn"; "1314" for refs. 13, 14; Fig. 5 caption gives a 1 V read, the text 0.7 V.

## 6. References

Ref. 35 supports the switching-voltage comparison but not the retention claim; ref. 37's abstract conflicts with the endurance claim. Refs. 20, 23, 30, 32, 33 and 39 were read only as abstracts, which did not settle the statements they support. Ref. 40 carries a publisher correction (not read; no claim depends on it). Other references were checked at most for their record.

## 7. Methods

Sound: process description, full-array maps, complete display of noise traces. Gaps: no interface control; Fe 2p fit; single-device endurance and retention; no programmed-level protocol; sampling interval stated as 10 ms and 30 ms with about 40 ms implied; conductance ranges that differ between Figs. 2, 3, 4 and 5 without explanation.

## 8. What would settle the open questions

The first addresses the Critical finding; the second and third address the main Major ones.

1. Sixteen pulse-programmed, verified levels on several devices, with distributions and retention.
2. Interface imaging or profiling plus Ti-free or Ti-thickness control devices without compliance.
3. Array-level write/read with worst-case patterns: read margin, disturb, error rate.
4. Every-cycle endurance on several devices; the 50-device retention data.
5. Supplementary material (XRD, Raman, first sweeps, energy protocol).
6. Raw data: per-device currents, voltages, noise time stamps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: Multiferroic BiFeO3 memory | not established |
| B-01: Forming-free | not established |
| B-03: Self-compliance through TiOx | established in part |
| B-08: Selector-free operation | established in part |
| B-09: Deployment bottlenecks addressed | established in part |
| C-01: 97% yield | established in part |
| C-02: Low variability | established in part |
| C-07: Endurance beyond 1e5 cycles | established in part |
| C-08: Retention above 1e5 s | established in part |
| D-01: 16 well-separated states | established in part |
| D-02: 4-bit by pulse programming | not established |
| E-01: Predominantly 1/f noise | established |
| E-02: Minimal RTN | established in part |
| F-01: 16 input words distinguished | established in part |
| G-01: Practical scalable platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TiOx forms naturally | 2 | Unsupported | Major | High |
| A-02 | BFO thickness | 1 | Partially Supported | Minor | High |
| A-03 | Bi 3+ | 1 | Supported | none | Medium |
| A-04 | Mixed Fe valence | 2 | Unsupported | Minor | Medium |
| A-05 | SEM shows conformal smooth films | 1 | Partially Supported | Minor | High |
| A-06 | Multiferroic BiFeO3 memory | 2 | Cannot Evaluate | Major | High |
| A-07 | Multiferroic functionality exploited | 3 | Contradicted | Major | High |
| B-01 | Forming-free | 2 | Cannot Evaluate | Major | High |
| B-02 | No current compliance | 1 | Partially Supported | Minor | Medium |
| B-03 | Self-compliance through TiOx | 2 | Partially Supported | Major | High |
| B-04 | Every memristor switches alike | 1 | Contradicted | Minor | High |
| B-05 | Lower energy from self-compliance | 2 | Unsupported | Minor | Medium |
| B-06 | Filamentary mechanism | 2 | Cannot Evaluate | Minor | High |
| B-08 | Selector-free operation | 2 | Partially Supported | Major | High |
| B-09 | Deployment bottlenecks addressed | 3 | Partially Supported | Major | High |
| C-01 | 97% yield | 2 | Partially Supported | Major | Medium |
| C-02 | Low variability | 2 | Partially Supported | Major | High |
| C-03 | Minimum C2C variability | 1 | Cannot Evaluate | Minor | High |
| C-04 | Normal distributions | 1 | Contradicted | Minor | High |
| C-05 | Mean switching voltages | 1 | Supported | none | High |
| C-06 | Mean currents and DR | 1 | Partially Supported | Minor | Medium |
| C-07 | Endurance beyond 1e5 cycles | 2 | Partially Supported | Major | High |
| C-08 | Retention above 1e5 s | 2 | Partially Supported | Major | Medium |
| C-09 | Endurance and retention averages | 1 | Supported | none | Medium |
| C-10 | 150 consecutive sweeps | 1 | Cannot Evaluate | Minor | High |
| C-11 | Beats the literature | 3 | Contradicted | Major | High |
| C-12 | Superior on all metrics | 3 | Unsupported | Major | Medium |
| D-01 | 16 well-separated states | 2 | Partially Supported | Major | High |
| D-02 | 4-bit by pulse programming | 3 | Unsupported | Critical | High |
| D-03 | Linear sub-threshold I-V | 1 | Contradicted | Minor | High |
| D-04 | Reproducibility of states | 2 | Contradicted | Major | High |
| D-05 | First array-scale analysis | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Predominantly 1/f noise | 1 | Supported | none | Medium |
| E-02 | Minimal RTN | 2 | Partially Supported | Major | Medium |
| E-03 | Stability across the window | 2 | Partially Supported | Major | Medium |
| E-04 | Exponent 1.5 excludes strong RTN | 2 | Unsupported | Minor | High |
| E-05 | Sampling interval | 1 | Contradicted | Minor | High |
| E-06 | RTN as primary noise source | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | 16 input words distinguished | 2 | Partially Supported | Major | High |
| F-02 | Write and erase polarity | 1 | Contradicted | Minor | High |
| F-03 | Latency and energy | 2 | Cannot Evaluate | Major | Medium |
| F-04 | Digit visualization | 2 | Partially Supported | Major | High |
| F-05 | Computation in the device | 2 | Unsupported | Major | High |
| G-01 | Practical scalable platform | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Choi et al., Wafer-scale fabrication of memristive passive crossbar circuits for brain-scale neuromorphic computing, Nature Communications 16, 8757 (2025) | full_text | confirmed |
| C-002 | J. Xie et al., On-chip direct synthesis of boron nitride memristors, Nature Nanotechnology 20, 1596 (2025) | abstract | confirmed |
| C-003 | M.-J. Lee et al., A fast, high-endurance and scalable non-volatile memory device made from asymmetric Ta2O5-x/TaO2-x bilayer structures, Nature Materials 10, 625 (2011) | abstract | confirmed |
| C-004 | M. Lanza et al., Standards for the Characterization of Endurance in Resistive Switching Devices, ACS Nano (2021) | abstract | confirmed |
| C-005 | M. Alaoui Mansouri et al., Unraveling Surface Chemistry of irreversible reduction of iron oxides through the Time-Resolved APXPS and Chemometrics, arXiv:2601.17052 (2026) | full_text | confirmed |
| C-006 | M. Rao et al., Thousands of conductance levels in memristors integrated on CMOS, Nature 615, 823 (2023) | abstract | corrected |
| C-007 | K.-H. Kim et al., A Functional Hybrid Memristor Crossbar-Array/CMOS System for Data Storage and Neuromorphic Applications, Nano Letters 12, 389 (2012) | abstract | confirmed |
| C-008 | K. Yin et al., Resistance switching in polycrystalline BiFeO3 thin films, Applied Physics Letters 97, 042101 (2010) | abstract | confirmed |
| C-009 | A. K. Jena et al., Effects of magnetic field on resistive switching in multiferroic based Ag/BiFeO3/FTO RRAM device, Applied Physics Letters 116, 092901 (2020) | abstract | confirmed |
| C-010 | S. Roy et al., Analog-Digital Hybridity of Resistive Switching in Ion-Irradiated BiFeO3 Memristor, Advanced Materials Technologies 10, 2400557 (2025) | abstract | confirmed |
| C-011 | S. Roy et al., Quantum Resistance in Multilayer Graphene-BiFeO3 Memristor for Brain-Inspired Computing, arXiv:2602.21986 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. 1-20 and Notes 1, 2 were not available.
- Raw data were not available; values were read from 192 ppi embedded figures (bar readings about +/-10%).
- Most references were read only as abstracts or checked only as records; "all" refers to the sources this review cites, not to the paper's reference list.
- Benchmark sources for the core checklist cards were not reopened.
- Item P-11 rests on reviewer judgement.
