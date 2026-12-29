# Review of "Microwave Drive and Flux Bias of Superconducting Qubits with a Single Line per Qubit"

| | |
|---|---|
| Paper | arXiv:2612.13470v1 |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper demonstrates one control line per flux-tunable transmon: a spiral inductor inside an on-chip low-pass filter gives a mutual inductance of 62.6 pH, flux bias passes through the pass band and microwave drive through the stop band. The core demonstration stands: full-range tuning and driving, a gate error of 6.0e-4, DC flux crosstalk below 3e-4 on the pairs measured, a filter that behaves as simulated, and much lower bias current. Two headline statements are weaker than written. "Coherence comparable" rests on one qubit whose time-averaged T1 and echo times are 0.57 to 0.72 of those of the two time-averaged qubits in the same-process reference. The suppression of flux crosstalk by the line has no same-layout control. Smaller points: the "nearly three orders of magnitude" dissipation saving applies to equal resistance (as wired, total DC dissipation falls about sevenfold), and the pulsed-crosstalk sequence is not described.

**In plain language.** The authors show that one cable per qubit can do the job that usually takes two, and the qubit still works well. One qubit is too few to show that nothing is lost in coherence, and how much of the low interference between lines comes from the new design is not yet known.

## 2. What the paper establishes

- One line tunes QB2 from 4.30 to 5.76 GHz and drives it from 4.31 to 5.71 GHz (A-01), with drive amplitude varying by 14 % as simulated (B-05).
- The mutual inductance is more than ten times that of conventional flux lines, so much less current and dissipation are needed (A-02, A-05).
- The test filters have low insertion loss to 1 GHz and a stop band near -29 dB, and the parasitic mode sits above all used frequencies (B-03, B-04).
- Median coherence times at both flux-insensitive points, from repeated measurements (C-04); a gate error of 6.0(4)e-4 at the lower point, of which decoherence accounts for about 4.4e-4 (D-01 to D-03).
- Flux-noise amplitudes of 6.9 and 6.4 uPhi0/rtHz, no larger than in the comparison device; Johnson noise of the attenuators is not the dominant source (E-01, E-02, E-04).
- DC flux crosstalk below 3e-4 on four measured elements (F-01), pulsed crosstalk far below it (F-05) and drive crosstalk near -45 dB (F-06).
- One cryostat line per qubit, with room-temperature photons at 5 GHz reduced to about 3e-4 (G-01, G-02).
- Methods done well: separate test structures for the filter, repeated coherence measurements with distributions shown, two dephasing fit models disclosed, both crosstalk normalizations given.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Comparable" coherence, on one qubit and against a better reference (C-06)

QB2 medians are T1 = 47.4/33.5 us and T2e = 78.1/50.9 us at 4.30/5.76 GHz. Ref. 45 (arXiv v1 [C-001]) reports time-averaged 83/50 us and 109/77 us for two tunable qubits at 4.42/5.66 GHz, and single measurements of T1 = 37, 53, 57 and 41 us for four others. The authors can reply that QB2 is within the range of published devices, and at 4.30 GHz within this spread; that supports "same order". The excess decay rate over the two averaged qubits (about 9 to 10 per ms) corresponds to about 100 to 110 us, against simulated line limits of 268 and 145 us stated as good to a factor of two. This does not show the line is responsible; device variation can do the same. A same-chip two-line qubit would separate the two.

#### I-2: The crosstalk suppression by the line is not isolated (F-03)

No conventional flux line of the same layout was measured. The paper's argument (26 times less current per flux quantum) assumes equal stray flux per unit current from a multi-turn spiral and a single segment, which is not tested. The measured values are low, and as the paper states, below the 5e-4 average of the flip-chip processor of Ref. 49 [C-002]; against that figure the margin is about two to seven, on four elements of one device. Flip-chip layout, routing and spacing may contribute.

## 4. Minor and cosmetic points

- A-04: (65/2.4)^2 = 733 holds for one resistance at the chip current. With the attenuators of Fig. 7, one flux quantum of bias gives (reviewer estimate, Ref. 8 resistances [C-003]) 138 against 929 uW at 4 K, 1.36 against 0.31 uW at 100 mK and 0.16 against 111 nW at the mixing chamber. The 100 mK excess is offset by the removed cable's passive load for bias up to about Φ0/2 (A-05).
- F-02: the "typical" 2e-3 to 7e-2 leaves out Ref. 49's flip-chip average of about 5e-4, which holds with and without shielding tunnels (measured on coupler SQUIDs). The paper does compare with that average but presents it as a shielded case.
- F-04: the Ramsey timing relative to the net-zero lobes and the derivation of the 95 % bound are not given. Equal coverage of both lobes would cancel linear crosstalk, but the paper's own remarks on target bias error and pulse length show the coverage is not equal.
- A-03: M has no uncertainty. Recomputing from the stated values gives 65 to 68 pH with 41 dB; 62.6 pH needs about 40.7 dB.
- A-06: the cited appendix has no heating analysis.
- B-06: ten drive frequencies cannot exclude narrow resonances.
- C-01: "as for a standard drive line", but Fig. 1a gives 74 dB against 66 dB.
- C-03: "at most a fifth" rests on a simulation stated as good to a factor of two.
- C-05: Fig. 8a reads T1 about 35 us and T2e about 22 us at 4.30 GHz against medians of 47.4 and 78.1 us.
- C-07: "not the dominant loss" rests on the simulation more than on the T1 comparison.
- D-04: Ref. 60's 0.1 % is a bound after 15 ns; here it is a 10 ns average met by eight of nine windows [C-006].
- E-03: a line contribution smaller than the device-to-device spread is not excluded.
- F-07: no comparison of filter placements.
- G-03: a diplexer and a custom Eccosorb filter are added hardware.
- Fig. 9 caption: sweeps of +/-17.5 V correspond to about +/-8.8 flux quanta, not +/-7.5.
- No data or code availability statement.

## 6. References

Refs. 8, 26, 36, 39, 48, 79 and 80 support the uses checked. Refs. 45, 49, 60 and 78 support part of the use, as described above. Ref. 47 is closed access and was not read. Most versions read were arXiv preprints. Ref. 64 carries a correction notice concerning figure labels [C-012]; it does not affect the paper's use.

## 7. Methods

Filter characterization, repeated coherence statistics and DC crosstalk fitting are sound. Gaps: no per-stage heat load or thermometry, no same-chip reference, unstated pulsed-crosstalk timing, no uncertainty on the current calibration, and no data availability (05_methods.md).

## 8. What would settle the open questions

No Critical findings. In order of weight:

1. XYZ and two-line qubits on one chip and cooldown: T1, T2, DC crosstalk, flux noise (I-1, I-2).
2. A per-stage heat-load budget, or thermometry against bias current (A-04, A-06).
3. The pulsed-crosstalk sequence diagram and the fit behind the bound (F-04).
4. An attenuation uncertainty for M, dates for Fig. 8a and 8b,c, and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: one line tunes and drives the qubit over its range | established |
| A-02: mutual inductance over ten times conventional | established |
| A-05: reduced bias current and heat load | established |
| C-06: coherence comparable to conventional wiring | established in part |
| D-01: single-qubit gate error 6e-4 | established |
| E-02: flux noise comparable | established |
| F-01: DC flux crosstalk below 3e-4 | established |
| F-03: flux crosstalk suppressed | established in part |
| G-01: two control lines reduced to one | established |
| G-02: room-temperature thermal noise suppressed | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Full-range control through one line | 2 | Supported | none | High |
| A-02 | Mutual inductance more than ten times conventional | 2 | Supported | none | Medium |
| A-03 | Measured M and current per flux quantum | 2 | Partially Supported | Minor | Medium |
| A-04 | Dissipation reduced by nearly three orders of magnitude | 2 | Partially Supported | Minor | Medium |
| A-05 | Reduced bias current and heat load | 2 | Supported | none | Medium |
| A-06 | No significant heating | 2 | Unsupported | Minor | High |
| B-01 | Unfiltered spiral would limit T1 | 1 | Supported | none | Medium |
| B-02 | Simulated line T1 limit | 2 | Supported | none | Medium |
| B-03 | Test-filter transmission | 1 | Supported | none | Medium |
| B-04 | Parasitic mode placed above all frequencies | 1 | Supported | none | High |
| B-05 | Drive-amplitude frequency dependence | 2 | Supported | none | High |
| B-06 | No resonances in the drive band | 1 | Partially Supported | Minor | Medium |
| C-01 | Attenuation as for a standard drive line | 1 | Partially Supported | Minor | High |
| C-02 | Residual excited-state population | 1 | Supported | none | Low |
| C-03 | Line share of the excited population | 1 | Partially Supported | Minor | Medium |
| C-04 | Median coherence times | 1 | Supported | none | High |
| C-05 | T1 across the tuning range | 1 | Partially Supported | Minor | Medium |
| C-06 | Coherence comparable to conventionally wired qubits | 2 | Partially Supported | Major | Medium |
| C-07 | Line decay not dominant | 2 | Partially Supported | Minor | Medium |
| D-01 | Single-qubit gate error | 2 | Supported | none | High |
| D-02 | Gate error against reference device | 1 | Supported | none | High |
| D-03 | Decoherence limit | 1 | Supported | none | High |
| D-04 | Flux-pulse fidelity | 2 | Partially Supported | Minor | Medium |
| E-01 | Flux-noise amplitude | 1 | Supported | none | High |
| E-02 | Flux noise comparable to a conventional device | 2 | Supported | none | Medium |
| E-03 | No measurable added flux noise | 2 | Partially Supported | Minor | Medium |
| E-04 | Johnson-noise dephasing | 1 | Supported | none | High |
| F-01 | DC flux crosstalk below 3e-4 | 2 | Supported | none | High |
| F-02 | Comparison with conventional flux lines | 2 | Partially Supported | Minor | Medium |
| F-03 | Flux crosstalk suppressed by the XYZ line | 2 | Partially Supported | Major | Medium |
| F-04 | Pulsed flux crosstalk bound | 2 | Partially Supported | Minor | Medium |
| F-05 | Pulsed bound against literature | 2 | Supported | none | Medium |
| F-06 | Drive crosstalk | 2 | Supported | none | Medium |
| F-07 | Filter placement and drive crosstalk | 1 | Partially Supported | Minor | Medium |
| G-01 | Two lines reduced to one | 2 | Supported | none | High |
| G-02 | Room-temperature thermal noise suppressed | 1 | Supported | none | High |
| G-03 | No new hardware | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. J. Norris et al., Performance characterization of a multi-module quantum processor with static inter-chip couplers, EPJ Quantum Technol. 13, 29 (2026) | full_text | confirmed |
| C-002 | S. Kosen et al., Signal crosstalk in a flip-chip quantum processor, PRX Quantum 5, 030350 (2024) | full_text | confirmed |
| C-003 | S. Krinner et al., Engineering cryogenic setups for 100-qubit scale superconducting circuit systems, EPJ Quantum Technol. 6, 2 (2019) | full_text | confirmed |
| C-004 | C. N. Barrett et al., Learning-based calibration of flux crosstalk in transmon qubit arrays, Phys. Rev. Applied 20, 024070 (2023) | full_text | confirmed |
| C-005 | S. Krinner et al., Realizing repeated quantum error correction in a distance-three surface code, Nature 605, 669 (2022) | full_text | corrected |
| C-006 | C. Hellings et al., Calibrating magnetic flux control in superconducting circuits by compensating distortions, Phys. Rev. Research 7, 043142 (2025) | full_text | confirmed |
| C-007 | A. H. Karamlou et al., Probing entanglement in a 2D hard-core Bose-Hubbard lattice, Nature 629, 561 (2024); read as the preprint arXiv:2306.02571, titled "Probing entanglement across the energy spectrum of a hard-core Bose-Hubbard lattice" | full_text | confirmed |
| C-008 | R. Manenti et al., Full control of superconducting qubits with combined on-chip microwave and flux lines, Appl. Phys. Lett. 119, 144001 (2021) | full_text | corrected |
| C-009 | A. Greco et al., Coherent microwave comb generation via the Josephson effect, Nat. Commun. 17, 2972 (2026) | full_text | confirmed |
| C-010 | J. Chu et al., Scalable algorithm simplification using quantum AND logic, Nat. Phys. 19, 126 (2023) | full_text | confirmed |
| C-011 | D. M. Abrams et al., Methods for measuring magnetic flux crosstalk between tunable transmons, Phys. Rev. Applied 12, 064022 (2019) | full_text | confirmed |
| C-012 | Google Quantum AI and Collaborators, Author Correction: Quantum error correction below the surface code threshold, Nature (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Cited works were read mainly as arXiv preprints; publisher pages were blocked for at least one. Ref. 47 was not read; Refs. 34, 36 (excitation values), 57, 72, 84 to 92 were not checked for content.
- Figure values were read by eye from 300 dpi renderings.
- The heat-load numbers are reviewer estimates from nominal attenuator values and Ref. 8 wiring data, not measurements.
- The literature flux-noise range quoted in the paper was not rechecked.
