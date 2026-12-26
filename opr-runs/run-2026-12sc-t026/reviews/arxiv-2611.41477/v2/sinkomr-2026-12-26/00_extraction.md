# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Magnetic feedback cooling of a Meissner-levitated micromagnet
- **Authors (as printed):** Andrea Marchese, Pietro Oreglia, Gianluca Rastelli, Andrea Vinante
- **Venue:** arXiv preprint (quant-ph; cond-mat.mes-hall, physics.app-ph). No journal reference or journal DOI on the listing.
- **Identifier:** arXiv:2611.41477v2 (dated in the paper December 15, 2026; v2 submitted 14 December 2026; v1 30 November 2026)
- **Public:** yes. **Notices:** none shown on https://arxiv.org/abs/2611.41477v2 (no withdrawal, no correction, no ancillary files).

## 2. Abstract (verbatim from the PDF)

"We cool a librational mode of a levitated micromagnet in a superconducting Meissner trap using a magnetic feedback technique. To detect the Brownian motion of the micromagnet and to generate the required feedback force, we employ a dedicated system of magnetic coils integrated into the trap and positioned close to the micromagnet. We use two distinct and uncorrelated detection coils to monitor the Brownian motion: the first one is employed in the feedback loop and is affected by the squashing effect, whereas the second one is not part of the loop. We apply feedback cooling at two different pressure values: a high-pressure regime, characterized by a quality factor Qhi−p ≃ 7.7 · 10^2, and a low-pressure regime, characterized by a quality factor Qlow−p ≃ 1.6 · 10^5. We analyze our experimental data according to a theoretical model for our specific feedback filter and scheme. Estimating a temperature of 7.9 ± 1.3 K in absence of feedback, we cool the librational mode down to a temperature of 6 ± 1 mK at low pressure."

## 3. Figures, tables, equations

- **Fig. 1** (p.1-2): trap, coils A, B (detection), C (feedback).
- **Fig. 2** (p.3): feedback-loop scheme; SR560 one-pole low-pass, f_c = 30 Hz (p.4), gain G.
- **Table I** (p.3): T0 = 4.2 K; p_hi = 1.2e-1 mbar; p_lo = 7e-4 mbar (ratio 171).
- **Fig. 3** (p.6): zero-gain spectra A, B at p_hi with fits; peaks of order 1e-7 (A) and 1e-6 V^2/Hz (B).
- **Table II** (p.6): a_A = 26 ± 1 V, a_B = 70 ± 2 V; f0 = 130.182(8), 130.179(8) Hz; Γ0/2π = 0.17(1) Hz; Q ≈ 766. θ0 = 20 ± 1 deg.
- **Eqs. (18)-(19)** (p.5): S_δA = 1.01(1)e-11, S_δB = 0.48(1)e-11 V^2/Hz.
- **Fig. 4** (p.7): high-pressure spectra G = 0 to 200.
- **Fig. 5** (p.7): g vs G at p_hi. Read from 300 dpi crop: A at G=100: 13.8 ± 0.4; G=200: 26.1 ± 0.7. B at G=100: 15.1 ± 0.5; G=200: 31.6 ± 1.0. Fit slopes A ≈ 0.132, B ≈ 0.147. Inset η ≈ 0.085.
- **Fig. 6** (p.8): low-pressure spectra G = 5 to 200. Detector B, G=200 at 126 Hz: data ≈ 7e-11, curve ≈ 3e-11 V^2/Hz (reading ±20%); G=100 at 130.4 Hz: data ≈ 2.3e-10, curve ≈ 1.7e-10.
- **Fig. 7** (p.9): g vs G at p_lo; caption reads "high-pressure, p(lo)". A slope 25.4 (stated, Fig. 9 caption); B ≈ 19 (line ≈ 4.0e3 at G=210). Inset η ≈ 0.0012.
- **Fig. 8** (p.9): c_A/(a_A^2 T0) ≈ 3.03 (points 2.6 to 3.4), c_B/(a_B^2 T0) ≈ 1.75.
- **Fig. 9** (p.10): T_eff/T vs G; five points (G = 10 to 200); minimum ≈ 7e-4.
- **Fig. 10** (p.12): ringdown; Γ̃0 = 5.20e-3 s^-1.
- **Fig. 11** (p.14): E_pot, E_kin over k_B T/2 vs g; minimum ≈ 3.5e-4 near g ≈ 3000; Θn = 1.06e-7, Γ0/ω0 = 6.1e-6, ω_c/ω0 = 0.23.
- **Eqs. (13)-(16)**: susceptibility and spectra. **(22)-(25)**: energies, T_eff, Θn. **(26)-(28)**: quantum limit, coupling, inductance. **(B1)-(B4)**: T estimate. **(C4), (C9)**: energy integral, cold-damping formula.
- **Text values:** θ̃0 = 26.3 ± 1.4 deg (p.13); T = 7.9 ± 1.3 K; T_eff = 6 ± 1 mK at G = 100 (p.10); M_CA = 22.8 pH, M_CB = 10.4 nH, ratio 2.2e-3 (p.13); Section VI.B: Φθ = 1.6e-10 Wb/rad, S_θ^imp = 9e-24 rad^2/Hz, S_τ^BA = 7e-47 N^2m^2/Hz, S_τ^th = 3e-47, T_min = 2 nK.

## 4. Methods as stated

- One sample: NdFeB micromagnet (MQP-S-11-9 powder), m = 1.4e-9 kg, R = 35.5 µm, I = 7.06e-19 kg m^2, magnetized at 10 T. All data are for this sample. Abstract, setup and conclusions name it consistently.
- Pb trap (99.95%), cylinder diameter 5 mm, hemispherical bottom radius 2.5 mm; vacuum can in liquid helium; CryoPerm shield; active vibration platform.
- Coils A, B (detection), C (feedback), eight-shaped, ~2 mm above magnet, NbTi; two-stage Magnicon SQUIDs, XXF-1 electronics.
- Feedback: SQUID A output through SR560 low-pass (f_c = 30 Hz), gain G, into coil C.
- Pressure: Pirani-Penning gauge at room temperature.
- Fitting: f0, Γ0, a at p_hi zero gain; then g (A), g and η (B); at p_lo f0, g, c (and η) at G=5, then f0 fixed; Γ̃0 from ringdown.
- Not stated: PSD estimation (window, averaging time, one- or two-sided), frequency resolution, acquisition duration per gain, number of repeats, fit objective and uncertainty method, gain values' units, whether SQUIDs were run in flux-locked mode, error bar definition in Figs. 5, 7, 8, order of measurements and time between the two pressures.

## 5. Supplementary material

None supplied and none referred to (appendices A-C are in the PDF).

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

1. A librational mode is cooled by magnetic feedback with dedicated coils (abstract). Tier 2.
2. Q ≈ 7.7e2 and 1.6e5 (abstract). Tier 1.
3. T = 7.9 ± 1.3 K without feedback at low pressure (abstract, VII). Tier 2.
4. T_eff = 6 ± 1 mK (abstract, VI.A, VII). Tier 2.
5. Cooling by about three orders of magnitude (VII). Tier 2.
6. Dual detection reveals squashing and cross-talk (abstract, VII). Tier 1.
7. The model describes the data (abstract, IV, VI.A). Tier 2.
8. A realistic path to ground-state (nanokelvin) cooling (VII). Tier 2.

## 8. Open questions

- Q-1: Why does the intro say "two or three orders of magnitude" when high-pressure g ≤ 32 (p.3, p.7)?
- Q-2: Do g(A) and g(B) agree at high pressure as stated (p.7)?
- Q-3: Is g_lo/g_hi equal to Γ_hi/Γ_lo for both detectors, given the stated change of a_A (p.8)?
- Q-4: Does detector B's data follow the model at G = 100, 200 (Fig. 6b)?
- Q-5: How does T depend on assuming the overall coupling unchanged (App. B)?
- Q-6: Does S_τ^BA = 7e-47 respect Eq. (26) with S_θ^imp = 9e-24 (p.11)?
- Q-7: Is 2 nK above the zero-point energy of a ~130 Hz oscillator (p.11)?
- Q-8: Is Fig. 11 normalised as labelled (p.14)?
- Q-9: Pressure "three orders of magnitude" (p.7) against Table I?
- Q-10: Cross-talk "less than 0.2 percent" (p.3) against 2.2e-3 (p.13)?
- Q-11: Prior work: T_eff ∼ 300 mK and masses 1e-5 to 1e-4 kg (p.2) against refs 47, 48?
- Q-12: Ringdown uncertainty "much lower than 1%" (p.12) against ±0.3e-4 Hz (p.7)?
- Q-13: Are references 35, 56, 57 recorded correctly?
