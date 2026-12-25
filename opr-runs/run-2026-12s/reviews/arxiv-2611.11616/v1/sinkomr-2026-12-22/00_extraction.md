# Extraction

## 1. Bibliographic header

- Title: Coherent Control of High-Order Lightwave Currents in Gate-Tunable Bilayer Graphene
- Authors (as printed): Samuel Haeuser, Martin Mootz, Dasol Kim, Avinash Khatri, Joong-Mok Park, Randall K. Chan, Richard H. J. Kim, Yongxing Yao, Ilias E. Perakis, Hou-Tong Chen, Thomas Koschny, Long Ju, Jigang Wang
- Server: arXiv:2611.11616v1 [cond-mat.mes-hall], dated 8 Nov 2026. Publicly available.
- Notices: arXiv abstract page (https://arxiv.org/abs/2611.11616v1) shows v1 only; no withdrawal or comment; no ancillary files. No published version found.
- Scope check: the paper reports new photocurrent measurements, so it is in scope.

## 2. Abstract (verbatim, from the paper)

"The sub-cycle acceleration of charge carriers in an electronic circuit by tailored terahertz (THz) electric-field waveforms, rather than conventional pulsed bias voltages, opens a transformative frontier for lightwave electronics operating far beyond the scaling limits of gigahertz electronic technologies. Yet gate-tunable coherent control of multi-order and non-perturbative currents has remained elusive. Here, we demonstrate lightwave control over the amplitude, phase flips, and zero-crossings of THz field-driven high-order currents by utilizing phase-locked pairs of single-cycle THz fields in a dual-gated bilayer graphene (BLG) device. By leveraging the in-situ tuning of both bandgap and charge doping, we reveal extreme THz photocurrent rectification and sub-THz-cycle current generation that are governed by a strong field-driven crossover from interband multi-photon coherence to intraband lightwave acceleration, whose competition provides an exceptional sensitivity to the THz-pulse pair drive. Our interferometric nonlinear THz photocurrent spectroscopy of sub-cycle electronic excitations accesses and controls non-perturbative, multi-quantum photocurrents, which manifest as an extreme-order THz frequency comb. Quantum-kinetic simulations map these lightwave-controlled electron trajectories, revealing that sub-THz-cycle ballistic transport underpins gate- and THz-field-driven functionality enabled by electrostatic doping and bandgap tuning within the atomically thin device architecture. The demonstrated on-demand coherent control of nonperturbative photocurrent transport regimes can be extended to a broad range of atomically thin device architectures, opening new avenues for gate- and field-programmable logic, memory, and quantum simulators in which electronic pathways are steered on sub-cycle, petahertz timescales and atomic length scales."

The arXiv listing abstract has the same wording.

## 3. Figures, tables, equations

- Fig. 1 (p. 4). a device cross-section (NiCr top gate, hBN/BLG/hBN, SiO2, doped Si back gate); b pulse-pair sketch, "Emax ≈80 kV/cm"; c single-pulse rectified current Irec vs E/Emax up to 0.63; d I(τ)/Irec at E/Emax = 0.39, 0.51, 0.63, 1; e I(0)/Irec(−6.5 ps) vs E/Emax, regimes shaded at ≈0.27 and ≈0.51.
  - 1c (600 dpi-class crop, ±2 pA): ≈1.5 (0.01), 3.5 (0.07), 6 (0.15), 2±3 (0.25), −6±3 (0.31), −12±3 (0.36), −12±5 (0.39), +27±3 (0.47), 53±5 (0.50), 135 (0.61), 147 (0.63) pA.
  - 1e (±0.2): ≈1 (0.00), 1.0, 1.3, 0.9, 0.55 (0.25), −0.55 (0.31), −1.4 (0.36), −7.0 (0.39), +3.6 (0.405), 4.9 (0.445), 4.2 (0.465), 5.2 (0.505), 4.4, 2.7, …, 2.6 (0.63), 2.2 (0.71), 2.1 (0.87), 1.5 (1.0). Error bars ≈±0.4–0.5.
- Fig. 2 (p. 8). a–e Fourier amplitude of I(τ) at 1.0, 0.87, 0.63, 0.51, 0.39 with calculated drive autocorrelation spectrum (dashed); f log comparison of 1.0 and 0.39, red lines at odd multiples of ≈0.59 THz up to 13; inset EOS waveforms at five fields (shape differs with field). Drive spectrum peaks ≈0.65 THz (a, b) and ≈0.45 THz (c–e). Spectral amplitude at 5–6 THz in a is ≈0.5–1 a.u. against a fundamental of ≈30.
- Fig. 3 (p. 10). a resistance map with CNP line, markers, right axis "Gap energy at CNP" (10 meV at δDbg ≈ −84 mV/nm); markers (δDtg, δDbg) ≈ green (12, −12), red diamond (43, −28), blue (49, −49), violet (100, −99), triangle (≈190, −17); b THz peak-to-peak vs D (Lorentzian) and DC conductance in "ms" (50–92) with Gaussian; c spectra and I(τ)−Irec at D = 0, −15.98, −46.93, −70.27, −128.36 mV/nm; d I(0)/Irec for n = 1.09e11 and 9.12e11 cm⁻²; e same for D = −39.8 and −47.0 mV/nm.
  - 3d doped triangles: 1 (0), −0.4 (0.39), −2 (0.445), 7 (0.505), 5.4 (0.55), 2.5, 2.1. No triangle between 0 and 0.39.
- Fig. 4 (p. 13). a,b schematics; c simulated ratio, sign change at E/Emax ≈0.08 and pole at ≈0.16 (−14 to +17); d simulated |intra| and |inter| integrals; e–h simulated I(τ)/I(−6 ps) at 1, 0.6, 0.25, 0.15, insets up to ≈5 THz.
- Equations (inline): S1(τ) = ∫(E1(t)+E2(t−τ))² dt (p. 5); γ = Δ/2ħΩR (p. 6); M = Δ/ħω0, γ/M = ω0/2ΩR (pp. 8–9); n e = δDtg + δDbg, D = (δDtg − δDbg)/2 (p. 9).

## 4. Methods

No methods section; details are deferred to the Supplementary Information. Stated in the main text: one dual-gated hBN-encapsulated BLG device (Fig. 1a); single-cycle pulses centred ω0 ≈ 0.6 THz, peak up to ≈80 kV/cm; EOS in free space; delay scans ≈ ±7–8 ps; baseline at τ = −6.5 ps; Δ ≈ 3.5 meV "slight electron doping" for Fig. 1.

Samples: abstract "a dual-gated bilayer graphene (BLG) device"; results "our BLG devices" (p. 3); conclusion "bilayer graphene". Figures show data from what appears to be one device.

Not stated: temperature; number of devices; dimensions and contact geometry; THz polarization relative to the channel; photocurrent bias (Vs in Fig. 1a); readout and averaging; field calibration at the device; how I(τ) and Irec uncertainties were obtained; Fourier window, padding and baseline subtraction; simulation parameters (relaxation times, temperature).

## 5. Supplementary material

Not supplied and not available as ancillary files. Referred to: Sections 1 (gating), 2 (INTENSE), 3 (75 THz control), 4 (M/γ axes), 5 (model), and "Supplementary" for the Keldysh parameter and ωt≈0 mapping. It cannot be requested (automated run).

## 6. Data and code availability

No statement.

## 7. Headline claims

| Id | Location | Tier | Claim |
|---|---|---|---|
| H1 | Abstract s.3 | 2 | control of amplitude, phase flips, zero-crossings of high-order currents |
| H2 | Abstract s.3 | 2 | field and gate control of the sign changes |
| H3 | Abstract s.5, §3 | 3 | non-perturbative multi-quantum currents, extreme-order comb to 13th order |
| H4 | §2 p.5 | 3 | definitive evidence of quantum interference between high-order currents |
| H5 | Abstract s.4; §2 p.6 | 3 | interband-to-intraband crossover (Keldysh regimes) |
| H6 | §4 p.11 | 2 | doping shifts the zero-crossing |
| H7 | Abstract s.6 | 2 | simulations show ballistic transport underpins gate and field functionality |
| H8 | §2 p.5 | 2 | interferogram shape varies with field |

## 8. Open questions

- Q-1 (p.6) Why is I(0)/Irec ≈1, not 2, at low field, including E/Emax = 0?
- Q-2 (p.4) Do the sign changes of the ratio follow sign changes of Irec?
- Q-3 (p.4) Are Fig. 1c and 1e uncertainties mutually consistent?
- Q-4 (p.6) Can γ go from ≫1 to ≪1 between E/Emax 0.27 and 0.51?
- Q-5 (p.8) What is the noise floor of Fig. 2f, and is its ordinate amplitude or power?
- Q-6 (p.9–11) Why do D, Δ and the Fig. 3a markers disagree?
- Q-7 (p.11) Is 0.48 compared with the same zero-crossing as 0.25?
- Q-8 (p.10) Is DC conductance in mS or µS?
- Q-9 (p.7) Does the waveform change with field confound the field dependence?
- Q-10 (p.11) Does a gate-dependent simulation exist?
- No text addressed to a reviewer or AI system was found.
