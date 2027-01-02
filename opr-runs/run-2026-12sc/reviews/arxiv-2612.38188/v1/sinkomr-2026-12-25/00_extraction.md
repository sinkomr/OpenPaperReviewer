# Phase 0: Extraction

## 1. Bibliographic header
- Title: Demountable microwave links between multiqubit superconducting processors
- Authors (as printed): Shun Hu, Bo Ren, Yu Yan, Zhaohua Yang, Shichuan Xue, Zhida Zhang, Zhongcheng Xiang, Zhihui Peng, Dongning Zheng, Xiang Fu, Mingtang Deng
- Server: arXiv:2612.38188v1 [quant-ph], 23 Dec 2026 (paper dated 24 Dec 2026). Publicly available, 13 pages.
- Landing page https://arxiv.org/abs/2612.38188v1 opened: one version, no withdrawal notice, no ancillary files.

## 2. Abstract (verbatim)
"Demountable links could simplify module replacement in superconducting processors, but their joints can introduce additional loss compared with fixed all-superconducting links. Understanding how to operate such loss-dominated channels is therefore important for practical modular architectures. Here we built demountable microwave links between multiqubit superconducting processors. The joints in this implementation contain normal-metal components, making the channel lossy. We performed and compared double-swap, resonant hybrid, and detuned hybrid transfer protocols through the lossy channels. Detuning both qubits from the bus reduces its occupation and increases the maximum transfer efficiency relative to resonant hybrid operation, at the cost of a longer gate. A three-state model reproduces the measured transfer maps and explains the competition between reduced bus-induced loss and the additional qubit relaxation accumulated during the longer gate. In the relaxation-only limit, the model also determines the gain boundary, onset, and gate-time cost for detuning-enhanced transfer. These results quantify the loss penalty of the present joints and provide experimentally grounded guidance for protocol selection in demountable and other loss-dominated quantum interconnects."

## 3. Figures, tables, equations
- Fig. 1 (p.2): rendering, package, PCB-connector joint (normal metal), two modules with four 52.5 cm Al cables, circuit.
- Fig. 2 (p.3): (a)-(d) spectroscopy, modes n=17-19 spaced about 213 MHz, splittings 11.7, 6.4, 3.0 MHz; (e)-(h) g from vacuum Rabi, up to 20.8 MHz, -2.8 MHz; (i),(j) T1,bus = 140 ns, T2*,bus = 235 ns; (k) double swap, PR first maximum 0.53 at ton,a = 24 ns (read 0.53 ± 0.02), unload fixed 72 ns, ga/2pi = 12.1, gb/2pi = 3.9 MHz; (l) resonant hybrid, maximum about 0.66 ± 0.02 near 90 ns, geff/2pi = 5.61 MHz.
- Fig. 3 (p.4): (a),(c) measured and model PR(Delta, tau), Delta/2pi within ±48 MHz; (b) cuts at 0, +18, -36 MHz; (d) max PR per detuning: 0.735 at 0; 0.787-0.788 at +18, +24; 0.785 at +27; about 0.54 at -24; about 0.43 at -36; about 0.73 at +36 (± 0.01, from the 300 dpi crop); (e),(g) P' maps; (f) resonance decomposition; (h) time-averaged P', Lorentzian HWHM 10.9 MHz, peak about 0.65.
- Fig. 4 (p.5): relaxation-only model; (d) F(r); (e) gain boundary; (f) onset; device point kappa/geff = 0.19, gamma1/kappa = 0.016.
- Eq. (1),(2): Hamiltonian and Lindblad equation (bus dephasing omitted). Eq. (3): r.
- Table S1 (p.8): Qa 4.313 GHz, T1 7.499 us, T2* 897 ns; Qb 4.193 GHz, T1 13.091 us, T2* 373.9 ns; bus 4.129 GHz, 140.2 ns, 234.5 ns.
- SM S3 (p.12): g/2pi = 4.181 MHz, geff/2pi = 5.913 MHz, T1,bus = 140 ns, gamma1 = 1/(8.9 us), Tphi(0) = 183.5 ns fitted with offset 0.03208; "for each remaining detuning gamma_phi was chosen to match the measured maximum PR". The other fitted gamma_phi values are not reported.
- SM S4 (p.13): boundary gamma1/kappa = 0.025; r_on = 12.9.

## 4. Methods
- Samples: two chips of 60 frequency-tunable transmons (10 x 6) each; four cables installed; one link (Qa, Qb) characterised. Sample list: abstract "multiqubit superconducting processors"; p.2 "two separate chips", "one of the four links as an example"; p.5 "two 60-qubit processors ... one link". Figures show data for one link only.
- Joint: waveguide wire-bonded to PCB; PCB bonded to CSMP push-on connectors with silver-filled epoxy; connector and PCB metal normal.
- Protocols: double swap, resonant hybrid, detuned hybrid; flat-top gmon pulses; hybrid edges 16 ns; 5120 averages at 3 ns steps (Fig. 2l), 1024 averages at 20 ns steps (Fig. 3).
- Fits: SM S1.6, S1.7, S3.
- Unstated: readout assignment correction for the transfer populations; number of cooldowns; any disconnect and reconnect between measurements; qubit maximum frequencies; fitted gamma_phi(Delta); why the double swap used unequal couplings.

## 5. Supplementary material
Included in the PDF (Secs. S1-S4). Referred to but not available: the "data package" (raw data, fit details, fit code).

## 6. Data and code availability
"openly available in [repository name] at [DOI]" (placeholders, p.6).

## 7. Headline claims
| Claim | Location | Tier |
|---|---|---|
| Demountable links between multiqubit processors built | Abstract | 2 |
| Normal-metal joints make the channel lossy | Abstract | 2 |
| Detuning increases maximum transfer efficiency | Abstract, p.4 | 2 |
| Enhancement arises from reduced bus participation | p.4, abstract | 2 |
| Model reproduces maps | Abstract | 1 |
| Model explains competition of bus loss and qubit relaxation | Abstract | 2 |
| Model determines boundary, onset, cost (relaxation only) | Abstract | 1 |
| Results quantify joint loss penalty and give protocol guidance | Abstract | 2 |
| Feasibility of demountable connectivity established | Conclusion | 2 |

## 8. Open questions
- Q-1: Were the cables ever disconnected and reconnected, and did the channel change? (p.1-2)
- Q-2: What fraction of the loss comes from the normal-metal parts? (p.3)
- Q-3: What are the fitted Tphi values at each detuning? (p.12)
- Q-4: Why is the transfer asymmetric in the sign of Delta when the model is symmetric? (Fig. 3)
- Q-5: Why do the resonant maxima differ (0.66, 0.735) between two scans? (p.8)
- Q-6: What uncertainty do the maximum PR values carry? (Fig. 3d)
- Q-7: How does "one-pass loss 1.6%" compare with the value in Ref. [7]? (p.3)
- Q-8: Where is the data repository? (p.6)
No text addressed to a reviewer or AI system was found.
