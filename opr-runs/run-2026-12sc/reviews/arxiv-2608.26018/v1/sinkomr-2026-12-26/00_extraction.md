# Phase 0: Extraction map

## 1. Bibliographic header

- Title: The Gain-Engineered Transmon
- Authors as printed: I. Yang, F. Adinolfi, A. Bruno, V. Hasanuzzaman Kamrul, D. Z. Haxell, A. Grimm
- Venue: arXiv preprint [quant-ph]; identifier arXiv:2608.26018; version v1 (submitted 26 Aug 2026; PDF dated 27 Aug 2026); 43 pages including Supplementary Information (SI).
- Publicly available: yes.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2608.26018v1), which lists v1 only and no comments field or ancillary files.

Scope check for this batch: the paper reports new measurements on a transmon device, so it is reviewed.

## 2. Abstract (verbatim)

"The interaction between a qubit and its environment can be engineered such that one error channel dominates over all others, resulting in noise bias. This property enables error correction codes to focus on the dominant error type, thereby significantly reducing the number of physical systems required for fault-tolerant quantum computation. However, engineering noise bias typically introduces complexity at the physical system level, which decreases its usefulness by limiting scalability. Here, we introduce and experimentally realize a noise-biased qubit in a standard transmon-readout resonator circuit, one of the most common superconducting architectures, by only adding a single microwave tone. We encode the qubit in the transmon |g⟩- and |f⟩-states, and engineer a frequency-selective gain channel that counteracts single-photon loss errors between the computational states. We demonstrate an order-of-magnitude enhancement in relaxation time compared to the |g⟩-|e⟩ encoding, conceding only a factor-of-two decrease in the echo-coherence time. Furthermore, we show that this qubit is compatible with fast, high-fidelity operations. Our results open a path towards using this system as a simple building-block for hardware-efficient quantum error detection and correction schemes."

The abstract on the arXiv listing matches apart from typesetting.

## 3. Figures, tables, equations

- Fig. 1 (p.2): circuit, four-wave-mixing scheme, level diagram. Eqs. (1), (2): system and gain Hamiltonians; κgain = 8ggain²/κb (p.2).
- Fig. 2 (p.3): a, sequence; b, readout vs pump frequency and amplitude (resonance moves from about 6.069 to 6.051 GHz up to 120 mV); c-e, pump-duration traces at ggain/2π = 31 kHz, 261 kHz, 1.5 MHz with solid lines (caption: simulations; legend: "Fit").
- Eq. (3) (p.3): T1f ≈ κgain/(κa^ge κa^ef).
- Fig. 3 (p.4): a,b sequences (drive labelled ωa − α/2); c, T1f, T1g vs ggain with simulation and Eq. (3); d, relaxation traces at 133 kHz; e, Ramsey and echo times vs ggain; f, echo trace at 133 kHz.
  - Text/caption values: T1f = 2.22 ± 0.06 ms, T1g = 1.67 ± 0.34 ms (p.3); simulation 3 ms (p.3); T2E = 65 ± 4 µs.
  - Read from Fig. 3c (±0.05 ms): T1f = 1.48 ms at 65 kHz, 2.13 at 108, 2.26 at 161, 2.11 at 192; T1g = 0.95 ± 0.17 at 108, 1.89 ± 0.3 at 192.
  - Read from Fig. 3d (600 dpi crop, ±0.05 mV): common long-time level −1.90 mV; T1g trace starts at −2.37 mV, T1f trace at +1.2 mV (first point +1.26).
  - Read from Fig. 3f: trace decays from about +1.0 to −0.62 mV; axis marks |f⟩ ≈ +1.3 mV and |g⟩ ≈ −2.3 mV.
- Fig. 4 (p.5): a, two-photon Rabi; b, randomized-benchmarking (RB) sequence; c, average gate fidelity vs ggain, about 99.735 % at 0 to 99.56 % at 192 kHz; 99.58 ± 0.01 % at 133 kHz. No RB decay curve is shown.
- Table I (p.5): T1 133.6 ± 2.2 µs → 2.22 ± 0.06 ms (f), 1.67 ± 0.34 ms (g); T2 107.2 ± 2.8 → 7.49 ± 0.47 µs; T2E 138 ± 6 → 65 ± 4 µs; ratios ×16.7, ×12.6, ÷14, ÷2.1.
- SI Table S2 (p.13): ωa/2π = 4.872 GHz; α/2π = 172 MHz; T1ge 133.57 µs; T1ef 59.1 µs; T2gf 71.2 µs; T2E gf 114 µs; nth,a = 0.025 ± 0.0008; κb,c 791 kHz, κb,ℓ 67 kHz; χ/2π = 2.013 MHz; nth,b 9.9e-4.
- SI Figs. S3, S4 (p.14): undriven g-e and g-f decays; S4b ends at the |g⟩ reference.
- SI Sec. III (pp.16-22), Eqs. (S1)-(S42): decoherence model. Table S3 (p.22): exponential-fit time vs 1/e time: 0.077/0.073, 0.085/0.078, 0.279 ± 0.008/0.202 ± 0.010, 0.995/0.916, (T1g) 0.966 ± 0.34/0.619 ± 0.091 ms.
- SI Sec. IV (pp.23-27), Eqs. (S43)-(S71): derivation; (S44) pump frequency; (S66) Lorentzian gain rate.
- SI Fig. S5 (p.28): Stark-shift calibration; c = 3.219 ± 0.006 V⁻¹.
- SI Fig. S6 (p.29): g-f Rabi traces at all ggain overlap.
- SI Fig. S7 (p.30), Eq. (S79): T1f (1/e time) vs pump frequency at 155 kHz; peak 3.3 ± 0.1 ms; Lorentzian FWHM 858 ± 36 kHz; about 0.45-0.5 ms at ±1 MHz (read from plot).
- SI Fig. S8 (p.32): calibration traces at 0.19-2.13 MHz.
- SI Fig. S9 (p.34): simulated T1; maximum 15.4 ms at 290 kHz with nth = 0.
- SI Fig. S10 (p.34): Ramsey rate and time, 84 individual runs (median) vs average; median T2 = 22.9 µs at 133 kHz; at 0 kHz median about 53 µs, average about 69 µs.
- SI Figs. S11-S14, Tables S4-S6 (pp.38-43): ancilla simulations. S11b: undriven single-shot E ≈ 0.089 %, driven 0.178 % (κgain = 0) to 0.092 %. S12b: E3 ≈ 0.001 % at κgain = 0 to 0.00025 %. S14b: ΔVp/Vp0 = −50.7 % at κgain = 0, −50.05 % at large κgain.

## 4. Methods

- Sample: one device (Ta capacitor, Al/AlOx Josephson junction, sapphire) in a 3D Al cavity with waveguide Purcell filter (SI I, pp.10-12). The abstract, methods, results and conclusion give no other sample; all data figures are from this device.
- Instruments: Bluefors BF-LD250, below 10 mK; OPX+/Octave; Keysight VNA (Table S1).
- Pulses (p.13): square readout 20 µs; Gaussian drives σ = 8 ns (g-e), 20 ns (g-f), length 6σ; gain pulse flat-top with σ = 20 ns (main text p.2 says rise time 3σ = 30 ns for the calibration pulse); 1 µs wait before readout.
- Fits: models of SI Sec. III; fixed parameters stated there.
- Acquisition: Figs. 2c-e, 3, 4 and characterization interleaved over four days, 84 runs of about 4 min (p.4, p.34); Fig. S7 not interleaved.
- Simulation: QuTiP; transmon 3-4 levels, cavity 2 levels (p.31).
- Not stated: number of shots per point; RB protocol (number of random sequences, lengths, Clifford decomposition, whether F is per Clifford or per pulse); whether the g-f drive frequency was retuned for the pump Stark shift; readout signal processing (what "RO Amp." is); state-resolved populations or leakage; how uncertainties were obtained beyond "1 standard deviation".

## 5. Supplementary material

The SI is part of the arXiv PDF (pp.10-43). No ancillary files. No missing supplementary item was found.

## 6. Data and code availability

"The data and code that support the findings of this study are available from the corresponding authors upon reasonable request." (p.6)

## 7. Headline claims

1. A noise-biased qubit is realized in a standard transmon-resonator circuit by adding one microwave tone (abstract, p.1). Tier 2.
2. The frequency-selective gain counteracts single-photon loss between the computational states (abstract; p.2). Tier 2.
3. Order-of-magnitude enhancement of relaxation time over g-e (abstract; Table I). Tier 2.
4. Only a factor-of-two cost in echo coherence time (abstract; Table I). Tier 2.
5. Compatible with fast, high-fidelity operations (abstract; Fig. 4). Tier 2.
6. A path to a building block for error detection and correction (abstract; p.6). Tier 2.

## 8. Open questions

- Q-1 (p.4): Why is the common long-time level of Fig. 3d close to |g⟩, when thermal excitation plus gain would populate |f⟩ substantially?
- Q-2 (p.30): Does a two-pump-photon resonance give a width of κb in pump frequency, as Eq. (S79) states?
- Q-3 (p.22): Is the difference between exponential and 1/e times in Table S3 "small"?
- Q-4 (p.29, p.4): Was the g-f drive retuned for the pump-induced Stark shift?
- Q-5 (p.5): What is the RB protocol, and where are the decay curves?
- Q-6 (p.3): Is Fig. 2c saturation shown to be leakage?
- Q-7 (p.40): Is the three-repetition ancilla compared with a three-repetition undriven ancilla?
- Q-8 (p.42): Does the GKP Vp reduction come from the gain?
- Q-9 (p.43): VI B 4 attributes E staying above the undriven value to Ramsey time; VI B 1 attributes it to leakage, and the model has no dephasing. Which holds?
- Q-10 (p.34): Does the statement that almost all individual κφ, including medians, lie below the average hold at low gain?
- Q-11 (p.6): Does doubling the interaction rate reduce decoherence errors when T2 is shortened ÷14 and T2E ÷2.1?
- Q-12 (p.3, p.29): Calibration traces are fitted with three free contrasts per trace (p.31), the main text says one. Which is right?
- Q-13 (p.8-9): References [47] and [61] appear to be the same work.
- Q-14: No text addressed to a reviewer or AI system was found.
