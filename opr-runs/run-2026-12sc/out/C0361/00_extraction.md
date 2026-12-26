# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A scalable edge-pass Purcell filter for high-fidelity readout of superconducting qubits
- **Authors (as printed):** Xudong Liao, Yuan Li, Sainan Huai, Shuyi Pan, Zhenxing Zhang, Zhiwen Zong, Kunliang Bu, Yulei Ye, Wen Zheng, Xinsheng Tan, Yang Yu, Xiaopei Yang, Tianqi Cai, Shengyu Zhang
- **Venue / identifier:** arXiv:2608.13627v1 [quant-ph], submitted 13 Aug 2026; publicly available.
- **Notices:** none found on https://arxiv.org/abs/2608.13627v1 (only v1 listed). No ancillary files.
- **Scope check (batch):** experimental paper with new measurements (S21, readout, randomized benchmarking, T1, reset). Review proceeds.

## 2. Abstract (verbatim; the arXiv listing matches)

"High-fidelity readout with strong Purcell protection of qubit coherence is essential for scalable superconducting quantum processors, yet the finite passband and sizable footprint of conventional band-pass Purcell filters make them hard to scale. Here we introduce a scalable edge-pass Purcell filter that separates the readout band from the protected qubit band by a single transmission edge, freeing the readout resonators from bandwidth constraint. Depending on whether the transmitting band lies above or below the cutoff, the compact network is realized as a high-pass filter (HPF) or a low-pass filter (LPF). The HPF reaches an average readout fidelity of 99.46(4)% (up to 99.56%) with a 150-ns pulse, and the LPF reaches 99.49(3)% (up to 99.57%) with a 130-ns pulse. The average single-qubit gate fidelities are 99.94% (HPF) and 99.93% (LPF). Relative to the filter-free Purcell limit, the filters substantially extend the qubit lifetime, and the Purcell protection deepens at higher filter order. In addition, an intrinsic dissipation mode of the filter offers a qubit-reset channel. This leads to a compact architecture that unifies fast, high-fidelity readout, Purcell protection, and effective reset within a single filter for large-scale fault-tolerant quantum computation."

## 3. Figures, tables, equations

Plot readings were made from 300 dpi crops.

- **Fig. 1 (p. 2):** schematics, micrographs, SEM, measured and finite-element S21 of the 11-order HPF and LPF. Measured passband sits at about +5 to +20 dB, simulation at 0 dB (not normalized to the same reference). HPF: measured edge about 6.45 ± 0.05 GHz, simulated about 6.55 ± 0.05 GHz; measured floor below 6 GHz about -40 to -55 dB, simulation falls to about -100 dB; dissipation peak measured 6.00, simulated 6.08 GHz (± 0.03). LPF: edge about 5.05-5.15 GHz; dissipation peak 5.77 ± 0.03 GHz.
- **Eq. (1) (p. 2):** C_k^h = 1/(Z0 ω_c g_k), L_k^h = Z0/(ω_c g_k).
- **Eq. (2) (p. 3):** C_k^l = Z0 g_k/ω_c, L_k^l = g_k/(Z0 ω_c).
- **Fig. 2 (p. 3):** (a) sequence with X01 and X12; LPF has a resonator reset first. (b,e) IQ scatter. (c,f) histograms, "Fidelity=99.56%" (HPF), "99.57%" (LPF). (d,g) RB of H1-H3, L1-L3 up to 2000 Cliffords; "Average Fidelity=99.94%" / "99.93%".
- **Fig. 3(a) (p. 4):** planar chip with the 11-order HPF, three tunable qubits H1-H3 and two fixed-frequency qubits; chip label reads "11TH-FILTER".
- **Fig. 3(b):** mean T1 over five qubits: order 5: 35 ± 4; 7: 38 ± 5; 9: 47 ± 7; 11: 60 ± 4 µs (read ± 1 µs; bars undefined).
- **Fig. 3(c):** box plots. Median T1: H1 66, H2 60, H3 60, L1 30.5, L2 24, L3 30 µs; Eq. (3) bars: 7, 9.5, 22, 7, 7.5, 29 µs (± 1 µs). L3 lower quartile about 27 µs, below its bar.
- **Fig. 3(d,e):** simulated S21, orders 5-13; HPF edge 6.3 GHz, dissipation peak near 5.7 GHz; LPF edge 5.0 GHz, peak near 5.9 GHz.
- **Fig. 3(f,g):** simulated T1 limits. HPF at 4.9 GHz (read ± 0.3 decade): 5-order about 1e3 µs, 7-order about 2e4, 9-order about 3e5, 11-order about 2e6; no filter about 10 µs.
- **Eq. (3) (p. 5):** T1(no filter) = Δ_qr²/(κ_r g_qr²). κ_r/2π = 6.85, 5.58, 2.58 MHz (H1-H3) and 10.00, 12.61, 3.00 MHz (L1-L3). g_qr not given.
- **Eq. (4) (p. 5):** T1(Purcell) = C_q/Re[Y_q(ω_q)].
- **Fig. 4(a) (p. 5):** LPF, population against qubit frequency (4.1-6.1 GHz) and delay; fitted T1 about 30 µs from 5.1 to 6.1 GHz, dips at about 4.57 and 5.76 GHz (lowest point about 0.02 µs); "Qubit" line near 6.09 GHz.
- **Fig. 4(b,c):** reset scans; star at about 0.2 µs (resonator) and 8.5 µs (dissipation mode); (c) shows fringes at short times on resonance.
- **Fig. 4(d):** proposed architecture (drawing).
- **Table I (p. 7):** g_k for orders 5-13.
- **Fig. S1 (p. 10):** measurement chain.
- **Fig. S2 (p. 11):** simulated dissipation mode against feedline length and position; 5.70 GHz (HPF) and 5.87 GHz (LPF) at 5 mm.
- **Fig. S3 (p. 12):** simulated one- against two-section 13-order filters.
- **Fig. S4 (p. 12):** simulated asymmetric filters; T1 maps (µs). HPF at 0.1 mm: (5,5) 3.61e2, (7,7) 8.03e3, (9,9) 1.14e5, (11,11) 1.02e6, (9,5) 3.25e2, (5,9) 5.83e3, (5,13) 4.45e3. LPF at 0.1 mm, row m = 5: 31.8, 40.9, 36.4, 43.9, 45.6.

## 4. Methods

- **Devices:** "three chips were fabricated and measured (see the Methods for the detailed fabrication procedure): a planar HPF (P-HPF) hosting 5 to 11-order filters, and flip-chip HPF (F-HPF) and LPF (F-LPF) chips hosting 11 to 13-order filters." (p. 2). Fig. 3(a) shows the 11-order feedline; p. 4 says the P-HPF chip carries the 5- to 11-order filters. Abstract and conclusions name no chips. Data shown: F-HPF/F-LPF 11-order (Figs. 1, 2, 4 LPF), P-HPF 5-11 order (Fig. 3b), P-HPF 11-order H1-H3 (Fig. 3c). No 13-order data.
- **Materials:** 200 nm α-Ta on sapphire; Manhattan junctions; lift-off airbridges; 9 µm indium bumps (p. 7).
- **Frequencies:** HPF cutoff "≈ 6.5 GHz", resonators 6.7-6.9 GHz, maximum qubit near 4.9 GHz; LPF cutoff 5 GHz, resonators 4.5-4.7 GHz, maximum qubit near 6.3 GHz; feedline about 5 mm (pp. 2-3). Section on simulations uses 6.3 GHz for the HPF cutoff (p. 5).
- **Filters:** Chebyshev type-I, 0.5 dB ripple (p. 6).
- **Readout:** JPA, multilevel protocol; F = ½[P(0|g) + P(1|e)]; 150 ns (HPF), 130 ns (LPF).
- **Gates:** Clifford randomized benchmarking.
- **Modelling:** finite element (S21), black-box quantization with substrate loss (T1 limits).
- **Left unstated:** number of shots; number of qubits in the fidelity averages; meaning of the (4) and (3) uncertainties; integration window; how |2⟩ outcomes are assigned; gate length; whether 99.9% is per Clifford or per physical gate; g_qr; qubit frequencies at which T1 and fidelities were taken; meaning of Fig. 3(b) error bars and Fig. 3(c) sample counts; substrate loss value; S21 normalization; reset residual populations; device footprint.

## 5. Supplementary material

Supplied in the same PDF (Sec. I-III, Figs. S1-S4). Nothing referred to is missing.

## 6. Data and code availability

Data and simulation code available from the corresponding authors on request.

## 7. Headline claims

1. Introduction of a scalable edge-pass filter separating the bands by one edge (abstract; tier 2).
2. Resonators freed from bandwidth constraint (abstract; tier 2).
3. HPF readout fidelity 99.46(4)% in 150 ns (abstract; tier 2).
4. LPF readout fidelity 99.49(3)% in 130 ns (abstract; tier 2).
5. Gate fidelities 99.94%, 99.93% (abstract; tier 1).
6. Lifetime substantially extended against the filter-free Purcell limit (abstract; tier 2).
7. Protection deepens with order (abstract; tier 2).
8. Dissipation mode offers a reset channel (abstract; tier 2).
9. Compact architecture unifying readout, protection and reset (abstract; tier 2).

## 8. Open questions

- Q-1 Does Eq. (2) have the right dimensions? (p. 3)
- Q-2 Does the measured rise of T1 with order agree in size with the simulated T1 limits? (pp. 4-6)
- Q-3 Is filter order the only variable across the four order groups? Are they separate dies? (p. 4; Phase 7: no, pp. 2 and 4 put them on one P-HPF chip)
- Q-4 Do all six qubits of Fig. 3(c) clearly exceed their filter-free limit? (p. 4)
- Q-5 Where does the LPF dissipation mode sit relative to the LPF qubit tuning range? (pp. 3, 5)
- Q-6 Over what readout bandwidth was the filter tested, and how uniform is κ_r? (pp. 3, 5)
- Q-7 What footprint comparison supports "substantially more compact"? (p. 3)
- Q-8 HPF readout data come from the flip-chip and T1 data from the planar chip, both labelled H1-H3: are these different qubits? (pp. 2-4)
- Q-9 Why is the HPF cutoff 6.5 GHz in the design text and 6.3 GHz in the simulations? (pp. 2, 5)
- Q-10 What are the reset residual populations? (p. 6)
- Q-11 How does the design differ from the high-pass line of Ref. [39] and the filter of Ref. [40]? (p. 1)
- Q-12 Does the simulated T1 limit grow with m + n in Fig. S4, as stated? (p. 12)
