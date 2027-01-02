# Phase 5: Methods

## Topic 1: Iterative learning as used

**What the paper does.** Eq. (5) with a forward-backward second-order Butterworth filter (4 kHz phase, 300 Hz detuning); α = 0.2 for phase; n tuned experimentally; convergence shown by traces at selected pulses (Fig. 2) and RMSE per pulse (Fig. 4).

**What standard practice requires.** Error against trial number, the learning settings and a statement on stability (unverified judgement: no ILC survey could be opened).

**Assessment.** Sound for detuning (Fig. 4 gives the whole trial history). Gap for phase: only six trials, no scalar error against i, and i = 200 worse than i = 125.

**Claims affected.** C-01, C-03, C-04.

**What would close it.** Phase-error RMS against i for all 1000 pulses; α and n for both experiments.

## Topic 2: Detuning estimate and RMSE

**What the paper does.** Detuning from the observer of [5]; RMSE against the common setpoint (Fig. 4). Observer bandwidth, calibration state and RMSE window are not given.

**What standard practice requires.** The estimator needs calibrated, offset-free RF signals and a known half bandwidth [C-004].

**Assessment.** Gap: the loop input and the performance metric come from the same estimate, so a calibration bias would not appear.

**Claims affected.** D-03, D-04, D-05.

**What would close it.** State window, observer bandwidth and calibration; show forward power or cavity phase against time as an independent check.

## Topic 3: Controls and separation of effects

**What the paper does.** Detuning tables start at zero, so pulse 0 is an uncompensated reference. RF feedback is added at pulse 53. Different amplifier linearisation in the two experiments.

**What standard practice requires.** Contributions of feedback and feed-forward shown separately (unverified judgement).

**Assessment.** Sound for the first 53 pulses, which show the piezo ILC alone. Gap after 53 and for Fig. 3.

**Claims affected.** D-02, D-04, D-06.

**What would close it.** A run with RF feedback off throughout, and Fig. 3 with it off.

## Topic 4: Consistency of model and figures

**What the paper does.** Eqs. (2)-(4) and Fig. 1.

**What standard practice requires.** Traces in one figure follow from one parameter set.

**Assessment.** Eq. (4) is correct; the Φref trace of Fig. 1 carries an extra 60 Hz (figures/fig1_phase_check.png). The ">20°" sentence matches Fig. 2 only through brief spikes.

**Claims affected.** A-04, C-04.

**What would close it.** Regenerate Fig. 1 with one Δf0; quote RMS and maximum phase error.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One run per experiment, one cavity for phase ILC, seven for detuning ILC; no uncertainties; no data or code statement.

**What standard practice requires.** Number of runs stated; spread quoted [C-006]; data or enough detail to repeat [C-005].

**Assessment.** Gap, expected to some degree in a short conference-style demonstration. The conclusions are worded as demonstrations and do not depend on precision.

**Claims affected.** None beyond caveats.

**What would close it.** Repeated runs and archived pulse data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data, code, analysis detail | departs | Topic 5 |
| P-2 | uncertainties and calibration | departs | Topics 2, 5 |
| P-3 | comparison without the effect | complies in part (pulse 0; before 53) | Topic 3 |
| P-4 | processing steps described | departs (RMSE window) | Topic 2 |
| P-5 | conclusions match results | complies | claims C-01, D-05, D-06 |
| P-6 | internal consistency | departs | Topic 4 |
| P-7 | number of runs and units | departs | Topic 5 |
| P-8 | convergence versus trial | complies for detuning, departs for phase | Topic 1 |
| P-9 | feedback separated from feed-forward | departs after pulse 53 | Topic 3 |
| P-10 | estimator calibration | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
