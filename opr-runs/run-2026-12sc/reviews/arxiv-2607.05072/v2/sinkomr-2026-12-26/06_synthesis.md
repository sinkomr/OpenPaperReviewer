# Review of "Transmon Phase Gates Controlled by Superconducting Soliton DAC"

| | |
|---|---|
| Paper | arXiv:2607.05072v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Josephson-transmission-line "soliton DAC" that turns a drive pulse into a flux pulse for a transmon phase gate. The core demonstration holds: the DAC has a sharp firing threshold, performs a 5.6 ns S gate with an error of order percent, and causes about 0.05% ground-state excitation per gate. Weaker than stated are the noise-filtering and multiplexing claims, the attribution of an ancilla error to non-local DAC firing and to the pulse edges, and the expectation that removing that error will bring the fidelity close to the simulated one. The reported result that DAC-induced relaxation is below the T1 limit comes with no data. The single most important reason for the gaps is that the decisive comparisons (noise off, amplitude series, number of DACs, relaxation data) are not shown.

**In plain language.** The authors built a small superconducting circuit that shapes control pulses right next to quantum bits, and showed it can carry out a basic quantum operation quickly. They also saw that firing many such circuits together seems to disturb a neighbouring qubit. The paper's explanations for that disturbance, and some of its broader promises, have not yet been tested.

## 2. What the paper establishes

- A fabricated DAC with a sharp injection threshold, below which there is no measurable qubit excitation over 800 pulses (A-04, A-05, B-08, Fig. 5a).
- A 5.6 ns S gate on a transmon; design flux and required flux agree within about 5% (A-06, C-01).
- Excitation per gate of about 0.05% at the worst drive amplitude, which this review reproduces from Fig. 5a (C-03), small beside the total gate error (C-06), and consistent with removal of the soliton after each pulse (C-04).
- Fringes and threshold that simulation reproduces qualitatively (C-02), and simulated filtering and waveform behaviour (A-08, B-01 to B-03, E-03, E-04, E-07).
- A simulated reduction of excitation by more than a factor of ten with a more strongly damped load junction (E-01), as a single-DAC model result not tested on hardware.
- A below-threshold control for the ancilla measurement, and a stated list of what the simulations leave out.

## 3. Main problems

### 3.1 Critical

#### I-1: Relaxation result is reported without data (C-05)

The abstract states that DAC-induced relaxation from |1⟩ is below the intrinsic T1 limit. Sec. IV gives one sentence: a sequence from |1⟩ showed no dependence on amplitude. There is no curve, rate, uncertainty or upper limit. The intrinsic decay in one 5.6 ns gate is about 0.07% (T1 = 8 µs), about the size of the excitation reported, so the sensitivity of the null decides what it means. Showing the data and a fitted limit would resolve this; the claim may well be true.

### 3.2 Major

#### I-2: Noise protection and passive coherence shown narrowly (B-04, B-07)

Fig. 3 has 1 V and 4 V noise of 9 MHz bandwidth through the DAC and no noise-off trace, although 6.7 µs is called the noise-free value. The unprotected comparison is a different qubit. The below-threshold trace is drawn only from about 1.1 µs. No T1 comparison is shown, and T2* is shown for one qubit, against a statement about many DACs and qubits. What stands: one DAC-coupled transmon keeps long fringes under 1 V noise.

#### I-3: Multiplexing is threshold rejection, not addressing (B-09)

All 30 DACs share a line and fire together. Fig. 5a shows that below-threshold pulses do nothing; no DAC was selected among others, and no threshold spread across DACs is given. Sec. III ties the term to below-threshold attenuation, and in that narrower sense it is shown.

#### I-4: The non-local error and its share are not isolated (D-01, D-03)

The ancilla idle error is 0.25 ± 0.49% below and 1.6 ± 0.60% above threshold. The rise on crossing threshold is 1.35%; quadrature gives ± 0.77%, probably an overestimate because both values share a reference decay. Crossing threshold also means a larger pulse on the line, so direct crosstalk or heating from the pulse is not separated from DAC firing, and IRB does not identify the error as phase. The quoted values also cannot be reconstructed from the plotted decays (D-02). An amplitude series and a line without DACs would settle it.

#### I-5: Hold-time independence and edge origin (D-04, D-05)

S (1.9 ± 0.4%) and T (1.8 ± 0.7%) cannot show independence: an error proportional to hold time, with T at half the S duration, would predict about 0.95%, 1.2 standard errors from the T value. The T value comes from Ramsey and excitation/relaxation experiments whose data and analysis are not shown (D-07).

#### I-6: Source of the ancilla error and the recovery after removing it (D-08, D-10)

The conclusion says simulation identified mid-DAC phase oscillations as the culprit. No simulation coupling those oscillations to a qubit is shown; Sec. IV calls it a hypothesis and says modelling the electromagnetic path was beyond scope. The expectation that fidelity will approach the single-DAC simulation (4e-6) does not follow: that model omits qubit decoherence and underestimates the measured excitation about tenfold. The paper does state that timing precision or a coupler is also needed.

#### I-7: Error budget (D-06)

"Phase noise dominated" rests on elimination: excitation is small (shown), relaxation is not shown, leakage above |1⟩ is not measured, and Sec. IV itself lists constant tune-up error among the sources.

## 4. Minor and cosmetic points

- A-01: the damping constant as printed lacks the capacitance C.
- A-02, A-03, A-07: design windows, disorder Monte Carlo and delay claims are asserted without output; A-07 is for β = 0.5, not 0.60.
- B-05: the signal-to-noise figure of about 10 is not tested. B-06: 1 V is about 0.4 of threshold, not "≪".
- Fig. 3 caption calls a fall from 6.7 to 1.4 µs "slightly attenuated"; how 4 V peak-to-peak noise exceeds a threshold near 2.35 V is not explained.
- C-03: the maximum excitation is described as "maximal destructive interference"; no uncertainty is given.
- C-07: the role of other DACs in excitation is untested.
- D-02: estimator not stated; D-07: T value estimated from Ramsey and excitation data that are not shown.
- E-02: the leakage floor in Fig. 8 starts near 120 ps, not 175 ps.
- E-01 (supported as a simulation result): the single-DAC model gives about ten times less excitation than measured, as the paper notes, so the benefit on hardware is untested.
- E-05: reference [35] treats phonon emission, not photons driving qubits.
- E-06: 0.1% is an upper-type estimate of the timing error, not a lower bound.
- F-02: the abstract words the tunable coupler as giving a robust fixed-time gate; no coupler was built or simulated, as Sec. IV indicates. "Would allow" would match the evidence.
- F-01: driven by a room-temperature AWG, not CMOS integrated at low temperature. F-03: no calibration of phase against hold time. F-04: scaling is a proposal. F-05: no data for the other design. F-06: output waveform noise not measured.

## 6. References

Magesan et al. [C-002], Helsen et al. [C-003], Abraham et al. [C-005] and Grover et al. [C-007] support their use (the last carries a 2022 correction, not opened). Bunyk et al. [C-006] and Hart et al. [C-008] support in part. McLaughlin and Scott [C-001] was read as an abstract only and supports in part. Savich et al. [C-004] does not support the photon-emission statement. The other references were checked at most for their record.

## 7. Methods

Sound: raw two-dimensional excitation data with a clear null region; a below-threshold control for the ancilla; reference and interleaved decays both shown; simulation omissions stated. Gaps: estimator and bounds for benchmarking; crosstalk not varied; no noise-off Ramsey; no relaxation or leakage data; no tune-up data, shot numbers or data statement.

## 8. What would settle the open questions

Smallest set resolving the Critical finding: the |1⟩-preparation data with a fitted DAC-induced rate and limit (first item).

1. Relaxation data from |1⟩ with sensitivity (C-05).
2. Ancilla IRB against drive amplitude through threshold, and with a line without DACs (D-01, D-03).
3. Ramsey and T1 with noise off and at several levels on the same qubits (B-04, B-07).
4. All benchmarking decays and the fidelity formula (D-02).
5. Several hold times (D-04, D-05); leakage measurement (D-06).
6. A single-DAC chip and a shunted chip (D-08, D-10; also tests E-01 on hardware).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: DAC filters control noise | established in part |
| B-09: native multiplexing | established in part |
| C-01: 5.6 ns S gates | established |
| C-02: qualitative agreement with simulation | established |
| C-03: 0.05% excitation per gate | established |
| C-05: relaxation below the T1 limit | not established |
| D-01: non-local 1.6% phase error | established in part |
| E-01: simulated tenfold lower excitation | established (as a simulation result) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Damping constant formula | 1 | Contradicted | Minor | High |
| A-02 | Operating windows for the DAC | 1 | Unsupported | Minor | Medium |
| A-03 | Trapping by critical-current disorder | 1 | Unsupported | Minor | Medium |
| A-04 | No hysteretic behaviour in test | 1 | Supported | none | Medium |
| A-05 | Fabricated threshold and input mutual | 1 | Supported | none | Medium |
| A-06 | Output flux gives a quarter turn | 2 | Supported | none | Medium |
| A-07 | Bulk shunts add little delay | 1 | Unsupported | Minor | Medium |
| A-08 | Simulated output against drive amplitude | 1 | Supported | none | High |
| B-01 | Simulated attenuation to 300 GHz | 1 | Supported | none | High |
| B-02 | Attenuation at transmon frequencies | 1 | Supported | none | High |
| B-03 | Shunts damp plasma resonances | 1 | Supported | none | High |
| B-04 | DAC filters control noise | 2 | Partially Supported | Major | High |
| B-05 | Signal-to-noise requirement | 2 | Unsupported | Minor | Medium |
| B-06 | Unprotected qubit dephases at small noise | 2 | Partially Supported | Minor | Medium |
| B-07 | No loss of coherence from the shared line | 2 | Partially Supported | Major | High |
| B-08 | Below-threshold pulses are rejected | 1 | Supported | none | High |
| B-09 | Native multiplexing | 2 | Partially Supported | Major | High |
| C-01 | 5.6 ns S gates on transmons | 2 | Supported | none | Medium |
| C-02 | Excitation pattern agrees with simulation | 1 | Supported | none | High |
| C-03 | Excitation of 0.05% per gate | 2 | Supported | none | Medium |
| C-04 | Soliton is removed after each pulse | 2 | Supported | none | Medium |
| C-05 | Relaxation below the T1 limit | 2 | Unsupported | Critical | High |
| C-06 | Excitation is a small part of gate error | 2 | Supported | none | Medium |
| C-07 | Why simulation shows less excitation | 2 | Unsupported | Minor | High |
| D-01 | Non-local error of 1.6% per gate | 2 | Partially Supported | Major | Medium |
| D-02 | Quoted benchmarking infidelities | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Most DAC-pulsing error is non-local | 2 | Partially Supported | Major | Medium |
| D-04 | Gate error independent of hold time | 2 | Unsupported | Major | High |
| D-05 | Error originates at the pulse edges | 2 | Unsupported | Major | High |
| D-06 | Phase noise dominates gate errors | 2 | Partially Supported | Major | Medium |
| D-07 | T gate infidelity | 2 | Unsupported | Minor | Medium |
| D-08 | Simulation identifies the culprit | 2 | Unsupported | Major | High |
| D-10 | Fidelity will approach single-DAC value | 3 | Unsupported | Major | High |
| E-01 | Overdamping lowers excitation tenfold | 2 | Supported | none | Medium |
| E-02 | Leakage floor slew time | 1 | Partially Supported | Minor | High |
| E-03 | Optimum slew time and error | 2 | Supported | none | High |
| E-04 | Below surface-code threshold | 1 | Supported | none | Medium |
| E-05 | Quasiparticle photons drive the qubit | 1 | Unsupported | Minor | High |
| E-06 | Timing resolution bounds phase error | 1 | Partially Supported | Minor | High |
| E-07 | Simulated excitation of the built design | 1 | Supported | none | High |
| F-01 | Controllable by CMOS | 2 | Partially Supported | Minor | High |
| F-02 | Fixed-time gate robust to fabrication variance | 2 | Unsupported | Minor | High |
| F-03 | Flux set by hold time | 2 | Partially Supported | Minor | Medium |
| F-04 | Scalability of the architecture | 3 | Unsupported | Minor | High |
| F-05 | Three-shunt design is better | 1 | Unsupported | Minor | High |
| F-06 | Noisy input becomes clean output | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. W. McLaughlin and A. C. Scott, doi:10.1103/PhysRevA.18.1652 | abstract | confirmed |
| C-002 | E. Magesan et al., doi:10.1103/PhysRevLett.109.080505 | full_text | confirmed |
| C-003 | J. Helsen, doi:10.1038/s41534-019-0182-7 | full_text | confirmed |
| C-004 | Y. Savich, doi:10.1103/PhysRevB.96.104510 | full_text | confirmed |
| C-005 | R. Abraham et al., arXiv:2609.01334 | full_text | confirmed |
| C-006 | P. I. Bunyk et al., doi:10.1109/TASC.2014.2318294 | full_text | confirmed |
| C-007 | J. A. Grover et al., doi:10.1103/PRXQuantum.1.020314 | full_text | confirmed |
| C-008 | P. T. Hart, doi:10.1109/JEDS.2021.3116975 | full_text | confirmed |
| C-009 | J. M. Gambetta et al., arXiv:1204.6308 | full_text | confirmed |

## Appendix C: Limits of this review

- The surface-code threshold comparison (E-04) rests on the reviewer's recollection; [37] and [1] were not opened.
- McLaughlin and Scott (1978) read only as an abstract; no open copy found. Sources read as preprints: [7], [18], [20], [33], [34], [35] and the crosstalk benchmark.
- Most background references were not opened.
- No raw data or code are available. Values from Figs. 3, 5 and 6 were digitized from the figures.
- No supplementary material exists for this version.
- The non-local electromagnetic mechanism could not be assessed: layout and packaging are not described.
