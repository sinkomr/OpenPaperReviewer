# Phase 5: Methods

## Topic 1: Shot-noise calibration and model

**What the paper does.** Calibrates on a clean gapped region, reuses the circuit parameters, inserts the measured dynamical resistance and leaves F* free at each voltage (pp. 2–3). The formula and F* definition are not in the main text.

**What standard practice requires.** A stated noise model including the transimpedance correction at low junction resistance [C-005] and uncertainty carried into F*.

**Assessment.** Gap. Sound: calibration on a separate region, with outside-gap F* near 1 at the defects. Missing: model, parameter uncertainties, and an account of the 0 mV misfit in Fig. 2b.

**Claims affected.** C-01, C-03, C-04, E-02.

**What would close it.** Model equations, parameters with uncertainties, a systematic band on F*, and the 0 mV residual.

## Topic 2: Current accuracy

**What the paper does.** Not stated: whether I is measured by the preamplifier or integrated from dI/dV, and how its zero is set.

**What standard practice requires.** A stated current-offset uncertainty, since F* divides excess noise by the current (reviewer's judgement; no separate source).

**Assessment.** Gap. Estimate in E-02: of order 20 pA would remove the two-sided asymmetry at position #1. It would not explain the reversal at defect #B.

**Claims affected.** E-02, C-04, F-01.

**What would close it.** I(V) offset measured out of tunnelling, and F* recomputed over its uncertainty.

## Topic 3: Controls

**What the paper does.** Clean-region calibration, outside-gap reference, a second position on defect #A, and an RJ-driven reversal on defect #B.

**What standard practice requires.** A case where the effect should be absent.

**Assessment.** Sound for the reversal at #B. Gap: no sub-gap null (a particle–hole-symmetric resonance measured to give F* = 1), and every defect shown is already trivial by conductance.

**Claims affected.** E-03, F-03.

**What would close it.** The test on a state of symmetric weight, or on a zero-bias peak that conductance cannot classify.

## Topic 4: Replication and selection

**What the paper does.** States at least five defects, several cleaves, cooldowns, tips and two readout instruments (p. 4).

**What standard practice requires.** The number of units and how they were chosen.

**Assessment.** Gap in the material reviewed: data are in the Supplement; number of zero-bias defects examined is not given.

**Claims affected.** E-01, E-05, E-06.

**What would close it.** A table of all defects measured with F*(±V).

## Topic 5: Conductance spectroscopy

**What the paper does.** RJ series, line cuts, maps (Figs. 1, 3).

**What standard practice requires.** Perturbation series to test a zero-bias peak.

**Assessment.** Sound. Modulation amplitude and energy resolution are not stated.

**Claims affected.** B-01, B-02, D-01.

**What would close it.** State the lock-in parameters.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; no code statement; Supplement URL is a placeholder.

**What standard practice requires.** Data and analysis obtainable.

**Assessment.** Gap.

**Claims affected.** C-05, E-05.

**What would close it.** Deposit of noise spectra, I(V), fit code and the Supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated and sourced | departs | C-04; Topic 1 |
| P-3 | Calibration error carried into F* | not enough detail to tell | Topic 1 |
| P-4 | Case with no effect | complies | C-01; Topic 3 |
| P-5 | Alternatives tested by measurement | departs | E-06, E-07 |
| P-6 | Processing steps described | not enough detail to tell | Topic 1 |
| P-7 | Independent lines of evidence | complies | B-02, D-03 |
| P-8 | Conclusions match results | departs | F-03, E-03 |
| P-9 | Consistent, recomputable values | departs | C-04; D-01 |
| P-10 | Number and choice of defects | not enough detail to tell | Topic 4 |
| P-11 | Scatter against error bars | complies | C-06 |
| P-12 | Noise model at zero current | departs | C-03 |
| P-13 | Dynamical-resistance correction accuracy | not enough detail to tell | Topic 1 |
| P-14 | F* defined, conditions stated | departs | A-01, E-09 |
| P-15 | Lifetime effect modelled | departs | A-02, E-04 |

## Effect on verdicts

No verdict changed in Phase 5. (Severities of C-03 and E-05 were lowered in Phase 7; see 07_verification.md.)
