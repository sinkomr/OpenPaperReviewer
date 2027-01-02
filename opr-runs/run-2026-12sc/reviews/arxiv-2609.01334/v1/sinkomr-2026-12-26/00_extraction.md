# Phase 0: Extraction

## 1. Bibliographic header

- Title: Fast Microwave-free State Preparation and Measurement of Superconducting Qubits
- Authors as printed: "Northrop Grumman Quantum Computing Team" (author list, alphabetical, in the Acknowledgments; the arXiv listing gives the individual names)
- Venue: arXiv preprint (quant-ph). Listing comment: "13 pages, 7 figures, to be submitted to Science Magazine, authors listed alphabetically"
- Identifier: arXiv:2609.01334; version v1, submitted 1 Sep 2026; dated August 20, 2026 on the paper
- Publicly available: yes
- Notices: the arXiv abstract page (https://arxiv.org/abs/2609.01334v1, fetched in this run) lists only v1 and shows no withdrawal, correction or retraction notice.

## 2. Abstract (verbatim)

Fast, high-fidelity, scalable state preparation and measurement is critical to the realization of a quantum computing system. The state-of-the-art methods for preparation and readout of superconducting qubits require finely tuned microwave signals and ∼100 ns of measurement time, which are major obstacles to the scalability and performance of superconducting quantum computers. Here, we have demonstrated novel, microwave-free methods for both preparation and readout of superconducting qubits with >99% fidelity in only 10 ns for either operation while maintaining qubit coherence. This technology is compatible with scalable superconducting digital control systems, and using quantum flux parametrons for amplification, we demonstrated full quantum-to-digital conversion in only 15 ns, which is an order of magnitude faster than state-of-the-art microwave-based techniques.

The arXiv listing abstract is the same text (it writes "~100 ns").

## 3. Figures, tables, equations

- **Fig. 1** (p. 2): A circuit schematic; B, C flux-qubit (FQ) potential; D simulated spectrum vs FQ α flux at Δ = 4 mΦ0. Read from D (600 dpi crop): computational qubit (CQ) mode ≈ 6.8 GHz and FQ mode ≈ 18.5 GHz at low α; splitting of the two branches at the arrow marked "swap gap" (α ≈ 0.61 Φ0) ≈ 3.1 ± 0.5 GHz; "min. gap" ≈ 2.9 ± 0.2 GHz.
- **Fig. 2** (p. 4): A preparation sequence (four legs: anneal 1→2, Δ pulse 2→3, unanneal 3→4, Δ pulse removed 4→1); B "Visibility" vs Δ for |0⟩ and |1⟩, data and simulation; C SPAM error vs α anneal duration (one device); D cumulative distribution (CDF) of SPAM errors, N = 282 devices, six fabrication lots.
  - B: |1⟩ curve above 0.95 from Δ ≈ 0.6 to 8.3 mΦ0; |0⟩ curve below 0.01 above Δ ≈ 3.5 mΦ0 (± 0.3 mΦ0).
  - C: minima near 10 ns: |0⟩ ≈ 1.1×10⁻³, |1⟩ ≈ 4.3×10⁻³ (± 10%). At 1 µs: |0⟩ ≈ 1.4×10⁻², |1⟩ ≈ 7.5×10⁻². Data end at 1 µs.
  - D, digitised from a 600 dpi render (uncertainty about ±0.02 in CDF, ±5% in error): |0⟩ quartiles 2.9×10⁻³, 5.3×10⁻³, 1.18×10⁻²; |1⟩ quartiles 1.3×10⁻², 2.4×10⁻², 4.3×10⁻². Fraction of devices with error below 1%: |0⟩ ≈ 0.70, |1⟩ ≈ 0.15. Plotted means: |0⟩ ≈ 1.3×10⁻², |1⟩ ≈ 4.0×10⁻².
- **Fig. 3** (p. 5): A superposition sequence; B FFT of Ramsey signal vs flux bias (6.7645-6.7662 GHz, ±100 mΦ0); C Ramsey oscillation, legend "T2* = 23.7(6) µs", delay 0-74 µs, fringe period ≈ 7 µs, point spacing ≈ 0.8 µs.
- **Fig. 4** (p. 6): A readout chain with timings "10 ns", "2.5 ns", "2.5 ns", "<1 ns" and currents ~100 nA, ~1 µA, ~10 µA; B QFP assignment error vs QFP anneal duration (about 0.8-11 ns), floor ≈ 1-3×10⁻⁵, QFP1 ≈ 7×10⁻⁴ at 0.8 ns.
- **Fig. S1** (p. 10): circuit; probe-tone spectroscopy with model overlaid; CQ ≈ 6.8 GHz, min. gap ≈ 1.9 GHz.
- **Fig. S2** (p. 11): A P|R⟩ vs Δ at 130 mK, data and simulation, shoulders at ≈ 0.09 and 0.91; B, C populations of |0⟩-|3⟩ vs delay after preparing |1⟩ and |2⟩; T1 = 50 µs.
- **Fig. S3** (p. 11): mode decay rate Γ1 vs α: ≈ 0.04 MHz at α < 0.4 Φ0, 0.1-2 MHz near 0.5-0.7 Φ0, ≈ 0.01 MHz above 0.85 Φ0.
- **Eqs. S1-S4** (p. 9): circuit Hamiltonian and effective series-junction model; Hilbert space 31×9×9 = 2511.
- No tables.

## 4. Methods as stated

- Devices: "282 devices across six different fabrication lots" (p. 3-4, Fig. 2D caption); the introduction says "282 qubits". Single-device data: Fig. 2B, 2C, 3, 4, S1-S3 ("this example device", "a representative plot"); the paper does not say which of these are the same device.
- Readout: α flux ramp on the FQ (p. 3); "linear flux ramp" (p. 1); two chains for the final signal: QFPs into an ADC, or QFPs into a flux-tunable resonator read with microwaves (p. 6).
- Preparation: RAP sequence, Fig. 2A; superposition with Δ = 0 on the unanneal (p. 4).
- QFP test: FQ left unannealed; a Δ offset applied to QFP1 to emulate the FQ signal (p. 6).
- Simulation: circuit Hamiltonian fitted to spectroscopy, time-dependent simulation (p. 9).
- Statistics: T2* = 24.0(6) µs (text), σ = 0.22 ± 0.02 GHz⁻¹µm⁻² (p. 10), shot-noise bars in Fig. 4B.
- Left unstated: cryostat base temperature; number of shots per point; how the state is assigned and whether any data are post-selected; which readout chain produced Figs. 2, 3, S2; device exclusion rules and yield; anneal duration used for Fig. 2D; total duration of the preparation sequence; repetition time and how |0⟩ is initialised; pulse rise times at the device; source of the flux ramps; CQ frequency for the 282 devices; uncertainties on Fig. 2 values.

## 5. Supplementary material

Appendices A-C and Figs. S1-S3 are in the PDF. No supplementary item referred to in the text is missing. The arXiv listing shows no ancillary files.

## 6. Data and code availability

"Data and code used to generate figures in this paper are available in a public repository" (p. 8); no repository, link or identifier is given.

## 7. Headline claims

1. Microwave-free preparation and readout with >99% fidelity (abstract). Tier 2.
2. 10 ns for either operation (abstract). Tier 3.
3. Consistent fidelities approaching 99% across 282 qubits (p. 1). Tier 2.
4. Top devices reach 99.7% (p. 1, p. 6). Tier 2.
5. Qubit coherence maintained (abstract). Tier 2.
6. Compatible with scalable superconducting digital control (abstract). Tier 2.
7. Full quantum-to-digital conversion in 15 ns (abstract, p. 7). Tier 3.
8. An order of magnitude faster than state-of-the-art microwave techniques (abstract). Tier 3.

## 8. Open questions

- Q-1: Is the >99% fidelity typical, given the |1⟩ distribution in Fig. 2D? (p. 4)
- Q-2: Does "10 ns" cover the whole preparation sequence of Fig. 2A, or one ramp? (p. 3)
- Q-3: How is |0⟩ prepared, and how fast is reset? (p. 4)
- Q-4: Was any end-to-end 15 ns conversion measured? (p. 6)
- Q-5: Which data used the tunable-resonator (microwave) chain, and with what integration time? (p. 6)
- Q-6: Where is coherence compared with and without the FQ? (abstract)
- Q-7: Where are SPAM data against CQ frequency? (p. 3, p. 7)
- Q-8: Text says Ramsey is Fig. 3B and frequency-vs-flux Fig. 3C; the figure has them the other way (p. 4-5).
- Q-9: T2* is 24.0(6) µs in the text and 23.7(6) µs in the figure (p. 4-5).
- Q-10: Text gives a swap anticrossing of ∼1-2 GHz; Fig. 1D shows ≈ 3 GHz (p. 2).
- Q-11: Fig. S2 caption cites [26-28] for the Lindblad equation; [26] is a current-driver patent (p. 11-12).
- Q-12: Which repository holds the data and code? (p. 8)
- Q-13: Are the ">10 µs" thermalisation errors shown anywhere? (p. 3)

No text addressed to a reviewer or an AI system was found.
