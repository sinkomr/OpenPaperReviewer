# Phase 5: Methods deep-dive

## Topic 1: Settling-time measurement

**What the paper does.** 50 MHz transients, t_row = 2.4 µs, median and percentiles per chip (Figs. 1, 2).

**What standard practice requires.** A stated tolerance and identical conditions for both systems [C-002].

**Assessment.** Sound: raw traces and every point are shown, with spread. Gap: no settling criterion, no description of the current-system data, no unit counts.

**Claims affected.** C-01, C-02, C-03

**What would close it.** State the tolerance, hardware, bias and counts.

## Topic 2: Crosstalk measurement

**What the paper does.** Shorted-input square-wave test, open rows as nulls, sweep of t_row (Figs. 3, 4).

**What standard practice requires.** Like-for-like comparison with the benchmark and separation of inductive and settling terms [C-001].

**Assessment.** Sound: built-in nulls, a t_row sweep with percentiles, and Fig. 3 agrees with Fig. 4 (0.040 % against 0.038 %). Gap: number of rows and chips, amplitude-extraction method, adjacency; benchmark measured differently.

**Claims affected.** D-01, D-03, D-05

**What would close it.** Same test on the current chip; state the estimator.

## Topic 3: SSA characterisation

**What the paper does.** Static modulation curves of three devices (Fig. 5).

**What standard practice requires.** Bandwidth and noise measured for a claim about either [C-002].

**Assessment.** Sound for modulation depth. Gap: no frequency response, noise, device count or differential readout description.

**Claims affected.** B-05, E-02, E-03, E-04

**What would close it.** Frequency response and noise with each SSA.

## Topic 4: Completeness of the performance comparison

**What the paper does.** Settling and crosstalk only, on a module without detectors, through single-ended electronics (Sec. 2).

**What standard practice requires.** Input-referred noise including aliasing, yield and dynamic range for a readout comparison.

**Assessment.** Sound: the single-ended legacy chain is a sensible way to compare the cryogenic parts, and the paper says so. Gap: no noise measurement.

**Claims affected.** F-01, F-02, F-04

**What would close it.** Noise spectra at the operating row time.

## Topic 5: Uncertainty, operating point and availability

**What the paper does.** Percentile bars in Figs. 2 and 4; minimal t_row from a median; no data statement.

**What standard practice requires.** Uncertainty on derived numbers and a stated interpolation rule.

**Assessment.** Gap: no uncertainty on 10 %, 0.14 % or the factor of ten; median-based t_row leaves about half the components unsettled; no data or code statement.

**Claims affected.** C-02, D-03, D-04, D-05

**What would close it.** Propagate the spreads; deposit transients and time streams.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | uncertainties and calibration | departs | Topic 5; C-02, D-03 |
| P-3 | controls and like-for-like comparison | departs | Topics 2, 4; D-05 |
| P-4 | processing steps described | departs | Topic 1; C-01, D-03 |
| P-5 | conclusions match results | departs | Topic 4; F-01, F-02 |
| P-6 | values and text consistent | departs | B-08; D-02 and E-01 agree with figures |
| P-7 | independent units stated | not enough detail to tell | Topics 1, 2 |
| P-8 | settling tolerance and hardware | departs | Topic 1; C-02 |
| P-9 | benchmark at same row time and method | departs | D-05 |
| P-10 | inductive and settling terms separated | not enough detail to tell | Topic 2; D-01 |
| P-11 | bandwidth and noise measured | departs | Topics 3, 4 |

## Effect on verdicts

No verdict changed.
