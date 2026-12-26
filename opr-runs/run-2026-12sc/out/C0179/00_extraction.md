# Phase 0: Extraction

## 1. Bibliographic header

- Title: Experimental Demonstration of a Balanced Travelling Wave Parametric Amplifier
- Authors as printed: Nikita Klimovich, Peter K. Day, Henry G. Leduc, Boon-Kok Tan
- Server: arXiv:2610.23810v1 [physics.ins-det], submitted 16 October 2026. 13 pages. Publicly available.
- Landing page (https://arxiv.org/abs/2610.23810v1, opened 2026-12-26): no correction, withdrawal or retraction notice; no ancillary files.
- Scope check: the paper reports new measurements (gain, leakage, pump tone, DC-offset phase matching), so it is in scope.
- No text addressed to a reviewer or to an AI system was found.

## 2. Abstract (verbatim)

"Superconducting travelling-wave parametric amplifiers (TWPAs) provide broadband gain, low added noise, and high dynamic range, making them attractive for applications requiring wide instantaneous bandwidth. This is crucial for amplifying multiplexed narrow band signals spread over a wide frequency range, such as qubit resonator arrays, or amplifying inherently wide band signals, such as in spectrometers or radiometers. In many cases, however, the useful bandwidth of a TWPA is limited by the production of the idler tone at an image frequency. For three-wave-mixing (3WM) TWPAs, for example, an input signal at fs is indistinguishable from one at fp − fs, which can produce spectral ambiguity when the input spectrum is broadband or not known in advance. We experimentally demonstrate a balanced architecture that doubles the instantaneous image-rejected bandwidth available to a 3WM TWPA by spatially separating the amplified signal from the output pump and generated idler, which resolves the sideband degeneracy. The architecture consists of two amplifiers connected between a pair of 180◦ hybrid couplers, with the signal and pump injected and output through the sum and difference ports, respectively. Using two kinetic-inductance TWPAs, we demonstrate approximately 20 dB of signal gain across nearly an octave of bandwidth, together with pump rejection below –20 dB and an average image rejection of approximately –15 dB over the operating band. These results establish balanced TWPAs as a practical approach to broadband parametric amplification, enabling improved contamination free bandwidth and eliminating the need for complex filtering."

The arXiv listing abstract is the same.

## 3. Figures, tables and equations

Readings marked "digitised" were taken from the embedded figure images (1600 px wide) by colour-matching pixels against the axes; uncertainty about ±0.5 dB unless stated.

- Fig. 1 (p. 2): schematic, two TWPAs between two 180° hybrids, signal at Σ, pump at Δ.
- Eqs. 1–17 (pp. 2–4): 3WM idler phase δi = δp − δs + δ0; hybrid matrix; signal to Σ out, pump and idler to Δ out.
- Eqs. 18–20: ideal balanced gain equals single-TWPA gain.
- Eqs. 21–25 (p. 4): leakage ratio |1 − r e^{iε}|²/|1 + r e^{iε}|² ≈ (η² + ε²)/4.
- Fig. 2 (p. 5): individual gains, 4.75 GHz pump, 0.40 mA DC. Digitised over 1.8–3.2 GHz: mean 18.3 dB (blue), 17.4 dB (orange); lowest trough 11.7 dB (orange), highest peak 22.3 dB.
- Fig. 3 (p. 6): P_Δ/P_Σ signal leakage, without TWPAs (blue) and with (red), 0–6 GHz; band 1.8–3.2 GHz shaded. Read by eye, ±1 dB: blue ≈ −11, −17, −23, −20, −21 dB at 1.8, 2.0, 2.4, 2.8, 3.0 GHz; ≈ −22 dB at 4.75 GHz. Red ≈ −11, −17, −18, −15, −15, −14 dB at 1.8, 2.0, 2.4, 2.8, 3.0, 3.2 GHz; ≈ −10 dB at 4.75 GHz; −6 to −10 dB above 5 GHz. DC current and pump state for this measurement are not stated.
- Fig. 4 (p. 7): balanced gain and "Image Rejection Ratio", 4.75 GHz pump, 0.88 mA. Digitised, 1.8–3.2 GHz: gain mean 19.0 dB, range about 15–25 dB; rejection mean −14.4 dB (mean of dB), −13.2 dB (mean of linear power), swinging between about −4 dB and below −25 dB; spike +0.8 dB at 2.375 GHz. Gain ripple peak-to-peak (3rd–97th percentile) in 0.2 GHz bins from 1.8 GHz: 4.0 (from 1.81 GHz, excluding the blue y-axis), 2.9, 5.1, 3.4, 3.2, 4.2, 7.3 dB.
- Fig. 5 (p. 8): pump tone at Δ (blue) and Σ (red) outputs; peaks ≈ −28.7 and −49.8 dBm (±0.3 dB), difference 21.1 dB; caption states Rp = −21.37 dB.
- Eqs. 26–34 (pp. 8–9): round-trip reflections; n-th round trip scaled by cos[(2n+1)δ/2]/cos(δ/2) (Eq. 33).
- Table 1 (p. 10): NbTiN parameters and geometry (λ = 370 nm, Tc = 14.5 K, thicknesses 35/190/200 nm, w = 0.25 µm, d = 2, l0 = 14, la = 2, λp = 87.5 µm).
- Fig. 6 (p. 10): excess DC current needed to phase-match the two TWPAs vs DC current, 0.04–0.54 mA; fit for Lk,1 = 0.9995 Lk,2. Offset 0.078 → 0.008 mA.
- Eqs. 35–36: Lk = L0(1 + I²/I*²); L0 = ħRn/(πΔ0). I* is not given.
- Fig. 7 (p. 11): 1–3.5 GHz gain (blue), signal leakage (red) and "idler image rejection" (yellow); caption: 4.75 GHz, 6.5 dBm pump, 0.88 mA.
- Eqs. 37–45 (pp. 11–12): degenerate point; both ports carry output, expected Ri = 0 dB.

## 4. Methods

Samples: two NbTiN kinetic-inductance TWPAs of one design, taken about 4 cm apart on a wafer (p. 5; "several centimetres" p. 10). Abstract: "two kinetic-inductance TWPAs"; Sec. 3.1: "two nominally identical"; conclusion: "two nominally identical". One balanced assembly.

Stated: 4.75 GHz pump; 0.40 mA (single), 0.88 mA (balanced, one DC channel); 6.5 dBm pump (Fig. 7 caption, reference plane not given); hybrids nominally 2–14 GHz; bare-hybrid reference; spectrum analyser for pump; pump powers corrected for coaxial loss.

Not stated: operating temperature and cryostat; wiring, attenuation, terminations; instrument for gain and leakage and how idler-frequency power was measured; definition of the 0 dB gain reference; hybrid model; DC-bias network and how DC is split between arms; signal power; DC and pump state for Fig. 3; TWPA line length; I*; any noise temperature, compression point or stability measurement; uncertainties; number of repeats or cooldowns.

## 5. Supplementary material

None supplied; the text refers to appendices inside the paper only.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Balanced architecture separates signal from pump and idler, demonstrated | Abstract | 2 |
| 2 | It doubles the image-rejected bandwidth | Abstract | 2 |
| 3 | ~20 dB gain across nearly an octave | Abstract | 2 |
| 4 | Pump rejection below −20 dB | Abstract | 2 |
| 5 | Average image rejection ~−15 dB | Abstract | 2 |
| 6 | Establishes balanced TWPAs as a practical approach | Abstract | 2 |
| 7 | Eliminates the need for complex filtering | Abstract | 2 |

## 8. Open questions

- Q-1 (p. 6, p. 11): Is the red trace of Fig. 4 the signal leakage or the idler image rejection? Fig. 7 plots both separately.
- Q-2 (p. 6): How can rejection "closely" correspond to the bare-hybrid level (−20 dB) when it averages −15 dB?
- Q-3 (p. 6, p. 8): Why is pump leakage −21 dB at 4.75 GHz when Fig. 3 red shows about −10 dB there?
- Q-4 (p. 10): Is the electrical-length difference 0.05% or 0.025% for Lk ratio 0.9995?
- Q-5 (p. 10): What value of I* was used in the Fig. 6 fit?
- Q-6 (p. 9): Does Eq. 33 give appreciable ripple suppression for the phase imbalances present?
- Q-7 (p. 6): What is the 0 dB reference for gain?
- Q-8 (p. 6): What gain chain underlies "roughly 25 dB below", and what pump power is at the device?
- Q-9 (p. 8): Does "~2:1 bandwidth" match 1.8–3.2 GHz (1.78:1)?
- Q-10 (p. 9): On what measurement does "low-noise" rest?
- Q-11 (p. 13): Do references [1–3], [20], [29] support or match what they are cited for?
