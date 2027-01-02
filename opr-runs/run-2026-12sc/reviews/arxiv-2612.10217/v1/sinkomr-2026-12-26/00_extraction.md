# Extraction

## 1. Bibliographic header

- **Title:** High-fidelity single qubit gates enabled by high-coherence transmons in the charge sensitive regime
- **Authors as printed:** Faranak Bahrami, Atharv Joshi, Jocelyn Liu, Paal H. Prestegaard, Matthew P. Bland, Zhengyi Lu, Jui-Lin Niu, Elizabeth Hedrick, Ambrose Yang, Alexander M. Young, Q. Rumman Rahman, Apoorv Jindal, Thomas Verrill, Guangming Cheng, Nan Yao, Robert J. Cava, Andrew A. Houck, Nathalie P. de Leon
- **Server:** arXiv (quant-ph; cond-mat.mtrl-sci), identifier arXiv:2612.10217, version v1 of 7 December 2026, 42 pages. Publicly available.
- **Notices:** the abstract page (https://arxiv.org/abs/2612.10217v1) shows no comment, journal reference, withdrawal or correction.

## 2. Abstract (arXiv listing; agrees with the PDF apart from typesetting)

It is widely accepted that in order to achieve long coherence times, transmons must be designed to be deep in the charge-insensitive regime, where the Josephson energy is much larger than the capacitive energy. At the same time, qubits with very low capacitive energy suffer from increased leakage error, radiative loss, and crosstalk. Here we show that mitigating dielectric loss in state-of-the-art tantalum qubits also leads to a dramatic reduction in low-frequency noise, and we exploit the reduced noise to design transmon qubits with low operating frequencies and moderate capacitive energy that are consequently more sensitive to offset charge, in order to extend lifetime (T_1) without any penalty to the coherence time (T_2). Combining this design principle with advanced surface processing to achieve further reduction in dielectric loss, we demonstrate planar transmons with an average quality factor of Q_{avg} = 1.6 x 10^7 and a peak quality factor of Q_{max} = 3.9 x 10^7. We characterize the remaining noise in these qubits in detail over eight decades of frequency, and we find that the added low-frequency noise for charge-sensitive, low-frequency qubits is slow enough to be efficiently refocused. At low frequencies (1.3 GHz), we achieve lifetimes (T_1) up to 4.58 ms and Hahn echo coherence times (T_{2E}) up to 4.60 ms, enabling single-qubit gate error rates down to 1.24 x 10^{-5}, the lowest reported across all superconducting qubit platforms.

## 3. Figures and tables (page numbers are PDF pages)

- **Fig. 1** (p. 7): (a) Q_TLS,0 vs p_MS for resonators with 7 and 14 nm evaporated Ta2O5; (b) STEM/EDS; (c) surface loss tangent vs oxide thickness: points read ≈3.8 (≈3.2–4.5)×10^-4 at 1.25 nm, 6.7 at 2 nm, 10.4 at ≈2.7 nm, 32 at 7 nm, 59 at 14 nm (±5% reading); dashed line ≈ linear with a small negative intercept; (d) SEM of E_C/h = 90 MHz transmon; (e) T1 = 4.58±0.22 ms, T2E = 4.60±0.44 ms traces (Q1); (f) Ramsey, T2R = 1.16±0.03 ms (Q2).
- **Fig. 2** (p. 8): (a) Q box plots for 14 qubits vs f (1.33–3.59 GHz); medians ≈6×10^6 to 2.3×10^7; (b) T2R and T2E violins for 12 qubits by E_J/E_C (31–67); T2E means from ≈0.14 ms (55) to ≈2.7 ms (31).
- **Fig. 3** (p. 9): (a) S(ω) 0.06 Hz–29.5 MHz with joint fit; near 0.5–1.2 MHz CPMG points (≈1–2×10^3 s^-1) lie above the fit and the spin-lock points (≈2–6×10^2 s^-1), read at ±50%; (b)–(d) frequency trajectory and level distributions (Q5); (e) predicted Ramsey envelopes, T2R = 379±151 µs.
- **Fig. 4** (p. 10): (a) RB on Q5, 48 ns, depths 2–7000, error per gate (1.24±0.29)×10^-5; return probability ≈0.985 at short depth, 0.786 at 6000, 0.753 at 6500, 0.752 at 7000 (±0.002, from the 557 dpi embedded image); (b) Q5 error vs duration 20–48 ns, 1.54×10^-5 at 48 ns; blue (coherence-limit) line ≈1.75×10^-5 at 48 ns and ≈8.0×10^-6 at 22 ns (±5%); model total minimum ≈8.4×10^-6 near 22.5 ns; inset error bar at 20 ns ≈±0.09×10^-4; (c) Q12, 16–48 ns, minimum 2.56×10^-5 at 32 ns; coherence line ≈4.5×10^-5 at 48 ns.
- **Table 1** (p. 12): 14 qubits; T1 avg 0.47–2.72 ms; Q_avg 0.6–2.3×10^7; T2R avg 0.10–0.69 ms; T2E avg 0.14–2.66 ms (12 qubits). Q5: 1.45 GHz, T1 1.96±0.50, T2E 1.22±0.31 ms. Q12: 3.59 GHz, T1 0.84±0.22, T2E 0.24±0.04 ms.
- **Table 2** (p. 12): noise strengths, Q5 vs Q2 (s^-1): white 650/730; differential 770/300; common-mode 500/250; drift <100/<100.
- **Eq. (1)** (p. 3): S(ω) = A(ω/ω0)^-α + S_L/(1+(ω/γ)^2) + S_∞.
- **Tables 3, 4** (pp. 14, 16): resonator Q_TLS,0 and p_MS. **Table 6** (p. 22): transmon p_MS 0.75 and 0.98×10^-4. **Table 7** (p. 26): 8 qubits with junctions deposited at higher background pressure, Q_avg (1.4±0.4)×10^7, mean T2R 0.2 ms, T2E 0.3 ms. **Table 8** (p. 35): joint and separate spectral fits.
- **Extended Data Figs.** 1–23 (pp. 13–42): resonator fits, XPS, oxide regrowth, etching and annealing, SPR, TLS spectroscopy, junction conditions, noise analysis of Q2, gate calibration and simulation, wiring.

## 4. Methods

- Ta (≈200 nm, 650 °C) on high-resistivity Si; Cl2/Ar RIE; piranha, 40% KOH 15 s, 4.9% HF 3 min, 250 °C UHV anneal 16 h; Al/AlOx junctions with Ar ion mill, background 1×10^-8 mbar; air exposure ≤2 h (resonators), ≤10 h (qubits) (p. 11).
- Instruments: VNA, Quantum Machines OPX, Bluefors XLD400/LD400, 66 dB line attenuation (pp. 11, 42).
- Coherence: each qubit monitored ≥23 h (p. 2). Noise: repeated Ramsey, CPMG, spin locking on Q5 and Q2 (pp. 29–35). Gates: raised-cosine DRAG, RB (100 circuits × 100 averages), leakage RB (20 × 25), purity RB, 3–6 repeats (p. 38).
- Sample lists: 14 qubits on 5 chips (abstract gives no number; main text and Table 1: 14; coherence data 12); 8 further qubits on 2 chips at higher pressure (Table 7); noise: Q5, Q2; gates: Q5, Q12; TLS spectroscopy: Q11, a Table 7 qubit, and one reduced-Al-oxide qubit.
- **Left unstated:** RB fit function, whether the asymptote was free, fitted A, B, p; date and T1/T2 during each gate run; fit-rejection rule for coherence traces and number rejected; which chips each qubit came from; XPS thickness model; participation ratios of the evaporated layers; method for the reduced-oxide loss budget; how many devices were fabricated but not reported.

## 5. Supplementary material

Methods, Extended Data and Supplementary Information are all inside the arXiv PDF. No ancillary files. Ref. [40] ("manuscript in preparation") is not available.

## 6. Data and code availability

"available from the corresponding author upon reasonable request" (both).

## 7. Headline claims

1. Mitigating dielectric loss leads to a dramatic reduction in low-frequency noise (abstract) — tier 2.
2. Low-frequency, charge-sensitive design extends T1 without penalty to T2 (abstract) — tier 2.
3. Q_avg = 1.6×10^7, Q_max = 3.9×10^7 (abstract) — tier 2.
4. Noise characterized over eight decades (abstract) — tier 1.
5. Added low-frequency noise is slow enough to be refocused (abstract) — tier 2.
6. T1 up to 4.58 ms and T2E up to 4.60 ms at 1.3 GHz (abstract) — tier 2.
7. Gate error down to 1.24×10^-5 (abstract, p. 4, Fig. 4a) — tier 3.
8. Lowest reported across all superconducting platforms (abstract, p. 4) — tier 3.

## 8. Open questions

- Q-1: Was the RB asymptote free, and what value did it take? (p. 10)
- Q-2: Do the last two depths in Fig. 4a control the fit? (p. 10)
- Q-3: Which T1 and T2 set the coherence-limit curves in Fig. 4b,c? (p. 10; Table 1, p. 12)
- Q-4: Is the incoherent error at 48 ns above the relaxation limit? (p. 10)
- Q-5: What noise baseline supports "dramatic reduction"? (p. 1)
- Q-6: Is T2 independent of frequency when T2E averages span 0.14–2.66 ms? (pp. 3, 12)
- Q-7: The gate result is on a 1.45 GHz qubit; why does the abstract tie it to 1.3 GHz? (pp. 1, 4)
- Q-8: Is the predicted T2R independent of the measured T2R used in the line grouping? (p. 34)
- Q-9: What does charge-parity splitting contribute to the gate error? (p. 4)
- Q-10: Does the 20 ns error bar ±0.93×10^-4 match the plot? (p. 10)
- Q-11: Is Ref. [34] the best earlier transmon result, given Ref. [14]? (p. 4)
- Q-12: Fig. 1c plots the reduced point near 3.8×10^-4 and the native point near 2.7 nm; the text says 4.2×10^-4 and 2.5 nm. Which is used? (pp. 3, 7)
