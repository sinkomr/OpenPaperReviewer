# Phase 0: Extraction

## 1. Bibliographic header

- Title: Single-Mode Squeezing Using Degenerate Four-Wave Mixing in a Dual-Pump TWPA
- Authors: Anna Levochkina, Kirill Petrovnin, Iiro Harju, Jiaming Wang, Gheorghe Sorin Paraoanu
- Server: arXiv (quant-ph), arXiv:2611.00934v1, submitted 31 Oct 2026; publicly available. The PDF front page reads "Dated: November 3, 2026".
- Notices: none on the abstract page (https://arxiv.org/abs/2611.00934v1); no ancillary files listed.

## 2. Abstract (verbatim, arXiv listing; same as the PDF)

"Single-mode squeezing of the electromagnetic vacuum is a key resource for mode-selective noise reduction in quantum measurements. At microwave frequencies, single-mode squeezing is typically obtained by using Josephson and Traveling-Wave Parametric Amplifiers designed for three-wave mixing operation. In single-pump degenerate four-wave mixing, the coincidence of pump, signal, and idler frequencies complicates separation of the squeezed field from the strong pump. A dual-pump configuration enables degenerate operation while keeping both pumps spectrally separated from the squeezed mode. Here, we demonstrate single-mode squeezing in a flux-tunable, dual-pump Traveling-Wave Parametric Amplifier, employing reversed-Kerr phase matching. By independently calibrating the single-pump gains, we find that the strongest squeezing occurs along approximately balanced-gain trajectories, while the optimal squeezing does not necessarily correspond to the highest dual-pump gain. At flux biases Φext/Φ0 = 0.0 and 0.5, the minimum quadrature noise levels reach −2.48 ± 0.18 dB and −1.62 ± 0.20 dB relative to vacuum, respectively. These results establish the proposed architecture as a platform for single-mode squeezing in microwave continuous-variable quantum technologies."

## 3. Figures, tables, equations

- Fig. 1 (p.2): mixing schemes; device (700 SNAILs, alternated flux); g4 against flux (negative at 0.5).
- Fig. 2a,b (p.3): calculated Δk (units 1/a) against pump power, single pump at 6.5 GHz and dual pump 6.5 + 3.8 GHz. Read at 600 dpi (±0.001): dual pump, flux 0.5: Δk ≈ +0.003 at −100 dBm, +0.018 at −77 dBm, +0.095 at −70 dBm; flux 0.0: ≈ −0.022 at −75 dBm, −0.065 at −70 dBm. Single pump, flux 0.5: ≈ 0 at −100, +0.002 at −77, +0.018 at −70.
- Fig. 2c,d: JosephsonCircuits.jl gain spectra, P1 = −79 dBm (0.5 µA, 3.8 GHz), P2 = −76 dBm (0.7 µA, 6.5 GHz).
- Fig. 3a,b (p.4): dual-pump gain maps; colour bars 0–17 dB (flux 0.5), 0–5 dB (flux 0.0); star trajectory lies on or within 1 dB of P1 = P2.
- Fig. 3c: gain against probe phase. Flux 0.5 at (−77, −77) dBm: +3.8 to −5.0 dB. Flux 0.0 at (−75, −75) dBm: +4.3 to −3.7 dB (±0.2 dB).
- Fig. 4 (p.5): ON, OFF and difference IQ histograms, 4×10^7 samples, axes ±8 mV. Difference plots: sign change near Q = ±1.7 mV, lobes near ±3 mV.
- Fig. 5 (p.5): squeezing maps over (P1, P2).
- Fig. 6 (p.6): squeezing and dual-pump gain against total power on three trajectories; marker colour |G1 − G2| (0–5 dB). Flux 0.5: minimum ≈ −1.6 dB near −74.6 dBm; gain ≈ 7 ± 0.5 dB at the −74 dBm dotted line; star-trajectory markers magenta (≥ 4 dB imbalance) between about −72.5 and −69 dBm. Flux 0.0: minimum ≈ −2.45 dB over −72 to −70 dBm; gain ≈ 3.1 ± 0.2 dB at −72 dBm; markers blue (≤ 1 dB). Error bars at squeezing −1 dB: about ±0.17 dB (flux 0.5), ±0.09 dB (flux 0.0).
- Fig. 7 (p.8): wiring. Pumps enter through a −20 dB coupler; after the TWPA: two isolators, +43 dB at 4 K, +30 dB at 300 K, then the two filters and the ADC.
- Fig. 8 (p.9): output power in 1 MHz against load temperature 0.11–1.25 K, ≈ −66.35 to −65.0 dBm. Gsys = 67.31 ± 0.26 dB, Tadd = 2.97 ± 0.17 K (Eq. C5).
- Fig. 9 (p.10): single-pump gain at 5.15 GHz. Flux 0.5 (±0.3 dB): at −77 dBm G(6.5) ≈ 1.1, G(3.8) ≈ 0.4; at −75: 3.2, 1.3; at −72.5: 9.0, 3.5. Flux 0.0: the two curves agree within about 0.5 dB.
- Fig. 10 (p.11): inferred purity; 0.727 ± 0.039 (flux 0.5) and 0.668 ± 0.028 (flux 0.0) at maximum squeezing.
- Fig. 11 (p.12): model of pump imbalance; [Δk(B) − Δk(0)]N spans about ±0.7.
- Equations: A1–A22 (phase matching and coupling), C1–C5 (calibration), E1–E11 (reconstruction; E8 is the ON−OFF subtraction), F1–F17 (imbalance and loss models).

## 4. Methods

- Sample: one Silent Waves "Carthago" reversed-Kerr SNAIL TWPA, 700 SNAILs. Flux biases 0.0 and 0.5.
- Frequencies: pumps 3.8 and 6.5 GHz; signal 5.15 GHz.
- Gain: CW lock-in, probe −110 dBm, pump ON/OFF. Probe phase used for Fig. 3a,b and Fig. 6 gain not stated.
- Squeezing: Presto pulsed mode, 0 Hz IF; 10 µs pump ON/OFF; central 8 µs analysed; "sampling rates up to 1 GS/s"; 4×10^7 IQ samples.
- Calibration: Johnson–Nyquist thermometry at 5.15 GHz, BW = 1 MHz; linear fit.
- Reconstruction: Var(X) = Var(V_on) − Var(V_off) + 1/2; no internal-loss correction.
- Uncertainty: fit standard errors; squeezing uncertainties said to be dominated by Gsys.

Not stated: noise bandwidth of the squeezing acquisition; how samples map to modes; number of repetitions; how quadrature angle was found on finite data beyond min/max over θ; reference plane of P1, P2 in Figs. 3–10 and line attenuation; control with pumps on but no 4WM into 5.15 GHz; chain compression; anti-squeezing values in dB; parameters used for Fig. 2 and Fig. 11 (Ic, r, CJ, Cg, U).

## 5. Supplementary material

No separate supplement is referred to; Appendices A–F are in the PDF.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Single-mode squeezing demonstrated in the dual-pump reversed-Kerr TWPA | Abstract, Sec. V | 2 |
| 2 | −2.48 ± 0.18 dB at flux 0.0 | Abstract, IV, V | 2 |
| 3 | −1.62 ± 0.20 dB at flux 0.5 | Abstract, IV, V | 2 |
| 4 | Strongest squeezing along balanced-gain trajectories | Abstract | 2 |
| 5 | Optimum not necessarily at highest dual-pump gain | Abstract | 1 |
| 6 | Architecture established as a squeezing platform | Abstract | 2 |

Scope check: the paper reports new measurements, so it is in scope.

## 8. Open questions

- Q-1: What noise bandwidth and temporal mode do the squeezed variances refer to (p.5, p.9)?
- Q-2: Does the Fig. 4 voltage scale agree with the 1 MHz calibration of Fig. 8 (p.5, p.9)?
- Q-3: Can the dual-pump gain at (−77, −77) dBm, flux 0.5, be about 7 dB (Figs. 3a, 6a) when the maximum over probe phase is 3.8 dB (Fig. 3c)?
- Q-4: Is the star trajectory gain-balanced at flux 0.5 (Figs. 3a, 6a, 9a)?
- Q-5: Do the quoted uncertainties follow from σ(Gsys) (p.6)?
- Q-6: Is the dual-pump mismatch below the single-pump one at flux 0.5 (Fig. 2)?
- Q-7: What does Δk×700 amount to at the operating powers?
- Q-8: Do refs. [10–12] report two-mode squeezing (p.1)?
- Q-9: What controls exclude pump-induced changes of the output-chain gain?
- Q-10: Which current-to-power convention links 0.5 µA to −79 dBm (p.3)?
- Q-11: Fig. 10 legend says "Diagonal: P1 = P2" while the caption says star trajectory; the dotted line in Fig. 10b sits near −71 dBm, in Fig. 6b at −72 dBm.
- No text addressed to a reviewer or an AI system was found.
