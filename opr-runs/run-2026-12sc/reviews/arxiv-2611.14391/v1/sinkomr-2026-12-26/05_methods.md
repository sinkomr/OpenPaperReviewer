# Phase 5: Methods

## Topic 1: Resonant lifetime extraction
**What the paper does.** Fits c + A exp(-t/T1) with fixed c at each hold frequency and takes the minimum as T1reset (Sec. VI, Fig. S7).
**What standard practice requires.** A fit function that matches the trace, or a threshold-based reset time [C-004]; the coupled-mode population is oscillatory for g > kappa_r/4 [C-001].
**Assessment.** Gap, limited in effect. On resonance the points are plateau, step and often a bump, and the fit misses them, although the raw points reach 1/e near 55 ns (median), close to the fitted 48 ns. A minimum over noisy frequency points also favours low outliers (7.5 ns).
**Claims affected.** B-01, B-05.
**What would close it.** Dense linear time grid at resonance; report time to 10% and 1% and a coupled-mode fit with uncertainties.

## Topic 2: Spectroscopy fits for g and kappa_r
**What the paper does.** Fits log T1(w) with Eq. (2), wr and background fixed.
**What standard practice requires.** Uncertainties and an independent check of one parameter.
**Assessment.** Sound in form and reproduces the wings of all 20 qubits; gap at resonance and in parameter separation.
**Claims affected.** B-04, B-05.
**What would close it.** Swap-oscillation fit; residuals and error bars.

## Topic 3: Single-shot classification and thermometry
**What the paper does.** Fixed threshold (two-state) or GMM (three-state) from no-reset data; uncorrected assignment fractions; Teff from one median.
**What standard practice requires.** Confusion-matrix correction, heralding where possible [C-004].
**Assessment.** Fixing the classifier is sound and avoids re-fitting to the result. Gap: no correction, no confusion matrix, no |f> population in the g/e experiment, temperature depends on preparation (30.6 vs 35.8 mK).
**Claims affected.** C-01, C-02, D-01.
**What would close it.** Confusion matrices; residual vs reset duration; e-f thermometry.

## Topic 4: Controls on coherence and crosstalk
**What the paper does.** Compares off and on resonance on the same qubits; groups qubits to reduce crosstalk.
**What standard practice requires.** A comparison without the added element.
**Assessment.** The on/off comparison is a sound control for the reset mechanism (24.6 us to 48 ns). No control for the cost of adding dissipators (the Purcell claim A-03 does not depend on it; the integration claim E-02 does), and no full simultaneous reset.
**Claims affected.** A-03, E-02.
**What would close it.** Reference chip without reset lines; simultaneous reset of all qubits.

## Topic 5: Circuit model and design
**What the paper does.** Lumped model, finite-line model, EM simulation.
**Assessment.** Sound; equations and design numbers recompute. R0 at base temperature is not measured, and the 140 vs 132 pH difference is not discussed.
**Claims affected.** A-04, A-05, A-06.
**What would close it.** Cryogenic resistance measurement (which the paper proposes).

## Topic 6: Sample, selection and reporting
**What the paper does.** 20 of 72 qubits, medians and IQRs; per-qubit maps and traces shown.
**Assessment.** Showing all 20 qubits' raw maps and traces is a strength. Gaps: selection rule, identity of "Q0" (its fit values match L6Q0; my inference), data and code statement absent, offset c not given. Some Fig. S7 traces (L5Q2) lie well above Pe = 1, which suggests a population normalisation problem in those data; L7Q0 traces are very noisy yet included.
**Claims affected.** E-01, E-02.
**What would close it.** Selection table for all 72 qubits, data deposit, population calibration.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties | departs | B-01, B-04; Topic 2 |
| P-3 | dissipator-free control | departs | A-03; Topic 4 |
| P-4 | processing described | departs | Topic 1, 6 |
| P-5 | conclusions match results | departs | D-02, E-02 |
| P-6 | values consistent | complies | medians and formulas recompute |
| P-7 | sample and selection | departs | E-01; Topic 6 |
| P-8 | fit function adequacy | departs | B-01; Topic 1 |
| P-9 | readout correction | departs | C-01, D-01; Topic 3 |
| P-10 | equilibration test | departs | C-02 |
| P-11 | model checked | complies (simulation only) | A-05; Topic 5 |

## Effect on verdicts
No verdict changed.
