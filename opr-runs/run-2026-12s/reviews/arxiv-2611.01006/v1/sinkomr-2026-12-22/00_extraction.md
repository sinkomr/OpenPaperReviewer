# Extraction

## 1. Bibliographic header

- Title: Excited-state-induced nonlinearity and polarity reversals in the thermocurrent through a quantum dot
- Authors as printed: Parvathy Gireesan, Giorgio Biasiol, Madhu Thalakulam
- Server: arXiv preprint, arXiv:2611.01006v1, submitted 31 Oct 2026; 24 pages including Supplemental Material. Publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2611.01006v1); no ancillary files listed there.

## 2. Abstract (verbatim; the listing's abstract matches)

"Quantum dots are electrically tuneable thermal machines capable of both energy harvesting and cooling at the nanoscale in the cryogenic regime. At large thermal biases, their thermoelectric transport shows a complex behaviour, including additional extrema and polarity reversals in the thermocurrent. Though these asymmetries and nonlinearities directly affect rectification and power conversion, their origin has not been studied systematically. We address this through measurements and modelling of a single GaAs/AlGaAs quantum dot whose source is heated by white-noise excitation. Using Pauli master equation for sequential tunnelling through a two-level dot, retaining the full Fermi distributions of both leads, distinct tunnel rates for the two levels, and relaxation between them, we show that the excited state acts as a second transport channel which competes with the ground-state contribution. Strong excited-state coupling combined with slow relaxation produces polarity reversals in the thermocurrent; without both, the excited state yields only additional extrema and an amplitude asymmetry across the charge degeneracy point. Experimentally, as the source temperature increases, an additional extremum emerges in the thermocurrent which develops into a polarity reversal. Using the excited-state level spacing and ground-state tunnel rate obtained independently from pulsed-gate and bias spectroscopies, the model reproduces the positions of the observed extrema and their amplitudes to within a factor of about three, placing the device in the regime of slow relaxation and strong excited-state coupling. Our results establish thermocurrent line-shape as a probe of excited-state tunnelling and relaxation in quantum dots. Excited states, often treated as a minor correction, can dominate quantum-dot thermoelectric transport far from equilibrium."

## 3. Figures, tables, equations

- Fig. 1 (p. 4): circuit and level scheme.
- Eqs. (1)-(5) (pp. 5-6): rates, rate equations for the excited state of the (N+1) state, current, ground-only current I_GS = -(e Γ_G/2)(f_L - f_R).
- Fig. 2 (p. 7): simulations at Γ_G = 5 GHz, Γ_E = 50 GHz, γ = 1 MHz, ΔE = 150 µeV; (a) diamonds 10 mK; (b) 500/100 mK; (c) I_GS and I_net with level diagrams.
- Fig. 3 (p. 9): (a) Γ_E = 5, 30, 50, 100 GHz; (b) γ = 0 to 1000 GHz.
- Fig. 4 (p. 10): (a) γ = 1 MHz, T_L = 0.25-0.80 K; (b) γ = 1000 GHz, T_L = 0.25-1.50 K.
- Fig. 5 (p. 12): (a) SEM and circuit; (b) diamonds at V_WN = 0; (c) pulsed-gate map, V_SD = -17 µV; (d) top: V_WN = 0 data and I_GS fit, Γ_G = 2.93 ± 0.03 GHz, T_L = 372 ± 16 mK, T_R = 347 ± 15 mK, extrema about +3.4 / -3.1 pA; bottom: V_WN = 60 mVpp; (e) model curve, Γ_E = 39 GHz, γ = 5.4 MHz, T_L = 620 mK, T_R = 347 mK, ΔE = 226 µeV.
  - Fig. 5d bottom, ε_g > 0 points read from a 900 dpi crop (about ±0.005 meV, ±0.15 pA): (ε_g meV, I pA) = (0.03, -1.6), (0.07, -1.3), (0.11, -1.8), (0.16, -0.2), (0.20, +1.2), (0.24, +0.5), (0.28, -2.3), (0.32, -3.4), (0.37, -2.8), (0.41, -2.35), (0.45, -1.8), (0.49, -1.1), (0.53, -0.25), (0.58, 0.0), (0.62, 0.0). Dashed marker lines at 0.075, 0.167, 0.283 meV. ε_g < 0 maximum about +7.9 pA at -0.14 meV.
  - Fig. 5e: extrema about -7.5 pA at 0.065 meV, +2.1 pA at 0.16 meV, -6.1 pA at 0.28 meV; the curve starts near +2 pA at 0.025 meV.
- Fig. S1 (SM p. 1): dI/dε_g diamonds, γ and Γ_E varied, 10 mK.
- Fig. S2 (SM p. 2): no reversal for Γ_E = Γ_G, γ = 0, or γ = 500 GHz; T_L = 0.5, 1.0 K.
- Fig. S3 (SM p. 3): I_SD-V_SD at V_g = -0.8086 V; I+ = 400 ± 37 pA, I- = -257 ± 3 pA; Eqs. S1, S2 (with a factor for spin degeneracy); Γ_eff = 1.465 ± 0.015 GHz.
- Fig. S4 (SM p. 4): derivative of pulsed-gate data; ΔE = 226 µeV (no uncertainty).
- Eqs. S3-S6 (SM pp. 4-5): model with the excited state of the N-electron state.
- SM VII (p. 6): least-squares fit; Γ_E in 3-100 GHz, γ in 0.1 MHz-30 GHz, T_L in 0.6-1.0 K.

## 4. Methods

- Sample: one gate-defined QD on doped GaAs/AlGaAs, 2DEG ~90 nm deep, n ~ 1.75e11 cm^-2, mobility ~1.5e6 cm^2/Vs at 4 K; dilution refrigerator, base ~10 mK.
- Sample lists: abstract "a single GaAs/AlGaAs quantum dot"; methods/results "a single QD"; conclusion "a GaAs/AlGaAs QD with a heated source electrode". Fig. 5 and S3-S4 all refer to this device.
- Measurement: DC two-probe I_SD with current preamplifier; white noise V_WN applied to source through a bias tee; pulsed-gate spectroscopy on gate g; lever arm 0.0421 from the diamond.
- Drive levels shown: V_WN = 0 and 60 mVpp.
- Analysis: Γ_G from saturation currents; T_L, T_R from I_GS fit at V_WN = 0; three-parameter least-squares fit (Γ_E, γ, T_L) on the ε_g > 0 half at 60 mVpp.
- Not stated: noise bandwidth, attenuation and filtering of the noise line, amplitude at the sample, number of sweeps or devices, how error bars were obtained, fit weighting, fit uncertainties, residuals, preamplifier offset handling, ΔE uncertainty.

## 5. Supplementary material

Supplied in the same PDF (pp. 19-24, Sections I-VII, Figs. S1-S4). Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement; the fit is said to use "a Python script" that is not supplied.

## 7. Headline claims

1. Theory: the excited state is a second, competing transport channel (abstract; Sec. III.A). Tier 1.
2. Polarity reversals need strong excited-state coupling and slow relaxation; otherwise only extra extrema and asymmetry (abstract; III.B-C; IV). Tier 2.
3. Reversals strengthen with thermal bias (III.C; IV). Tier 2.
4. Experiment: with source heating an extra extremum emerges and develops into a reversal (abstract; III.D; IV). Tier 2.
5. The model with independently measured Γ_G and ΔE reproduces extrema positions and amplitudes within about three (abstract; III.D; IV). Tier 2.
6. The device is in the slow-relaxation, strong-excited-state-coupling regime (abstract; IV). Tier 2.
7. Thermocurrent line shape is established as a probe of excited-state tunnelling and relaxation (abstract; IV). Tier 2.
8. Excited states can dominate QD thermoelectric transport far from equilibrium (abstract). Tier 1.
9. The origin of these nonlinearities has not been studied systematically (abstract; intro). Tier 1.

## 8. Open questions

- Q-1 Does the excited-state definition ΔE = E_E - E_G in SM VI match the sign used in the plotted fit? (SM p. 5)
- Q-2 Does the fitted model agree with the data outside the plotted range of Fig. 5e, including ε_g < 0.025 meV? (p. 12)
- Q-3 Which value is meant for the agreement: factor three, order of magnitude, or experimental uncertainty? (pp. 1, 3, 12, 14)
- Q-4 Is γ = 5.4 MHz constrained by the data? (p. 12)
- Q-5 Is γ "three orders of magnitude below both tunnel rates"? (p. 14)
- Q-6 Is T_R fixed at 347 mK justified with 60 mVpp applied? Ref. [32] reports drain heating. (p. 12)
- Q-7 Can noise rectification produce the structure instead of heating? (p. 11)
- Q-8 Where is the evolution with source temperature, given only two drive levels? (p. 12)
- Q-9 Are the simulations inside the stated regime k_B T > lifetime broadening? (pp. 4, 7-10)
- Q-10 Why does Fig. S3 give ± 0.015 GHz on Γ_eff from a 9 % uncertainty on I+? Are the plateaus plateaus? (SM p. 3)
- Q-11 Spin degeneracy is used in Eqs. S1-S2 but not in the rate model: is that consistent? (SM p. 3)
- Q-12 Do Refs. [8] and [29] treat an orbital excited state? (pp. 2-3)
- Q-13 Does the fit lean on the 0.6 K lower bound on T_L? (SM p. 6)
