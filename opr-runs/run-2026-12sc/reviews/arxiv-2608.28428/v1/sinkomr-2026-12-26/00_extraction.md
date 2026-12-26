# Phase 0: Extraction

## 1. Bibliographic header

- Title: Kerr nonlinearity and three-wave mixing in superconducting resonators hosting Al-InAs weak links
- Authors as printed: Vittorio Buccheri, Ivo P. C. Cools, Nermin Trnjanin, Ankit Khola, Oleg Shvetsov, Thomas Kanne, Jesper Nygård, Attila Geresdi, Simone Gasparinetti
- Server: arXiv (quant-ph). Identifier: arXiv:2608.28428, version v1 (28 Aug 2026). Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2608.28428v1) as read in this run; only v1 listed. No ancillary files listed.
- Scope check: experimental paper with new measurements. Reviewed.

## 2. Abstract (verbatim from the paper; the listing agrees apart from line-break hyphenation)

"Nonlinear microwave resonators are a versatile tool in quantum information processing, enabling parametric amplification, continuous variable quantum computing, and engineered mode interactions. Many of these applications especially benefit from cubic nonlinearities enabling three-wave mixing; at the same time, they are limited by quartic nonlinearities giving rise to undesired Kerr effects. A recurrent challenge is therefore to engineer resonators with a finite cubic nonlinearity while suppressing quartic terms. Here, we investigate a superconducting resonator hosting two weak links fabricated from an aluminum-capped indium arsenide nanowire. We characterize the Kerr nonlinearity as a function of magnetic flux and gate bias, showing that it can be tuned to zero with either control parameter. Furthermore, we experimentally demonstrate three-wave mixing in a semiconductor-superconductor hybrid device, establishing nonzero cubic nonlinearity. An effective model based on Andreev bound states qualitatively captures the observed trends. Our results validate semiconductor-superconductor hybrid devices as a promising platform for tunable nonlinear superconducting circuits, with applications in parametric amplification, quantum control of bosonic modes, and engineering interactions between microwave modes."

## 3. Figures, tables, equations

- Fig. 1 (p.2): a SEM; b circuit; c bare resonator (ωr0/2π = 6.759 GHz, Qi = 2.1e4, Qc = 2.5e3); d gate and flux spectroscopy; e power sweep at V1=V2=−1 V (dip moves from ≈6.742 to ≈6.760 GHz); f pump on/off at V1(2)=0.5(0.3) V, pump 13.518 GHz, −56 dBm. Read from 300 dpi crop of f: off-resonance level −18.5 ± 0.5 dB, OFF minimum −25.7 ± 0.5 dB, ON maximum −1.2 ± 0.5 dB.
- Fig. 2 (p.4): a δωr(φ1) for Datasets I, II, III (V1 = 0.35, 2.2, 1.25 V); b ABS schematic; c two-tone; d K(φ1) full and zoom; e |g3|(φ1). Read from 600 dpi: I |g3| data maximum 28 ± 1 kHz; II maximum 75 ± 2 kHz; data K crosses zero near φ1 = 0.70 ± 0.03 π (I) and 0.80 ± 0.02 π (II); |g3| there ≈ 13–22 kHz (I) and about 75 kHz (II) (corrected in Phase 7). No III |g3| data between about 0.6π and 1.4π. K at π: ≈ +10 (I), +38 (II), −20 kHz (III, corrected in Phase 7), ± 3 kHz.
- Fig. 3 (p.5): two junctions; a, b K at V1=1.58 V, V2=1.94 V; c, d |g3| at V1=−0.05 V, V2=1.15 V. In b, φ1=π: data peak ≈ +20 kHz, curve ≈ 0; at φ2 = 0.8π data ≈ −50, curve ≈ −83 kHz.
- Eq. 1–3 (p.3, p.5): δωr, g3 = λ³c3/6, K = (λ⁴/2)(c4 − 5c3²/3c̃2) + gc⁴/δ−³.
- Fig. S3 (p.11): extended spectroscopy. Fig. S4 (p.12): a δωkerr vs n̄ with fit labelled "δωkerr = 2Kn̄ + K′n̄²", K/2π = 230 kHz, K′/2π = 2 kHz (curve: ≈2.1 MHz at n̄=10, ≈5.8 MHz at n̄=37, concave); b bare-resonator power sweep; c, d gain extraction (d: baseline ≈ −18, OFF dip ≈ −23.5, ON ≈ −9.5 dB).
- Fig. S5 (p.13): a G0 map; b G0 vs Pa (reference line 22 dB, −1 dB point −139 dBm on the plot, −138 in text); c G and ΔSNR vs frequency. Read from 600 dpi crop of c: peak 24.1 ± 0.3 dB; width 3 dB below peak 0.35 ± 0.1 MHz; width at 10 dB ≈ 1.4 MHz; ΔSNR peak 20 dB. Text: "approximately 2 MHz".
- Fig. S6 (p.14): two-tone for I–III with τ=(0.8, 0.86, 0.97), Δ=(16, 15, 13) GHz.
- Fig. S7 (p.16): JJ2 single-junction data, Datasets IV–VI.
- Table S1 (p.15): one/two-channel Δ, τ, τ2, λ. III one-channel Δ = 9 GHz (two-channel 13); VI one-channel 9.5 (two-channel 12.8); V 15 / 13.
- Table S2 (p.15): double-junction fit parameters, separate for K and g3.
- Eqs. S2–S6 (p.12–13): n̄ = (4Ql²/Qc)(Pa/2πℏωr)(Z0/Zr); δωkerr = 2Kn̄ + K′n̄²; G(ω) Lorentzian (S4); G0 = 1 + 4κ²|2g3√np|²/(δp² + κ²/4 − 4|2g3√np|²)²; np = κe Pp/[((ωp−ωr)² + (κ/2)²)ℏωp].

## 4. Methods

- One device; one nanowire with two ≈250 nm junctions 4 µm apart (the abstract calls it "two weak links"); NbTiN resonator on sapphire; Ti/Al contacts; dilution refrigerator, 10 mK; differential drive, reflection readout with VNA; crosstalk compensation (Eq. S1); flux-to-phase linear conversion with periods 0.138 / 0.158 mA; nominal attenuation plus 6 dB cable loss for powers, "uncertainty of a few dB"; circle fit for bare parameters.
- Unstated: number of cooldowns and devices measured; how error bars in Fig. 3 are obtained; fit uncertainties of τ, Δ, λ; Ql used for S2 and S5 at each flux point; loop inductance used in S11; data-selection rule for gain points; number of averages outside Sec. E.

## 5. Supplementary material

Supplied in the same PDF (Secs. A–F, Figs. S1–S7, Tabs. S1, S2). Nothing referred to is missing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. K tuned to zero with flux (abstract, p.1) – tier 2.
2. K tuned to zero with gate (abstract, p.1) – tier 2.
3. Three-wave mixing in a hybrid device / nonzero cubic nonlinearity (abstract) – tier 2.
4. ABS model qualitatively captures trends (abstract) – tier 1.
5. Platform promising for tunable nonlinear circuits (abstract) – tier 1.
6. Operating point with negligible K and sizable g3 (conclusion, p.6) – tier 2.
7. First demonstration of nonzero cubic nonlinearity in a hybrid device (conclusion, p.6) – tier 2.

## 8. Open questions

- Q-1: Is there any measurement of K against gate voltage at fixed phase showing a zero crossing? (p.5)
- Q-2: Does the factor 2 in Eq. S3 match the fit in Fig. S4a? (p.12)
- Q-3: Is Eq. S2 dimensionally complete, and why does Z0/Zr appear in S2 but not S6? (p.12–13)
- Q-4: Does Eq. 3 with c_n defined from +U_ABS give the sign of the plotted curves? (p.5)
- Q-5: Eq. S5 uses δp² where the signal detuning is δp/2; does it also assume a lossless resonator? (p.13)
- Q-6: Is the "approximately 2 MHz" bandwidth visible in Fig. S5c? (p.14)
- Q-7: Δ is said to be fixed, but Table S1 gives different Δ for the same dataset. (p.14–15)
- Q-8: Are the 35 and 70 kHz values of |g3| the data at K = 0? (p.5)
- Q-9: Is K known at the amplifier operating point? (p.6)
- Q-10: Are "25 dB", "exceeding 20 dB" and the 22 dB reference of Fig. S5b consistent, and relative to what level is the gain? (p.2, 6, 14)
