# Phase 0: Extraction

## 1. Bibliographic header

- Title: Resonant filling for long-pulse operation of EuXFEL using iterative learning based feed forward
- Authors as printed: B. Richter, J. Branlard, J. Einstein-Curtis
- Server: arXiv, physics.acc-ph; identifier arXiv:2611.26223v1 (19 Nov 2026); listing comment: "4 pages, 4 figures, Poster presented at LLRF Workshop 2025"; report number LLRF2025/10
- Publicly available: yes
- Notices on the listing (https://arxiv.org/abs/2611.26223v1): none found (one version, no withdrawal comment, no ancillary files listed)

## 2. Abstract (verbatim; listing and PDF agree in content)

"A future operation scenario of the European XFEL (EuXFEL) is long-pulse (LP) mode, where the 800 superconducting radio frequency (SRF) cavities of the linac are energized with RF pulse lengths of up to 500 ms. Compared to the current, short-pulse (SP) mode with less than 2 ms, the dominant mechanical eigenmodes of the cavities at a few hundred Hertz pose a significant control challenge, as the RF pulse extends beyond a multiple of their periods. To improve energy efficiency of LP operation, cavities are operated at bandwidths in the range of tens of Hertz, a factor of 10 narrower than in SP. Due to peak power limitation of the proposed high power amplifiers, even the fill time surpasses mechanical mode periods. This paper presents experimental evaluation of two feed forward adaptation approaches to facilitate resonant-filling despite mechanical mode transients: In a single-cavity regulation setup, the RF drive phase is adjusted to match the Lorentz force detuning induced cavity phase shift. In vector-sum RF regulation systems, the incident phase cannot be adjusted to each cavity individually, so the concept is inverted by adapting mechanical cavity tuner drives to match each individual cavity resonance trajectory with a fixed common RF drive phase."

## 3. Figures, tables, equations

- Eq. (1), p.1: Δf_LFD = k V_acc²; "k varies between −1.2 and −0.7 Hz/MV²".
- Eqs. (2)-(4), p.1: resonant filling V(t), phase integral, closed form.
- Eq. (5), p.2: n-step-ahead error-filtered ILC law.
- Fig. 1, p.2: model V_acc, Δf, Φ_ref for f1/2 = 32 Hz, k = -0.8 Hz/MV²; fill to 10 ms. Read from the 450 dpi crop (±0.1 ms, ±3 Hz, ±3°): V(10 ms) = 15 MV; Δf(0) = 180 Hz, Δf(10 ms) = 0; Φ_ref: -175° at 0, wraps at ≈4.9 ms, 0° at 10 ms.
- Fig. 2, p.3: phase ILC, cavity voltage and phase difference over 0-100 ms for i = 0, 50, 100, 125, 200, 1000. Voltage at i = 1000 ≈ 10.5 ± 0.1 MV at 100 ms. i = 200 dips to ≈9.1 MV near 50 ms (i = 125 ≈ 9.7 MV). Phase error i = 1000: slowly varying part ≤ 13 ± 1°, brief spikes to ≈ 23° near 48.5 ms; i = 200 up to ≈ 48°.
- Fig. 3, p.3: cavity voltages after 100 pulses of detuning ILC; RF from 5 ms, fill to 15 ms, flattop to 35 ms. Flattop-end values (±0.1 MV): C2 9.3, C3 12.3, C4 10.25, C5 10.2, C6 9.15, C7 9.2, C8 9.65, VS/7 10.0. Q_L: 2.1, 2.0, 1.3, 1.7, 1.7, 1.4, 1.6 (×10⁷).
- Fig. 4, p.3: detuning RMSE per cavity, pulses 0-200 (axis clipped at 25 Hz); lines at pulses ≈32 and 53. Digitised (±0.5 Hz; overlapping lines hide samples): pulses 60-200 per-cavity medians 2.7-4.4 Hz, extremes 1.6-8.1 Hz; C5 and C6 start at ≈8-9 Hz at pulse 0.
- No tables.

## 4. Methods

- Facility: CMTB; one EuXFEL-type cryomodule, no beam; CW-capable 40 kW IOT feeding 8 cavities through waveguide distribution with fixed power fractions; 1 Hz repetition (p.2).
- IOT nonlinearity: additional ILC in phase ILC experiment; static inversion in detuning ILC (p.2).
- Error filter H: second-order Butterworth, forward-backward, "as described in [4]"; 4 kHz (phase), 300 Hz (detuning).
- Phase ILC: cryomodule XM50.1, f1/2 ≈ 16 Hz (Q_L = 4×10⁷; modified module, down to 10 Hz), flat initial drive phase, α = 0.2, Δf0 adapted manually (pp.2-3).
- Detuning ILC: cryomodule XM8, 7 cavities (first has defective tuner cabling), 31 Hz < f1/2 < 50 Hz, 40 ms piezo tables initialised to zero, delay n tuned experimentally, setpoint from mean V = 10 MV, mean f1/2 = 39.9 Hz, k = -0.9 Hz/MV², Δf0 = +90 Hz; detuning estimated with the observer of [5]; vector-sum RF feedback enabled at pulse 53 (p.3).

Sample lists: abstract: "single-cavity regulation setup" and "vector-sum"; methods: "cavities of XM50.1" (phase), "7 cavities of XM8" (detuning); results: Fig. 2 (cavity not named), Figs. 3-4 (C2-C8); conclusion: "seven cavities".

Unstated: which XM50.1 cavity Fig. 2 shows and whether others were tested; phase ILC drive power and pulse length in words; value of α and n for detuning ILC; time window and sampling of the RMSE; observer bandwidth and calibration; vector-sum feedback gain; whether Fig. 3 was taken with feedback on; number of repeated runs; microphonics level.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Experimental evaluation of two feed forward adaptation approaches for resonant filling | Abstract | 1 |
| H2 | Both phase and detuning ILC demonstrated experimentally | Conclusion | 2 |
| H3 | Phase ILC overcame the ponderomotive drop | Conclusion; Phase ILC results | 2 |
| H4 | Convergence was slow | Conclusion | 1 |
| H5 | Substantial residual phase errors | Conclusion | 2 |
| H6 | Detuning ILC reduced tracking RMSE below 10 Hz for all seven cavities | Conclusion | 2 |
| H7 | Demonstrates feasibility for vector-sum RF regulation | Conclusion | 2 |

## 8. Open questions

- Q-1 (p.2): Does the Φ_ref curve of Fig. 1 equal the time integral of the Δf curve in the same figure?
- Q-2 (p.3): Do the i = 1000 phase errors of Fig. 2 exceed 20°, and over what part of the pulse?
- Q-3 (p.3): Why is i = 200 worse than i = 125 near 50 ms in Fig. 2?
- Q-4 (p.3): Where are the "notable discontinuities" in the drive phase shown?
- Q-5 (p.3): Is there data for initialisation with Eq. (4)?
- Q-6 (p.3): Was vector-sum feedback on when Fig. 3 was recorded (pulse 100 > 53)?
- Q-7 (p.3): How much of the final 3-6 Hz RMSE is due to RF feedback enabled at pulse 53?
- Q-8 (p.3): Over what time window is the RMSE computed, and how accurate is the observer estimate?
- Q-9 (p.3): What does "to minimize the error at k = 0" mean, k also being the LFD constant?
