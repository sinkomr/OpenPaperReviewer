# Review of "All-in-one Spintronic Sensory Neurons for Magnetic Edge Intelligence"

| | |
|---|---|
| Paper | arXiv:2611.30740v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material referred to in the paper was not available.

## 1. Summary

The paper uses the field dependence of stochastic spin-transfer-torque switching in a foundry magnetic tunnel junction as a field sensor and spike encoder, and simulates a 10×10 array of such encoders classifying handwritten trajectories. The device-level effect is clearly shown: switching probability rises sigmoidally with field, the sensitive window moves with write voltage, and constant fields are recovered from measured bit streams. The broader statements go further than the data: ±40 mT is reached by changing voltage, as the paper says, with readout shown only to ±20 mT; the array result is an idealized simulation, the claimed robustness to device variation has no supporting result, and nothing is reported on junction-to-junction spread or temperature, to which this scheme is sensitive.

**In plain language.** A tiny magnetic memory element flips at random, and how often it flips depends on the magnetic field nearby. The paper shows this works as a field sensor on the lab bench. It does not yet show that many such elements would behave alike, or stay accurate as temperature changes. The handwriting-recognition result comes from a computer model, not from a built array.

## 2. What the paper establishes

- Junctions with two well-separated resistance states from an MRAM process (A-01, A-02).
- Switching probability that increases with field of the expected sign, sigmoidal at fixed voltage (A-05, C-02), with a probability sensitivity consistent with 2.91%/mT (B-02).
- A measured map spanning ±40 mT across write voltages, with the sensitive window shifted electrically and no added field structures or feedback (B-01, B-03, B-04).
- Transduction of a field into a random one-bit stream by the junction under clocked drive (C-01), and recovery of constant fields within ±20 mT from measured streams (C-03).
- Convergence of the readout with number of cycles and the expected resolution-time trade-off (B-06, B-08).
- Within the simulation, 87.2% base accuracy and a result comparable to a software encoder (D-02, D-04).

Sound practice: raw switching records are shown, the decoding errors are shown as distributions over trials, and the network is compared with a same-architecture software baseline.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The array result is an idealized simulation and the robustness statement has no result behind it (D-01, D-06)

90.7% comes from software with 100 identical response curves, one split and no stated spread (Sec. 2.4, p. 14). Sec. 2.4 and the Fig. 5 caption say the array is simulated, but the PDF abstract says it "achieves" the figure, unlike the arXiv listing abstract. Sec. 2.5 states "strong robustness to device variation", but no experiment or simulation varying devices appears. With the map's slope of about 1.2 mT per mV, spread in switching voltage is a first-order question. Simulate with measured spread over many junctions and several seeds.

#### I-2: Scalability for sensing is projected, not shown (E-03)

The data appear to come from one junction at room temperature; the number of junctions is not stated. Switching probability is temperature dependent [C-007] and junctions differ [C-008]. An estimate (τ0 = 1 ns, temperature-independent barrier) gives about 0.8% in Psw per kelvin, or 0.26 mT/K. Measurements over junctions and temperature, and a calibration scheme, are needed.

## 4. Minor and cosmetic points

- The ±40 mT range needs write voltages from about 220 to 303 mV; at 260 mV the Psw = 0.2-0.8 band is about -12 to +11 mT. The paper says the window is shifted by voltage, so the claims stand, but it shows no voltage-selection rule, no readout beyond ±20 mT and no discussion of the time cost (B-01, B-04).
- The text does not say whether the sinusoidal and multi-junction results (Figs. 4d-4g) were measured or generated, and no time-varying field apparatus is described; state the procedure (C-07).
- Field sensing from excitation-driven switching probability was reported with a spin-orbit-torque nanomagnet (ref. 27) [C-001]; the wider "new paradigm" wording of Sec. 2.5 should say what is new (E-01).
- Fig. 4b prints RMSE = 0.5 mT; the plotted points suggest RMSE near 0.7 mT, while the 0.544 mT mean absolute error in the text fits them (C-04).
- "Approximately 50%" error reductions read as about 42% and 41% in Figs. 4e and 4g (C-05, C-06).
- "53% fewer epochs" depends on an unstated criterion (D-03).
- Three block averages spanning 0.15 s do not test drift (B-07).
- Fig. 3e points follow Bmin·√N = 15.6 mT exactly, as Eq. 3 would give; whether they are measured scatter cannot be told (B-09).
- No PCSA measurement is described although the text says the state is read by one (B-10).
- "Minimal peripheral circuitry" is not designed or budgeted (C-08).
- Eq. 4 is a monopole profile; Fig. 5a draws a spherical magnet; h is not given (D-05).
- Refs 6 and 7 are about brain energy use, not artificial sensory neurons (E-04). Ref. 30 concerns SOT, not STT, junctions (E-05).
- Statements resting only on unsupplied material: 5 ns pulses, read separation, sensor comparison table, 170-fold transistor reduction (A-03, A-06, B-05, C-09).

## 6. References

Refs 27, 25, 26, 34, 35 support their use (abstracts). Ref. 37 supports the noise-over-slope ratio but not the sampling factor in Eq. 3 (full text; a publisher correction to an axis unit does not affect this). Ref. 43 supports a monopole profile only for a monopole-like tip. Ref. 44 could not be judged from its abstract. Refs 6 and 7 do not support their sentence.

## 7. Methods

The switching protocol is appropriate and raw records are shown. Missing: number of junctions, reset conditions and reliability, field calibration, grid and counts of the lookup table, independence of test data, decoder parameters, origin of dynamic data, seeds and h for the simulation. The supplement, data and code are not available with the preprint.

## 8. What would settle the open questions

The paper has no Critical findings. In order of weight:

1. Psw(B, V) for many junctions and several temperatures, then the array simulation with that spread (I-1, I-2).
2. Blind readout of fields across ±40 mT with a stated voltage-selection rule and timing (B-01, B-04).
3. A measured time-varying field, or a statement of how Figs. 4d-4g were generated (C-07).
4. Scatter of extracted field over repeated blocks, and over hours (B-07, B-09).
5. Posting the supplement and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ±40 mT sensing range | established |
| B-02: 2.91%/mT average sensitivity | established |
| B-03: window shifted by write voltage | established |
| B-04: alleviates sensitivity-range constraint | established |
| C-01: sensing, encoding, spike generation in one device | established |
| C-02: sigmoidal spike-rate response | established |
| C-03: encoding validated by NEF on measured trains | established |
| D-01: 90.7% trajectory recognition | established in part |
| E-03: scalable MRAM-compatible route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | foundry 40 nm MRAM junctions | 1 | Supported | none | Medium |
| A-02 | stack and two resistance states | 1 | Supported | none | High |
| A-03 | 5 ns write pulses | 1 | Cannot Evaluate | Minor | High |
| A-04 | thermally activated barrier model | 1 | Supported | none | Medium |
| A-05 | sign of the field effect | 1 | Supported | none | High |
| A-06 | read levels well separated | 1 | Cannot Evaluate | Minor | High |
| B-01 | ±40 mT sensing range | 2 | Supported | none | Medium |
| B-02 | average sensitivity 2.91%/mT | 1 | Supported | none | Medium |
| B-03 | window shifted by write voltage | 1 | Supported | none | High |
| B-04 | relieving the sensitivity-range constraint | 2 | Supported | none | Medium |
| B-05 | comparison with conventional sensors | 2 | Cannot Evaluate | Minor | High |
| B-06 | convergence with N | 1 | Supported | none | Medium |
| B-07 | no drift up to 1e5 cycles | 1 | Partially Supported | Minor | High |
| B-08 | resolution against sensing time | 1 | Supported | none | High |
| B-09 | Bmin against N | 2 | Cannot Evaluate | Minor | Medium |
| B-10 | readout by a pre-charge sense amplifier | 1 | Unsupported | Minor | Medium |
| C-01 | transduction, encoding and spike generation in one device | 2 | Supported | none | Medium |
| C-02 | sigmoidal spike-rate response | 1 | Supported | none | High |
| C-03 | validation by NEF decoding of measured spike trains | 2 | Supported | none | Medium |
| C-04 | mean absolute error 0.544 mT | 1 | Supported | none | Medium |
| C-05 | encoding ratio 5 to 50 | 1 | Partially Supported | Minor | High |
| C-06 | one to five MTJs per SSN | 1 | Partially Supported | Minor | Medium |
| C-07 | SSN as a compact front end | 2 | Partially Supported | Minor | Medium |
| C-08 | elimination of digitization and spike-generation stages | 2 | Partially Supported | Minor | Medium |
| C-09 | 170-fold transistor reduction | 2 | Cannot Evaluate | Minor | High |
| D-01 | 90.7% accuracy with a 10×10 array | 2 | Partially Supported | Major | High |
| D-02 | 87.2% with the base encoding | 1 | Supported | none | Medium |
| D-03 | 53% fewer epochs | 1 | Partially Supported | Minor | Medium |
| D-04 | comparable to the software baseline | 1 | Supported | none | Medium |
| D-05 | field profile of the moving source | 1 | Partially Supported | Minor | Medium |
| D-06 | robustness to device variation | 2 | Unsupported | Major | Medium |
| E-01 | a new stochastic sensing paradigm | 2 | Partially Supported | Minor | Medium |
| E-02 | sensing-to-spike interfaces largely unexplored | 2 | Supported | none | Low |
| E-03 | scalable, MRAM-compatible route | 2 | Partially Supported | Major | Medium |
| E-04 | citation for artificial sensory neurons | 1 | Unsupported | Minor | Medium |
| E-05 | prior uses of stochastic switching | 1 | Partially Supported | Cosmetic | Medium |
| E-06 | non-contact sensing through nonmagnetic materials | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. (ref. 27) | abstract | confirmed |
| C-002 | Nicolas et al. (ref. 25) | abstract | confirmed |
| C-003 | Nicolas et al. (ref. 26) | abstract | confirmed |
| C-004 | Schaefer et al. (ref. 37) | full_text | confirmed |
| C-005 | Zhou (ref. 36) | abstract | removed |
| C-006 | Udani et al. | full_text | confirmed |
| C-007 | Sengupta et al. | full_text | corrected |
| C-008 | Zink (ref. 33) | abstract | confirmed |
| C-009 | Yu et al. (ref. 34) | abstract | confirmed |
| C-010 | Han et al. (ref. 35) | abstract | confirmed |
| C-011 | Jun et al. (ref. 39) | abstract | confirmed |
| C-012 | Freitag et al. (ref. 43) | full_text | confirmed |
| C-013 | Brisbois et al. (ref. 44) | abstract | confirmed |
| C-014 | Herculano-Houzel (ref. 6) | abstract | confirmed |
| C-015 | Raichle and Mintun (ref. 7) | abstract | confirmed |
| C-016 | Yang et al. (ref. 29) | abstract | confirmed |
| C-017 | Zhang et al. (ref. 30) | abstract | confirmed |

## Appendix C: Limits of this review

No supplementary material (Figures 1-5, Table S1, Section 5). The number of junctions, raw data and code are not available. Some repository and publisher copies were blocked or returned no article, so refs 25, 26, 27 and 44 were read as abstracts only. Ref. 31 and background references were checked by record only and no finding rests on them. Values read from plots carry the stated reading uncertainties. The prior-work search was limited. No person has checked this review.
