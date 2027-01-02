# Extraction

## 1. Header

- Title: Microwave Drive and Flux Bias of Superconducting Qubits with a Single Line per Qubit
- Authors: Kieran Dalton, Nessim Dridi, Vivek Dhande, Zih-Yang Chen, Dante Colao Zanuz, Ilya Besedin, Andreas Wallraff
- arXiv:2612.13470v1 [quant-ph], submitted 8 Dec 2026 (title page dated December 9, 2026). Publicly available.
- Notices: none found on https://arxiv.org/abs/2612.13470v1 (checked 2026-12-26). Comments field: "17 pages, 9 figures". No ancillary files.

## 2. Abstract (arXiv listing; same wording as the PDF)

Scaling superconducting quantum processors requires advances in device design and fabrication, and in delivering control signals to every qubit. Space and heat load in the cryostat limit the number of control lines, yet flux-tunable transmons usually need two per qubit. A drive line carries microwave pulses and is strongly attenuated to suppress thermal photons. A flux line carries the baseband currents that tune the qubit frequency and is only weakly attenuated, since these currents would otherwise dissipate too much heat. We combine both in one line, which couples to the superconducting quantum interference device (SQUID) of the qubit through a spiral inductor, with a mutual inductance more than ten times larger than in conventional setups, reducing the bias current and heat load. To protect the qubit from decay into this strongly coupled line, we integrate the spiral inductor into an on-chip low-pass filter and drive the qubit in the stop band of the filter. We tune and control the qubit over its full frequency range and achieve single-qubit gate errors of $6\times10^{-4}$, coherence and flux noise comparable to conventionally wired qubits, and DC flux crosstalk below $3\times10^{-4}$. The approach reduces the number of control lines per flux-tunable qubit from two to one while suppressing flux crosstalk and thermal noise from room temperature at the qubit frequency, using existing electronics, wiring and fabrication processes.

## 3. Figures, tables, equations

- Fig. 1 (p.2): circuits and layout. (a) XY DC -60 dB, 5 GHz -74 dB; Z DC -20 dB, 5 GHz < -80 dB. (d) XYZ DC -41 dB, 5 GHz -66 dB.
- Fig. 2 (p.3): (a) I^2 R in 50 ohm vs M, markers 2.4 and 65 pH. (b) test-filter transmission, measured and simulated, 0-10 GHz; stop band about -28 to -30 dB (4-6 GHz, reading +/-1 dB); peak -7.5 dB near 8.1 GHz.
- Fig. 3 (p.4): test-filter micrograph.
- Fig. 4 (p.5): (a) f vs flux, 4.30-5.76 GHz; top axis on-chip current (33 uA per flux quantum from tick spacing). (b) pi-pulse incident amplitude, 10 frequencies 4.31-5.71 GHz: 5.43, 5.63, 5.40, 5.35, 5.18, 5.02, 4.82, 4.96, 4.69, 4.68 uV (+/-0.03 uV reading).
- Fig. 5 (p.5): (a) RB, 48 ns, 6.0e-4. (b) Gaussian pure-dephasing rates vs flux sensitivity 0-4.7 GHz/Phi0.
- Table I (p.6-7): QB2 6.94 GHz readout, 5.76/4.30 GHz, -174 MHz, EC 163 MHz, EJ 26.9 GHz, d 0.56; QB3 7.36, 6.11/4.65, -163, 153, 32.1, 0.58.
- Fig. 6 (p.7): chip micrographs. Fig. 7 (p.8): wiring. XYZ: -13 dB, -14 dB at room temperature, diplexer, 20 dB at 4 K, 20 dB at 100 mK, Eccosorb at 15 mK.
- Fig. 8 (p.10): (a) QB2 T1, T2*, T2e at 18 bias points. Read from the 300 dpi crop (+/-10 %): at 4.30 GHz T1 ~35, T2e ~22, T2* ~23 us; at 5.76 GHz T2e ~50 us; T1 24-36 us. (b,c) repeated measurements at 5.76 and 4.30 GHz.
- Fig. 9 (p.12): (a,b) DC crosstalk sweeps, +/-17.5 V; (c,d) pulsed crosstalk, probe shift and odd part (odd part about +0.5 and -1.6 uPhi0 at 0.2 Phi0).

Values in text: simulated M 65 pH; measured 62.6 pH; 33 uA; 26x. Filter C1 2.1 pF, L1 6.6 nH, L2 1.6 nH, C2 3.4 pF, Lq 4.6 nH (targets). Residual population 3.86(19) % at 4.30 GHz (64 mK). Medians 4.30 GHz: T1 47.4, T2* 53.0, T2e 78.1 us; 5.76 GHz: 33.5, 36.1, 50.9 us. Simulated line T1 limits 268, 145 us. Error per gate 6.0(4)e-4. Flux noise 6.9(2), 6.4(2) uPhi0/rtHz (comparator 9.2(5), 7.5(3)). DC crosstalk 2.69(26)e-4, 7.5(7)e-5, 1.40(3)e-4, 1.70(8)e-4. Pulsed bound 9.6e-6 (95 %). Drive crosstalk -44.8(9), -46.5(9) dB.

## 4. Methods

- Devices: test device with three filters (4 K transmission); one 3-qubit flip-chip device; QB2 characterized, QB3 and line 1 used for crosstalk (p.4, App. A). 125 nm Nb on Si, Al/AlOx/Al junctions, SU-8 spacers, In bumps (App. B).
- Sample lists: abstract names no sample count; Sec. IV "three-qubit 3D-integrated device"; App. A "All three qubits were operational; we characterize two neighboring qubits, QB2 and QB3"; conclusion "a flux-tunable transmon qubit". Coherence, gates, noise: QB2 only.
- Wiring, electronics (App. C, D, Fig. 7). DC/flux control, predistortion, cryoscope, pi-pulse calibration, DRAG RB (App. E). Coherence: 119 repetitions/13.2 h (upper), 57/5.4 h (lower); 18-point sweep (App. F). Gaussian dephasing fits (App. G). Crosstalk (App. H).
- Unstated: RB number of sequences and shots; Ramsey timing relative to the two lobes of the net-zero crosstalk pulse; uncertainty of the line attenuation used to get M; mixing-chamber and cold-plate temperatures under bias; uncertainty of the residual-population method beyond the quoted error, and the method itself; date/cooldown relation between Fig. 8a and 8b,c.

## 5. Supplementary material

None referred to outside the appendices, which are in the PDF.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims (tiers)

A-01 one line tunes and controls over full range (2); A-02 M >10x conventional (2); A-05 reduced bias current and heat load (2); D-01 gate error 6e-4 (2); C-06 coherence comparable (2); E-02 flux noise comparable (2); F-01 DC crosstalk <3e-4 (2); F-03 flux crosstalk suppressed (2); G-01 two lines to one (2); G-02 room-temperature thermal noise suppressed (1).

## 8. Open questions

- Q-1: Does the dissipation comparison hold stage by stage with the attenuators actually used? (p.3, p.8)
- Q-2: App. E is cited for "without significant heating"; where is the heating estimate? (p.4)
- Q-3: Why does Fig. 8a at 4.30 GHz read below the repeated-measurement medians of Fig. 8c? (p.10)
- Q-4: How do T1 values compare with Ref. 45 itself? (p.4)
- Q-5: Where do the Ramsey pulses sit relative to the net-zero pulse? (p.11)
- Q-6: Does Ref. 49's low crosstalk require shielding tunnels? (p.6)
- Q-7: How is 66 dB "as for a standard drive line" when Fig. 1a gives 74 dB? (p.2)
- Q-8: What uncertainty does the attenuation calibration put on M? (p.9)
- Q-9: Do 17.5 V sweeps correspond to +/-7.5 Phi0 as the caption says? (p.12)
- No text addressed to reviewers or AI systems found.
