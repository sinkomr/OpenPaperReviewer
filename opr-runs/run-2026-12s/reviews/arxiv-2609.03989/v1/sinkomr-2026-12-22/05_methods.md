# Phase 5: Methods deep-dive

## Topic 1: Echo measurement and decay fitting

**What the paper does.** Hahn echo with magnitude detection, fit exp(-(2 tau/T2)^beta), data above 1 kG to avoid 183W modulation (Sec. III B, App. D).

**What standard practice requires.** The time convention stated consistently and, for long decays in electromagnets, shot-by-shot magnitude when phase noise matters [C-002].

**Assessment.** Gap. The traces of Fig. 4b fall to 1/e at tau = T2 (D-02); the averaging order is not stated (E-04). The field cut-off for modulation is sound and is shown in Fig. 9.

**Claims affected.** D-02, E-04.

**What would close it.** State the fit variable and averaging order; show raw decays with fit parameters.

## Topic 2: From decay to noise spectrum

**What the paper does.** Assumes Gaussian 1/f angular noise and converts Gamma to an amplitude (Eq. 8-10).

**What standard practice requires.** A consistent spectral-density convention [C-001] and a test of the spectrum by multi-pulse sequences.

**Assessment.** Gap: missing factor 1/2 (D-01); spectrum assumed, exponent not supporting it (D-03); Gaussian quasi-static form used for fast phonon noise (D-08). The use of a Hahn filter to separate static mosaicity from dynamical noise is sound (A-07).

**Claims affected.** D-01, D-03, D-08, E-01, F-01.

**What would close it.** Correct prefactor; CPMG noise spectroscopy at two fields.

## Topic 3: Model fitting and parameter count

**What the paper does.** A "global fit" of two parameters, with further values below 4 K, per tightness state and per setup (Sec. III C 4, App. K).

**What standard practice requires.** A statement of the data fitted, objective, uncertainties and residuals.

**Assessment.** Gap: none are given; fitted totals conflict with the phonon term (D-06); Fig. 19a misses by about three (D-04). The bath model with independently measured inputs and shown uncertainty bands is a sound and useful baseline (B-07, B-08).

**Claims affected.** D-04, D-05, D-06, D-07.

**What would close it.** A joint fit with all nuisance parameters declared and residual plots.

## Topic 4: Vibration controls

**What the paper does.** Pump on/off with damping weights, and two screw tightness states.

**What standard practice requires.** An independent measurement of motion (accelerometer or second probe) and separation of mechanical from electromagnetic coupling (as in ref. 28, which used an accelerometer [C-010]; separating the coupling routes is this review's judgement; P-15).

**Assessment.** Sound as a demonstration that the echo responds to mechanical changes (C-01); gap for attributing the baseline rate (C-02).

**Claims affected.** C-02, C-03.

**What would close it.** Isolation run that raises the plateau, with accelerometer spectra.

## Topic 5: Characterization of the bath

**What the paper does.** CW quantification against an Er standard [C-006], Mo T1 measured, literature T1 for others, Tb T1 measured.

**What standard practice requires.** The same, with uncertainties.

**Assessment.** Sound. Concentrations carry uncertainties and are propagated to the bands. T1 scatter about Eq. (7) is up to a factor of two (B-01).

**Claims affected.** A-08, B-01, B-07, B-09.

**What would close it.** Nothing essential.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A repository or a stated reason.

**Assessment.** Gap: the model and fits cannot be re-run.

**Claims affected.** D-04, D-06.

**What would close it.** Deposit T2(T, Br, setup) tables and the model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | E-01; Topic 3 |
| P-3 | Calibrations valid | departs | A-08 complies; E-03 |
| P-4 | Null or control measurement | complies | C-01, B-11 |
| P-5 | Alternatives measured | departs | C-02, E-05 |
| P-6 | Processing and fits described | departs | Topic 3 |
| P-7 | Independent lines of evidence | departs | C-02, F-01 |
| P-8 | Values consistent and recomputable | departs | D-05, D-06 |
| P-9 | Figures match text | departs | B-03, B-06, D-04 |
| P-10 | Repeats and selection disclosed | not enough detail to tell | C-01, Topic 3 |
| P-11 | Echo formula and convention | departs | D-01 |
| P-12 | Time convention consistent | not enough detail to tell | D-02 |
| P-13 | Noise spectrum tested | departs | D-03 |
| P-14 | Phase-noise protocol | not enough detail to tell | E-04 |
| P-15 | Independent motion measurement | departs | C-02, F-01 |

## Effect on verdicts

No verdict changed.
