# Methods deep-dive

## Topic 1: Photopeak fitting and energy scale

**What the paper does.** Background subtraction with live-time normalisation and Poisson errors, then Gaussian fits; energy scale from the 662 keV centroid (Secs. IV, V).

**What standard practice requires.** A fit that accounts for the continuum under the peak and a stated window.

**Assessment.** Sound subtraction. BGO fit reproducible and stable (11.9–14.1 %); prototype 23–27 % against 24.14 %. GAGG: gap, width moves 24–60 % with window and continuum.

**Claims affected.** C-04, C-06, E-01.

**What would close it.** Modelled response or peak-plus-continuum fit, window stated and varied.

## Topic 2: Calibration from phase to energy

**What the paper does.** LED calibration mentioned (Sec. IV); results given only as radians and source-equivalent keV.

**What standard practice requires.** Absorbed energy per detector when light yields are compared (judgement). LED photostatistics calibration, which needs no prior knowledge of the deposited energy, is available for such detectors [C-008].

**Assessment.** Gap: the LED calibration result, device identity and responsivity are not reported; matched-filter templates for two different pulse shapes are not described.

**Claims affected.** C-05, E-01.

**What would close it.** eV per radian per device, energy collected per keV, template description.

## Topic 3: Noise and thresholds

**What the paper does.** Nominal 5σ (and 4σ) thresholds from filtered noise.

**What standard practice requires.** A trigger-efficiency curve and accidental rate for a veto threshold.

**Assessment.** Arithmetic sound and labelled nominal; no efficiency, no position dependence, one Fig. 3 label wrong.

**Claims affected.** C-03, C-06, C-07, D-07.

**What would close it.** LED or injected-pulse efficiency against energy.

## Topic 4: Pulse-shape analysis

**What the paper does.** Two-exponential source convolved with a detector response (Table II).

**What standard practice requires.** Response measured and shown; residuals; systematic errors.

**Assessment.** Gap: none of these shown.

**Claims affected.** C-10.

**What would close it.** Figure of LED and crystal pulses with fit and residuals.

## Topic 5: Prototype multiplexing

**What the paper does.** Transmission scan, coincidences, one channel's spectra, 1 h with and without source.

**What standard practice requires.** Per-channel noise, threshold, coincidence definition, crosstalk.

**Assessment.** Background run is a good null for the source peak; five resonances and two environmental lines are shown. Gap: one channel only.

**Claims affected.** D-03, D-07, D-08.

**What would close it.** Table of five channels and the Δt distribution.

## Topic 6: Simulation

**What the paper does.** Geant4 ratios (Table I).

**What standard practice requires.** Geometry, sources, statistics, errors.

**Assessment.** Gap: not described here.

**Claims affected.** A-05, B-02, B-03, B-05.

**What would close it.** A description with absolute rates and errors.

## Topic 7: Samples, data and code

**What the paper does.** One small crystal of each material, one prototype; no data or code statement.

**What standard practice requires.** Number of independent devices stated; data availability.

**Assessment.** Gap, expected for a progress report but limits material comparison.

**Claims affected.** E-01.

**What would close it.** Release of the spectra and a statement of which device and cooldown gave each.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties include systematics | departs | C-04, C-06, B-02 |
| P-3 | Calibration described and reported | departs | Topic 2 |
| P-4 | Controls and nulls | complies for source runs; departs for spike attribution | Topic 5; C-09 |
| P-5 | Processing stated and robust | departs for GAGG | Topic 1 |
| P-6 | Conclusions no stronger than results | departs | D-08, E-01 |
| P-7 | More than one line of evidence | departs | Topic 1, Topic 2 |
| P-8 | Values agree and recompute | departs for one label; otherwise complies | C-07 |
| P-9 | Number of devices and runs | departs | Topic 7 |
| P-10 | Light yield calibrated | departs | C-05 |
| P-11 | Peak fit robust | departs for GAGG; complies for BGO | Topic 1 |
| P-12 | Decay time separated from response | not enough detail to tell | C-10 |
| P-13 | Per-channel performance and crosstalk | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
