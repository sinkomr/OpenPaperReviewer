# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Waveguide-integrated NbTiN single-photon detector with a 1.78 ns reset time at 532 nm
- **Authors (as printed):** Amir Targholizadeh, Saraswati Behera, Aswini K. Pattanayak, Kristina Malinowski, Jagi Rout, Holland K. Frieling, Benjamin E. C. Koltenbah, Harry A. Atwater, Pankaj K. Jha
- **Server / identifier:** arXiv:2612.08214v1 [quant-ph], submitted 4 December 2026; publicly available
- **Pages:** 15
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2612.08214v1); one version; comments field "15 pages, 4 figures".

## 2. Abstract (verbatim)

"Waveguide-integrated superconducting nanowire single-photon detectors (SNSPDs) offer an on-chip route to high-speed, low-noise photon detection, but they have been developed mostly for telecom wavelengths, whereas satellite laser ranging and many quantum emitters use visible light. Here, we report the 532 nm characterization of an SNSPD in which a 20 µm long U-shaped niobium-titanium nitride (NbTiN) nanowire absorbs the light guided in a silicon nitride waveguide. At 3.6 K the photon count rate reaches a plateau at 0.67 times the switching current, indicating saturated internal detection efficiency, and the dark count rate is at most 1 count/s up to 0.81 times the switching current. The low inductance of the short nanowire gives a reset time of 1.78 ns, about one-fifth of that reported for a waveguide-integrated NbTiN detector with a nanowire about 300 µm long. The system detection efficiency is 2.4 × 10−4, limited mainly by the free-space coupling into the grating. The system timing jitter, 82.1 ps full width at half maximum, is an upper bound dominated by the 72 ps laser pulse; assuming Gaussian profiles, removing the pulse width in quadrature leaves about 40 ps. The short reset time and low dark count rate are relevant for the time-resolved detection of visible photons guided or generated on a photonic chip."

The arXiv listing abstract matches.

## 3. Figures, tables and equations

- **Fig. 1 (p. 12).** (a) SEM images: grating, taper, waveguide, U nanowire, contact leads; period 388 nm. (b) I–V at 3.6 and 4.5 K: Ic = 13.8, 11.4 µA; Ir = 2.2, 1.8 µA (p. 3). (c) Low-bias R(T) with logistic fit: Rn = 363 ± 3 kΩ, Tcr = 8.8 ± 0.1 K (p. 3); read from the panel, data rise to ≈ 372 ± 3 kΩ at 13 K and ≈ 345 ± 3 kΩ at 10 K, above the fitted plateau at high T. (d) Ic(T) with fit I0[1 − (T/Tcsw)²]^(3/2), 3.6–7.0 K: I0 = 19.1 ± 0.2 µA, Tcsw = 8.2 ± 0.1 K.
- **Fig. 2 (p. 13).** PCR and DCR vs Ib at 3.6 K, 0.78 nW at 532 nm; Ic = 13.9 µA; plateau 5.0 × 10^5 /s; 98 % point 9.31 µA (0.67 Ic). Read from the panel (±0.003 in Ib/Ic): DCR squares of 1 count/s at Ib/Ic ≈ 0.595, 0.68, 0.708, 0.72, 0.75, 0.78, 0.79, 0.806; then 4 /s at 0.82, 11 at 0.835, 28 at 0.85. PCR − DCR stays at 5.0 × 10^5 (±0.05 × 10^5) from 0.69 to 0.975.
- **Fig. 3 (p. 14).** 999 pulses at 11.0 µA, mean pulse and fit, τ = 1.78 ns. Read from the panel: mean peak ≈ 162 ± 3 mV at ≈ 0.25 ns; shoulders/bumps at ≈ 2.6, 4.4 and 7.0 ns; abrupt drop to ≈ 0 at ≈ 4.7 ns.
- **Fig. 4 (p. 15).** (a) Delay histogram, 1 525 467 counts, FWHM 82.1 ± 0.2 ps, right-hand tail beyond the Gaussian core. (b) FWHM vs Ib 8.0–11.5 µA: 121.4 to 75.7 ps; 105.8 to 82.1 ps in the optimal range; pulse height ≈ 107 to 170 mV; open symbols with 72 ps removed (≈ 98 to 23 ps).
- **Equations in text:** logistic R(T); Ic(T) fit; A exp[−(t − tpk)/τ]; τ = L/RL (L = 89 nH for RL = 50 Ω); Lk ≈ ħRn/(πΔ) = 57 nH with Δ = 1.76 kB Tcr; √(FWHM² − 72²).
- **Tables:** none in the main text (Table S1 is supplementary).

## 4. Methods (as stated)

- **Sample:** one device: SiN waveguide (120 nm thick, 400 nm wide, n = 2.03 at 532 nm) on SiO2 (n = 1.471), ≈10 nm Al2O3 + 100 nm SiO2 cover; U-shaped NbTiN nanowire 7 nm thick, 100 nm wide, 20 µm total; grating period 388 nm; fabricated by Quantum Opus (p. 2). Abstract, results and conclusion each describe the one "SNSPD"/"device"; all data figures show it.
- **Cryostat:** attocube attoDRY800, 3.6–13.0 K; 0.82 NA cryogenic objective; green LED imaging; half-wave plate; SMU bias through 10 kΩ and bias tee (p. 3).
- **Readout:** two cascaded room-temperature LNAs (0.1–1000 MHz, ≈46 dB including bias tee); Swabian Time Tagger Ultra for counting; R&S RTE1204 oscilloscope (2 GHz, 5 GSa/s, interpolated to 50 ps) for pulses (pp. 3–4).
- **PCR/DCR:** 0.78 nW (2.09 × 10^9 photons/s) measured before the cryostat window; DCR integrated 1 s per point, without illumination; bias step 0.2 µA (p. 3).
- **Pulse analysis:** pulses with single-exponential fit R² ≥ 0.9 kept; aligned at 50 % rising edge; baseline subtraction; eight outliers removed; 999 pulses; fit from peak to first sample below 5 % of peak (p. 4).
- **Jitter:** PicoQuant LDH-D-FA-530L, 532 nm, 10 MHz; Thorlabs DET025AFC reference; time tagger high-resolution mode, 3 ps bins; trigger level 90 mV; detection probability 1.0 % at 11.0 µA; 24-point series from 0.27 % to 73.675 % (p. 5). Pulse width 72 ps from manufacturer calibration.
- **Left unstated:** whether the Fig. 2 illumination was CW or pulsed; counting trigger level for PCR/DCR; PCR integration time and number of sweeps; power-meter model and calibration and power uncertainty; window transmission; focal spot position/size; polarization dependence of the count rate; count rate versus optical power; number of devices and cool-downs; the laser intensity setting at which 72 ps applies.

## 5. Supplementary material

Not supplied: the 15-page PDF contains none, and the arXiv listing shows no ancillary files. No published version was identified. Referenced and missing: Sec. I (fabrication), Sec. II / Fig. S1 (mode simulations), Sec. III / Fig. S2 (grating FDTD), Figs. S3–S7 (I–V, readout, 4.5 K counts, reset time), Sec. VII (outlier removal), Table S1 (detector comparison), Figs. S8–S10 (jitter setup, pulse height, detection-probability series). The run is automated, so it could not be requested.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | PCR plateau from 0.67 Ic, indicating saturated internal detection efficiency | Abstract; p. 4; p. 5 | 2 |
| H2 | DCR at most 1 count/s up to 0.81 Ic | Abstract; p. 3; p. 5 | 2 |
| H3 | Reset time 1.78 ns | Title; Abstract; p. 4; p. 5 | 2 |
| H4 | The low inductance of the short nanowire gives that reset time, about one-fifth of a ≈300 µm NbTiN device | Abstract; p. 4–5 | 2 |
| H5 | SDE 2.4 × 10⁻⁴, limited mainly by free-space coupling into the grating | Abstract; p. 3 | 2 |
| H6 | System jitter 82.1 ps, an upper bound dominated by the 72 ps laser pulse | Abstract; p. 5 | 2 |
| H7 | Removing the pulse in quadrature leaves about 40 ps | Abstract; p. 5 | 2 |
| H8 | The nanowire absorbs light guided in the SiN waveguide | Abstract; p. 2 | 1 |

## 8. Open questions

- Q-1: Is the Fig. 2 illumination CW or pulsed, and what trigger level was used for counting? (p. 3)
- Q-2: With 0 or 1 count per 1 s point, what rate limit does "at most 1 count/s" carry? (pp. 3, 13)
- Q-3: How much of the count rate comes from light that reached the nanowire without being guided (scatter, substrate, direct illumination)? (pp. 3, 12)
- Q-4: Was the count rate measured versus optical power or polarization? (p. 3)
- Q-5: Is 1/e pulse decay the time in which detection efficiency recovers? (p. 4)
- Q-6: Do the reflections visible in Fig. 3 affect τ beyond the quoted window range? (p. 14)
- Q-7: Does Rn = 363 kΩ include the leads, and is Rn/200 a valid sheet resistance? (p. 4)
- Q-8: At 73.7 % detection probability a 72 ps Gaussian pulse should give a narrower first-photon histogram; why does the FWHM not change? (p. 5)
- Q-9: What is the uncertainty of the 72 ps pulse width, and was it measured at the setting used? (p. 5)
- Q-10: Does Ref. 44 (a large-area photodetector assessment) give the DET025AFC jitter of 14 ps? (p. 5)
- Q-11: Do Refs. 7, 32 and 37 report the reset times quoted, with comparable definitions? (pp. 2, 4)
- Q-12: How many devices and cool-downs do the results rest on? (whole paper)
- No text addressed to a reviewer or an AI system was found.
