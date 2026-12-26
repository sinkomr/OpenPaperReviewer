# Phase 5: Methods

Colour-map readout used below (this review's own analysis): the embedded map images of Figs. 2a, 2b, 4a, 4b, 5a and 5b were extracted from the PDF (pdfimages). Each pixel colour was matched to the nearest colour of its own colour bar (median of a 5×5 patch), with axes set from tick positions, and sampled on a grid B = -50 to 50 µT in 2.5 µT steps and T = 30 to 49 °C in 1 °C steps (about 620 points inside the V-shaped domain). The hatched region of Fig. 2a was approximated by |B| below 8-30 µT, rising with T; an independent trace in Phase 7 (about |B| below 17 µT at low T) gives similar stripe-region means and somewhat lower correlations outside it. Readout error is about one colour step: 0.012 (Kerr), 0.012 (F6), 0.006 (C6), 0.01 (C6+C12). Maps are interpolated contour plots, so grid points are not independent. As a check of the readout, applying the paper's two calibration equations to the values read from Figs. 4b and 2b reproduces those read from Figs. 5a and 5b (median absolute residual 0.008 and 0.002; r = 0.95 and 0.99).

## Topic 1: azimuthal harmonic analysis

**What the paper does.** S3: saturated-background subtraction, centre finding, Gaussian radial fit, annulus, masked projection, normalization by ΣI.

**What standard practice requires.** A noise or speckle floor for each coefficient and an estimate of leakage through the mask. A diffracted magneto-optic signal is set by magnetization Fourier components [C-010].

**Assessment.** Sound: masking the beam-stop sector instead of filling it, and keeping the twofold term visible. Gap: no floor, no leakage estimate (the paper calls it quantifiable but gives no number), no annulus width or bin number; Fig. 3 and Fig. 4 amplitudes differ by about 5 (C6) and 2 (C12).

**Claims affected.** B-08, C-03, C-04, C-05, D-09.

**What would close it.** Repeat frames, isotropic references, a simulated-ring leakage test, stated normalization.

## Topic 2: what the harmonics can measure

**What the paper does.** Reads C6, C6+C12 and F6 as measures of ⟨|ψ6|⟩, also for multigrain states (pp. 6, 9).

**What standard practice requires.** A local order parameter and a global (area-averaged) anisotropy are different quantities; random crystallites have no global orientational order [C-002].

**Assessment.** Gap. See C-01 for the derivation. The link between the two depends on grain size relative to the 1 mm spot, which is not measured.

**Claims affected.** C-01, C-02, C-06, D-10.

**What would close it.** Grain-size statistics from the Kerr positions over the spot area, or the modulus of the area-averaged ψ6, plotted against the diffraction metrics.

## Topic 3: lithographic calibration

**What the paper does.** MuMax3 patterns etched into Pt/Co/Ta, measured with the same pipeline (S4).

**What standard practice requires.** Calibration points, fit uncertainty and matched measurement conditions.

**Assessment.** Sound: the idea of references with controlled order, and Fig. S3 shows a clear visual trend. Gap: no points, residuals, number of samples or exposure settings; the 0.97 lattice is not shown; transfer to magnetic contrast untested; the F6 baseline maps to 0.52.

**Claims affected.** D-01 to D-04, D-08.

**What would close it.** The calibration plot with error bars and the floor marked.

## Topic 4: comparison with Kerr microscopy

**What the paper does.** Maps side by side; rigid alignment up to about 5 µT; agreement said to be clearest in averaged maps (p. 11).

**What standard practice requires.** A point-by-point comparison with a statistic and uncertainty.

**Assessment.** Gap. Readout r: 0.25 (F6), 0.48 (C6+C12); with a ±5 µT shift at most 0.32 and 0.56; with temperature shifts up to 3 °C also, 0.42 and 0.56. The averaged maps and coefficients are not in the file. The two instruments use separate preparations (separate coil and heater), so state-to-state differences are expected and not quantified.

**Claims affected.** D-05 to D-07.

**What would close it.** Same-area, same-preparation measurements and the coefficients.

## Topic 5: sample, preparation and statistics

**What the paper does.** One film; one preparation per field followed in temperature; positive saturation before each sweep.

**What standard practice requires.** Stated number of preparations and frames, repeat scatter.

**Assessment.** Sound: the preparation difference from [9] is disclosed. Gap: no repeats, skyrmion counts or error bars; field and temperature uncertainties absent; temperature range inconsistent (p. 3 against figures).

**Claims affected.** A-03, C-04, C-07, C-08, C-09.

**What would close it.** Repeat sweeps, including one from negative saturation.

## Topic 6: optical geometry

**What the paper does.** Pinhole, polarizers near crossed, beam stop, camera; lens "optional".

**What standard practice requires.** Wavelength, distance, lens and pixel scale.

**Assessment.** Gap: none of wavelength, distance or lens use is stated. The statement "about 5 mdeg from the crossing point" is not checked by any data shown.

**Claims affected.** A-04, B-02, B-05.

**What would close it.** A geometry table.

## Topic 7: availability

**What the paper does.** Data on request; no code statement.

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap: raw frames and code would let the metric claims be re-tested directly.

**Claims affected.** D-07.

**What would close it.** Deposit frames, positions and the pipeline.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties carried through | departs | D-02, D-08 |
| P-3 | calibrations described | departs | A-04, B-02 |
| P-4 | null and noise floor | departs | B-08, D-09 |
| P-5 | alternatives tested | departs | C-05, C-07 |
| P-6 | analysis choices disclosed | departs | D-03, D-07 |
| P-7 | processing described, robust | not enough detail to tell | Topic 1 |
| P-8 | raw frames shown | departs | C-09, Topic 7 |
| P-9 | evidence sized to claims | departs | D-07, E-02 |
| P-10 | internal consistency | departs | A-03, B-07, B-10, D-05 |
| P-11 | numbers recompute | departs | D-02, C-03 |
| P-12 | sample sizes and scatter | departs | Topic 5 |
| P-13 | local order versus net orientation | departs | C-01, C-02 |
| P-14 | noise floor of C_n | departs | C-03, B-08 |
| P-15 | ψ6 procedure and threshold | complies | B-03 |
| P-16 | relation to Fourier components | complies | B-05 |
| P-17 | references match the sample | not enough detail to tell | D-04 |

## Effect on verdicts

No verdict changed in this phase (for changes made at verification, see 07_verification.md).
