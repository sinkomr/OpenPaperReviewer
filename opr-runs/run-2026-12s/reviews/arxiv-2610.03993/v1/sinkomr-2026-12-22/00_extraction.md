# Extraction

## 1. Bibliographic header
- Title: ToF-PAX-RIXS: A Time-of-Flight Spectrometer for combined ARPES and RIXS
- Authors as printed: Chafic Fawaz, Tom Lacmannn, Yaryna Lytvynenko, Sergii Chernov, Olena Tkach, Siegmar Roth, Jan O. Schunck, Amon Lanz, Jakob Dilling, Lukas Bruckmeier, Markus Scholz, Frank Scholz, Arne Meyer, Dirk Fuchs, Lara Schmieder, Yiran Liu, Matteo Minola, Bernhard Keimer, Dmytro Kutnyakhov, Kai Rossnagel, Olena Fedchenko, Angela Wittmann, Moritz Hoesch, Gerd Schönhense, Matthieu Le Tacon, Hans-Joachim Elmers, Martin Beye
- Venue: arXiv preprint, cond-mat.str-el; arXiv:2610.03993v1, submitted 2 Oct 2026. Publicly available.
- Notices on https://arxiv.org/abs/2610.03993v1: none found (no withdrawal, correction or comment).

## 2. Abstract (verbatim)
"We present ToF-PAX-RIXS, a compact instrument that combines time-of-flight momentum-microscopy angle-resolved photoemission spectroscopy (ARPES) with resonant inelastic X-ray scattering (RIXS). The latter is based on photoelectron spectrometry for analysis of X-rays (PAX). The two techniques are implemented with a single multimode electron-optical column, allowing measurements to be performed sequentially on the same sample under identical experimental conditions. In ARPES mode, the instrument records the photoemission intensity as a function of kinetic energy and two in-plane momentum components. In PAX-RIXS mode, scattered soft X-ray photons are absorbed in a thin metallic converter, and the generated photoelectrons are analyzed in energy and position of emission on the converter. The electron kinetic energy retains the spectral information of the scattered photons, while the position is related to the scattering angle and therefore to the momentum transfer, enabling simultaneous access to a finite momentum-transfer interval. We describe the mechanical design, converter assembly, scattering geometry, and multimode electron optics of the instrument. Its PAX-RIXS performance is benchmarked at the Cu L3 edge using CaCuO2, with Au, Ag, and Pt converters. The measured spectra reproduce the principal features obtained with a conventional grating RIXS spectrometer, and deconvolution yields an effective reconstructed energy resolution better than 120 meV under the present conditions. Finally, combined ARPES and PAX-RIXS measurements on the same Ca-doped YBa2Cu3O6.45 sample demonstrate the capability of the instrument to correlate electronic structure and collective excitations within a common compact platform."
The arXiv listing abstract is the same text.

## 3. Figures, tables, equations
- Fig. 1 (p.6): sketch of PAX-RIXS and momentum-microscopy modes; 4 mm converter field.
- Figs. 2–4 (pp.7–9): CAD and photographs; manipulators; ARPES and RIXS configurations. Fig. 5 (p.10): converter assembly.
- Fig. 6 (p.13): geometry; 2θ ≈ 146–166°, |Q| 0.90–0.93 Å⁻¹, Q_in-plane −0.81 to −0.68 Å⁻¹ at θ = 22.5°, 930 eV; max ~70°.
- Fig. 7 (p.14): simulated ray tracing, 900 eV, 4 mm field; ∆x 20–200 µm for contrast apertures 2–14 mm; reproduced from Tkach & Schönhense 2025.
- Fig. 8 (p.17): CaCuO2, Au/Ag/Pt. (a–c) PAX spectra, reference (orange), convolved grating data (red). Au main peak ≈1.35 cts/s, Ag ≈0.9, Pt ≈0.03. Pt reference edge 10–90 % width 0.28 ± 0.05 eV (read from Fig. 8c at 300 dpi). (d–f) deconvolutions, λ = 1e-5, 50 meV step, 1e5 (Au, Ag) or 5e5 (Pt) iterations.
- Fig. 9 (p.19): (a) deconvolved Ag spectrum, Q = (0.4,0), 500 iterations, λ = 1e-2, 40 meV step; (b) fit: magnon ≈ −0.40 eV, phonon ≈ −0.05 eV, multimagnon ≈ −0.55 eV; elastic FWHM 90 meV; (c) resolution history; "This work < 0.12 eV".
- Fig. 10 (p.20): raw PAX, Q = 0.388, 0.416, 0.444 r.l.u., offset vertically; marker positions ≈ −0.43, −0.37, −0.35 eV (± 0.05 eV).
- Fig. 11 (p.22): Ca-YBCO ARPES (a–d) and PAX-RIXS (e raw with "converter" curve; f deconvolved, one low-energy peak at ≈ −0.2 eV, no separate elastic peak).
- No tables. No numbered equations (Q = 2k sin(2θ/2), p.12).

## 4. Methods
- Samples: CaCuO2 (001) infinite-layer thin film (Sec. 5.1; data in Figs. 8–10); polycrystalline graphite (converter reference, Figs. 8); carbon tape (reference, Fig. 11e); Y0.89Ca0.11Ba2Cu3O6.45 single crystal (abstract, Sec. 5.2, conclusion; Fig. 11). Abstract and conclusion name CaCuO2 and the Ca-doped crystal.
- Instrument: P04 beamline, PETRA III 40-bunch mode (192 ns); beam 20×20 µm²; delay-line detector (80 mm for Fig. 9); ToF momentum microscope; converters ~200 nm Al foil with 10–30 nm Au, Ag or Pt (nominal 20 nm in benchmark).
- CaCuO2 settings (p.16): room temperature, 932 eV, circular polarization, incident bandwidth ≈200 meV, analyzer ≈150 meV, ~8 h per spectrum. Fig. 9: combined ≃180 meV.
- Ca-YBCO (p.21): cleaved in situ, 30 K, ARPES resolution 36 meV, hν 270 and 305 eV (text) / 275–305 eV (caption); RIXS analyzer ≈125 meV; H ≈ 0.34 r.l.u.
- Processing: deconvolution after Higley et al. 2022; fits with Gaussians and a damped harmonic oscillator.
- Not stated: background treatment and scaling of the convolved curves; converter position-to-angle calibration; how Fig. 10 regions were chosen; deconvolution parameters for Fig. 11f; incident bandwidth for Fig. 11; Ca-YBCO surface doping; inner potential for k_z; error bars anywhere; count totals.

## 5. Supplementary material
None supplied, none referred to; no ancillary files on arXiv.

## 6. Data and code availability
"Data availability: Data are available upon request." Code: not mentioned.

## 7. Headline claims
1. One column does ARPES and PAX-RIXS sequentially on the same sample (abstract; tier 2).
2. Position on converter gives simultaneous access to a finite momentum-transfer interval (abstract, conclusion; tier 2).
3. CaCuO2 PAX spectra reproduce grating-RIXS features (abstract, conclusion; tier 2).
4. Effective reconstructed resolution better than 120 meV (abstract, conclusion; tier 2).
5. Ag is the best compromise converter (conclusion; tier 1).
6. Combined measurements on Ca-YBCO demonstrate correlating electronic structure and collective excitations (abstract, conclusion; tier 2).
7. A new approach to compact multimodal soft-X-ray spectroscopy (conclusion; tier 2).

## 8. Open questions
- Q-1: How robust is the sub-120 meV width to iterations and regularization (p.19–20)?
- Q-2: Can a Pt edge be 100 meV wide with 200 meV bandwidth and 150 meV analyzer resolution (p.16, p.18)?
- Q-3: Is the Fig. 10 shift larger than the magnon dispersion over 0.388–0.444 r.l.u. (p.20–21)?
- Q-4: Do 270 and 305 eV give k_z = 8.0 and 8.5 G001 (p.21)?
- Q-5: Does Higley et al. give "two orders" for the Pt efficiency (p.11)?
- Q-6: Did Schunck et al. use non-imaging detection (p.3 vs p.5)?
- Q-7: Is −0.1 < L < 0.1 consistent with the geometry (p.16)?
- Q-8: Does Cava et al. 1987 report RIXS (p.23)?
- Q-9: What surface doping does the ARPES Fermi surface correspond to (p.21–22)?
- Q-10: Is the smooth "converter" curve in Fig. 11e data or a fit (p.22)?
- Q-11: Why is there no elastic line in Fig. 11f (p.22)?
- Q-12: Fig. 9(c) labels "Braicovich et al. 2010" (not in the reference list) and "2024" for Martinelli et al. 2022 (p.19)?
