# Phase 5: Methods deep-dive

## Topic 1: Shapiro-step spectroscopy

**What the paper does.** Current-biased I-V, dV/dI and dI/dV against microwave power at several frequencies (7.5-21 GHz over two devices) and temperatures (Figs. 2, 3; ED Figs. 2, 3).

**What standard practice requires.** Linear scaling with frequency and oscillation with power identify ac Josephson steps; a matter of the Josephson relation.

**Assessment.** Sound. Frequency, power, temperature and cool-down dependence are all shown.

**Claims affected.** None.

**What would close it.** Nothing further for the observation.

## Topic 2: Voltage measurement and calibration

**What the paper does.** Nothing is stated on the dc circuit, gain, offsets or calibration (p. 16). ED Fig. 4d,e read 1.02 hf/3e.

**What standard practice requires.** The claim is a voltage value, so the voltage chain should be described and checked against a known junction.

**Assessment.** Gap. Control B (hf/2e) limits the concern to a caveat.

**Claims affected.** A-05, D-02.

**What would close it.** Circuit description; a same-session 2e reference on the same range; explanation of the 2% excess.

## Topic 3: Controls and alternative origins of fractions

**What the paper does.** Compares with device B (70 K, 38-44 dBm); cites 12 further devices; argues against alternatives in text.

**What standard practice requires.** A control matched in temperature, power and Jc, and a test of each ordinary source of fractions, including those described in [25] (C-001).

**Assessment.** Gap. No field dependence, no RCSJ or parallel-path simulation, no flux-periodicity probe of the charge. Thermal cycling is a useful test and is done well.

**Claims affected.** F-01, F-02, C-04, C-05, D-05.

**What would close it.** Ic(B) pattern of A1; step ladder against small field; RCSJ and two-path simulations with measured C, R and Ic; a loop measurement of flux periodicity.

## Topic 4: Device set, doping and junction strength

**What the paper does.** Two devices with hf/3e, one detailed control, a yes/no table of others (ED Tables 1, 2).

**What standard practice requires.** Comparable parameters for test and control devices.

**Assessment.** Gap. Jc differs by 35-40 times between A1/A2 and B; Jc is not listed for the other devices; no damping, plasma frequency or penetration-depth estimate (P-16).

**Claims affected.** A-04, F-06, F-07.

**What would close it.** Jc, Rn, Tc criterion and step unit for every device.

## Topic 5: Data processing

**What the paper does.** Sums dI/dV over power, excluding slices with erratic jumps (criterion unstated); peak positions give Vs; ΔIn is the current span within 10% of Vs(n).

**What standard practice requires.** A stated exclusion rule.

**Assessment.** Mostly sound: single-power maps and raw I-V curves show the same ladder. The exclusion rule is unstated.

**Claims affected.** None.

**What would close it.** The criterion and the fraction of slices excluded.

## Topic 6: Simulations

**What the paper does.** Fig. 4g and ED Fig. 6, without equation of motion or parameters.

**What standard practice requires.** Model and parameters stated.

**Assessment.** Gap; ED Fig. 6 also omits the sin φ term.

**Claims affected.** D-07, D-08.

**What would close it.** Equations, parameters and code; a scan including a sin φ term.

## Topic 7: Data availability and consistency

**What the paper does.** Placeholder DOI. Device B Tc given as 88 K in text and 85 K in figure and tables; ED Fig. 4d,e current in mA; Fig. 3e axis "Ic"; Fig. 4e,f colour-bar units swapped (dI/dV in Ω, dV/dI in S).

**What standard practice requires.** A working data identifier and consistent values.

**Assessment.** Gap.

**Claims affected.** A-03, C-02, D-03, E-04, E-05.

**What would close it.** Corrections and a deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | E-05; Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 5 |
| P-3 | Uncertainties on voltages | departs | B-04; Topic 2 |
| P-4 | Voltage chain calibration | departs | A-05; Topic 2 |
| P-5 | Matched control | departs | A-05; Topic 3 |
| P-6 | Alternatives measured | departs | F-01; Topic 3 |
| P-7 | Exclusion rules | departs | Topic 5 |
| P-8 | Raw data, robustness | complies | B-03; Topic 5 |
| P-9 | Values agree | departs | A-03, C-02, D-03 |
| P-10 | Axes and labels | departs | D-03; Topic 7 |
| P-11 | Evidence proportional | departs | F-01 |
| P-12 | Device count | not enough detail to tell | B-05, F-06 |
| P-13 | Selection protections | not enough detail to tell | Topic 4 |
| P-14 | Ordinary fractions excluded | departs | B-02, D-05, F-01 |
| P-15 | Correct comparison CPR | departs | E-01 |
| P-16 | Junction parameters comparable | departs | F-06; Topic 4 |
| P-17 | Simulation stated | departs | D-07, D-08 |

## Effect on verdicts

No verdict changed.
