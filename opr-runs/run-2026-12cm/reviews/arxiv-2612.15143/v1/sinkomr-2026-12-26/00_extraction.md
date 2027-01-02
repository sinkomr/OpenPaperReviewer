# Phase 0: Extraction

## 1. Bibliographic header

- Title: A Vertically Stacked Semiconductor Spin Qubit Array
- Authors as printed: Dario Denora, Pietro Borghi, Marion Bassi, Naoual El Yazidi, Michèle Jakob, Lucas E. A. Stehouwer, Setareh Kazemzadeh, Giordano Scappucci, Stefano Bosco, Menno Veldhorst
- Server: arXiv (cond-mat.mes-hall), arXiv:2612.15143v1, dated 9 December 2026; publicly available
- Notices on the landing page (https://arxiv.org/abs/2612.15143v1), checked in this run: none; v1 only; no ancillary files
- Scope check: experimental (new measurements on a fabricated device), so reviewed

## 2. Abstract (verbatim; the listing abstract is the same)

"High qubit connectivity is essential for quantum computation, but semiconductor spin qubits have so far been limited to a single plane, which restricts their connectivity and routing paths. Here, we demonstrate that spin qubits can also be vertically integrated and routed between planes. To this end, we realize an addressable bilayer hole spin qubit array in a strained germanium double quantum well. Pauli spin blockade between vertically stacked dots provides vertical single-spin initialization and readout. We show coherent shuttling within and between layers and obtain single-qubit gate fidelities of 99% at every site. We measure and model the g-tensors and find that they depend on the layer and on the charge occupation, which we propose as knobs to locally engineer qubit properties. These results motivate three-dimensional spin qubit architectures for high-connectivity quantum circuits compatible with semiconductor manufacturing."

## 3. Figures, tables and equations

- Fig. 1 (p. 2): device, stack, charge stability of the 2×2 vertical array, vertical PSB detuning map and histogram (readout point ε4L = -15 mV).
- Fig. 2 (p. 4): a-l intra- and inter-layer shuttling (Ramsey, EDSR); m-o exchange fingerprints; p exchange vs virtual barrier, J43 16.7 mV/dec, JL43 14.5 mV/dec.
- Fig. 3 (p. 5): a-d g-tensor anisotropy; e table (gx, gy, gz, Δθ, Δϕ): D3 0.184(1), 0.270(1), 6.821(23), 0.593(9)°, 101.7(3)°; D3L 0.124, 0.339(1), 10.545(20), 0.700(3)°, 119.61(11)°; D4 0.152(1), 0.297(1), 6.877(29), 0.862(11)°, 90.4(3)°; D4L 0.120(2), 0.343(1), 10.59(3), 0.858(5)°, 105.83(15)°. f-i: T2* = 7.6(5), 10.42(24), 3.64(14), 9.78(27) µs; FC = 0.990(1), 0.981(1), 0.995(1), 0.982(1) (D3, D4, D3L, D4L). Caption: 20 mT, θ = 90.75°, ϕ = -30°.
- Fig. 4 (p. 6): a-d g-tensors of D1-D4 at N = 1, 3, 5; e D4L (1h) with D4 (3h, 5h); f, g misalignment angle β maps; h model, orbital weights s 96%, px 96%, py 88%.
- Table I (p. 12): layers of the virtualization scheme.
- Table S1, S2 (p. 15): inverted virtual-gate matrices; X_ij and XL_ij drive the same physical barriers.
- Fig. S1-S5 (pp. 17-21): shuttling diagrams, pre-shuttling points, spectator Ramsey, ramp-time calibrations (intra > 100 ns adiabatic; inter: three regimes, 100 and 560 ns).
- Fig. S6 (p. 23): intra-layer exchange spectroscopy (not at the same settings as Fig. 2).
- Fig. S7, S8 (pp. 24-25): inter-layer exchange: shifts 41(20), -7(23) kHz at symmetry point; J/h = 1.212(5) MHz at ε4L = -12.1 mV.
- Fig. S9-S11 (pp. 26-29): vertical PSB ramp times, parity histograms (four states, (1,1)), occupancy: contrast 0.850(22), 0.536(29), 0.39(4).
- Fig. S12, S13 (pp. 30-31): Rabi and Hahn echo.
- Table S3 (p. 32): fL 63.32, 54.49, 84.35, 72.58 MHz; fR 0.2044, 0.3753, 0.6528, 0.1445 MHz; AD 12, 12, 5, 15 mV; drive gate P3, P4, B23, B23; T2H 12.04, 40(8), 20.10, 53(6) µs; Fg 99.47(8), 98.99(3), 99.72(2), 99.03(6) % (D3, D4, D3L, D4L).
- Fig. S14, Table S4 (pp. 33-34): EDSR spectra and G matrices.
- Fig. S15, Tables S5-S9 (pp. 34-36): occupancy and neighbour dependence. D4 alone at 1h, 3h, 5h, 7h (Table S6): Δϕ 114.0, 171.9, 96.3, 172.0°. Table S8 (D4 vs D3 loading): Δϕ 89.5, 88.5, 87.5°. Table S9 (Fig. 4 data) D4: Δϕ 164(6), 136.3, 53.69°.
- Eqs. (S12) (p. 36-37): β from the symmetric square roots of G.
- Fig. S16-S20, Table S10 (pp. 38-48): microscopic model; 14 parameters against 9 measured quantities for D3/D3L.

## 4. Methods

- Sample (p. 11): one device; Ge/SiGe double quantum well, 16 nm lower well, 10 nm SiGe barrier, 10 nm upper well, 55 nm SiGe spacer; nominally identical heterostructure to Ref. [29]. Gates: three Ti/Pd layers. Fig. 1 SEM shows a nominally identical device.
- Sample list across sections: abstract "bilayer hole spin qubit array"; main text "rightmost 2×2 vertical dots" (D3, D4, D3L, D4L); Fig. 4 and SI 6 also use upper dots D1, D2.
- Setup: Bluefors LD400, about 12 mK; 20 mT vector magnet; Qblox QCM/QRM; RF single-hole transistors.
- Coherence and RB (SI 5, pp. 28-32): 20 mT at θ = 90.75°, ϕ = -30°; vertical PSB on D4-D4L; D3, D3L by shuttling (50 ns and 300 ns ramps). Ramsey 600 shots × 8; Hahn 600 × 8; RB 10 random sequences × 400 shots, NCliff 1 to 1024, primitives {I, Xπ/2, Zπ/2}, 1.875 per Clifford.
- g-tensor (SI 6, p. 33): four field sweeps per dot; six-component G fit; 20 µs chirp.
- Left unstated: number of devices or cooldowns measured; how RB recovery and Z gates are implemented (physical or virtual); uncertainty from readout threshold choice; drive frequencies and amplitudes used in the RB runs.

## 5. Supplementary material

Supplied in the same PDF (pp. 13-50). Supplementary Video 1 (charge stability frames) is referred to and said to be provided; it is not in the arXiv listing; it was not viewed (it is in the Zenodo record according to that record's file list).

## 6. Data and code availability

"The raw data and analysis supporting the findings of this study are openly available in a Zenodo repository: https://doi.org/10.5281/zenodo.24971196." The record exists (version 1.0.2, data and code). In this review, eight Figure 3 data files were read with h5py; the authors' analysis package was not installed or run.

## 7. Headline claims

1. Spin qubits can be vertically integrated and routed between planes (abstract) - tier 3.
2. An addressable bilayer hole spin qubit array in a Ge double quantum well (abstract) - tier 2.
3. Vertical PSB provides initialization and readout (abstract) - tier 2.
4. Coherent shuttling within and between layers (abstract) - tier 3.
5. Single-qubit gate fidelities of 99% at every site (abstract) - tier 2.
6. g-tensors depend on the layer (abstract) - tier 2.
7. g-tensors depend on charge occupation (abstract) - tier 2.
8. Occupancy tuning is a hardware-efficient, independent control of g-tensor anisotropy (Sec. IV) - tier 3.
9. "semiconductor spin qubits have so far been limited to a single plane" (abstract) - tier 3.

## 8. Open questions

- Q-1: Does the {I, Xπ/2, Zπ/2} primitive set give 1.875 primitives per Clifford? (p. 32)
- Q-2: Were all RB and Ramsey data taken at the same voltage and field, as SI 5 states? (p. 28)
- Q-3: What new does this paper add over Ref. [29] on inter-well shuttling and coherent control? (p. 1)
- Q-4: Are upper and lower exchange "independently" tunable if both virtual barriers drive the same electrodes? (p. 5, p. 15)
- Q-5: How large is the DC-voltage dependence of Δϕ compared with the occupancy dependence? (Tables S6, S8, S9; Fig. 3e)
- Q-6: Is weaker confinement the cause of larger gz in the lower layer, given one heterostructure? (p. 6)
- Q-7: Is β up to 42° "approaching 45°" for an in-plane field, when the in-plane maximum is 39.5°? (p. 7, p. 37)
- Q-8: Does parity readout hold at 3 and 5 holes for all four states? (p. 29)
- Q-9: What fraction of spins is transferred in inter-layer shuttling? (p. 21-22)
- Q-10: Are T2*, gate fidelity and drive measured at 3 and 5 holes? (Sec. IV)
