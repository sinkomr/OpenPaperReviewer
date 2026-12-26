# Phase 0: extraction

## 1. Bibliographic header

- Title: High-Harmonic Electrically Driven Spin Resonance by Quantum Spin Torques
- Authors as printed: Richard Schlitz, Stepan Kovarik, Jose Reina-Gálvez, Aishwarya Vishwakarma, Dominic Ruckert, Nicolás Lorente, Christoph Wolf, Pietro Gambardella, Sebastian Stepanow
- Identifier: arXiv:2612.34505v1 [cond-mat.mes-hall], submitted 21 December 2026; reviewed version v1, 7 pages
- Listed journal reference: Physical Review Letters 137, 246703 (2026), doi:10.1103/jblf-8l39 (the published version was not opened)
- Publicly available: yes
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2612.34505v1); OpenAlex lists the work as not retracted. The publisher page refused the fetch (HTTP 403), so it was not checked for notices.

## 2. Abstract (verbatim)

"Nonlinear driving of electron spin resonance (ESR) is key to frequency mixing and up-conversion processes involving spin dynamics. Here, we demonstrate second- and third-harmonic driving of a single spin in a pentacene molecule using a radio-frequency electric field in a scanning tunneling microscope. High harmonic resonances in the tunneling current appear when the system is driven at integer fractions of the Larmor frequency, reaching amplitudes up to 20% of the linear response. Unlike multi-photon high harmonic generation found in quantum dots, our results are explained by the time-dependent modulation of the tunneling barrier and spin-dependent tunneling, which introduce transport nonlinearities in the presence of spin-polarized currents. This work establishes spin torque mediated by electron transport as a novel mechanism in nonlinear ESR that is applicable to both molecules and quantum dots."

The listing abstract matches.

## 3. Figures, tables and equations

- Fig. 1 (p. 2): schematics, STM image, dI/dV (panel e; feedback opened at 250 pA, 1.2 V; SOMO peak near -700 mV, SUMO near +900 mV).
- Fig. 2a-b (p. 2): 1f and 2f spectra at 4.68-9.11 GHz; I = 150 pA, Vdc = -450 mV, Vrf ≈ 260 mV. Resonance fields read from Fig. 2b (±0.004 T): 1f 0.166, 0.214, 0.251, 0.277, 0.323 T; 2f 0.338, 0.426, 0.500, 0.554, 0.641 T.
- Fig. 2c (p. 2): one resonance (a dip of about 0.2 pA) at B = 2.59 T, f = 36.3 GHz; I = 100 pA, Vdc = 650 mV, Vrf ≈ 230 mV.
- Fig. 3a-b (p. 3): ΔIp(Vrf) and 2f/1f ratio; f = 18.3 GHz, 160 pA, 650 mV. Ratio 3.5 % at 60 mV, 8.4 % at 105 mV, about 17 % at 215 mV, maximum 20 % at 300 mV. In 3a a 2f point at about 45 mV (1.3 pA) lies above the 1f point there (1.0 pA).
- Fig. 3c-e (p. 3): constant-height current, 1f and 2f maps; 18.257 and 9.13 GHz, Vrf ≈ 215 mV, B = 636.3 mT, setpoint 250 pA at 650 mV. From the colour bars (±0.5 pA), upper lobe: 1f +5.2/-4.5 pA; 2f +4.5/-1.6 pA.
- Fig. 4a (p. 4): 1f, 2f, 3f spectra at -200 mV. Peak-to-peak about 11, 2.9, 0.5 pA.
- Fig. 4b-c (p. 4): ΔIa, ΔIs against Vdc; 2f plotted ×4, 3f ×16; I = 50 pA, Vrf ≈ 180 mV, 18.22, 9.11, 6.00 GHz. 3f measured only for |Vdc| ≤ 300 mV. As plotted (±0.15 pA), (ΔIa, ΔIs): at -100 mV 1f (2.55, -1.15), 2f×4 (2.4, -5.8); at -150 mV 1f (3.6, -1.65), 2f×4 (4.5, -5.3); at -250 mV 1f (6.35, -1.45), 2f×4 (4.95, 2.9).
- Eq. (1) (p. 4): γTσ(t) = γTσ0 (1 + AT cos 2πft)^2. Eq. (2) (p. 5): exchange field along n_T.
- Fig. 5 (p. 5): simulations. 5a at Vdc = -900 mV; 5b ΔIa/|Idc|, ΔIs/|Idc| for 1f and 2f×4; 5c 2f amplitude against Vdc and tip angle α, maximum about 6 % at 140°, -650 mV.
- Values in text (p. 3): r1f = 28.3 ± 0.3 GHz/T, r2f = 14.5 ± 0.2 GHz/T; Btip = -2 ± 2 mT (1f), -16 ± 6 mT (2f); B ≈ 2.6 T gives 72.6 GHz; setup bandwidth f < 40 GHz [38].

## 4. Methods

- Sample: "pentacene molecules adsorbed on a two-monolayer MgO film on Ag(001) in a low-temperature STM at 4.5 K" (p. 2). Abstract and summary speak of "a pentacene molecule"/"a single-spin molecule"; introduction of "individual pentacene molecules". The number of molecules and tips, and which figure used which, is not stated.
- Magnetic tip; rf voltage applied to a wire antenna; lock-in detection with amplitude modulation of the rf; magnetic field along the surface normal (pp. 2-3).
- Analysis: fit of symmetric and antisymmetric Lorentzians; ΔIp = sqrt(ΔIs^2 + ΔIa^2) (p. 3).
- Model: single-orbital Anderson model, quantum master equation, Floquet treatment; parameters in [36] (pp. 4-5).
- Unstated in the main text: how Vrf is calibrated at each frequency; spectral purity or harmonic filtering of the rf source and line; numbers of molecules, tips and repeats; uncertainties on amplitudes; tip height against bias; rf frequency used for the 2f data of Fig. 3a-b.

## 5. Supplementary material

Not supplied. Ref. [36] points to the publisher's supplement (methods, mechanical-motion estimate, field maps, raw bias spectra, theory and simulation parameters). The arXiv listing has no ancillary files; the publisher URL returned HTTP 403 on 2026-12-26.

## 6. Data and code availability

No statement in the arXiv v1 text.

## 7. Headline claims

1. Second-harmonic driving is demonstrated (abstract; p. 3). Tier 2.
2. Third-harmonic driving is demonstrated (abstract; p. 4). Tier 2.
3. The results are explained by transport nonlinearity from a modulated tunnel barrier and spin-dependent tunneling (abstract). Tier 2.
4. First- and higher-harmonic responses are driven by field-like and damping-like torques (p. 5). Tier 2.
5. Transport spin torque is a novel nonlinear-ESR mechanism applicable to molecules and quantum dots (abstract). Tier 3.

## 8. Open questions

- Q-1: Was the harmonic content of the rf source and line measured or filtered (all pages)?
- Q-2: Why is the 2f/1f ratio in the Fig. 3d,e maps far above the Fig. 3b value at a similar Vrf (p. 3)?
- Q-3: Do Fig. 4b,c ratios at low |Vdc| exceed the quoted 20 % (p. 4)?
- Q-4: Which molecule and tip, and how many, underlie each figure?
- Q-5: Does the 16 mT difference in Btip survive a fit with the 2f slope fixed (p. 3)?
- Q-6: Does the third harmonic appear at more than one frequency, and how does it scale with Vrf (p. 4)?
- Q-7: How does "all three harmonics" at SOMO and SUMO follow when 3f stops at ±300 mV (p. 4)?
- Q-8: Which simulated features are absent from experiment (Fig. 5b against Fig. 4b,c)?
- Q-9: What rf frequency was used for the 2f data of Fig. 3a,b (p. 3)?
