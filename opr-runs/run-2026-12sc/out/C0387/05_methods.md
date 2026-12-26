# Phase 5: methods

## Topic 1: hot/cold-load responsivity and laboratory NET

**What the paper does.** Two loads at the cryostat window; secant responsivity; NET from PSDs (Sec. 3.1).

**What standard practice requires.** Responsivity near the operating load, or a load sweep, with dark-resonator response removed [C-004].

**Assessment.** Sound: direct measurement at the window, per detector, with full PSDs shown from mHz upward. Gap: linearity untested; dark response not discussed; Fig. 8a axis says MHz for Hz.

**Claims affected.** B-02, B-03, B-05.

**What would close it.** A small load step at each operating point.

## Topic 2: on-sky flux calibration

**What the paper does.** Gains from Neptune, taken from the companion paper; footnote says a beam-dilution correction must be applied (Sec. 4.2).

**What standard practice requires.** Reference temperature, source-size correction, opacity correction and uncertainty stated [C-003].

**Assessment.** Gap: none of the four is given in this paper. The Fig. 11 amplitude (E-02) is evidence that the scale may be wrong, at least for spectra. The same gains set Fig. 10.

**Claims affected.** D-01, D-03, D-04, D-05, E-02.

**What would close it.** The gain equation with numbers for one detector, and a cross-check on a second planet.

## Topic 3: beam measurement

**What the paper does.** 2D Gaussian fits per channel to point sources; maps smoothed by 1.88 arcsec (Fig. 9).

**What standard practice requires.** Fit unsmoothed data, compare FWHM with a FWHM prediction, report the scaling.

**Assessment.** Sound: per-channel fits, stated selection, 77 channels. Gap: first-null radius used as the limit; scaling asserted and not fitted; error bars undefined.

**Claims affected.** C-03, C-04.

**What would close it.** Exponent fit and aperture efficiency.

## Topic 4: noise estimation and consistency between techniques

**What the paper does.** NET from timestreams (5-10 Hz) and from map scatter (Fig. 10).

**What standard practice requires.** Two estimators with a common input are a check on the noise analysis only.

**Assessment.** Sound: agreement of medians within 8%. Gap: sharp floor in Fig. 10a; number of observations not stated; 5-10 Hz band does not describe position switching.

**Claims affected.** D-01, D-02.

**What would close it.** NET at the switching frequency, or achieved noise against integration time.

## Topic 5: spectroscopy processing

**What the paper does.** Position switching on NGC 253; processing described only in the companion (spline baseline, on-off differencing, inverse-variance weighting, quality cuts).

**What standard practice requires.** Integration time, channel width, error definition, channel selection.

**Assessment.** Sound: other channels give a null. Gap: about 26 channels shown; none of these four items is stated here. If error bars of 1.4 K were set by the quoted NET they would correspond to (0.106/1.4)² = 5.7 ms of integration; the companion says they come from drift, so spectroscopic noise is far from the NET-based value.

**Claims affected.** E-01, E-02.

**What would close it.** Noise against integration time and a repeat observation.

## Topic 6: data and code availability

**What the paper does.** No statement.

**What standard practice requires.** A statement or repository.

**Assessment.** Gap.

**Claims affected.** none

**What would close it.** Deposit of reduced spectra, maps and gains.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topic 6 |
| P-3 | Uncertainties on headline values | departs | B-03, D-01 |
| P-4 | Calibration uncertainty carried | departs | D-01; Topic 2 |
| P-5 | Calibration described | departs | Topic 2 |
| P-6 | Null comparison | complies | E-01 (line-free channels); A-04 departs |
| P-7 | Alternatives tested | departs | B-05, D-04, D-05 |
| P-8 | Processing described | not enough detail to tell | Topic 5 |
| P-9 | Robustness to processing | not enough detail to tell | E-06 |
| P-10 | Conclusions match results | departs | F-01, D-06 |
| P-11 | Values beyond limits | departs | E-02, C-04 |
| P-12 | Independent methods | departs | D-02 |
| P-13 | Same samples and values | departs | A-05, B-02, F-01 |
| P-14 | Recomputable numbers | departs | B-04, C-03 |
| P-15 | Figures and units | departs | E-05; Topic 1 |
| P-16 | Number of observations | departs | C-02; Topic 4 |
| P-17 | Selection rules | complies | C-01; D-02 floor unexplained |
| P-18 | Scatter against errors | not enough detail to tell | D-02, E-01 |
| P-20 | Responsivity linearity | departs | B-03 |
| P-21 | Dark-resonator subtraction | not enough detail to tell | B-02 |
| P-22 | NET reference stated | departs | D-01 |
| P-23 | Planet size correction | not enough detail to tell | D-01 |
| P-24 | Opacity correction | not enough detail to tell | D-04 |
| P-25 | FWHM diffraction limit | departs | C-03, C-04 |
| P-26 | Line amplitude, width, time | departs | E-02 |

## Effect on verdicts

No verdict changed.
