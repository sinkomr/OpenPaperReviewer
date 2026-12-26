# Phase 0: Extraction

## 1. Bibliographic header

- Title: Scaling Alternating-Bias-Assisted Annealing for Precision Transmon Frequency Targeting on Superconducting Quantum Processors
- Authors (as printed): Xiqiao Wang, Mark Field, Teng Zhang, Xian Wu, Ferhat Aydinoglu, Joel Howard, Angela Q. Chen, Sara Elzeiny, Robert Smith, Timothy McSorley, Nicholas Sharac, Eyob Sete, Alysson Gold, Hilal Cansizoglu, Greg Stiehl, Josh Mutus, Kameshwar Yadavalli, Andrew Bestwick, Stefano Poletto, Raja Katta, David P. Pappas
- Server: arXiv quant-ph, arXiv:2608.27789v2 (v1 27 Aug 2026; v2 16 Dec 2026). Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2608.27789v2) showed no correction, withdrawal or comment field, and no ancillary files. No published version was found listed there.

## 2. Abstract (verbatim, from the PDF)

"Recent advances in the alternating-bias-assisted annealing (ABAA) technique have successfully mitigated intrinsic Josephson-junction (JJ) fabrication variations. This new technique enables precision qubit frequency tuning alongside simplicity. However, it is critical to enhance tuning throughput and yield while investigating the factors that drive targeting performance as the technology scales. Here, we characterize ABAA tuning performance within a 150-mm wafer process flow and extend this technique to simultaneous, multi-channel tuning, demonstrating that a wafer-scale JJ resistance tuning precision of σ = 0.50 ± 0.05% can be achieved alongside a short-free component yield of 98.8% among screened chiplets. Furthermore, we demonstrate a strong correlation between yield, tuning speed, and junction breakdown voltage, establishing the latter as a vital process control parameter for meeting production goals. Finally, we demonstrate a successful implementation of ABAA tuning on a quad-module quantum processor (Rigetti Cepheus-1-36Q™) that achieved high median two-qubit gate fidelity, where the measured qubit-frequency targeting error is 132 ± 30 MHz relative to the design. These results confirm the efficacy and scalability of ABAA for high-precision Hamiltonian targeting, a critical enabler for modular superconducting quantum processor technology."

The listing's abstract matches.

## 3. Figures and tables

- Fig. 1 (p. 3): (a) one junction's ΔR versus time, with active-tuning log fit and relaxation power-law fit; (b) resistance histograms by stage; (c) wafer map, 9 shorted components; (d) offset, spread and predicted-frequency spread versus weeks (0, 1, 2, 4, 5, 8, 13, 14). Read from (d): wafer spread 0.45 → 0.95 ± 0.03%; chip median 0.25 → 0.55 ± 0.05%; wafer f_pred spread ≈ 11 → 22 ± 1 MHz.
- Table I (p. 4): ⟨R⟩−R_T and σ: as-fab −12.0%, 4.2%; screened −12.4%, 3.2%; R_a stop −2.7%, <0.1%; completed 0.70%, 0.44%; weeks 1, 2, 4, 5, 8, 13, 14: 1.34/0.51, 1.35/0.57, 1.49/0.62, 1.40/0.68, 1.75/0.76, 2.58/0.92, 2.87/0.94 (%).
- Fig. 2 (p. 5): (a) throughput gain versus channels; 9, 18, 27 measured (medians ≈ 4.6, 8, 11 ± 0.5), 36–108 extrapolated (108: ≈ 31 ± 1); (b) pre/post resistance for W#0–W#9 (serial), W#10–W#23 (parallel).
- Table II (p. 4): serial 10 wafers, parallel 14; pre ⟨R⟩ −11.4 ± 1.4 / −12.1 ± 1.2%; pre σ 3.7 ± 0.5 / 3.3 ± 0.4%; post ⟨R⟩ 0.07 ± 0.32 / 0.13 ± 0.38%; post σ 0.53 ± 0.06 / 0.50 ± 0.05%.
- Fig. 3 (p. 6): (a) short probability per pulse versus wafer-median BDV at 0.82, 0.86, 0.90, 0.94 V; 0.86 V fit ≈ 2e-3 at 1.052 V to ≈ 7.5e-6 at 1.16 V; 0.82 V fit ≈ 4e-5 at 1.076 V to ≈ 2e-6 at 1.131 V (reading uncertainty about ×1.3); (b) 15% tuning time versus BDV (0.86 V fit ≈ 15 → 75 min) and versus voltage (≈ 140, 41, 16, 6 min).
- Fig. 4 (p. 7): (a) lattice; (b) target, as-fab, tuned R per qubit; (c) target, predicted and measured f01max; (d) CDFs of f error; (e) Δ_NN errors and iRB CZ fidelity versus detuning deviation.
- Table III (p. 8): R: −11.32 ± 3.55% → 0.39 ± 0.49%; f01max: 294 ± 106 → 9 ± 12 MHz predicted, 132 ± 30 MHz measured; Δ_NN: 51 ± 123 → 2 ± 11 predicted, 1 ± 32 MHz measured.
- Eqs. (S1), (S2) (p. 12): E_J = α_AB/R_N; f_pred = f_sim (E_J,est/E_J,sim)^(1/2).
- Fig. S1 (p. 13): predicted and measured f error printed for all 36 qubits.
- Table S1 (p. 13): per-die μ ± σ; chiplet-removed σ 6.6 (predicted) and 20.0 MHz (measured); σ of chiplet means 25.7 MHz.
- Fig. S2 (p. 14): process-control flow; 23 wafers: BDV (1116 ± 14 mV), adaptive voltages 0.81–0.84 V, measured short probability (7 ± 5)e-6, projected values at fixed 0.86 V.
- Fig. S3 (p. 15): T1 median 25.6 µs, T2* median 14.2 µs.
- Table S2 (p. 15): comparison of tuning methods.
- Fig. S4 (p. 16): coupler R and f; TC +253 ± 81 MHz, IMC −79 ± 120 MHz measured versus design.

## 4. Methods

- Wafers: 150 mm; one example wafer with 136 9Q chiplets of one design, 83 screened in (747 qubit junctions). Screening removes chiplets with junctions <3% below target, above target, or >25% below (p. 2).
- ABAA recipe: four-step cycle (±V_a, V_m); stop when R_a reaches a threshold (≈ −2.7%); details deferred to refs. [27, 28].
- Storage for aging: N2, room temperature, 14 weeks.
- Parallel tuning: multichannel SMUs, 27-channel cantilever probe card; throughput gain = sum of component tuning times / longest, per touchdown.
- BDV: average of median positive and negative BDV on dedicated test devices before ABAA.
- Short probability: shorts / applied pulses. Tuning time: log-fit extrapolation to 15%.
- Processor: Cepheus-1-36Q, four 9Q flip-chip chiplets; diced, bonded and cooled within about a week of the last probe (p. 7); frequencies at ~10 mK; CZ by iRB, pulse duration and rise time optimized per edge.
- Lists of samples: abstract "a 150-mm wafer process flow" and the processor; Sec. II one wafer; Table II 10 + 14 wafers; Fig. 3 a set of wafers (number not stated); Fig. S2 23 wafers; conclusion "wafer-level".

Left unstated: pulse amplitude, width and count for the Sec. II wafer; whether it was tuned serially or in parallel; the meaning of "±" in Table II and in the abstract; BDV ramp rate and number of test devices; α_AB value used; probe resistance repeatability; how frequencies were measured; iRB uncertainties; the number of wafers in Fig. 3; which wafer(s) the four Cepheus chiplets came from; the extrapolation method of Fig. 2(a); which wafers gave the 9/18/27-channel data.

## 5. Supplementary material

Appendices A–D, Figs. S1–S4 and Tables S1–S2 are in the PDF. Nothing referred to is missing, except the 42-wafer α_AB study, marked "to be published separately".

## 6. Data and code availability

No statement.

## 7. Headline claims

- H1 σ = 0.50 ± 0.05% wafer-scale resistance precision (abstract). Tier 2.
- H2 98.8% short-free component yield among screened chiplets (abstract). Tier 2.
- H3 Strong correlation of yield, tuning speed and BDV (abstract). Tier 2.
- H4 BDV is a vital process control parameter (abstract). Tier 2.
- H5 Measured frequency targeting error 132 ± 30 MHz (abstract). Tier 1.
- H6 Successful implementation on Cepheus-1-36Q with high median CZ fidelity (abstract). Tier 2.
- H7 Efficacy and scalability of ABAA for high-precision Hamiltonian targeting (abstract). Tier 2.

## 8. Open questions

- Q-1 Does the 98.8% come from the same wafers as σ = 0.50%? (pp. 1–3)
- Q-2 Is the tuned predicted error of +9 MHz consistent with a tuned resistance 0.39% above target under Eqs. (S1)–(S2)? (p. 7, p. 12)
- Q-3 Do the four chiplets share one global frequency offset? (p. 8, Table S1)
- Q-4 Is aging a major error source for the processor? (p. 4 versus p. 8 and App. A)
- Q-5 Do refs. [36, 37] report a BDV–RA correlation? (p. 5)
- Q-6 Is ref. [32] the intended reference? (p. 2)
- Q-7 What coupler frequency tolerance does ref. [13] set? (p. 14)
- Q-8 Would a fixed lower voltage also have met the short-rate target in Fig. S2? (p. 14)
- Q-9 What does 108 channels correspond to on a 36Q device with 96 junction-bearing elements? (p. 4)
- Q-10 Text points to Fig. 3(a) for the y = 0.5x line (in Fig. 2a), and App. B to Fig. S1(a) for the flow chart (Fig. S2a). (p. 4, p. 12)

No text addressed to a reviewer or an AI system was found.
