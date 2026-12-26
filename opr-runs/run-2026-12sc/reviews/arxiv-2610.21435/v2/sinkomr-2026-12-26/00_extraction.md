# Phase 0: Extraction

## 1. Bibliographic header

- Title: Accurate gap control of 3D-integrated superconducting quantum circuits using asymmetric indium architecture and multi-angle flip-chip bonding
- Authors as printed: L. Richard, N. Bruckmoser, J. Feigl, D. Bunch, A. Bhattacharjee, L. Koch, I. Tsitsilin, V. P. Bader, H. Hu, L. Södergren, S. Filipp
- Server: arXiv (quant-ph). Identifier: arXiv:2610.21435v2 (v1 15 Oct 2026, v2 16 Oct 2026). Publicly available. 14 pages.
- Notices: none found on the abstract page https://arxiv.org/abs/2610.21435v2. No ancillary files.

## 2. Abstract (verbatim, from the paper)

"Flip-chip 3D integration is a key enabling technology for overcoming the routing and layout constraints of planar superconducting quantum processors, but it requires accurate and uniform control of the inter-chip spacing while preserving qubit coherence. In conventional processes, thick indium bumps are deposited symmetrically on both chips, while dedicated spacers are introduced to limit the residual tilt. Here, we present a flip-chip bonding process based on an asymmetric indium architecture, combining 20 µm thick indium bumps on the control chip with 200 nm thin indium pads on the qubit chip. Using electrical and microwave measurements, we demonstrate low-resistance and low-loss indium interconnects, and show that transmon qubits integrated with this process reach relaxation and coherence times of T1 = (159 ± 14) µs and T2,echo = (294 ± 42) µs, respectively, comparable to planar devices. Combined with a multi-angle compression procedure that suppresses systematic tilt, this approach reduces the average post-bonding tilt to (20 ± 12) µrad. These results establish an asymmetric indium architecture combined with multi-angle compression as a robust, coherence-preserving route toward 3D-integrated superconducting quantum processors."

The listing abstract differs only in typography.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): schematic; SEM of 20 µm bump, control ground plane, 200 nm pad, interconnect cross-section. Bump lateral size is not stated in the text.
- Fig. 2 (p. 3): (a-c) three bonding schemes; (d) spacing violins, 2 samples group a, 2 group b, 4 group c; (e) polar plot of tilt.
  - Read from Fig. 2e at 300 dpi (full radius 400 µrad; reading uncertainty about ±5 µrad, ±0.1 rad for large points, worse near the centre):
    - a: θ ≈ 126, 357 µrad; φ ≈ 1.33, 1.56 rad
    - b: θ ≈ 121, 284 µrad; φ ≈ 2.00, 1.85 rad
    - c: θ ≈ 40, 18, 10, 13 µrad; φ ≈ -0.84, -2.14, 2.16, 1.11 rad
  - These reproduce the printed means and ± values when ± is the population standard deviation (divide by n): a 242±116 (printed 248±118), b 203±82 (209±84), c 20±12 (20±12).
  - Fig. 2d: group b minima ≈ 10.05 and 10.1 µm; dashed spacer-height line at 10.28 µm.
- Table I (p. 4): mean errors. fr: -4.46±0.54 (2D), -3.92±0.34 (3D); fq: -2.08±1.53, -1.20±1.51; Ec: -1.51±0.17, -1.18±0.59 (%).
- Eq. (1) (p. 6): δint = x δcontrol + (1-x) δqubit + nc δIn. The values of x are not given.
- Fig. 3 (p. 5): Qint vs photon number: (a) 4 control-chip resonators, (b) 6 qubit-chip, (c) 6 with nc = 1-6; (d, e) low-power loss vs nc.
  - Low power, read: (a) ≈ 0.93, 0.86, 1.06, 0.75 ×10⁶; (b) ≈ 1.95, 2.35, 2.05, 1.7, 1.2, 2.35 ×10⁶. Highest power: (a) ≈ 6.4, 5.6, 4.4, 2.8; (b) ≈ 10.6, 9.1, 8.1, 4.0, 6.6, 6.4 ×10⁶ (±0.1).
  - (d): δint ≈ 4.8, 9.7, 6.3, 8.4, 10.9, 9.0 ×10⁻⁷ for nc = 1-6; model ≈ 4.7, 9.0, 7.0, 9.3, 8.6, 10.0.
- Fig. 4 (p. 6): T1, T2,echo violins, 6 flip-chip qubits, 100 points each over 24 h.
- Fig. A1 (p. 8): fabrication flow. Fig. A2 (p. 8): spacing reconstruction. Fig. A3 (p. 9): R(T) of 3810-joint chain; I-V of 10-joint chain (max ≈ 105 mA). Fig. A4 (p. 10): RF setup. Fig. A5 (p. 11): sample layouts.
- Table A1 (p. 12): per-qubit errors, 2D and 3D, (a) facing niobium, (b) facing silicon.
- Table A2 (p. 12): T1, T2,echo per qubit: (a) reference planar, (b) flip-chip facing Nb, (c) facing Si.
- Eqs. (A1)-(A5) (p. 9): quadratic and plane fits, tilt angles, spacer compression Δh = F h0/(A E).

## 4. Methods

- Wafers: 100 mm high-resistivity Si, Piranha + BOE, 150 nm sputtered Nb, optical lithography, SF6 RIE (p. 7).
- Control chip: extra Piranha oxidation, SU-8 3010 spacers, hard bake 150 °C, BOE, second hard bake, two layers AZ 15 nXT, Ar milling, 20 µm In at -10 °C, lift-off in acetone and NI555 at 100 °C (pp. 7-8).
- Qubit chip: Manhattan Al junctions and bandages first, then ma-N 1420, Ar milling, ≈200 nm In, acetone lift-off (p. 7).
- Bonding: Finetech Fineplacer Femto2, room temperature, 16 N; multi-angle: 4 compressions at 0, π/2, π, 3π/2, rotated by hand (pp. 2-3, 7-8).
- Spacing: SEM on coincident edges (9 points per edge, <100 nm each), two 150 nm Nb films subtracted, profilometry at 3 positions, quadratic and plane fits (pp. 8-9).
- RF: ~15 mK, 81 dB plus ~8 dB at 4 GHz, VNA circle fit, SHFQC for qubits (pp. 5, 10-11).
- Simulations: HFSS (PEC metals, εr = 11.45, convergence limit below 1 %), Maxwell for capacitance (p. 10).
- DC: kiutra ADR, 2-10 K (p. 9).

Sample lists: abstract gives no sample counts. Sec. III / Fig. 2: groups a (2), b (2), c (4), 6×10 / 6×8 mm²; plus four 14.3×14.3 mm² assemblies (no figure). Sec. IV: one six-qubit device measured planar then flip-chip; App. G adds a silicon-facing variant. Sec. V: one resonator sample (4 control, 6 qubit chip), one transition sample (6 + 4 reference), qubit device of Sec. IV, and a "planar transmon sample fabricated with the same process" (6 qubits). App. D: a 3810-joint and a 10-joint daisy chain.

Left unstated: bump lateral dimensions and count; per-sample spacing and tilt values; uncertainty of fitted tilt; meaning of the ± values; the x fractions of Eq. (1); DC excitation current; bonding procedure of the daisy chains and RF samples' force; force per bump; frequencies of the planar coherence reference; whether that reference is the same chip measured before bonding.

## 5. Supplementary material

None referred to beyond the appendices, which are in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

A-01 (asymmetric architecture, t1); B-06 (tilt 20±12 µrad, t2); B-08 (systematic tilt largely eliminated, t2); B-11 (rms non-uniformity 64 nm, t2); B-12 (preserved at 14.3 mm, t2); D-02 (low resistance, t1); E-02 (single-photon Qint, t2); E-09 (low-loss interconnects, t2); F-01 (T1, T2, t2); F-02 (comparable to planar, t2); F-03 (coherence preserved, no added loss, t2); G-01 (robust route, t2).

## 8. Open questions

- Q-1 (p. 3): What do the ± values on tilt mean, with n = 2 per single-bond group?
- Q-2 (p. 3): What is the measurement uncertainty of a fitted tilt, compared with 20 µrad?
- Q-3 (p. 3): Would four compressions without rotation give the same result?
- Q-4 (p. 4): Do the changes in Table A1 stay below the 20 µrad simulation limit the text quotes?
- Q-5 (p. 4): Is an unpaired comparison appropriate for the same six qubits before and after?
- Q-6 (p. 4): Do 0.2 % and 2.6 % follow from the simulated 2 µm sensitivities?
- Q-7 (p. 6): How fragile is the δIn bound, given 6 points and 3 parameters?
- Q-8 (p. 6): At what frequency was the planar coherence reference measured?
- Q-9 (p. 9): Can an elastic compression explain a spacing reduction that persists after unloading?
- Q-10 (p. 8): Where are the data for the x-y alignment statement?
- Q-11 (pp. 5-6): Are the ± definitions the same throughout (population vs sample standard deviation)?
