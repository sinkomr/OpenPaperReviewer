# 05 Methods

## Topic 1: Timing measurement and slew-rate correction

**What the paper does.** Oscilloscope traces against the laser sync; 10–90% slew; −100 mV threshold delays; "slew-rate-corrected" histograms with EMG fits (Fig. 1b).
**What standard practice requires.** Correction described, instrument response and raw width given [C-004].
**Assessment.** Gap: the correction, IRF, event number and uncertainties are absent. Sound: the slew–delay scatter plots show event-level data rather than only histograms.
**Claims affected.** A-03, A-04, C-03, F-06.
**What would close it.** Algorithm, raw histograms, IRF.

## Topic 2: Spatial scanning

**What the paper does.** Micrometer-steered free-space spot; edges identified by count-rate drop.
**What standard practice requires.** Spot size and position calibration (unverified judgement, P-10).
**Assessment.** Gap: no spot size, no µm calibration, no µm positions for Center/Off Center/Edge; 20 µm in text against a 30 µm axis. Sound: the scan shows a symmetric dependence about the centre.
**Claims affected.** B-02, B-04, B-05, F-05.
**What would close it.** Knife-edge profile; stated positions.

## Topic 3: Consistency between the histogram and trace analyses

**What the paper does.** Figs. 2b,c and 3a show peak separations of about 33, 35 and 24 ps; the slew clusters of Fig. 3c differ by about 15 ps; Fig. 1d slew values differ from Figs. 2d and 3c.
**What standard practice requires.** Same quantity, same value, or stated differences in conditions.
**Assessment.** Gap: wavelength, bias, rail, spot position and temperature are not all given per panel, so the differences cannot be traced. The similar-size, opposite-sign offsets of Fig. 3c,d do not by themselves account for the narrowing in Fig. 3a,b.
**Claims affected.** B-02, C-02, C-04.
**What would close it.** A conditions table and cluster-resolved delays from the same data set as the histograms.

## Topic 4: Rail operation and controls

**What the paper does.** Timing at 0 and 14.4 mA; counts at up to 14.46 mA.
**What standard practice requires.** A rail-current scan, reversed polarity, and heating measurement [C-001].
**Assessment.** Count-rate data: sound, four rail currents at two temperatures. Timing: two currents only; reversed polarity mentioned without data; no heating or power figure.
**Claims affected.** C-02, C-06, D-05, D-07.
**What would close it.** Jitter and cluster delays against rail current, both polarities, with stage temperature.

## Topic 5: TDGL model

**What the paper does.** 4 µm strip, TDGL plus two temperatures, no rail, 1 µH and 50 Ω circuit.
**What standard practice requires.** Comparison at matched conditions (unverified judgement, P-13).
**Assessment.** Sound: parameters are listed and the non-quantitative nature is stated. Gap: no rail case, no readout band, no quantitative comparison, code unavailable.
**Claims affected.** E-03, E-05.
**What would close it.** Rail-profile runs; traces filtered by the readout response.

## Topic 6: Sample, statistics and availability

**What the paper does.** One device; 32,768 traces per position; data on request; code unavailable.
**Assessment.** Gap: a single device, no repeats or uncertainties, device Tc and geometry of the rail not given. Trace numbers per position are stated.
**Claims affected.** B-10, D-04, E-02.
**What would close it.** A second device or width; deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, analysis detail | departs | Topics 1, 6 |
| P-2 | Uncertainties and calibration | departs | A-03, C-03 |
| P-3 | Absent-effect controls | departs | B-06, C-06, Topic 4 |
| P-4 | Processing described | departs | Topic 1, D-01 |
| P-5 | Conclusions match evidence | departs | B-10, E-05 |
| P-6 | Values consistent | departs | Topic 3; A-03 |
| P-7 | Devices and events stated | departs | Topic 6 |
| P-8 | Instrument response reported | departs | Topic 1 |
| P-9 | Conditions per histogram | departs | Topics 1, 3 |
| P-10 | Spot size against width | departs | Topic 2 |
| P-11 | Rail-current scan | departs | Topic 4 (counts scanned; timing not) |
| P-12 | Rail heating measured | departs | D-05 |
| P-13 | Model matches measurement | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
