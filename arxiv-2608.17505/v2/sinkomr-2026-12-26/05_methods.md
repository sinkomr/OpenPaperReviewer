# Methods deep-dive

## Topic 1: high-pressure environment

**What the paper does.** Membrane cell, argon, ruby calibration, one crystal description (p. 2).

**What standard practice requires.** Report pressure spread and know the medium's limit; argon degrades with pressure [C-007].

**Assessment.** Gap. No ruby linewidths, no statement of the temperature at which pressure was read, no number of runs or decompression data.

**Claims affected.** A-01, D-02, D-03.

**What would close it.** Tabulated ruby data per pressure; a helium repeat.

## Topic 2: Raman spectra and line-shape fits

**What the paper does.** Memory-function continuum plus Lorentzian (p. 3); fits drawn in Fig. 2; 95% intervals.

**What standard practice requires.** Stated fit range, parameters, phonon treatment and background robustness.

**Assessment.** Sound in part: all 14 spectra and their fits are shown, and the low-pressure peak and its shift are plain without any fit. Gap: parameters are not given, the peak is weak above about 9 GPa beside strong phonons, and the intervals omit model uncertainty. Δ = peak/2 is never stated.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** A parameter table and the fit repeated with another background.

## Topic 3: determination of TSDW

**What the paper does.** Spectral weight against temperature, four intersection fits (Fig. 1 caption).

**What standard practice requires.** Show the data and fits and give a statistical uncertainty [C-005 shows such a temperature series at ambient].

**Assessment.** Gap, the largest one. Nothing is shown; the bar definition is a range among fits and spans 0.8 to 21 K.

**Claims affected.** C-01 to C-06, E-01, E-03.

**What would close it.** Publish the temperature series, window, fits and raw integrals.

## Topic 4: statistics of the trends

**What the paper does.** Trends are stated by eye; Fig. 1 has a hatched linear fit with no slope quoted.

**What standard practice requires.** Slope with uncertainty, compared with zero.

**Assessment.** Gap. Δ: 0.71 ± 0.08 meV/GPa (resolved). TSDW: 0.1 ± 0.6 (equal weights) or 1.4 ± 1.3 K/GPa (bar weights): not resolved. Ratio: 0.11 ± 0.04 per GPa. Fit errors are the standard errors of straight-line least squares; the weighted ones are scaled by √(χ²/11) when above 1.

**Claims affected.** C-02, C-03, C-05, C-06.

**What would close it.** Report these fits.

## Topic 5: peak assignment and controls

**What the paper does.** Adopts the gap reading from literature (p. 3).

**What standard practice requires.** A measurement that separates gap from two-magnon scattering [C-006, C-011].

**Assessment.** Gap. Only B1g at 20 K is shown under pressure.

**Claims affected.** B-02, C-09, D-01.

**What would close it.** Temperature and polarization series under pressure.

## Topic 6: internal consistency and availability

**What the paper does.** v2 revised the TSDW analysis (two fits to four) and Fig. 1.

**What standard practice requires.** Derived panels recomputed; data available.

**Assessment.** Gap. Fig. 3b still follows the v1 temperatures (C-08). The supplement is absent and there is no data statement.

**Claims affected.** C-08, C-01, A-02.

**What would close it.** Replot; post supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Numbers of samples and runs | departs | Topic 1 |
| P-2 | Trends tested against constant | departs | Topic 4; C-02 |
| P-3 | Scatter against error bars | not enough detail to tell | Topic 3; C-01 |
| P-4 | Uncertainty definition and propagation | departs | Topic 3; C-06 |
| P-5 | Pressure and temperature calibration | not enough detail to tell | Topic 1 |
| P-6 | Consistency and recomputation | departs | C-08, C-07 |
| P-7 | Figures match text | departs | B-01 (guide line) |
| P-8 | Processing described and robust | departs | Topics 2, 3 |
| P-9 | Alternatives tested | departs | Topic 5; D-02 |
| P-10 | Conclusions match results | departs | C-02, D-03, E-02 |
| P-11 | Independent line of evidence | departs | C-04, D-03 |
| P-12 | Data and code availability | departs | Topic 6 |
| P-13 | Non-hydrostaticity quantified | departs | Topic 1 |
| P-14 | Gap versus two-magnon test | departs | Topic 5 |
| P-15 | Comparison with other probes | departs | A-06, C-04 |

## Effect on verdicts

No verdict changed.
