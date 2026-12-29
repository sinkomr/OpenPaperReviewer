# Phase 5: Methods deep-dive

## Topic 1: Film preparation and identification
**What the paper does.** Sol-gel precursor, spin coating, 550 °C Ar anneal (p. 4); XPS, GIXRD, SEM (pp. 4-6).
**What standard practice requires.** Phase identification by full pattern or Raman, thickness, and for VO2 a resistance-temperature transition (unverified judgement).
**Assessment.** The recipe is given in usable detail. Gaps: no thickness (GIXRR is named but not shown), no R(T), no cross-section, Eq. 2 unbalanced, d-spacing and texture statements wrong.
**Claims affected.** A-01, A-06, A-07, A-09, A-10.
**What would close it.** R(T), Raman, cross-section.

## Topic 2: XPS analysis
**What the paper does.** CasaXPS, Shirley background, GL line shapes, 7.0 eV splitting, 2:1 ratio (pp. 4-5).
**What standard practice requires.** Stated widths and constraints, a reliable energy reference [C-004, unverified].
**Assessment.** Splitting and area ratio are stated; widths, residuals and uncertainties are not. The O 1s position in the text and figure differ.
**Claims affected.** A-02 to A-05.
**What would close it.** Fit table and residuals.

## Topic 3: DC switching, retention and conduction analysis
**What the paper does.** ±5 V sweeps for 200 cycles; log-log slopes; 2.5 V read retention (pp. 6-7).
**What standard practice requires.** Zero-bias retention with low-voltage reads; several devices; area, thickness and temperature dependence for mechanism (unverified judgement).
**Assessment.** The sweeps show clear, repeatable hysteresis. Gaps: one device, read at the depression voltage, states coincide at low voltage, no compliance, sweep rate or area given.
**Claims affected.** B-02 to B-05, B-09.
**What would close it.** See B-03 and B-05.

## Topic 4: Pulsed synaptic and application measurements
**What the paper does.** Single pulse trains for LTP/LTD, PPF, memory, Pavlov, nociceptor and Morse (pp. 7-13).
**What standard practice requires.** Common read voltage, baselines, controls, repeats [C-001 for nociceptors; otherwise unverified judgement].
**Assessment.** Pulse amplitudes and widths are given for several experiments. Gaps: state is mostly read during the write pulse, no unpaired or baseline controls, no repeats, read conditions missing, one duplicated trace (C-08).
**Claims affected.** C-01 to C-09, D-02 to D-06.
**What would close it.** Controls listed in the claim blocks; raw time-stamped data.

## Topic 5: Network simulation
**What the paper does.** 784-512-10 network with weights from an LTP fit, straight-through estimator (pp. 13-15).
**What standard practice requires.** Include device noise, variation and asymmetry, state all parameters (unverified judgement).
**Assessment.** The weight construction is written out. Gaps: α, Nmax, seeds, code and the single-memristor result are missing.
**Claims affected.** D-07 to D-09.
**What would close it.** Code and a noise-inclusive run.

## Topic 6: Statistics, controls and availability (considered together)
**What the paper does.** Reports single records; no error bars except fit labels; no data or code statement.
**What standard practice requires.** Device counts, spread, uncertainties and accessible data (core cards).
**Assessment.** Gap. The same untested alternatives (heating, trapping, drift, Ag or Si contribution) affect most pulsed results at once, and no bare Ag/Si or unpaired control exists.
**Claims affected.** B, C and D groups.
**What would close it.** Ten or more devices, a no-VO2 control, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | uncertainties | departs | C-04, Topic 6 |
| P-3 | controls | departs | D-02, C-07, A-10 |
| P-4 | processing described | departs | C-02, C-05 |
| P-5 | conclusions match results | departs | D-08, D-11 |
| P-6 | internal consistency | departs | C-08, A-07, A-09, D-08 |
| P-7 | device counts | departs | Topic 6 |
| P-8 | XPS fit support | not enough detail to tell | A-02 |
| P-9 | XRD numbers | departs | A-07, A-09 |
| P-10 | common-voltage read, retention | departs | C-01, B-03 |
| P-11 | nociceptor criteria | departs | D-03, D-04 |
| P-12 | simulation realism | departs | D-07 |

## Effect on verdicts

No verdict changed.
