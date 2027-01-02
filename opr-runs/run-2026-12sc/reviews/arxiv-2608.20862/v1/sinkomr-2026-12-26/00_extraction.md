# Extraction

## 1. Bibliographic header

- Title: Time-Resolved Thermal Susceptibility Mapping via Low-Temperature Scanning Laser Microscopy
- Authors as printed: N. Lejeune, S. Van der Heyde, A. V. Silhanek
- Server: arXiv:2608.20862v1 [cond-mat.supr-con], 21 Aug 2026 (PDF dated 24 Aug 2026). Public, CC BY 4.0. 11 pages.
- Notices: none found on https://arxiv.org/abs/2608.20862v1 (only v1 listed, no comments, no ancillary files).

## 2. Abstract (verbatim; the listing's text is the same)

"We present a multiharmonic lock-in detection approach that utilizes the inverse Fast Fourier Transform to reconstruct the time evolution of thermal susceptibility with high spatial resolution. The method is implemented on a custom-built, modular scanning laser microscope designed for operation in low working-distance optical cryostats and thoroughly calibrated for spatial accuracy. A demonstrative case study using a superconducting resonator highlights the capability of this technique to generate thermal images on time scales significantly shorter than the intrinsic scanning speed, thus enabling dynamic thermal characterization with high spatial fidelity. The proposed technique of low-temperature time-resolved scanning laser microscopy offers unique opportunities to explore superconducting devices, 2D materials, hybrid planar structures, and other low-dimensional systems."

## 3. Figures, tables and equations

- Fig. 1 (p. 3): microscope layout.
- Fig. 2 (p. 4): chessboard calibration. (b) erf edge fit; (c) spot sizes, means about 13, 6.5, 4, 1.4, 1.0 µm for 5x to 100x (±5%); (d) against NA with Airy and Gaussian limits.
- Fig. 3 (p. 4): Nb junction thermometer. (a) R(T) to 10 K, normal value about 8.7 Ω; (c) R(r) at 3.2 to 8.4 K; (d) ΔT(r): about 4-5 K at 5 µm, 0.35-0.65 K at 40 µm.
- Eq. 1: erf edge fit. Eqs. 2-5 (p. 5): lock-in references and C_n = -V_y + i V_x.
- Fig. 4 (p. 5): chopped-light test at 188.27 Hz; spectrum (n = 1 about 45 mV) and reconstruction.
- Fig. 5 (p. 7): (a) average δ over one period (0 to -0.1); (b) S21 peaks, probe near 5.257 GHz; (c) optical and thermal profiles; frames at 46 µs, 185 µs, 2.606, 2.857, 3.107 ms at 10x, 20x and model.
- Fig. 6 (p. 9): (a,b) five positions; (c) delay map; (d) delay against r: red plateau about 0.26 ms; orange linear, about 0.31 ms at 100 µm.
- Eqs. 6-8 (pp. 10-11) and Fig. 7: thermal waves from a square-wave point source.
- Stated values: D = 41.7 ± 1.2 mm²/s, speed 307 ± 4 µm/ms (p. 9); κ = 1.5 W/mK, Cv = 5.33 J/kgK, ρ = 6740 kg/m³, 500 µm LSAT, 30 K (p. 8); ~50 K rise at 2.5 mW (p. 4).

## 4. Methods

- Samples: Al chessboards on Si/SiO2 (Fig. 2); one 50-nm Nb bridge on Si/SiO2 (Fig. 3); a mirror (Fig. 4); YBCO half-wave resonator(s), "optimally doped" (p. 6), reused from Ref. [33] (Figs. 5, 6). The abstract names "a superconducting resonator"; the Conclusion "a YBCO resonator".
- Instruments: 532 nm laser, chopper (0.1-1 kHz), galvo scanner, SR830 lock-ins (three for harmonics 1-100, 101-200, 201-300; a fourth on the photodiode, odd harmonics), VNA as CW source, 15 dB amplifier, Krytar 203B diode, Montana cryostat.
- Processing: Hermitian extension, inverse FFT, DC set to zero; per-pixel delay from a two-timescale periodic saturating-exponential fit; COMSOL thermal model convolved with current density squared.
- Unstated: lock-in time constant, dwell, pixel number and total time for resonator scans; laser power on the resonator; probe power; resonator dimensions; normalization of Figs. 5 and 6b; delay-fit function; fit procedure for model parameters; number of harmonics in Fig. 4.

## 5. Supplementary material

The text refers to "a more detailed full animation" as Supplementary Material. Not in the arXiv listing (no ancillary files); no published version known. No headline claim depends on it alone. The "Annex" is in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Calibrated custom microscope (Abstract), tier 1.
2. Multiharmonic inverse-FFT reconstruction (Abstract), tier 2.
3. Thermal images faster than the scan (Abstract), tier 2.
4. Standing wave imaged in time (Conclusion), tier 2.
5. Sensitivity follows current density (Conclusion), tier 1.
6. Contrast evolution reflects thermal diffusion (Conclusion), tier 2.
7. Thermal parameters can be estimated (Conclusion), tier 2.
8. Susceptible regions revealed (Conclusion), tier 1.

## 8. Open questions

- Q-1 (p. 2, Fig. 2c): does the 100x spot grow toward the edges?
- Q-2 (p. 4): where does R(T) above 10 K come from for the 50 K estimate?
- Q-3 (Fig. 3c,d): how is the flat 8.4 K curve used?
- Q-4 (p. 6): how can three SR830s record 300 harmonics simultaneously?
- Q-5 (p. 5, Figs. 5, 6): why are traces not centred on zero?
- Q-6 (p. 9): is a delay of the maximum comparable with the fundamental's phase velocity?
- Q-7 (p. 8): are COMSOL parameters fitted independently of D?
- Q-8 (p. 6): is the sample optimally doped, given Ref. [33]'s title?
- Q-9 (p. 6 vs Fig. 5b caption): are the two S21 curves two temperatures or laser near and away?
- Q-10 (Eq. 6): is the prefactor right for a surface source?
- No text addressed to a reviewer or AI system was found.
