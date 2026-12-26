# Review of "Wavelength-selective bidirectional plasticity in self-powered Se/ZnMgO visual synapses"

| | |
|---|---|
| Paper | arXiv:2610.21618, v1 (submitted 15 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page opened in this run: one version, no withdrawal, no comment, no journal reference) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Status: Phase 7 (verification) was done by a separate agent; its log is `07_verification.md`. Citation verification is partial: five sources remain unverified (Appendix B).

## 1. Summary

The paper reports Se/ZnMgO thin-film photodiodes in which the short-circuit photocurrent of light pulses acts as the synaptic weight. At equal nominal photon flux, 365 nm pulses raise it by 38 % and 455 nm pulses lower it by 22 % (30 % at 4.7 times the flux), which the paper attributes to "photon energy alone"; it adds a spectral light-soaking sweep, a crossover attributed to the interface defect population, a reverse-bias and sub-gap-light reset read as electrons trapped in interface defects, relearning, bending on PET, and a simulated MNIST network that reaches 89 % (85 % with noise). The central observation is real in the data shown: one device, two wavelengths, opposite changes far larger than the pulse-to-pulse scatter, with the raw samples and the exclusion rule disclosed; the optical calculations, the numbers I could recompute, the voltage dependence of the electrical reset and the 1450 nm erasure also stand. What does not stand as written is every explanatory step: that photon energy alone sets the sign (the same 455 nm light potentiates in the second batch, the order of the trains is not given, the depression depends on dose and one pair of trains converges to a common level), that the batch-to-batch shift is a defect population effect, that the stored state is electrons in interface defects, that the network numbers follow from "measured" updates, and, as a smaller point, that the four features of Table 2 were all shown in one device type under one read mode. The single most important reason is that the central claim rests on one device and one pair of trains of unstated order, and the abstract states hypotheses about the cause as conclusions that no measurement of the cause supports. No finding is Critical: a narrower form of each headline claim stands.

**In plain language.** The authors made a thin-film solar-cell-like device whose electrical response to short flashes of light changes with its past illumination, and they use that as an artificial synapse. In one device, ultraviolet flashes made the response grow and blue flashes made it shrink, which is a genuine and interesting effect. But the paper tests only two colours on one device in one order, finds that blue light does the opposite in a second batch of devices, and explains the effect by electrons trapped at an interface without measuring that interface. The handwritten-digit result is a computer simulation that assumes the device behaves in sequences the authors did not measure.

## 2. What the paper establishes

- **The central observation (B-01, B-02, B-04, B-05, B-06, B-12).** In a batch A device at 0 V, 5 ms trains of 365 nm and 455 nm light at the same nominal flux moved the pulse-averaged photocurrent by about +38 % and -22 % (Fig. 1b; the values reproduce from the plot), more strongly at higher flux for the depression, with the potentiation saturating within about ten pulses at longer pulses and the depression depending on frequency and pulse length (Fig. 2). The photocurrent at zero bias both writes and reports the state.
- **Spectral dark-current sweep (C-01, C-03, C-05).** In one batch B device the dark current rose by about 60 % and 208 % after cumulative exposures at 455 and 365 nm, and 1450 nm light removed the potentiated state faster than a dark rest (about twice the rate in absolute points per minute, two to six times in first-order terms, ending 6 % below the initial value); retention is minutes to tens of minutes.
- **Electrical reset (E-04, E-07).** A reverse bias erases the potentiated state with a voltage dependence in two readout modes, and can push the photocurrent below its starting level (Fig. 5).
- **Optics (D-01 to D-04).** Both wavelengths are absorbed within the first tens of nanometres of Se (59 to 60 % within 50 nm, recomputed), and 365 nm light generates about twice as many carriers within 5 nm of the interface. The calculations are consistent with the measured equal photocurrents, and pure ZnO is rightly excluded as a window.
- **Device model (E-09, E-12).** A drift-diffusion model calibrated to the EQE reproduces the two photocurrent ratios with interface-charge shifts of 2 to 13e10 q cm-2 of opposite signs (a one-parameter fit per ratio), and surface photodesorption is reasonably argued against by the buried geometry.
- **Relearning numbers and bending numbers (F-01, F-03, F-04).** The reported speed-ups (3.5 to 8) and the bending percentages reproduce from Fig. 6; the paper states honestly that the stored change after bending cannot be separated from degradation.
- **Network details (G-01, G-04).** The fits are as described and most of the simulated accuracy loss remains with noise-free continuous states, so it comes from the shape of the updates; the failure of the 10 ms case is reported.
- **Novelty statements (H-01).** The two closest works are described correctly per their abstracts.
- **Methods done well.** The raw samples of the two headline trains are shown (Fig. S3), the exclusion rules are stated and marked in the figures, the model parameters and the network are specified in detail (Table S1, S6), the network results come with seeds and a floating-point baseline, the update-size dependence is studied on a validation set, a failing configuration is reported, and a limitations section states the main gaps (retention, batch dependence, no device statistics, no paired-pulse facilitation).

## 3. Main problems

### 3.1 Critical

None. For each headline claim a narrower form stands (see section 9).

### 3.2 Major

#### I-1: The sign of the change is not shown to be set by photon energy alone (B-03, C-04, D-05)

The abstract says the direction is "set by the photon energy alone". The evidence is: (a) batch A, one device, two wavelengths, one pair of trains "recorded three minutes apart" with the order and the prior rest not stated (Fig. 1b); (b) batch B, one device, dark current (not the zero-bias weight) after cumulative 5 min exposures in order of increasing photon energy at seven wavelengths with the dose of each LED not stated (Fig. 3a); (c) the zero-bias photocurrent of batch B at 455 nm only (Fig. 5a,b), which potentiates, whereas 455 nm depresses in batch A. Further points from the paper's own figures: the depression depends on dose (30 % at 4.7 times the flux; frequency and pulse length in Fig. 2b,d); in Fig. S2 the 365 nm train starts near 650 nA and the 455 nm train near 1650 to 1750 nA (against 600 to 640 nA for 455 nm trains of 25 to 45 ms pulses in Fig. 2b,d; the first two S2 pulses are excluded points, pulse 3 is at about 1520 nA) and the two trains end at about 1150 to 1190 nA, which is what two trains approaching a common level from below and from above look like; the 0.5 V sweep of Fig. 3a already shows +32 to +44 % at 530 and 505 nm, below the claimed onset; and the Conclusions say that photon energy and the interface carrier density decide the sign "together". The absorption calculation (D-05) excludes one alternative (a different absorption profile) but not dose, history or response kinetics (Fig. S3 shows the samples of one pulse spanning a factor 1.6, A-02). What is established: opposite-sign changes at 365 and 455 nm in one device. What would resolve it: alternating up-down sequences from a defined reset state, in both orders, at two or more doses per wavelength, on several devices, and a zero-bias spectral sweep at equal dose in random order (see section 8).

#### I-2: The batch-to-batch shift of the crossover is attributed to the defect population without a measurement (C-06)

The abstract states that the crossover is "set by the defect population of the interface"; the text concludes that the shift between batches "a direct consequence of its defect origin" and that the crossover can be controlled "by controlling the interface during fabrication" (p. 6). The two batches are compared through different quantities (zero-bias photocurrent at two wavelengths in batch A; dark current at seven wavelengths and a zero-bias photocurrent at 455 nm in batch B); the crossover of batch A is bracketed by two wavelengths (2.73 to 3.40 eV); "low-energy photons depress or erase" is shown in batch A only through the 455 nm result that potentiates in batch B; the layer composition (Mg fraction "not known precisely"), the fabrication differences between batches and the batch dates (B before A as printed) are not given; no defect measurement exists. The paper itself says that the defect identification "is still just a hypothesis". What is established: the batches differ in the sign of the 455 nm response. What would resolve it: devices with a deliberate interface variation, the crossover mapped at fine wavelength spacing on each, and a direct interface-charge measurement.

#### I-3: "Interface defects filled with electrons" is a consistent hypothesis, not an identification (E-02, E-10, E-13)

The abstract says the reverse-bias and sub-gap-light erasure "indicates that potentiation corresponds to interface defects filled with electrons, in agreement with drift-diffusion simulations". The erasure by field and light is shown (Figs 3b, 5), with a clear voltage dependence. The sign and location of the charge are not measured: no capacitance-voltage, admittance or deep-level data. The claim that the direction can be deduced "independently of the defect identification" (E-02) relies on the SCAPS mapping, which fits one free charge parameter to each of two photocurrent ratios, without a sensitivity analysis to other parameters (interface recombination, band offset, Se lifetime), and cannot describe the dark conductance used in most electrical experiments (E-10). The 455 nm process would have to be capture in batch B and photoionisation in batch A. Alternatives not excluded by any measurement: field-driven migration of mobile ions or vacancies (the standard bias-reset mechanism of oxide memories), photoinduced doping change in ZnMgO (the effect that the paper's own source [29] predicts for the oxygen vacancy: a persistent increase of free electrons by photoionisation with optical thresholds of 2.4 to 2.83 eV, which does not by itself explain erasure by 0.85 eV photons), trap states in Se or at the MoO3/Au contact, heating by the 1450 nm LED. The bias-interruption undershoot (Fig. 5c-e) has no dark control (E-06). What is established: the stored change is field- and light-erasable, consistent with a charged-trap population. What would resolve it: C-V and admittance spectra in the three states, a window or Se-thickness control, a thermal control for the 1450 nm light, and the dark control for the bias interruption.

#### I-4: The network numbers rest on single-branch curves applied to up-down sequences (G-05)

The simulated accuracies (88.7 %, 85 %, against 97.5 %) are consistent between text, Fig. 7h and Table S2 and the network is well documented. The premise is that each device in a differential pair can be driven up and down along two fitted curves, each measured as one train from the rested state and normalised to its own window because the two readings are on different wavelengths (S6). No train in which one device is potentiated and then depressed (or the reverse) is shown for batch A; the 455 nm train of Fig. S2 starts about 2.4 to 2.8 times above the rested 455 nm level (pulse 3 and the excluded pulses 1 and 2); the device is read by a writing pulse, whereas the simulation reads without disturbing; each cell would need wavelength-selective addressing. The paper discloses the normalisation and calls the 10 ms case an indication. The array image of Fig. 7d-g inherits this (G-02, Minor) and the accuracy claim (G-03, Minor) is blocked by it. What is established: a simulation under stated assumptions. What would resolve it: an alternating up-down sequence on one device and the update curves extracted from it.

## 4. Minor and cosmetic points

- H-02: Table 2's four "Yes" combine batches and read modes: SP, AOB and WSR rest on batch A at zero bias with two wavelengths (and are limited by B-03); the electrical reset, relearning and bending use a 0.5 to 0.7 V read bias in batch B; mechanical modulation "Yes" rests on one device and the stored, synaptic change falls from 12.3 % to 7 to 8 % without recovery (F-04), a distinction the table's own footnote d makes for [19]; for [21] the abstract does not show all-optical bidirectional plasticity. The core claim (zero-bias reading with wavelength-selective bidirectional plasticity in a solid-state junction) stands in batch A; the table cells need correcting (lowered from Major to Minor in Phase 7: the paper states in Sec. 2 that both batches have the same stack and in Sec. 3.3 that the stored change cannot be distinguished from degradation).
- A-02: the samples within one 5 ms pulse span a factor of up to 1.6 (Fig. S3); about half of the 455 nm depression comes from a lower sample cluster (highest samples fall about 12 %, the mean 22 %). The sign is robust, the size depends on the sampling.
- A-04: no flux calibration or uncertainty; equal flux 3.2e14 exceeds the stated 365 nm maximum 3.1e14 by 3 %; power densities up to 5.61 mW cm-2 in Fig. 6a exceed the stated maximum of 0.66 mW cm-2.
- A-05: the number of devices is not given; the paper states that statistics remain to be done.
- B-07: the rate of the potentiation is not tunable by dose in the tested range; only the depression is.
- B-08: "up to 19 distinguishable levels per branch" is a maximum over conditions: the 19-level depression train (10 ms, higher flux, Fig. S2) has a 9-level potentiation partner; at equal flux the values are 15 and 6; the level criterion (2 sigma spacing) is lenient.
- B-09: "no electrical energy spent" holds for the device bias only; the optical energy is 56 to 530 nJ per pulse and the source and readout energies are not counted.
- C-02: the onset of potentiation depends on the read voltage (0.5 V series: +32 % at 530 nm).
- E-01: [29] supports vacancy persistent photoconductivity as a prediction in bulk n-ZnO; the level and "previously observed" rest on [31,32] (not opened).
- E-03: the text says the second bias period brings the photocurrent "38 %" below its initial value; Fig. 5b gives about 21 % (0.79).
- E-05: the 10 s reverse-bias result is asserted without data. E-06: the explanation of the 0 V undershoot has no dark control.
- E-11: what limits the EQE (junction or the Se bulk lifetime of 10 ps, a diffusion length of about 3.4 nm) is not separated.
- F-02: the relearning speed-up equals the retention of 40 to 50 % of the first-train change; the second-train rate is lower than the first at low power; read bias 0.5 V. F-05: the piezopotential contribution is an expectation. F-06: the frequency dependence is clear in two of four bending states.
- G-02, G-03: simulation results blocked by I-4; the abstract does not say that the 89 % is a simulation.
- H-03: the extension to other photovoltaic systems is an untested extrapolation. H-05: the persistence of light soaking over days is uncited.
- H-04 (cosmetic): "earth-abundant materials" is undefined, and the stack includes ITO and Au.
- Presentation: batch dates printed in reverse order (B "January 2024", A "December 2024"); Table 1 is captioned batch A but includes batch B rows; Figs S3 and S4 are not cited from the main text; the SI reference list reuses [1]-[3].

## 5. Concerns raised at intake

None: this was a standard review.

## 6. References

- [29] Lany and Zunger (PRB 2005), read in full as an arXiv preprint: supports vacancy-related persistent photoconductivity in n-ZnO as a prediction (Supports in part for the paper's use; see ref_29). Its optical thresholds for the oxygen vacancy (2.4 to 2.83 eV) and its sign of conductivity change are relevant to I-3.
- [10] Lany and Zunger (JAP 2006): record matches; article not opened (Could not access). A related preprint by the same authors treats metastability in CIGS as a bulk property (C-002); it is not evidence about [10].
- [22] Fujimura et al. (2022): record matches; not opened (Could not access); the fabrication, piezopotential and ITO-cracking statements are therefore unverified.
- [20] Zeng et al. (2026) and [21] Wang et al. (2026), read at abstract level: they support the paper's description; the abstract of [21] does not settle Table 2's "AOB: Yes".
- [31] Janotti and Van de Walle (2007): record matches; not opened (Could not access).
- [S1] Todorov et al. (2017), full text: Se band gap and mobility of Table S1 are in it; the Se carrier density in it (2.8e12 cm-3) differs from the 1e16 cm-3 acceptor density taken from [2] in the model (not opened).
- Records: 43 of 44 DOIs match the text of the reference list; [24] (a DataCite DOI) is not in Crossref and its repository page was not reachable. No notice of correction or retraction was reported for any record. [26] (the authors' code, GitHub, "n.d.") was not opened.

## 7. Methods

- Pulsed zero-bias photocurrent (Topic 1): clearly described rule with the raw samples shown (a strength), but the per-pulse mean is not shown to be a steady-state value, the photocurrent is strongly sub-proportional to flux (EQE about 15 % at 3.2e14 against about 3 % at 1.5e15), and the flux has no calibration or uncertainty.
- Order, history and controls (Topic 2): trains minutes apart, cumulative spectral exposures, powers swept in sequence; no alternating sequence anywhere; partly mitigated by the recovery of the starting level between runs in Fig. 2.
- Samples and replication (Topic 3): no device counts or spread; two batches that disagree at 455 nm.
- Spectral soaking (Topic 4) and electrical reset (Topic 5): strong, large effects with a clear voltage dependence; missing doses, randomisation, controls for bias interruption and repeats.
- Modelling (Topic 6): optical results internally consistent; SCAPS sensitive to the interface by construction and fitted with one free parameter per ratio.
- Network simulation (Topic 7): fully described and benchmarked, premise untested (I-4).
- Flexible devices (Topic 8): one device, one measurement per state, stated.
- Statistics, uncertainties, consistency (Topic 9): recomputations agree except the 38 % against 21 %; no uncertainties on most headline quantities.
- Availability (Topic 10): data and scripts only upon publication; processing and network described in detail.

## 8. What would settle the open questions

Most decisive first. No finding is Critical; the smallest set that would turn the Major findings I-1 and I-2 into established results is marked (*).

1. (*) On several devices per batch, from a defined reset state, alternating 365 nm and 455 nm trains in both orders (up, down, up) at two or more doses per wavelength, recording the zero-bias photocurrent; this tests the sign (I-1), the history, the device-to-device spread and the premise of I-4.
2. (*) A zero-bias spectral sweep at equal photon dose in random order with a reset between exposures, on both batches (I-1, I-2).
3. (*) A flux series (linearity) and a steady-state/response-time measurement with long pulses or fixed-phase sampling (A-02, B-02).
4. Capacitance-voltage and admittance spectra of the junction in the rested, potentiated and reverse-biased states, with a window (TiO2) or Se-thickness control (I-3).
5. Dark controls: bias interruption without a light train; a thermal control for the 1450 nm light; the 10 s reverse-bias data (E-05, E-06, C-03).
6. A deliberate interface variation across devices with the crossover mapped on each (I-2).
7. An alternating sequence on one device, the extracted update curves, and a re-run of the network with them (I-4).
8. Zero-bias reset, relearning and bending experiments on several devices with electrode resistance measured (H-02).
9. Deposit of the raw multimeter blocks and the scripts; flux calibration with uncertainty; corrections of the items in section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: "the photocurrent increases by 38 % under 365 nm ... decreases by 22 % under 455 nm" | established (one device, one run each; sizes depend on the sampling) |
| B-03: "a direction of change set by the photon energy alone" | established in part (opposite signs at two wavelengths in one device; "alone" not shown) |
| B-12: "the photocurrent at zero bias writes and reads the synaptic weight" | established |
| C-04: "short wavelengths potentiate while low-energy light erases" | established in part (dark current, one device, cumulative exposures) |
| C-06: crossover set by the interface defect population | established in part (the batches differ; the cause is not tested) |
| D-03: both wavelengths absorbed within the first tens of nm of Se | established |
| E-07: erased by a reverse bias in a voltage-dependent way | established |
| E-13: potentiation corresponds to interface defects filled with electrons | established in part (consistent hypothesis; no measurement of the charge) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device stack and area | 1 | Supported |  | Medium |
| A-02 | Per-pulse photocurrent as the mean of retained samples | 2 | Partially Supported | Minor | Medium |
| A-03 | First two pulses excluded, reference is pulses 3 to 5 | 1 | Supported |  | Medium |
| A-04 | Photon fluxes | 1 | Partially Supported | Minor | Medium |
| A-05 | Reproduction over devices | 2 | Partially Supported | Minor | Medium |
| A-06 | External quantum efficiency about 15 % | 1 | Supported |  | High |
| B-01 | Similar initial photocurrents | 1 | Supported |  | High |
| B-02 | +38 % at 365 nm and -22 % at 455 nm at equal flux | 2 | Supported |  | Medium |
| B-03 | "Direction of change set by the photon energy alone" | 3 | Partially Supported | Major | Medium |
| B-04 | Depression of 30 % at 4.7 times the flux | 1 | Supported |  | High |
| B-05 | 365 nm potentiation saturates within about ten pulses at 10 to 45 ms | 1 | Supported |  | High |
| B-06 | 455 nm depression depends on frequency and pulse length | 1 | Supported |  | Medium |
| B-07 | Fast saturating potentiation versus slow depression; rate tunable by dose | 2 | Partially Supported | Minor | Medium |
| B-08 | Up to 19 distinguishable levels per branch | 2 | Partially Supported | Minor | Medium |
| B-09 | No electrical energy spent | 2 | Partially Supported | Minor | High |
| B-10 | Optical energy per pulse | 1 | Supported |  | High |
| B-11 | Energy expected to scale with area | 2 | Supported |  | Medium |
| B-12 | Photocurrent at zero bias writes and reads the weight | 1 | Supported |  | High |
| C-01 | Dark current +60 % after 455 nm and +208 % after 365 nm | 1 | Supported |  | High |
| C-02 | Potentiation sets in between 2.45 and 2.73 eV | 2 | Partially Supported | Minor | Medium |
| C-03 | 1450 nm light erases the potentiated dark current faster than rest | 2 | Supported |  | Medium |
| C-04 | Spectrally resolved light soaking: short wavelengths potentiate, low-energy light erases | 2 | Partially Supported | Major | Medium |
| C-05 | Retention from minutes to tens of minutes | 1 | Supported |  | Medium |
| C-06 | Same behaviour in both batches except the crossover, attributed to defect population | 3 | Partially Supported | Major | Medium |
| D-01 | Pure ZnO would absorb the 365 nm light in the window | 1 | Supported |  | Medium |
| D-02 | Se absorbs 55 to 72 % of 365 nm and about 68 % of 455 nm; ratio of photocurrents 0.98 | 2 | Supported |  | Medium |
| D-03 | Both wavelengths are absorbed within the first tens of nanometres of Se | 1 | Supported |  | Medium |
| D-04 | Carrier generation within 5 nm of the interface about twice as high at 365 nm | 1 | Supported |  | Medium |
| D-05 | Photon energy itself must decide the sign in batch B | 3 | Partially Supported | Major | Medium |
| E-01 | Oxygen vacancy as the candidate defect [29,31,32] | 1 | Partially Supported | Minor | Medium |
| E-02 | Direction of charge transfer deduced from the electrical experiments | 3 | Partially Supported | Major | Medium |
| E-03 | Reverse-bias reset | 2 | Partially Supported | Minor | High |
| E-04 | Relaxation of the stored state in the dark | 1 | Supported |  | Medium |
| E-05 | Short reverse bias (10 s) is not sufficient | 2 | Unsupported | Minor | Medium |
| E-06 | Undershoot at 0 V explained by the built-in field | 2 | Unsupported | Minor | Medium |
| E-07 | Voltage dependence of the electrical reset | 2 | Supported |  | Medium |
| E-08 | Sub-gap erasure consistent with optical or photothermal emptying | 2 | Supported |  | Medium |
| E-09 | Drift-diffusion model reproduces the changes with a shift of interface charge | 2 | Supported |  | Medium |
| E-10 | The two wavelengths drive interface charge in opposite directions | 3 | Partially Supported | Major | Medium |
| E-11 | Low EQE indicates collection limited by the junction | 1 | Partially Supported | Minor | Medium |
| E-12 | Photodesorption of oxygen is unlikely | 1 | Supported |  | Medium |
| E-13 | Abstract mechanism: potentiation is interface defects filled with electrons | 3 | Partially Supported | Major | Medium |
| F-01 | Second train reaches the first-train level 3.5 to 8 times faster | 1 | Supported |  | Medium |
| F-02 | The devices show relearning | 2 | Partially Supported | Minor | Medium |
| F-03 | Bending modulates the response under illumination | 2 | Supported |  | Medium |
| F-04 | Stored change cannot be distinguished from degradation | 1 | Supported |  | Medium |
| F-05 | Piezopotential expected to contribute through the defect population | 2 | Unsupported | Minor | Medium |
| F-06 | Frequency dependence preserved in all bending states | 2 | Partially Supported | Minor | Medium |
| G-01 | Soft-bound fits and nonlinearity | 1 | Supported |  | Medium |
| G-02 | Optical writing and erasing of an image in the simulated array | 2 | Partially Supported | Minor | Medium |
| G-03 | MNIST accuracy of 88.7 % and 85 % against 97.5 % | 2 | Partially Supported | Minor | Medium |
| G-04 | Where the accuracy loss comes from | 2 | Supported |  | Medium |
| G-05 | Each weight a differential pair driven only by the fitted single-branch pulses | 2 | Partially Supported | Major | Medium |
| H-01 | Zero-bias wavelength-dependent bidirectional plasticity is largely unexplored | 2 | Supported |  | Medium |
| H-02 | Combination of zero-bias reading, wavelength-selective bidirectional plasticity, reset and flexibility in one solid-state junction | 2 | Partially Supported | Minor | Medium |
| H-03 | Metastable defect physics can be used as a memory in other photovoltaic systems | 3 | Unsupported | Minor | Medium |
| H-04 | Earth-abundant materials | 1 | Unsupported | Cosmetic | Medium |
| H-05 | Light soaking persisting for days or weeks | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Lany and A. Zunger, Anion vacancies as a source of persistent photoconductivity in II-VI and chalcopyrite semiconductors, arXiv:cond-mat/0503018v1 (preprint of Phys. Rev. B 72, 035215, 2005) | full text (preprint) | confirmed |
| C-002 | S. Lany and A. Zunger, Light-induced metastability in Cu(In,Ga)Se2 caused by VSe-VCu complexes, arXiv:cond-mat/0503411v1 (2005) (related preprint, not ref. [10]) | full text | confirmed (for the statements attached to it only) |
| C-003 | T. K. Todorov et al., Ultrathin high band gap solar cells with improved efficiencies from the world's oldest photovoltaic material, Nat. Commun. 8, 682 (2017) | full text | confirmed |
| C-004 | T. Gokmen and Y. Vlasov, Acceleration of Deep Neural Network Training with Resistive Cross-Point Devices, arXiv:1603.07341 (2016) | full text | confirmed |
| C-005 | J. Zeng et al., Dual-Wavelength Photoelectrochemical Synapse for Spectral Sensing and Synaptic Plasticity, Adv. Opt. Mater. 14, e03359 (2026) | abstract | confirmed |
| C-006 | Z. Wang et al., Self-powered wavelength-selective bipolar dual-mode optoelectronic device based on a SnO2/CsBi3I10-IR820 heterojunction, Appl. Phys. Lett. 128, 253311 (2026) | abstract | confirmed |
| C-007 | S. Lany and A. Zunger, J. Appl. Phys. 100, 113725 (2006) (paper's ref. [10]) | metadata | unverified |
| C-008 | J. Fujimura et al., Nano Energy 99, 107385 (2022) (paper's ref. [22]) | metadata | unverified |
| C-009 | A. Janotti and C. G. Van de Walle, Native point defects in ZnO, Phys. Rev. B 76, 165202 (2007) (paper's ref. [31]) | metadata | unverified |
| C-010 | Y. Kozuka, Optical constants of MgxZn1-xO, doi:10.48505/nims.5313 (paper's ref. [24]) | metadata | unverified |
| C-011 | R. Waser and M. Aono, Nanoionics-based resistive switching memories, Nat. Mater. 6, 833 (2007) (paper's ref. [4]) | metadata | unverified |

## Appendix C: Limits of this review

- Not opened: [10], [22], [31], [32], [24], [4], [26] (code), [27], [2] and the other references of the paper beyond those in Appendix B; their statements are unverified. [29] was read as an arXiv preprint, which may differ from the published version.
- Raw data, raw multimeter blocks and scripts are not available (deposit "upon publication"); no simulation (SCAPS, transfer matrix, network) was re-run; values read from figures carry the reading uncertainties given in the claim blocks.
- Supplementary material: the SI is appended to the PDF and was read in full; no supplementary item cited in the main text is missing.
- Web access was used for the arXiv page, the Crossref records and the sources of Appendix B; some hosts (DataCite, the NIMS repository, publisher sites) were not reachable in this run.
- No literature search for uncited prior work was made beyond the two closest references; the novelty statement is therefore assessed only for the works the paper cites.
- Phase 7 was done by a separate agent with a fresh context. Statements resting on the unverified sources C-007 to C-011 (the (2+/0) level and "previously observed" in E-01, the fabrication and piezopotential statements in F-05, the "common to many thin film heterojunctions" statement in H-03, the optical constants behind D-01) stay marked as unverified; no Contradicted verdict and no Critical severity rests on an unverified source (there are none).
