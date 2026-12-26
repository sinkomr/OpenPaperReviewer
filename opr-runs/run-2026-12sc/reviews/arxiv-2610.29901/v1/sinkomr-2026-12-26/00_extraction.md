# Phase 0: Extraction

## 1. Bibliographic header
- Title: Superconducting parametric amplifiers based on arrays of unequal Josephson junction elements
- Authors as printed: Boris Chesca, Tom Dixon, Narendra Acharya, Renuka D. Pothuraju, Jacob W. Dunstan, Connor D. Shelly, Oscar W. Kennedy (Oxford Quantum Circuits)
- Server: arXiv:2610.29901v1 [quant-ph], submitted 21 Oct 2026; 15 pages. Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2610.29901v1) shows no withdrawal, correction or later version. No ancillary files listed.
- Scope check: the paper reports new measurements (spectroscopy, gain, noise visibility ratio), so it is in scope.

## 2. Abstract (verbatim; the listing's text is the same)
"Impedance matching is a crucial feature of an amplifier used to increase its instantaneous bandwidth and is typically achieved using static LC resonators. Here we show an approach to impedance matching in parametric amplifiers using arrays of unequal Josephson-junction-based elements (rf/dc SQUIDs, SNAILs, etc). The elements act either as small-footprint flux-tunable inductors forming an impedance-matching circuit, or 'active' amplifier elements which result in amplifier gain. We develop an analytical theory describing these systems, predicting a quasi-non-periodic amplifier frequency and gain modulation with applied flux and the broadening of gain bandwidths. We demonstrate this in devices using arrays of flux-focused SNAILs where flux biasing varies across the array. We find instantaneous bandwidths of 200 MHz with >17 dB of gain centred at ∼5.4 GHz in a device without a static impedance matcher. This broadening of amplifier bandwidth is stable with >100 MHz bandwidth at 17 dB gain across >1.2 GHz tunable bandwidth. Our analytical model captures flux dependence and qualitatively reproduces gain-bandwidths giving confidence in our understanding of these systems and allowing operational figures of merit to be optimised in future devices."

## 3. Figures, tables, equations
- Fig. 1 (p.2): SNAIL-array schematic, chip micrograph and reflection setup. Fig. 1c shows three SNAILs connected galvanically in series; no series capacitor is visible between them.
- Fig. 2 (p.4): calculated ωa(φ) and |g3 αp,eff|² for M=(1,2), R=(1,1.32) vs three identical SNAILs.
- Fig. 3 (p.6): calculated G(ω): 1.2 Zopt (blue, peaks ≈22.3 dB at ≈5.325 and 5.425 GHz), Zopt (orange, flat 20 dB; width at 17 dB ≈140 ± 5 MHz read from 3a), M=3 no LC (green, ≈37 MHz at 17 dB). Text: orange "between 145 and 160 MHz", green "about 32 MHz". Inset circuit: amplifier SNAIL, series capacitor, variable inductor, amplifier SNAIL. Parameters: Zopt = 506.6 Ω, LM = 15 nH, CM = 58 fF, Cp = 8.9 pF.
- Eqs. 1–6 (p.3–4): potential, inductances, ωa = 1/sqrt((L+Larray) CJPA), g3, g4. Eq. 7 susceptibility. Eq. 8 (p.5): αp,eff = αp Larray/LJ. Eqs. 9b, 9c: Δ = (1/Cp) ωLM/(4(ωLM)²+R0²); κ = (R0/Cp) 4/(4(ωLM)²+R0²). Eqs. 10a,b gain.
- Fig. 4 (p.7): single-tone S21 vs flux with fitted ωa. (a) M=(1,1,1), R=(1,1.32,1.40), α=0.25, β=0.46; (b) M=(3,1,1), R=(1,1.43,1.60), α=0.28, β=3. Horizontal fringes across both maps with spacing ≈100–130 MHz (measured from the 600 dpi rendering of 4a, ±20 MHz).
- Fig. 5 (p.7): (a,c) gain maps at low pump; (b,d) Gmax (dB) and |g3 αp,eff|² (a.u.) vs φ. In (b) peak positions agree to ≈0.02. In (d) experimental outer peaks are at |φ| ≈ 0.46 and 0.53 and theory at ≈0.49 and 0.51 (±0.005).
- Fig. 6 (p.8): (a) gain and NVR of the 180 MHz operating point with the Fig. 3 theory curve; data peaks at ≈5.305 and 5.445 GHz (theory 5.325, 5.425), gain ≈20–24 dB, NVR ≈10–11 dB. (b) gain vs pump power. (c) legend: 200 MHz (green, spans ≈4.94–5.13 GHz, centre ≈5.04, dips to ≈16.5 dB near 5.065), 180 (blue, ≈5.29–5.47, centre ≈5.38), 105 (≈5.54–5.66), 110 (≈5.96–6.08), 110 (≈6.25–6.36), and 100 MHz M=(3,1,1) (≈4.97–5.07). Reading uncertainty ±0.01 GHz.
- Fig. A1, A2 (p.10, 13): 2D potential, Larray/LJ (≈5–27), |g4 α²|².

## 4. Methods
- Devices: M=(1,1,1) (3 SNAILs) and M=(3,1,1) (5 SNAILs); single SNAIL (M=1) mentioned in text only (p.8, no data shown). Abstract: "devices using arrays of flux-focused SNAILs". Sec. II end and conclusions: M=(1,1,1) and (3,1,1). Figures show data for M=(1,1,1) (4a, 5a-b, 6a-c) and M=(3,1,1) (4b, 5c-d, 6c).
- Microstrip λ/2 resonator, width 437 µm; interdigitated input capacitor; separate weak pump port.
- Dilution refrigerator, 20 mK; VNA with two sources; solenoid flux bias. Gain = S21(pump on) − S21(pump off), 10 MHz detuning for Fig. 5. NVR = noise(pump on) − noise(pump off). Line attenuation 50 dB + ≈18 dB.
- Fit: CJPA, α, β, R tuned to Fig. 4; LS = 68 pH estimated; L from commercial software.
- Not stated: values of L, CJPA, Ic, resonator linewidth κ, flux bias and pump frequency and power for each curve of Fig. 6c, which device (chip) each curve comes from beyond M, saturation power, origin of LM, CM, Cp, Zopt, number of devices measured.

## 5. Supplementary material
None referred to beyond the appendices, which are included.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. A new impedance-matching approach using unequal JJE arrays, some acting as matching inductors and some as amplifiers (abstract, intro, conclusions). Tier 3.
2. Analytical theory predicts quasi-non-periodic frequency and gain modulation (abstract). Tier 1.
3. The theory predicts broadened gain bandwidth (abstract). Tier 2.
4. 200 MHz at >17 dB centred at ∼5.4 GHz without a static matcher (abstract). Tier 2.
5. >100 MHz at 17 dB across >1.2 GHz tunable bandwidth (abstract). Tier 2.
6. The model captures flux dependence (abstract). Tier 2.
7. The model qualitatively reproduces gain-bandwidths (abstract). Tier 2.
8. Significant bandwidth improvement over identical-element arrays (conclusions). Tier 2.

## 8. Open questions
- Q-1 (p.1, p.8): Why does the abstract give 200 MHz at ∼5.4 GHz when the 200 MHz curve in Fig. 6c is near 5.04 GHz?
- Q-2 (p.5): Is the factor 4 in Eq. 9c correct, given Ref. [36]?
- Q-3 (p.5–6): Where do LM, CM, Cp and Zopt come from, and where is the series capacitor in the device?
- Q-4 (p.5): How is αp,eff = αp Larray/LJ derived?
- Q-5 (p.8): Are the single-SNAIL data (<33 MHz) available, and what are κ for all devices?
- Q-6 (p.7): Can line-impedance ripples (fringes in Fig. 4) produce the structured gain curves?
- Q-7 (p.1, p.3, p.8): Tunable range is given as >1 GHz, >1.2 GHz and 1.5 GHz.
- Q-8 (p.8): At which flux biases were the Fig. 6c curves taken, and which SNAILs are active there?
- Q-9 (p.6): Is βS ≪ 1 without the value of L?
