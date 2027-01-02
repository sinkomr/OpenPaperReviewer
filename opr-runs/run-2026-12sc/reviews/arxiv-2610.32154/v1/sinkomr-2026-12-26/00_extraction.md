# Phase 0: Extraction

## 1. Bibliographic header

- Title: Photon-Number Discrimination from Increasing Time-of-Arrival Separation in Wide Superconducting Microstrip Single-Photon Detectors
- Authors as printed: Hsin-Yeh Wu, Shu-Xiao Liu, Boris Tuchming, Xavier-François Navick, Pu-Kai Wang, Yi-Ren Wu, Jia-Wern Chen, Marc Besançon, Jean-François Glicenstein, Pisin Chen, Yu-Jung Lu, Stathes Paganis
- Server: arXiv:2610.32154v1 [quant-ph], submitted 23 Oct 2026 (PDF dated 26 October 2026). Comments field: "Draft Prepared for APL". Public.
- Notices on the landing page (https://arxiv.org/abs/2610.32154v1): none found. No ancillary files.

## 2. Abstract

"Measurements of photon-number-dependent time-of-arrival (TOA) distributions in wide NbN superconducting microstrip single-photon detectors (SMSPDs) are presented. Two 10 µm-long devices with widths of 3.2 µm and 6.4 µm are characterized under pulsed 515 nm excitation. The TOA histograms are described by sums of exponentially modified Gaussian (EMG) components, with the wider device exhibiting components assigned to photon numbers up to n = 8. Adjacent TOA peaks become more distinguishable relative to their widths at higher photon number, in contrast to the compression of neighboring photon-number timing shifts observed in conventional narrow-wire SNSPDs. For the components assigned to n = 7 and n = 8, the FWHM-normalized peak separation is 2.15, and the fitted EMG distributions yield an equal-prior pairwise TOA-assignment fidelity of 99.6%. The EMG exponential-tail parameter τn decreases strongly with photon number, while the Gaussian-location parameter µn continues to shift between neighboring components. A phenomenological model motivated by absorption-site-dependent vortex processes and collective current redistribution captures these timing trends. These results support wide SMSPDs as a platform for TOA-based photon-number discrimination at high photon number, relevant to multiphoton-state characterization and photonic quantum information processing. The same geometry also provides a setting to examine how the spatial distribution of photon absorption affects vortex-assisted detection."

The listing abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 3): schematic of hotspots, edge vortex nucleation, traversal.
- Fig. 2 (p. 4): TOA histograms at three powers per device with EMG components. (a) A, linear: P = 0.21, 1.70, 5.11 µW with ⟨n⟩fit = 0.99, 2.68, 9.08. (b) B, "log" with no tick values: P = 0.80, 1.60, 1.72 µW with ⟨n⟩fit = 3.07, 7.08, 8.96.
- Fig. 3 (p. 5): (a) τn with fits to Eq. (6): A c = 7.86, p = 0.652; B c = 9.36, p = 0.540. Text: A τ1 ≈ 490 ps, τ5 ≈ 34 ps; B τ1 ≈ 2120 ps. (b) barrier proxy.
- Fig. 4 (p. 5): (a) µn. A (read ±0.01 ns): 75.89, 75.63, 75.46, 75.30, 75.21 ns for n = 1–5. B (read ±0.03 ns, error bars up to about ±0.27 ns): 17.69, 17.03, 16.57, 16.15, 15.81, 15.43, 15.11, 14.85 ns for n = 1–8. (b) µn − µc; legend γ = 0.26, β = 0.12 (A); γ = 0.13, β = 0.06 (B). (c) axis "Udep(n)/kBT", values from about +0.4 to −2.6.
- Fig. 5 (p. 6): (a) FWHM-normalised separation: A 0.76, 0.84, 1.35, 1.12; B 0.55, 0.74, 1.08, 1.12, 1.86, 2.02, 2.15 (±0.02). (b) pairwise fidelity: A 77.5, 89, 92, 87.5 %; B 89, 83.5, 85, 91, 99.3, 99.3, 99.6 % (±1).
- Fig. 6 (p. 7): Monte Carlo TOA for B for deffMC/w0 = 0.5, 1, 1.5, 2, 3, 6.
- Eqs. (1)–(2): EMG mixture, n = 1…Nmax plus constant. (4)–(6): edge barrier and τn. (7)–(10): β = deff/W and µn = µc + T0 exp[−γn/(1−nβ)], γ = αβU0/kBT. (11)–(12): separation and fidelity metrics. p. 6: deff ~ W/Nmax ≈ 0.6–0.8 µm.

## 4. Methods

- Devices: 15 nm NbN on sapphire (RF sputtering, 800 °C), Tc ≈ 9 K, laser direct writing, RIE, 5 nm Al2O3 (p. 2).
- Samples, as listed: abstract "Two 10 µm-long devices with widths of 3.2 µm and 6.4 µm"; methods "Device A has a width of 3.2 µm, whereas Device B has a width of 6.4 µm"; conclusion "The 3.2 µm- and 6.4 µm-wide devices". Figures show both, except Fig. 6 (B, simulation).
- Operation: 6 K; Isw = 90 µA (A), 220 µA (B); bias ≈ 0.80 Isw.
- Optics: PicoQuant Prima, 515 nm, 100 kHz, pulse < 170 ps FWHM; LT-APO/VIS/0.82 objective; "estimated Gaussian-equivalent beam waist is w0 ≈ 0.3 µm"; power varied.
- Readout: ZFBT-4R2GW+ bias tee, LNA-1030 (20 MHz–1 GHz, 30 dB), PicoHarp 300 with CFD, 4 ps bins, laser sync as reference.
- Analysis: EMG mixture; labels by temporal order and power dependence; conditional Poisson over 1 ≤ n ≤ Nmax; deff fixed at 25 nm "for the timing fits" (p. 4).
- Left unstated: where the optical power is measured; beam position on the strip and how w0 was obtained; integration time and counts per histogram; dark counts; fit cost function and weights; whether parameters are shared between powers; residuals; meaning of the error bars in Figs. 3–5; how many devices were made; τ0; Monte Carlo parameters (photon number, noise, number of events).

## 5. Supplementary material

Referred to for the Poisson fits (pp. 3, 5) and the full σn data and fit uncertainties (p. 6). Not supplied; not among arXiv ancillary files; no published version found. Claims resting only on it cannot be evaluated.

## 6. Data and code availability

No statement.

## 7. Headline claims (tier)

1. TOA histograms are described by EMG sums, with components assigned up to n = 8 (B) (2).
2. Peaks become more distinguishable relative to width at higher n (2).
3. This contrasts with compression of timing shifts in narrow-wire SNSPDs (2).
4. Title: discrimination arises from increasing TOA separation (2).
5. R7,8 = 2.15 and pairwise fidelity 99.6 % (2).
6. τn decreases strongly; µn continues to shift (2).
7. A phenomenological model captures the trends (2).
8. Wide SMSPDs are a platform for TOA-based photon-number discrimination at high photon number (2).

## 8. Open questions

- Q-1 Do the Fig. 2 ⟨n⟩fit values scale linearly with P, as coherent light requires? (p. 4)
- Q-2 Do the plotted component areas follow the stated conditional Poisson law? (p. 4)
- Q-3 Which β was used in the µn fits: 25 nm/W (text) or 0.12 and 0.06 (Fig. 4b)? (pp. 4–5)
- Q-4 Is a negative barrier (Fig. 4c) compatible with the activated form used? (p. 5)
- Q-5 Does the uniform-absorption assumption hold with w0 ≈ 0.3 µm on 3.2 and 6.4 µm strips? (pp. 2–3)
- Q-6 Where is P measured, given about 5×10^6 photons per pulse at 0.21 µW? (p. 4)
- Q-7 Does the absolute µn spacing grow or shrink with n? (p. 5)
- Q-8 Is the highest component "n = Nmax" or "n ≥ Nmax"? (p. 3)
- Q-9 Has CFD walk or a rise-time origin of the timing shift been excluded? (p. 2)
- Q-10 Why does Fig. 4c label the barrier Udep while Eq. (9) defines Utrav? (p. 5)
- Q-11 γ is 0.14 for B in the text and 0.13 in Fig. 4b; which is right? (p. 5)
- Q-12 What are the error bars in Figs. 3–5? (pp. 5–6)

No text addressed to a reviewer or an AI system was found.
