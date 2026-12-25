# Phase 0: Extraction

## 1. Bibliographic header

- Title: Programmable memristive circuits for reconfigurable collective pseudomagnetic ordering, transport, and learning
- Authors (as printed): Sichang Qiu, Yuxin Jiang, Yongchao Wu, Peng Han, Xinxin Gao, Zekun Huang, Ce Shang, Ronny Thomale, Tie Jun Cui, Shuo Liu
- Server: arXiv, cond-mat.mtrl-sci; identifier arXiv:2610.15346; version v1 (submitted 11 Oct 2026; page dated 14 Oct 2026); 35 pages, 6 figures; public.
- Notices: none found on https://arxiv.org/abs/2610.15346v1 (no correction, withdrawal or comment beyond page count).

## 2. Abstract (verbatim)

"Programmable hardware typically uses fixed architectures, whereas complex physical systems obtain diverse behavior by connecting reusable local elements through different interaction rules. Memristive devices combine writable states with nonlinear dynamics, but translating these local properties into reconfigurable collective order and symmetry-governed transport remains challenging. Here we develop modular circuits configured through programmable connections between identical memristive units. Experiments establish binary conductance states as Ising-type pseudospins and show that signed feedback between units selects uniform or staggered pseudospin order. Circuit-model simulations then examine controllable domain-wall motion and pattern recovery. A symmetry encoder combines measured conductance patterns with sublattice labels and a selected symmetry rule to configure a fixed transport layer, implementing circuit analogs of ferromagnetic, antiferromagnetic, and altermagnetic transport symmetries. Although the antiferromagnetic and altermagnetic encodings share a compensated pattern, their distinct voltage spreading illustrates how programmed circuit symmetry affects transport. Device-calibrated simulations show that memristive dynamics generates history-dependent features for reservoir computing. By separating local memory from programmable interactions, symmetry encoding and task-specific readout, this architecture provides a modular route from device dynamics to collective order, symmetry-dependent transport, and learning."

The listing abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 4): schematic of the platform. The I-V sketch axis is labelled "Current (A)".
- Fig. 2 (p. 8): a, threshold-programming block diagram; b, photograph of one circuit-board unit; c, measured I-V loop, current axis "×10^-2", no unit printed, V_in from -5 to 5; high branch reaches about 4.5×10^-2 at +5, low branch about 0.7×10^-2 (±0.3×10^-2); d,f, feedback schematics; e,g, x(t) traces for xi = +1, -1, saturating at ±1 by about 45 ± 5 µs (text: numerical integration of Eq. 3); h, 40-site ring with 12-site minority domain; i, annihilation probability vs g_U (0.2-2.25) and R_pin/R_NN (1-4), boundary at g_U ≈ 0.75, 1.17, 1.75 (±0.08) for ratios 1.5, 2, 4; j,k, trajectories (annihilated by about 1.3 cycles; pinned).
- Fig. 3 (p. 11, simulation): a, uniform/staggered probabilities vs R_U; b, bootstrap of R_U*: median about 1365 ohm, 95% about 1356-1374.5 ohm; c, final states; d, shared recovery reliability map; e, R_U = 1410 ohm: uniform about 0.98-1.0 for k = 0-18; staggered about 1.0 for k = 0-10, 0.0 for k = 11-18; f,g, 8-flip examples.
- Fig. 4 (p. 16): a,e,i, lattices; b,f,j, TB bands; c,g,k, constant-energy contours; d,h,l, spectra reconstructed from measured impedance matrices (λ in mS). Read from panels cropped at 500 dpi (±0.05 mS): d (FM) branches at Γ 0.05 and 0.47, at X 1.00 and 1.12, M 5.00 and 5.12, Y 4.20 and 4.32; h (AFM) Γ 0.12 and 0.52, X-M-Y single line (1.12, 5.12, 4.32); l (AM) Γ 0.12 and 0.52, X 1.12 and 4.32, M 5.12, Y 1.12 and 4.32. f: the two low AFM TB bands overlap at Γ; b: the two low FM TB bands are separated by about 4 energy units at Γ.
- Fig. 5 (p. 18): input maps (uniform; checkerboard), selector table (FM: Q = m, P = m·eta; AFM: Q = m·eta, P = m·eta; AM: Q = m, P = m·eta), measured voltage maps for A and B injection and polar lobes. Colour bars "max/min" with no values. FM and AFM: both injections spread along the anti-diagonal. AM: A along the anti-diagonal, B along the diagonal.
- Fig. 6 (p. 20, simulation): confusion matrix; test accuracy ON-120 93.11, OFF-120 11.43, PCA-120 92.14, RP-120 91.31, RAW-324 92.35 (%); e, final currents about 2.5-4.5 mA; i, accuracy vs reservoir size.
- Eqs. 1-2 pseudospin and threshold rule (p. 4-5); Eqs. 3-5 feedback dynamics and growth rate (p. 6-7); Eq. 6 collective channel (p. 9); Eqs. 7-8 2D model (p. 10); Eqs. 9-16 TB model and symmetries (p. 13-14); Eqs. 17-20 encoding rules (p. 15); Eqs. 21-25 (p. 22-23); Eqs. 26-45 (p. 23-25); Eqs. 46-53 transport reconstruction (p. 27-28); Eqs. 54-62 reservoir (p. 28-30).

## 4. Methods

Stated (p. 22-31): unit driven with 1 kHz, 10 Vpp sine (Tektronix AFG31102), SIGLENT SPD3303C supply, Tektronix 3 Series oscilloscope, current from an AD844 voltage-to-current stage; R_in = 1 kohm, R_c = 8 kohm (p. 7); R_NN = 8 kohm in 1D (p. 9); coupled units connected direct or through an inverter; binary maps 6×6 transferred offline to an MCU; transport layer a 6×6 resistor lattice; 3 V source through 1 kohm, 1 kohm to ground; all 36 nodes excited in turn; truncated SVD inverse with 10^-10 cutoff; spatial averaging and Bloch sum (Eqs. 49-50). Reservoir: MNIST resized 18×18 bilinear, 48,000 fit and 8,000 validation images, 10,000 test, 120 simulated units, mask of four ±1/4 entries per row, A_i = 5.0 V + 0.5 V·s_i, f = 1 kHz, T_col = 2 µs, t_start = 162 µs, g(0) = 1, ten seeds.

Sample lists as given: abstract: "identical memristive units"; intro (p. 3): "measured 6 × 6 conductance maps"; Sec. II (p. 5): "Cycle-resolved measurements of all 36 units"; methods: one "memristive circuit unit" driven, "coupled-unit measurements" between neighbouring units, a "6 × 6 resistor lattice". Figures show data for: one unit (Fig. 2c), 6×6 maps (Fig. 5 top), the transport lattice (Figs. 4d,h,l, 5). No coupled-unit data appear in any main-text figure.

Left unstated: that the unit is a physical memristor or an emulator circuit; component list and schematic; C_f, mu, nu; V_t, beta, resistance bounds; G_H, G_L values; units of the Fig. 2c current; number of coupled units measured; how the 36 binary states were written and read and whether they came from coupled dynamics; transport resistor values (t1, t2, t_nn, grounding), tolerances, switch type; C, drive current, saturation and noise for Eqs. 7 and the 1D simulations; integration method; reservoir model parameters and calibration data; spectral-intensity broadening; polar-plot construction; uncertainties on any measured quantity.

## 5. Supplementary material

Referred to as [46] "Supplementary Materials": cycle-resolved data for 36 units (p. 5), coupled-unit waveforms (p. 7), simulation parameters and convergence tests (p. 9-10), SVD cutoff analysis (p. 27). Not supplied. No ancillary files on the arXiv listing; the source archive holds only new.tex, references.bib, a README and six figure PDFs (file names listed, contents not reviewed). No published version found. So not available.

## 6. Data and code availability

"The datasets generated and analyzed in this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. Binary conductance states are Ising-type pseudospins, shown experimentally (abstract; Sec. II A), tier 2.
2. Signed feedback selects uniform or staggered order, shown experimentally (abstract; Sec. II B), tier 2.
3. Domain-wall control and pattern recovery in circuit-model simulation (abstract; Secs. II C, III), tier 2.
4. Encoder implements FM, AFM, AM transport analogs (abstract; Sec. IV), tier 2.
5. AFM and AM share a pattern but spread voltage differently (abstract; Sec. IV C), tier 2.
6. Reconstructed spectra and voltages resolve the three analogs in momentum and real space (intro; Sec. IV), tier 2.
7. Memristive dynamics generates history-dependent reservoir features, in device-calibrated simulation (abstract; Sec. V), tier 2.
8. A modular route from device dynamics to order, transport and learning (abstract; Sec. VI), tier 2.

## 8. Open questions

- Q-1 (p. 5-8): Is the "memristive unit" a memristor or an op-amp emulator?
- Q-2 (p. 7): Where is the experimental evidence for feedback-selected order, given that Fig. 2e,g are numerical?
- Q-3 (p. 8): What are the units of the Fig. 2c current, and do they agree with the mA currents of Fig. 6e?
- Q-4 (p. 11): Why does uniform-target recovery stay near 0.98 at k = 18, where the input holds no information about the target?
- Q-5 (p. 15, 18): The FM and AM selector rules are the same formulae; does C4z·Tm then also leave the FM circuit invariant, contrary to p. 15?
- Q-6 (p. 16): Does the transport circuit contain any pseudospin degree of freedom?
- Q-7 (p. 16): Why is the measured AFM splitting at Γ as large as the FM one when the TB model has weak splitting?
- Q-8 (p. 18): Can the real-space data tell FM from AFM?
- Q-9 (p. 19): What does OFF-120 measure when the final current depends only on the last, mostly blank, image column?
- Q-10 (p. 29): 48,000 + 8,000 of 60,000 training images: what of the other 4,000?
- Q-11 (p. 22-31): Were the 6×6 input maps produced by collective dynamics in hardware?
- No text addressed to a reviewer or an AI system was found.
