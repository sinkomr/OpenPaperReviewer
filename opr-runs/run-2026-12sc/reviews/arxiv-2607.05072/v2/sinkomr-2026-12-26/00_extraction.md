# Phase 0: Extraction

## 1. Bibliographic header

- Title: Transmon Phase Gates Controlled by Superconducting Soliton DAC
- Authors as printed: Derek Reitz, Tony X. Zhou, Aditya Sharma, Ryan Bilotta, John McFarland, Aref Fouladi, Jacob Glasby, Aruna Ramanayaka, Zachary Stegen, Aaron Pesetski, Mark Covington, Gregory Boyd, Jeremy Clark
- Server: arXiv, quant-ph. Identifier arXiv:2607.05072, version v2 (8 Nov 2026; v1 6 Jul 2026). Public.
- Landing page https://arxiv.org/abs/2607.05072v2 read in this run: no correction, withdrawal or retraction notice; no ancillary files. Listing comment: "7 pages, 8 figures" (the PDF has 9 pages including references).

## 2. Abstract (verbatim, from the PDF)

"We introduce a superconducting digital-to-analog converter (DAC) that filters control noise, provides native multiplexing, performs quantum gates in nanoseconds, and can be controlled by CMOS. This is achieved by transducing a trapezoidal drive pulse into a superconducting soliton, which is then held in the DAC load loop, applying flux to a mutually-coupled superconducting qubit or gate coupler. The analog flux output by the DAC can be easily controlled by varying the soliton hold time, or with a DC-biased tunable DAC-qubit coupler, allowing the DAC to perform a fixed-time, high-fidelity gate that's robust to fabrication variance or flux offsets in the quantum circuit. Our initial demonstration shows that the DAC can successfully perform 5.6 ns S-gates on transmons. We measure the DAC-induced quantum state excitation probability per gate to be 0.05%, and find that the DAC-induced relaxation rate from the qubit |1⟩ state is below the intrinsic T1 rate limit of the transmon. Quantum simulations show qualitative agreement with the measured data, and predict that the DAC excitation rate can be lowered 10 times further by overdamping the Josephson junction (JJ) in the DAC load loop. Interleaved Randomized Benchmarking (IRB) sequences on an observer qubit reveal that, when scaling to many qubits, the DAC's performance may be limited by a non-local, DAC-induced phase error of 1.6% per gate, appearing in ancilla that are not directly coupled to any of the 30 DACs on the chip. We discuss strategies for future layouts of multi-DAC chips that focus on mitigating the source of these non-local, high-frequency electromagnetic interactions (EMI), and how to incorporate a DC-tunable coupler for phase correction."

The listing abstract differs trivially ("ancilla qubits" for "ancilla").

## 3. Figures, tables, equations

- Eqs. 1-4 (p. 2): discretized JTL, sine-Gordon continuum limit, soliton solution. α and f0 as printed: α = sqrt(Φ0/2πJcR²), f0 = sqrt(2πIc/Φ0C).
- Fig. 1 (p. 2): schematic. Printed values: 20 pH spine, 32 pH (junction inductance), 10 µA junctions, 400 pH load, 47 nA transmon junctions, 84 fF (text: 83 fF).
- Fig. 2 (p. 3): WRSpice current transfer function, 0-300 GHz. Green (10-spoke, 100 Ω) between about -63 and -140 dB; about -90 to -100 dB at 5-12 GHz. Blue (no bulk shunts) peaks up to about -37 dB near 100-190 GHz.
- Fig. 3 (p. 4): Ramsey with control noise. Envelope fits T2* = 6.7 µs (DAC, below threshold) and 1.4 µs (DAC, above). Red: no DAC, on an ancilla. Read from the 300 dpi crop: the teal (below-threshold) trace is plotted only from about 1.1 ± 0.1 µs to 5 µs.
- Fig. 4 (p. 4): simulated trapezoidal inputs 2.0, 2.7, 3.3, 4.0 V and load current about 5 µA.
- Fig. 5a (p. 5): measured P(1) vs input height 0-4 V and N = 0-800. Threshold about 2.35 ± 0.05 V. Read through the colour bar (±0.01): baseline 0.055, peak columns about 0.10 at N = 100 and 0.17-0.18 at N = 800.
- Fig. 5b (p. 5): simulation; peak about 0.042 at N = 800.
- Fig. 6a (p. 5): character IRB, DAC S gate; legend "S infidelity - 1.9%". Fig. 6b: ancilla idle; legend "below threshold - 0.3%, above - 1.6%".
- Fig. 7 (p. 6): simulated waveforms for L/R = 10-300 ps.
- Fig. 8 (p. 7): 500 simulations. Leakage about 7e-5 at 10 ps, about 2e-8 above 120 ps; moving-average gate error minimum about 3e-6 near 70-80 ps.
- Text values (p. 4-6): df01/dΦ = 4 GHz/Φ0; f01 = 6.8 GHz; tgate = 5.6 ns; T1 = 8 ± 0.3 µs; excitation 0.05% per gate; idle IRB 0.25 ± 0.49% and 1.6 ± 0.60%; S 1.9 ± 0.4%; T 1.8 ± 0.7%; γ↑ 36 times smaller than gate error; 200 ps AWG hold-time resolution; 0.1% phase-error bound.

## 4. Methods

- Samples: "Two superconducting chips were fabricated and tested" (p. 3): a control chip with 30 soliton DACs and a qubit chip of transmons; ancilla qubits not connected to the DAC drive line; transmons read out with flux qubits [32]. Abstract: "30 DACs on the chip". Conclusion: "a chip containing 30 soliton DACs". Data are shown for one DAC-coupled transmon (Figs. 3, 5, 6a; whether the same one is not stated) and one ancilla (Figs. 3, 6b; whether the same one is not stated).
- Instruments: Tektronix 5208 AWG (drive), Agilent 33220A (9 MHz noise), 780 MHz low-pass filters.
- Designs: two 10-spoke variants (one vs three 10 Ω shunts); three-shunt variant reported.
- Simulations: WRSpice; Circuitizer with 20 quantum states, Johnson noise of one resistor at 0.1 K.
- Statistics: IRB by binomially shot-weighted chi-squared fit.
- Unstated: number of shots, sequences and repetitions; which drive amplitude was used for IRB and ancilla runs; delay between S gates; IRB gate set, character group and fidelity formula; tune-up data; T-gate method; fridge temperature; relaxation data; T1 with and without DAC; which qubit is in which panel.

## 5. Supplementary material

None supplied, none referred to, none among ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. The DAC filters control noise (abstract; Sec. III) - tier 2.
2. The DAC provides native multiplexing (abstract) - tier 2.
3. It performs 5.6 ns S gates on transmons (abstract) - tier 2.
4. Excitation probability per gate 0.05% (abstract) - tier 2.
5. DAC-induced relaxation below the T1 limit (abstract) - tier 2.
6. Simulations agree qualitatively (abstract) - tier 1.
7. Simulations predict 10 times lower excitation with overdamping (abstract) - tier 2.
8. Non-local DAC-induced phase error of 1.6% per gate (abstract) - tier 2.

## 8. Open questions

- Q-1: Where are the |1⟩-state relaxation data? (p. 5)
- Q-2: Which estimator turns the Fig. 6 decays into 1.9%, 0.3% and 1.6%? (p. 5)
- Q-3: Why does the below-threshold Ramsey trace in Fig. 3 start near 1 µs, and where is the noise-off reference? (p. 4)
- Q-4: Where are the T1 data with and without DACs? (p. 1)
- Q-5: Were the ancilla runs done at two drive amplitudes only? (p. 5)
- Q-6: Which simulation identifies mid-DAC junction oscillations as the source of ancilla error? (p. 6, 8)
- Q-7: Does the source cited as [35] report photon emission? (p. 6)
- Q-8: Is the 0.1% AWG figure a lower or an upper bound? (p. 6)
- Q-9: Is α missing the junction capacitance? (p. 2)
- Q-10: How can a 4 V peak-to-peak noise exceed a threshold near 2.35 V? (p. 4)
