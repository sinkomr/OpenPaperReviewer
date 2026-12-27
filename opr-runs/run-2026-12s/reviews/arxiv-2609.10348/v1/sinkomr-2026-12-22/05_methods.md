# Phase 5: Methods deep-dive

## Topic 1: Spectrally resolved detection with a single 35 fs pulse spectrum

**What the paper does.** Pump and probe come from one 825 nm, 50 nm FWHM oscillator spectrum; the reflected probe is filtered by a monochromator (p. 3). SM II repeats the measurement with four narrower tuned spectra.

**What standard practice requires.** A spectrally filtered probe mixes the sample's response at neighbouring optical frequencies, separated by the phonon frequency, weighted by the pulse spectrum [C-012]. A material spectral dependence is usually established with a broadband probe [C-003] or shown to be unchanged when the pulse spectrum changes.

**Assessment.** Gap. The tuned-pulse data are used only for the initial response. Reviewer reanalysis of the vector traces of Fig. S4(b) gives A1g amplitudes (10^-4) at fixed probe wavelength that depend strongly on the pulse:

| Probe (nm) | pulse 800 nm | 818 nm | 825 nm (main) | 835 nm | 852 nm |
|---|---|---|---|---|---|
| 800 | 0.09 | 0.36 | 0.19 | 0.40 | – |
| 811 | 0.23 | 0.19 | 0.17 | 0.50 | – |
| 823 | 0.44 | 0.11 | 0.13 | 0.31 | 0.59 |
| 834 | 0.47 | 0.18 | 0.11 | 0.19 | 0.37 |
| 845 | – | 0.28 | 0.15 | 0.19 | 0.24 |

Fit: constant, exponentials of 0.6 and 6 ps, and damped sinusoids at 3.46 THz (0.57 ps^-1) and 6.15 THz (0.38 ps^-1), 0.35–4.9 ps. Changing the start to 0.5 ps moves the values by at most about 0.1. Amplitudes are largest, roughly, where the probe is far from the pulse centre. As a check of the extraction, the 825 nm AM amplitudes give an intensity ratio 845/800 nm of about 5, against about 4.6 in Fig. 5(b). The traces are five pulses' worth of single runs with no stated uncertainty, and each pulse also changes the pump spectrum.

**Claims affected.** E-01, E-03, E-05, E-06, E-09.

**What would close it.** Fig. 5 measured with a second pulse spectrum or a white-light probe, including phase.

## Topic 2: Fourier analysis of the coherent response

**What the paper does.** FFT of the fit residual; intensity integrated over each mode; background from neighbouring frequencies (Fig. 5 caption).

**What standard practice requires.** Stated time window, windowing, integration and background ranges, and uncertainties. Judgement of the reviewer.

**Assessment.** Gap. None of these is stated. Fig. 5(c) equals Fig. 5(b) to within 0.6% of the peak at all 20 energies although it is described as a different time window; panel (b) has no background while the caption says each does; the caption calls ZFP1 panel (d). Power spectra discard phase. The separation of AM and ZFP1 by time window (Figs. 2c, S2, S3) is sound.

**Claims affected.** E-01, E-08.

**What would close it.** Release of the numerical spectra and windows; signed amplitudes and phases.

## Topic 3: Non-oscillatory fits and the reflectance model

**What the paper does.** Biexponential plus offset for t > 350 fs at each wavelength (p. 4–5); Drude–Lorentz reflectance from refs. 26, 27 and ellipsometry at 297 K (Fig. 1b); schematic of a redshift (Fig. 4d).

**What standard practice requires.** A transition-energy shift is normally tested by fitting ΔR/R(E) with the dielectric model [C-003].

**Assessment.** The fits follow the data well (sound). Gaps: no fit of ΔR/R(E); R(E) at 4.8 K was not measured on this crystal; the arXiv version of ref. 26 does not list the Lorentz parameters [C-004] and none were found in ref. 27 [C-005]; τ1 varies 2.8-fold while being called almost constant.

**Claims affected.** B-05, B-06, C-01, E-04.

**What would close it.** Tabulated model parameters and a fit of ΔR/R(E).

## Topic 4: Excitation conditions and temperature

**What the paper does.** 3.45 µJ/cm2 absorbed, 80 MHz, 60 µm pump spot, cryostat at 4.8 K. SM temperature series at 5 µJ/cm2.

**What standard practice requires.** An estimate or measurement of steady laser heating at MHz rates. Judgement of the reviewer.

**Assessment.** Gap, minor. Heating is not discussed (reviewer's rough estimate 8–80 K; claim A-02). Oscillation amplitude in Fig. S1 (about 6 × 10^-5 at 4.8 K, 5 µJ/cm2) is about a third of that in Fig. 2 (about 1.6 × 10^-4, 3.45 µJ/cm2); the paper gives no reason, so the fluence definitions or set-ups may differ.

**Claims affected.** A-02.

**What would close it.** Fluence or repetition-rate series; statement of how SM and main-text conditions differ.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One bulk crystal from a commercial supplier; error bars in Figs. 4 and S3 are fit standard deviations; none in Fig. 5; data on request.

**What standard practice requires.** Repeated scans or cleaves and uncertainties on the profiles the conclusion rests on. Judgement of the reviewer.

**Assessment.** Gap. The reproduction of the sign change with tuned pulses (Fig. S4c) is a sound internal check. No repeat of the Fig. 5 profiles is reported.

**Claims affected.** B-04, E-01, E-02.

**What would close it.** Number of scans and spots, error bars on Fig. 5, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, SM available | complies (SM); data on request | Topic 5 |
| P-2 | Uncertainties on extracted values | departs | B-03, B-05; Topic 5 |
| P-3 | Controls against optics artefacts | departs | Topic 1; A-02 |
| P-4 | Fit and FFT windows stated | departs | Topic 2 |
| P-5 | Evidence in proportion | departs | E-07, E-09, E-10 |
| P-6 | Numbers agree across paper | departs | B-02, E-01, E-04, F-01; Topic 4 |
| P-7 | Samples and repeats | not enough detail to tell | Topic 5 |
| P-8 | Independence from pulse spectrum | departs | Topic 1; E-03, E-09 |
| P-9 | Shift tested against dR/dE | departs | Topic 3; C-01 |
| P-10 | Coherent phase reported | departs | E-05, E-09 |
| P-11 | XPM confined and excluded | not enough detail to tell | F-03 |

## Effect on verdicts

No verdict changed.
