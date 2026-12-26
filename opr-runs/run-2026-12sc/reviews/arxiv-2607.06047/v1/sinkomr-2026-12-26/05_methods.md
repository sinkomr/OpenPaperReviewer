# Methods deep-dive

## Topic 1: Fabrication and sample description

**What the paper does.** Self-masked Au/NbTiN process; SEM top views (p. 3, 5).

**What standard practice requires.** Dimensions, film thicknesses, T_c, I_c and device count.

**Assessment.** Sound as a process. Gap: none of these values is given, and each optical and electrical comparison rests on one device per geometry.

**Claims affected.** A-01, C-02, C-04

**What would close it.** Table of geometry, thicknesses, T_c, I_c for every measured device.

## Topic 2: Simulation and reflection spectroscopy

**What the paper does.** FDTD absorption and reflection; measured reflection (Fig. 2).

**What standard practice requires.** Stated settings and convergence; measured spectra with a reference and no repeated data.

**Assessment.** Gap: dashed curves identical between Fig. 2c and 2f; no settings; simulated spectra have narrow spikes absent from the data.

**Claims affected.** A-02, B-03 to B-07

**What would close it.** Correct raw spectra; FDTD settings and convergence.

## Topic 3: Photon counting and electrical characterization

**What the paper does.** Pulses, dark counts, waveplate scans against one bare reference wire (Fig. 3).

**What standard practice requires.** Rates in Hz with bin widths, maximum count rate, efficiency [C-001].

**Assessment.** Partly sound: waveplate scans show clear polarization dependence, the chiral one with a very close fit, and a bare-wire reference was made. Gap: no DCR in Hz, efficiency, maximum rate, integration times or uncertainties; scatter in Fig. 3c is far above counting noise and unexplained.

**Claims affected.** C-01 to C-09, D-01

**What would close it.** Disclose bin widths and integration times; flux and bias sweeps.

## Topic 4: Tomography calibration and validation

**What the paper does.** Six calibration states, dark subtraction, flux normalization, constrained maximum likelihood, 19 test states (p. 5).

**What standard practice requires.** Reported instrument matrix [C-012]; counting and waveplate-setting errors propagated [C-011]; test data independent of calibration.

**Assessment.** Partly sound: overcomplete calibration and a physical estimator are appropriate. Gap: matrix, V and D responses, the state list, independence of test data and reference uncertainty are absent; only pure states tested.

**Claims affected.** D-02, D-04, F-04

**What would close it.** Publish the matrix, counts and states; add mixed states.

## Topic 5: Consistency of numbers between figures and text

**What the paper does.** Numbers quoted in text for Figs. 2-5.

**What standard practice requires.** Text, labels and plotted data agree.

**Assessment.** Gap: visibility 0.4 against 0.28; 3.5 against 1.5; κ of ideal axes; photon axis; Fig. 4c bars; Fig. 3b caption order; Ref. [20] venue.

**Claims affected.** B-03, D-03, D-07, D-09, E-05

**What would close it.** Regenerate figures and numbers from one analysis script.

## Topic 6: Analysis of measurement completeness

**What the paper does.** Pixels disabled, fidelity plotted (Fig. 5c).

**What standard practice requires.** State which pixel is removed and the reconstruction equations [C-011].

**Assessment.** Gap: conflicts with flux normalization for two of the four possible removals; data or simulation not stated.

**Claims affected.** E-01, E-02

**What would close it.** All four removals, with equations.

## Topic 7: Availability

**What the paper does.** No data or code statement; Supplementary Information cited but absent.

**What standard practice requires.** Data for headline results and the analysis framework available.

**Assessment.** Gap.

**Claims affected.** E-03 and all of group D

**What would close it.** Deposit counts, calibration matrix, code and the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter against measurement noise | departs | C-06, D-06 |
| P-2 | Numbers recomputable | departs | Topic 5 |
| P-3 | Figures show what text says | departs | B-04, D-09 |
| P-4 | Uncertainty and calibration | departs | C-06, D-04 |
| P-5 | Processing steps described | not enough detail to tell | D-07, Topic 4 |
| P-6 | Controls and alternatives | departs | A-02, Topic 2 |
| P-7 | Choice of shown examples | departs | D-10 |
| P-8 | Test/calibration independence | not enough detail to tell | D-04 |
| P-9 | Instrument matrix reported | departs | D-02, D-03 |
| P-10 | Crosstalk and beam position | not enough detail to tell | D-02 |
| P-11 | Incomplete-measurement analysis | departs | E-01 |
| P-12 | Gold/no-gold control | departs | A-02 |
| P-13 | SNSPD figures of merit | departs | C-05 |
| P-14 | Data and supplement availability | departs | Topic 7 |
| P-15 | Framing matched to sources | departs | F-01, F-02, F-03 |

## Effect on verdicts

No verdict changed.
