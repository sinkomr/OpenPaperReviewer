# Methods

## Topic 1: Sample and pump-probe measurement
**What the paper does.** One 80 nm film on STO/LSAT; 800 nm, 35 fs, 1 kHz; 5 mJ/cm²; cryostat (Sec. II).
**What standard practice requires.** Probe conditions and averaging stated, because the optical properties at the probe wavelength enter the detected signal [C-007].
**Assessment.** Gap. The pump side is adequately stated; probe wavelength, angle, polarization, spot sizes, number of scans and film characterization are not. The effect of 5 mJ/cm² on the average and transient temperature is not discussed, although Fig. 1 is labelled 8 K.
**Claims affected.** A-01, A-02, D-04.
**What would close it.** State these, and give an estimate of laser heating.

## Topic 2: Background subtraction and what survives it
**What the paper does.** Subtracts an "exponential fit" (Fig. 1(a)) without giving its parameters.
**What the reviewer did.** Digitized the black traces of both panels from the image embedded in the PDF (6094 × 1665 px; median dark-pixel row per column; 0.5 ps grid, 14-362 ps). Panel (a) minus its drawn green line and panel (b) agree (correlation 0.97), which also shows the two panels are consistent. Refitting the panel (a) background as an exponential or a quadratic moves no spectral peak by more than 0.25 GHz.
**Spectrum of panel (b), units 1e-3.** 14-362 ps: 8.0 GHz (0.64), 26.8 (0.21), 30.8 (0.16). 14-120 ps (linear term removed): 14.8 (0.60), 29.0 (0.44). The short window cannot resolve 8 GHz well, so its low-frequency peak is not meaningful.
**Assessment.** The 8 GHz feature is robust. The fast feature is confined to early times.
**Claims affected.** B-01, B-02, B-05.
**What would close it.** Show the background parameters and the spectrum.

## Topic 3: Model fit
**What the paper does.** Fits Eqs. (1)-(2), 14 parameters, one trace.
**What the reviewer did.** Evaluated Table I on the digitized grid and refitted the same form by Levenberg-Marquardt from several starting frequencies.

rms residual, units 1e-3:

| Window (ps) | no model | R1+R2 (Table I) | R2 only | R1 only |
|---|---|---|---|---|
| 14-362 | 0.69 | 0.48 | 0.47 | 0.70 |
| 14-70 | 0.75 | 0.60 | 0.73 | 0.62 |
| 70-140 | 0.92 | 0.64 | 0.49 | 1.03 |

Refit: rms 0.35; f1 = 28.6 ± 1.5 GHz, f2 = 8.19 ± 0.19 GHz; tg,2 = 44 ± 5 ps, td,2 = 201 ± 17 ps; mode-1 tg = 31 ± 170 ps and td = 64 ± 270 ps (errors inflated for correlated noise by the integrated autocorrelation). This solution is not unique: others within 0.02 of it have the fast term at 25.6, 29 or above 45 GHz, and the lowest found (0.348) has two low frequencies (5.3 and 7.8 GHz) and no fast term. Several have unphysical parameters (negative or very large rates), as the form is unconstrained. Most with an 8.2 GHz term put tg,2 near 44-46 ps. Two damped sinusoids (8 parameters) give rms 0.455.
**Limits of this test.** The digitized trace loses pixels hidden under the drawn curves and the authors' fit weighting is unknown. Panel (a), which carries only the thin background line, gives the same R2-against-R1+R2 ordering.
**What standard practice requires.** Stated objective, uncertainties and residuals, and a model no more complex than the data determine (reviewer's judgement, P-10).
**Assessment.** Gap. The fit is neither unique nor optimal on the plotted data.
**Claims affected.** B-03, B-04, B-06, C-01, C-02.
**What would close it.** Better signal to noise and a parameter covariance table.

## Topic 4: Mode assignment
**What the paper does.** Takes 8.2 GHz as a quarter-wave film mode (vs = 4d/T) and 33 GHz as the transit frequency.
**What standard practice requires.** Distinguish thickness resonances from Brillouin oscillations, whose frequency is 2nv/λ [C-003, C-008], by changing probe wavelength or thickness.
**Assessment.** Gap. No layered model, thickness or wavelength dependence. STO alone would give about 46 GHz at 800 nm (43.6 GHz at about 840 nm scaled by 840/800) [C-008]. LSAT: 2 × 2.0 × 6.5e3 m/s / 800e-9 m = 32.5 GHz, from unverified constants.
**Claims affected.** C-03, D-01, D-04, D-06.
**What would close it.** Probe-wavelength and thickness series; transfer-matrix calculation.

## Topic 5: Evidence for transfer between modes
**What the paper does.** Infers energy transfer and anharmonic decay from two envelopes at one fluence and temperature.
**What standard practice requires.** Amplitude dependence and matching of decay products (P-8).
**Assessment.** Gap.
**Claims affected.** C-01, C-02, C-03.
**What would close it.** Fluence series showing nonlinear scaling of the slow component.

## Topic 6: Uncertainty and availability
**What the paper does.** No uncertainties on any result; no data or code statement.
**What standard practice requires.** Uncertainty on each derived quantity and accessible data.
**Assessment.** Gap.
**Claims affected.** B-01, B-02, B-04, D-01.
**What would close it.** Repeat scans, error bars, deposited traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and description available | departs | Topics 1, 6 |
| P-2 | uncertainties stated and propagated | departs | Topic 6; D-01 |
| P-3 | controls and alternatives tested | departs | Topics 4, 5 |
| P-4 | processing described, robust | departs | Topics 2, 3 |
| P-5 | values agree, recomputable | complies | B-03, B-04, D-01: f, T, FWHM, vs recompute |
| P-6 | scatter against precision | departs | Topic 3 |
| P-7 | evidence proportionate | departs | C-01, C-02 |
| P-8 | fluence dependence | departs | Topic 5 |
| P-9 | resonance versus Brillouin | departs | Topic 4 |
| P-10 | fit identifiability | departs | Topic 3 |
| P-11 | like-with-like comparison | not enough detail to tell | D-02 |

## Effect on verdicts
No verdict changed.
