# Extraction

## 1. Bibliographic header

- Title: Tracking exciton diffusion across distance and time in rubrene microcrystals
- Authors: Moha Naeimi, Ingo Barke, Stefan Lochbrunner, Sylvia Speller
- Server: arXiv, cond-mat.mtrl-sci; arXiv:2611.37672v1, submitted 27 Nov 2026; 8 pages; publicly available
- Notices: none on https://arxiv.org/abs/2611.37672v1 (opened in this run). No ancillary files listed.

## 2. Abstract

"Exciton diffusion in organic semiconductors strongly depends on molecular packing and excitation conditions. Here, we investigate spatial exciton diffusion and diffusion dynamics in orthorhombic rubrene crystals. We determine the diffusion coefficients in the geminate time regime, in which the recombination of spin-correlated triplet-pair states dominates, and in the non-geminate recombination time regime, upon random-walk of independently diffusing triplet excitons. We show that the geminate recombination is associated with the lifetime of 3.5 ns and the dominant emission band centred at 650 nm. Moreover, the diffusion in the non-geminate regime is strongly anisotropic, with diffusion coefficients differing by orders of magnitude, depending on the crystallographic direction. Finally, the 650 nm band is proposed as a signature for geminate recombination of the triplet-pair state. Diffusion is also supportive for the observation of quantum beating, i.e., periodic oscillations in slightly delayed fluorescence, caused by superposition of spin-coherent triplet pairs from singlet fission."

The listing's abstract is the same text.

## 3. Figures, tables and equations

Values marked "digitized" were taken from the embedded figure images (4725 px wide, about 1388 ppi) by colour-thresholding the plotted points and calibrating on the axis ticks. Fit values from digitized points are good to roughly 10-20 %; they are fits to the plotted (smoothed, binned) points, not to raw data.

- **Fig. 1** (p. 2): (a) excitation spot on silicon; (b-d) emission at 10, 100, 2000 ns, each with its own colour scale; (e) zone-sectored crystal, bright top/bottom and dark side sectors; (f) a = 0.7 nm, c = 2.6 nm.
- **Eq. (1)** (p. 3): excitation-corrected standard deviation, sqrt(second moment - sigma_ex^2). sigma_ex is not given.
- **Eq. (2)** (p. 3): L(t) = sqrt(2Dt). The diffusion equation beside it is printed with D on the time-derivative side.
- **Eq. (3)** (p. 4): I(t) proportional to (1 + T0 gamma t)^-2.
- **Fig. 2** (p. 3), bright zone: (a) PL along a and c; drawn exponential labelled "tau = 3.5 ns"; T0gamma legend 0.9 and 3.1 us^-1. Digitized: the drawn exponential passes through 0.69, 0.31, 0.14, 0.045, 0.021 at 1, 3, 5, 8, 10 ns (tau about 2.6 ns); the a-axis points fitted over 0-5 ns give 2.6 ns. (b) sigma(t); legend D = 3.3e-1 and 2.1e-1 (TT), 3.5e-3 and 1.2e-4 (T...T) cm^2/s. Digitized: sigma = 0.20 um at 0.13 ns; 0.70 (a) and 0.61 (c) um at 6-12 ns; 2.10 (a) and 0.86 (c) um at 3-4 us. The solid curve (3.3e-1) follows the a-axis points. (c) lifetime map with the two regions of interest. (d) spectrum: main band near 643-650 nm, weaker 564 and 700 nm.
- **Fig. 3** (p. 4), dark zone: (a) PL with power-law lines n = -0.55 and -1.45, crossover "~3ns"; T0gamma 0.37 (a), 1.80 (c) us^-1. Digitized slopes: -0.52 to -0.61 before 3 ns; -1.0 to -1.3 over 3.5-20 ns without background subtraction. (b) sigma(t): legend D = 3.78e-3 (a), 0.67e-3 (c). Digitized: about 0.2 um at 0.1 ns, 0.33 um at 6-12 ns, 0.28 (a) / 0.22 (c) um at 20-50 ns, 1.67 (a) / 0.39 (c) um at 3-4 us. The c-axis dashed curve ends near 0.42 um at 4 us. (c) lifetime map. (d) spectrum: 564 and 600 nm bands, weak 650 and 700 nm.
- **Fig. 4** (p. 6): (a) one decay, 0-12 ns, raw and smoothed, "tau = 3.5 ns"; (b) residual after a monoexponential; (c) FFT, tallest bar labelled 0.63 GHz, neighbouring bars about 0.7 and 0.57 of it.

Values in the text (pp. 3-5): D_TT = (2.1 +/- 0.1)e-1 along a and (3.3 +/- 0.08)e-1 along c; "~ 2.6 x 10^-1" (p. 5); "~ 2.5 x 10^-1" (conclusion); T0gamma = 0.90 +/- 0.01 (a), 3.10 +/- 0.05 (c), 0.37 +/- 0.01 (a, dark), 1.80 +/- 0.08 (c, dark) us^-1; D = (3.5 +/- 0.01)e-3 (a), (1.2 +/- 0.005)e-4 (c), dark (3.78 +/- 0.003)e-3 (a), (0.67 +/- 0.002)e-3 (c) cm^2/s; L_TT = sqrt(D tau) "~ 118 nm" with tau = 3.5 ns.

## 4. Methods

- Samples: preparation "explained in details" in Ref. [10]; b-oriented, zone-sectored rubrene crystals. No list of samples or their number. p. 4 says T0gamma values "are obtained for various samples"; Figs. 2 and 3 each show one crystal inset.
- Instrument: MicroTime 200 confocal microscope, TCSPC, galvo scanner for decoupled excitation and detection; 440 and 532 nm ps lasers, 250 kHz; 20x objective; excitation polarisation along c (Fig. 1a); between a and c for the beats.
- Processing: LOESS (first order) then log binning (Figs. 2a, 3a captions); Eq. (1); fits of Eqs. (2), (3); monoexponential subtraction and FFT (Fig. 4).
- Not stated: pulse energy or fluence, NA, spot size on the crystal (only "about 1 um" on p. 6), which wavelength was used for which figure, detector time response, integration times, background subtraction, sigma_ex, fit windows and weighting, meaning of the quoted uncertainties, LOESS span, number of crystals, temperature, atmosphere, offset position used for Fig. 4.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

Captions of Figs. 2 and 3: "the raw data are available in the data repository"; no repository, DOI or link is given. No code statement.

## 7. Headline claims

1. Early-time diffusion is fast and nearly isotropic, D ~ 2.5e-1 cm^2/s (abstract, conclusion). Tier 2.
2. Geminate recombination has a 3.5 ns lifetime (abstract, p. 3). Tier 1.
3. Late-time diffusion is anisotropic (p. 2 "key result"; abstract). Tier 1.
4. The anisotropy is "orders of magnitude" (abstract). Tier 2.
5. Late-time a-axis D ~ 3e-3 cm^2/s (conclusion). Tier 1.
6. The 650 nm band is a fingerprint of geminate triplet-pair recombination (abstract, conclusion). Tier 3.
7. Quantum beats are seen without magnetic field (p. 6, conclusion). Tier 3.
8. Diffusion supports the observation of beating (abstract, conclusion). Tier 3.

## 8. Open questions

- Q-1: Do the drawn fits in Figs. 2b and 3b follow Eq. (2), given that they do not start at zero? (pp. 3-4)
- Q-2: Which of 2.1e-1 and 3.3e-1 belongs to the a axis? (p. 3, Fig. 2b)
- Q-3: Is the decay time in Fig. 2a 3.5 ns? (p. 3)
- Q-4: Does T0gamma = 0.90 us^-1 reproduce the a-axis points? (Fig. 2a)
- Q-5: Is D_c in the dark zone 0.67e-3 or 0.67e-4? (p. 5, Fig. 3b)
- Q-6: Does sqrt(D tau) give 118 nm? (p. 5)
- Q-7: What fluence was used, and does annihilation broaden the profile? (p. 2)
- Q-8: How large is sigma_ex and the instrument response relative to the 0.2 um first point? (Figs. 2b, 3b)
- Q-9: Are the beats larger than the noise, and is there a null trace? (Fig. 4)
- Q-10: Where is the data repository? (Figs. 2, 3)
- Q-11: Do "30 times lower" and "almost one order of magnitude" refer to the same ratio? (p. 4)
