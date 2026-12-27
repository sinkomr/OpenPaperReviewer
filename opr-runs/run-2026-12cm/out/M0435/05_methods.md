# Phase 5: Methods

## Topic 1: HHG spectroscopy and line positions

**What the paper does.** Reflection HHG with ~100 fs MIR pulses, response-corrected spectra, centroid positions (SI 2, 3).

**What standard practice requires.** A stated integration window and background model, calibration of the spectrometers, repeat runs and uncertainties.

**Assessment.** Sound for the existence of large shifts: they appear in raw line shapes, vanish at low field, and are absent in semiconductor controls. Gap: no window, background model, calibration or uncertainty, which matters most for HH17 and HH19 on a sloping baseline.

**Claims affected.** A-02, A-03.

**What would close it.** The analysis code or window definition, a second extraction method, and scatter across repeats.

## Topic 2: Field strengths and their transfer to theory

**What the paper does.** Quotes vacuum fields for experiment (up to 45 MV/cm), internal = 0.55 × vacuum (SI 10, 13), and ED fields in MV/cm without saying which.

**What standard practice requires.** Theory compared at the field inside the sample.

**Assessment.** Gap. The ED conversion E = A0ħΩ/(ea) makes 12.6, 25.1, 41.9 MV/cm internal fields; matched to experiment they are about 23, 46 and 76 MV/cm in vacuum. Strong gating appears mainly in the last.

**Claims affected.** D-03, D-04.

**What would close it.** A table pairing A0, internal field and vacuum field, and runs at 9–17 MV/cm internal with spectra.

## Topic 3: Optical and propagation effects

**What the paper does.** Lorentz-oscillator fit in 1.7–2.55 eV, extrapolated to the MIR, then phase calculation; reflected MIR spectra (SI 11, 12).

**What standard practice requires.** Optical constants valid at the drive frequency; free carriers included where carriers are generated [C-001], since a plasma shifts the frequency of light passing through it [C-004], including in semiconductor harmonic generation [C-003].

**Assessment.** Gap, as in B-01. The reflected-spectrum measurement is a useful partial bound.

**Claims affected.** B-01, B-02, D-04, G-01.

**What would close it.** Drude–Lorentz model with THz or MIR constraint, self-consistent propagation, time-resolved reflected or transmitted fundamental.

## Topic 4: Controls

**What the paper does.** Three semiconductors, a second cuprate, temperature, polarization.

**What standard practice requires.** Controls matched in the variable thought to matter.

**Assessment.** Sound as a set of checks. The semiconductor controls are not matched in carrier density, and there is no wavelength other than 6885 nm for them.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** Carrier densities for the controls; an uncorrelated or weakly correlated material with comparable photocarrier density and index.

## Topic 5: Simulations and models

**What the paper does.** ED on 12–16 sites with size check; Floquet and Bloch equations; SBE with phenomenological terms.

**What standard practice requires.** The computed observable compared with the measured one.

**Assessment.** The size check and several models that fail to produce the effect are useful. Gap: ED never yields a harmonic position; the SBE argument for incompatibility rests on order-of-magnitude dephasing estimates; SBE runs are at other wavelengths.

**Claims affected.** D-04, D-06, E-01, E-02, E-03, F-02.

**What would close it.** Spectral analysis of ED (windowed, broadened) or DMFT centroids at matched fields and experimental wavelengths.

## Topic 6: Availability

**What the paper does.** States that data are in the paper and supplement; no code.

**What standard practice requires.** Numerical data and analysis code, or enough detail to rewrite them.

**Assessment.** Gap: only plots are given.

**Claims affected.** A-02 (reanalysis).

**What would close it.** A repository with spectra, centroid code and simulation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis rewritable | departs | Topics 1, 6 |
| P-3 | Uncertainties stated | departs | A-02, C-04 |
| P-4 | Uncertainties propagated | departs | C-04 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Control present | complies | B-03, Topic 4 |
| P-7 | Alternatives tested | departs | B-01, B-02 |
| P-8 | Processing described | departs | Topic 1 |
| P-9 | Robust to processing | not enough detail to tell | A-02, A-03 |
| P-10 | Evidence for tier-3 | departs | D-04 |
| P-11 | Independent lines | departs | D-03 |
| P-12 | Conclusions match results | departs | G-01, G-02 |
| P-13 | Same conditions everywhere | departs | B-04, B-05 |
| P-14 | Numbers recompute | departs | E-01; γK reproduces (C-03) |
| P-15 | Figures match text | departs | D-01, D-02, E-03 |
| P-16 | Number of repeats | departs | A-02 |
| P-17 | Drive phase from carriers | departs | B-01 |
| P-18 | Shift in calculated spectra | departs | D-04, F-02 |
| P-19 | Optical constants at drive | departs | B-01 |
| P-20 | Matched theory fields | departs | D-03 |

## Effect on verdicts

No verdict changed.
