# Phase 0: Extraction map

## 1. Bibliographic header

- Title: Ultrafast X-ray-induced dephasing of valence electrons
- Authors as printed: J. Vonka, B. Pedrini, J. Ravnik, A. Steppke, E. Prat, S. Reiche, D. G. Mazzone, P. Anand, S. Allenspach, Y. Ekinci, U. Staub, S.-W. Huang, M. Sander, R. Mankowsky, H. T. Lemke, G. Aeppli, S. Gerber
- Server and identifier: arXiv:2611.03635v1 [cond-mat.str-el], dated 2 Nov 2026; publicly available.
- Version reviewed: v1. 34 PDF pages (main text pp. 1-19 with references; supplementary materials pp. 20-34, numbered S1-S15). Page numbers below are PDF pages.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2611.03635v1) showed no correction or withdrawal notice and no ancillary files.

## 2. Abstract

Verbatim from the PDF (pp. 1-2):

> Diffract-before-destroy schemes for atomic-scale electron mapping assume that ultrashort X-ray pulses outrun radiation damage. Although atomic cores move over tens of femtoseconds, outer electrons respond much faster, compromising measuring their locations. We test this limit in elemental silicon using broadband, energy-chirped X-ray pulses to encode time with few-femtosecond resolution. Comparing a valence-sensitive structurally forbidden reflection with a simultaneously measured lattice Bragg peak reveals valence-bond dephasing on sub-20-fs timescales even at fluences where direct ionization is negligible. Our findings demonstrate that crystallography where outer electrons contribute substantially to Bragg peaks requires pulses shorter than today's ∼50 fs standard. They also establish a path to disentangle valence electron and lattice contributions to order and dynamics with hard X-rays, enabling studies across molecular biology, quantum matter and devices.

The arXiv listing abstract differs:

> Diffract-before-destroy schemes for atomic-scale electron mapping assume that ultrashort X-ray pulses outrun radiation damage. Although atomic cores move over tens of femtoseconds, outer electrons respond much faster, compromising their locations. We test this limit in elemental silicon using broadband, energy-chirped X-ray pulses to encode time with few-femtosecond resolution. Comparing valence-sensitive structurally forbidden reflections with simultaneously measured core-dominated Bragg peaks reveals valence-bond dephasing on sub-20-fs timescales even at pulse energies where direct ionization effects are negligible. Our findings demonstrate that crystallography where outer electrons contribute substantially to Bragg peaks requires pulses shorter than today's standard ∼50 fs standard. They also establish a path to disentangle valence electron and lattice contributions to order and dynamics with hard X-rays, enabling studies across molecular biology, quantum matter and devices.

(The listing comment says "8 pages, 4 figures".)

## 3. Figures, tables, equations

- Fig. 1 (p. 9): schematic of (111) planes, core and bond density, and proposed time sequence. No data.
- Fig. 2 (p. 10): beamline and chirped-pulse scheme. No data values.
- Fig. 3 (p. 11): streaked electron beam (time vs photon energy), time and energy projections, monochromator scan (red). Used region 0-125 fs, 6.075-6.2 keV.
  - Time projection (left, blue; electron current), read from the 300 dpi crop, ±0.03: about 0.03 at 25 fs, 0.09 at 50 fs, 0.2 at 75 fs, 0.45 at 100 fs, 0.98 at 125 fs.
  - Ridge position (darkness maximum per energy column, ±5 fs): 6.19 keV 44 fs; 6.175 keV 57 fs; 6.165 keV 67 fs; 6.15 keV 77 fs; 6.14 keV 85 fs; 6.125 keV 105 fs; 6.11 keV 113 fs; 6.095 keV 120 fs.
  - Full width at half maximum of the ridge in time at fixed energy (±5 fs): about 30 fs at 6.19-6.165 keV, about 22-29 fs at 6.11-6.15 keV (Phase 7 re-reading: about 20-33 fs over 6.11-6.19 keV) (narrower near 125 fs, where the coloured region is cut off).
  - Monochromator scan (red, ±0.02): about 0.03 at 6.185, 0.09 at 6.15, 0.15 at 6.11, 0.22 at 6.075 keV; maximum 1 at 5.996 keV.
- Fig. 4A (p. 12): I220 vs delay, highest fluence, 19 points, about 0.07e3 counts/shot at 2 fs to 2.2e3 at 125 fs, with a linear fit; the last points lie above the line.
- Fig. 4B (p. 12): R = I222/I220 vs delay for six fluences F_end = 1.2, 2.4, 6.2, 13.1, 24.1, 30.1 nJ/µm², with fits. All traces overlap (within error bars) up to about 25-30 fs, going from about 5.9 ± 0.2 % to about 5.2 %. At 125 fs: about 4.4-4.6 % (lowest fluences) to 5.2 % (highest).
- Fig. 4C (p. 12): χ² vs fixed phonon frequency. Read ±2: minimum about 503 at 15 THz; secondary minima about 515 at 24 THz and 518 at 33 THz; "instant drive" line about 520.
- Fig. S1 (p. 28): monochromatic rocking curves at 6069.1 eV. FWHM about 0.019° (220) and 0.010° (222); offset 0.003° (0.4 eV).
- Fig. S2 (p. 29): σ/⟨I⟩ for both reflections, about 0.45-0.73; 500 shots per point.
- Fig. S3 (p. 30): spectrometer-(220) correlation map; maximum near 6069.6 eV, width σ_Bragg about 0.7 eV.
- Fig. S4 (p. 31): beam profile vs photon energy.
- Fig. S5 (p. 32): beam position vs delay and fluence; vertical drift of about 20 µm at the latest delays, common to all fluences.
- Fig. S6 (p. 33): fit residuals, within about ±6 %.
- Table S1 (p. 34): R0 = 5.96 ± 0.13 %; ΔR0 = 2.13 ± 0.12 %; τ = 18.6 ± 2.1 fs; F_s = 24.7 ± 6.1 nJ/µm²; A = 1.34 ± 0.18 %; t0 = −1.2 ± 2.9 fs; f = 15.1 ± 1.5 THz; χ² = 503.3, reduced 2.27, 7 parameters, 228 points.
- Eq. S1 (p. 22): FEL resonance. Eq. S2 (p. 26): R = R0 − ΔR0 G(t,τ) + A x(t). Eqs. S3-S4: G(t,τ), intensity assumed linear in time. Eqs. S5-S7: undamped oscillator driven by F/(F+F_s). Eq. S8: effective variance with timing error.

Text values:
- p. 4: 3 % bandwidth at ≈6 keV; p. 21: 190 eV bandwidth, 100 Hz.
- p. 6: τ = 18.6 ± 2.1 fs; lowest fluence at 50 fs: 0.92 meV/atom, 0.22 nJ/µm²; thresholds ≈0.65 and ≈0.9 eV/atom.
- p. 23: σ_t0 = 2 fs; 5 % uncertainty on the energy conversion.
- p. 24: spot 10 × 10 µm²; ≈5.6e10 photons per unattenuated pulse; 3.8e8 to 9.2e9 photons/shot; damage threshold ≈1.1e10 photons, ≈0.58 eV/atom; hysteresis correction 0.29 MeV; Al foils 32 µm (222) and 160 µm (220).
- p. 25: 125 eV energy range scanned; I222/I220 = 2.88e-3 before foils; |F222|²/|F220|² ≈ 6.8e-4.

## 4. Methods

- Sample (only one, quoted p. 24): "A Boron p-doped silicon single crystal (SM52 from Si-Mat) with an estimated dopant concentration of ∼ 1 × 1015 cm−3 and a (111) surface normal was used." Ambient, N2 flow. The abstract says "elemental silicon"; all data figures are from this crystal.
- Source (pp. 21-23): SwissFEL Aramis, overcompressed chirped bunches, time axis from a transverse-deflecting-structure image at 5.58 GeV scaled to 4.32 GeV.
- Time zero (p. 23): E_max (highest energy above spectrometer noise floor) minus E_Bragg.
- Optics and detection (pp. 23-25): KB focusing, harmonic rejection mirrors, Jungfrau detector, photon threshold, local background subtraction.
- Statistics (pp. 24, 27): ratio of mean intensities over 500 shots per delay, fluence and scan direction; global weighted least squares.
- Not stated: how F_end of the six fluences was computed and attenuation settings; how the mapping from central electron energy to delay is tabulated; the instrument time resolution; X-ray incidence angle and penetration depth used for dose; counts per shot for I222; background levels; the covariance of τ with t0, R0 and ΔR0; fit results for alternative models; the measured-fluence-profile fit referred to on p. 27.

## 5. Supplementary material

Supplied within the PDF: Materials and Methods, Figs. S1-S6, Table S1. Nothing referred to is missing.

## 6. Data and code availability

"The data that support the findings of this article are openly available (49)" (Zenodo 10.5281/zenodo.22026090); no code statement.

## 7. Headline claims

1. (Tier 1) Ultrashort pulses are assumed to outrun damage, but outer electrons respond much faster than cores (abstract).
2. (Tier 2) Chirped broadband pulses encode time with few-femtosecond resolution (abstract, pp. 4).
3. (Tier 2) The (222)/(220) comparison reveals X-ray-induced valence-bond dephasing on sub-20-fs timescales (abstract, p. 6).
4. (Tier 3) The effect occurs even at fluences where direct ionization is negligible / much below damage threshold (abstract, p. 7).
5. (Tier 2) The fitted response time is 18.6 ± 2.1 fs, virtually independent of fluence (p. 6).
6. (Tier 2) The later partial recovery is a coherently driven zone-center optical phonon (p. 6).
7. (Tier 3) Crystallography sensitive to outer electrons requires pulses shorter than ∼50 fs (abstract); few- to sub-femtosecond (p. 2).
8. (Tier 2) The method is a path to disentangle valence-electron and lattice contributions (abstract).

## 8. Open questions

- Q-1 (p. 26): Is the instantaneous intensity linear in time, given that the time projection in Fig. 3 (p. 11) is strongly convex and the chirp is curved?
- Q-2 (pp. 2, 11): What is the time resolution, given the width of the streaked ridge at fixed energy?
- Q-3 (p. 12): Why is the early suppression the same over a factor of 25 in fluence, if it is caused by the X-ray dose?
- Q-4 (p. 6): How many valence electrons are excited at 0.92 meV/atom, and can that fraction suppress F222 by the observed amount?
- Q-5 (pp. 11-12): What does R(t) look like in a measurement where the energy setting is scanned but no dose precedes the probe (for example unchirped or monochromatized beam)?
- Q-6 (p. 6): Does crystal symmetry allow an isotropic photoexcitation to displace the zone-center optical mode?
- Q-7 (p. 12): How significant is the oscillator fit over the instant-drive limit, with reduced χ² = 2.27?
- Q-8 (pp. 25, 34): Is R0 ≈ 6 % consistent with the foil attenuations and the 2.88e-3 rocking-curve ratio?
- Q-9 (p. 24): Are photon numbers per shot and F_end consistent?
- Q-10 (p. 27): Does χ²_ν = 2.27 indicate model inadequacy or underestimated errors?

No text addressed to a reviewer or an AI system was found.
