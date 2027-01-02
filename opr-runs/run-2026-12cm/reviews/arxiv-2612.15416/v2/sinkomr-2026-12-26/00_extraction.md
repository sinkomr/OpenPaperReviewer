# Phase 0: Extraction

## 1. Bibliographic header

- Title: Advanced analysis of beam-offset frequency-domain thermoreflectance with a line-shaped heater: A contactless tool for studying directional thermal transport
- Authors as printed: Simon Freund, Pubali Chaudhury, Mariano Campoy Quiles, Markus Retsch, Juan Sebastián Reparaz
- Venue: arXiv preprint, cond-mat.mtrl-sci ("Preprint submitted to Elsevier")
- Identifier: arXiv:2612.15416v2 (v1 9 Dec 2026, v2 10 Dec 2026); publicly available
- Notices: the abstract page https://arxiv.org/abs/2612.15416v2 shows no correction or withdrawal; no ancillary files listed.

## 2. Abstract (verbatim, from the PDF)

Heat transport in low-symmetry crystals, layered materials, and nanostructures is inherently direction-dependent. Quantifying the in-plane and cross-plane components of the thermal conductivity tensor requires measurements that isolate heat flow along a well-defined direction, ideally without contacting the sample. Frequency-domain thermoreflectance (FDTR) with a line-shaped optical heater confines the heat flow perpendicular to the line, and its beam-offset variant (BO-FDTR), which probes at offsets much larger than the beam widths, is highly sensitive to in-plane heat flow. Here, we extend the analysis of BO-FDTR in three respects. First, we develop a multilayer Green’s function analysis that accounts for the finite heater length and, by restricting the fit to large offsets with a free constant at each frequency, the analysis becomes insensitive to the beam widths. For gold-coated glass, a crossover between gold-dominated and glass-dominated lateral heat flow enables the simultaneous determination of the thermal conductivities of transducer and substrate. Furthermore, we present an empirical criterion predicting the frequency at which this crossover occurs. Second, line- and point-shaped heaters on a 2 µm thick Si membrane yield diffusivities that agree to within 5 %, and their independent extraction from amplitude and phase provides an internal validation. We further establish the minimum heater line length for undistorted phase and amplitude trends, which amounts to approximately ten and four thermal penetration depths, respectively. This material-independent design rule quantitatively explains the low-frequency deviations observed on two membranes with very different diffusivities. Third, we introduce an ultrathin, non-percolating gold nanoparticle transducer layer that ensures sample-dominated in-plane heat transport, preserving a single-material analysis for transparent samples, as demonstrated for a 50 nm thick SiNx membrane.

The listing abstract is a shortened wording of the same statements (for example it omits "heat transport ... without contacting the sample").

## 3. Figures and tables

- Fig. 1 (p. 3): schematics of point heater, line heater, line heater on Au/bulk.
- Table 1 (p. 5): validity criteria: x0 > 2(w_pu+w_pr); l_pu ≳ 4.7 μ [34]; l_pu ≳ 10 μ (phase), 4 μ (amplitude), offsets up to 100 µm; Δx_edge > 2.75 μ [30]; d < μ/2 [30]; d ≫ μ [8]; p < 1e-2 mbar [8].
- Eqs. 1-6 (pp. 3-4): 1D, K0 and 3D solutions; Eq. 3 slopes; product method. Eqs. 7-14 (pp. 5-6): multilayer Green's function with top-hat line. Eq. 15 (p. 11): sensitivities.
- Fig. 2 (p. 9): Si 2 µm membrane. (c) point heater, 63 Hz-20 kHz, mean 73.7 ± 0.7 mm²/s; D_A, D_φ, D_product agree. (f) line heater, 63 Hz-100 kHz, mean 76.2 ± 1.7 mm²/s. Read from the enlarged panel (±3 mm²/s): at 63 Hz D_A ≈ 14, D_product ≈ 30; around 2-5 kHz D_A ≈ 57-66, D_φ ≈ 90; D_φ ≈ 95 near 7.5 kHz.
- Fig. 3 (p. 10): SiNx 50 nm + Au nanoparticles, line heater, 63-1000 Hz; mean D_product 0.71 ± 0.01. (c) read from the enlarged panel (±0.005 mm²/s):

| f (Hz) | 63 | 112 | 174 | 251 | 341 | 445 | 563 | 695 | 840 | 1000 |
|---|---|---|---|---|---|---|---|---|---|---|
| D_φ | 0.862 | 0.799 | 0.759 | 0.745 | 0.739 | 0.739 | 0.737 | 0.738 | 0.730 | 0.737 |
| D_A | 0.571 | 0.636 | 0.664 | 0.675 | 0.687 | 0.679 | 0.666 | 0.687 | 0.689 | 0.690 |

  (d) SEM image, 200 nm scale bar.
- Fig. 4 (p. 11): calculated phase and ln A at 63 Hz (μ = 47 µm), l_pu = 3, 10, 30, 100, 300, 1000, 3000 µm.
- Fig. 5 (p. 12): sensitivities to k_Au, k_glass, w_pu, 0-50 µm, up to 5 kHz; crossover line near 800 Hz.
- Fig. 6 (p. 13): Au/glass data and global fit, 63 Hz-5 kHz, 10-50 µm (high frequencies stop near 31 µm). k_Au = 124 ± 1, k_glass = 0.87 ± 0.01 W m⁻¹ K⁻¹.

## 4. Methods

- Samples (Sec. 3.2, p. 7): "a 2 µm thick Si membrane with a lateral width of 5 mm, a 50 nm thick low-stress SiNx membrane ... lateral width of 1 mm ..., and a 2 mm thick piece of soda-lime glass". Glass coated with "a 40 nm thick gold transducer layer on top of a 5 nm thick titanium adhesion layer"; the model (Sec. 3.3) uses d_Au = 45 nm. Sec. 4 and conclusions name the same three samples; all have data.
- Instruments (p. 6-7): 405 nm pump modulated 63 Hz-100 kHz, 532 nm probe ≈100 µW, 10x objective, diffractive optical element giving l_pu = 400 µm, w_pu ≈ 3 µm, w_pr ≈ 1 µm, balanced detector, lock-in; offset calibrated with a CMOS camera; vacuum < 1e-2 mbar.
- Fitting (p. 8): per-frequency slopes (membranes); global two-layer fit with free constants (glass), C_p = 800 J/kg/K, ρ = 2530 kg/m³, C_Au ρ = 2.48 MJ/m³/K; data removed near the heater and at large offsets/high f.
- Unstated: number of spots or repeat runs; fit ranges and exclusion thresholds (deferred to SI); offset calibration uncertainty; flatness of the line intensity profile; pump power per sample and DC temperature rise; meaning of the ± on the mean diffusivities; SiNx density and heat capacity; weighting of phase and amplitude in the global fit.

## 5. Supplementary material

Not supplied: the PDF has no SI and the arXiv listing shows no ancillary files. Referred to: Fig. S1 (setup), Sec. S2/Fig. S2 (nanoparticles, resistivity), Sec. S3, S5 (integration, fitting), Sec. S4/Fig. S4 (crossover, sensitivities), Fig. S5 (finite length with Au film). No published version was found.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code.

## 7. Headline claims

1. Multilayer analysis with finite length, insensitive to beam widths (abstract; tier 2).
2. Simultaneous determination of k of Au and glass (abstract, conclusions; tier 2).
3. Empirical crossover criterion (abstract, conclusions; tier 2).
4. Line and point heaters agree within 5 % (abstract; tier 1).
5. Amplitude/phase internal validation (abstract; tier 1).
6. Minimum line length 10 μ (phase), 4 μ (amplitude) (abstract, conclusions; tier 2).
7. The design rule quantitatively explains the low-frequency deviations on both membranes (abstract, conclusions; tier 2).
8. Nanoparticle transducer gives sample-dominated transport, single-material analysis (abstract, highlights; tier 2).

## 8. Open questions

- Q-1 Why does Fig. 3c (SiNx) show D_A and D_φ splitting at l_pu/μ ≈ 7, above both stated thresholds for amplitude (p. 10-11)?
- Q-2 Why does D_product stay flat on SiNx but fall on Si at low frequency (pp. 9-10)?
- Q-3 Does the nanoparticle layer's heat capacity enter D (p. 9)?
- Q-4 Is the quoted ±0.01 on k_glass inclusive of C_glass, offset calibration (p. 13)?
- Q-5 Conclusions say "for l_pu ≳ 4 μ, the amplitude slope increases strongly"; should it be ≲ (p. 13)?
- Q-6 Au thickness 40 nm + 5 nm Ti vs "45 nm thick Au" (pp. 7, 11).
- Q-7 Measured Si reduction 17 % vs quoted model 28 % (p. 8).
- Q-8 Is D = 0.71 mm²/s "similar" to Ref. [40] (p. 10)?
