# Phase 5: Methods deep-dive

## Topic 1: Raman frequency precision
**What the paper does.** Lorentzian fits; error bars on o-TaS3 positions of 0.25-0.6 cm-1 (Fig. 3b,d); no frequency uncertainties shown in the main text for the other two materials.
**What standard practice requires.** A stated definition of the uncertainty, a calibration reference recorded with each spectrum (here the Si line is available), and resolution and integration settings (judgement of this review).
**Assessment.** Gap: error bars undefined; no calibration or Si position reported. The zero-bias frequencies of the two o-TaS3 devices differ by about 0.8 cm-1, close to the size of the effect.
**Claims affected.** B-01, C-01, D-01.
**What would close it.** Plot the simultaneously measured Si position against bias; define the error bars; report repeat acquisitions.

## Topic 2: Bias protocol and repeatability
**What the paper does.** One plotted value per bias; bias order, dwell time and repeats not stated; one device each for (TaSe4)2I and NbSe3, two for o-TaS3.
**What standard practice requires.** Up and down sweeps and repeats, so that drift and hysteresis (known in CDW systems, for example [C-007]) can be separated from bias dependence.
**Assessment.** Gap. In Fig. 4d adjacent points differ by about eight error bars (1.0 to 1.09 Vth).
**Claims affected.** C-02, C-03, E-08, F-03.
**What would close it.** Repeated sweeps in both directions with return-to-zero points.

## Topic 3: Heating
**What the paper does.** Fourier estimate for o-TaS3 (dT < 1 K, reproduced here as about 0.12 K); laser heating of about 6 K from o-TaS3 (Fig. S8, not supplied).
**What standard practice requires.** The same for every material and over the full bias range.
**Assessment.** Sound for o-TaS3. Gap for NbSe3, whose data extend to about 37 Vth (about 1.5 V): the paper's model with L = 10 um, W = 0.3-0.7 um and 6-7 kOhm gives about 16-46 K there (12-27 K with oxide spreading), below 1 K at 0.12 V. Two-terminal resistance includes contacts, and the current above 120 mV is not shown, so these are rough figures.
**Claims affected.** A-07, D-02 (highest-bias points only).
**What would close it.** I-V over the full range for each device and a measured temperature at the highest biases.

## Topic 4: Intensity normalisation and optics
**What the paper does.** Divides CDW peak intensity by the Si peak intensity; interprets the residual.
**What standard practice requires.** Demonstrated focus and position stability, and an interference model or measured reflectivity before assigning a residual to the Raman tensor.
**Assessment.** Gap. The wire (0.3-0.7 um wide) is comparable to the spot (0.5-1 um), so a small lateral or vertical movement changes wire and Si signals in different ways; CDW depinning can twist o-TaS3 whiskers that have one end free [C-007]. The Si signals themselves are only in missing supplementary figures.
**Claims affected.** E-01, E-02, C-03, D-02.
**What would close it.** Line scans across the wire at each bias, autofocus log, bias-off controls of equal duration.

## Topic 5: Fitting and line shape
**What the paper does.** States Lorentzian fitting; Figs. 4b and 5b show only fitted curves, no data.
**What standard practice requires.** Data with fit and residual for the headline spectra.
**Assessment.** Gap. Fig. 5b curves are Gaussian-shaped (claim D-05). No raw biased spectra appear in the main text.
**Claims affected.** D-05, D-01, D-02.
**What would close it.** Raw spectra, fit function, baseline and windows.

## Topic 6: Transport
**What the paper does.** DC two-terminal I-V under illumination; Vth read from departure from a straight line.
**What standard practice requires.** dV/dI or a stated criterion; four-terminal or contact estimate.
**Assessment.** Adequate for showing nonlinearity; the o-TaS3 and NbSe3 thresholds are gradual, so Vth carries an uncertainty that is not given and that scales the V/Vth axes.
**Claims affected.** A-03, A-04, B-05.
**What would close it.** Differential resistance with a stated threshold criterion.

## Topic 7: Availability
**What the paper does.** No data or code statement; 12 supplementary figures referred to and not available.
**What standard practice requires.** Supplement posted with the preprint and data for the main figures.
**Assessment.** Gap.
**Claims affected.** A-01, A-06, B-02, C-04, D-03, D-04, E-01.
**What would close it.** Post Figs. S1-S12 and the raw spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 7 |
| P-2 | Analysis reproducible from text | departs | Topic 5 |
| P-3 | Uncertainty and calibration | departs | Topic 1 |
| P-4 | Null or control comparison | departs | claim C-03; Topic 4 |
| P-5 | Sweep order and repeats | not enough detail to tell | Topic 2 |
| P-6 | Alternatives tested by measurement | departs | Topics 3, 4 |
| P-7 | Raw data shown | departs | Topic 5 |
| P-8 | Robustness to fit choices | not enough detail to tell | claim D-05 |
| P-9 | Independent lines of evidence | departs | claims E-04, E-07 |
| P-10 | Abstract matches results | departs | claims E-02, E-07; note on D-01 |
| P-11 | Consistent values | departs | claim B-05 |
| P-12 | Separate panels, separate data | complies | Figs. 3-5 differ in values and noise |
| P-13 | Number of devices | departs | Topic 2 |
| P-14 | Effect against scatter | departs | claim C-03; note on D-01; Topic 2 |
| P-15 | Selection disclosed | not enough detail to tell | Topic 2 |
| P-16 | Frequency precision | departs | Topic 1 |
| P-17 | Heating in every device | departs | Topic 3 |
| P-18 | Substrate reference and focus | departs | Topic 4 |
| P-19 | Threshold criterion and contacts | departs | Topic 6 |
| P-20 | Sample motion excluded | departs | Topic 4; claim B-01 |

## Effect on verdicts

No verdict changed.
