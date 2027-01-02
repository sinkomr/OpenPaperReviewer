# Phase 5: Methods

## Topic 1: Constant-current topography and pattern writing

**What the paper does.** Bias sweeps create patterns; imaging at 300 mV, 500 pA (Fig. 1b) and 500 mV, 700 pA (Fig. 4).
**What standard practice requires.** Before and after images of the written area, counts of attempts, and conditions of each sweep.
**Assessment.** Sound on existence: atomic resolution, clear motif, fixed contaminants as markers. Gap: no pre-write image, setpoints and counts unstated.
**Claims affected.** B-01, E-01, B-05.
**What would close it.** A table of all sweeps with setpoint, bias, sign, Imax and outcome.

## Topic 2: Electric-field calibration

**What the paper does.** E = Vs/(z0+Δz), App. B; states absolute values are estimates.
**What standard practice requires.** A stated or measured z0 and the sensitivity to it.
**Assessment.** Gap: sign of Δz, unreproducible axis, relative positions depend on z0.
**Claims affected.** B-04, B-05, B-10.
**What would close it.** Conductance-calibrated z and a re-plotted map with the setpoints listed.

## Topic 3: Spatial lock-in analysis

**What the paper does.** First-order Bragg demodulation with a 360 pm Gaussian (Sec. III.C).
**What standard practice requires.** Removal of drift and scan distortion, as Lawler et al. do from the topograph [C-009], a pristine-area noise floor, and a check against intensity-only changes.
**Assessment.** The method and filter width are stated, and the maps localise on the patterns. Gap: none of the three checks is described.
**Claims affected.** D-01 to D-03, F-01, F-03, F-04, F-05.
**What would close it.** Simulated-image test, noise floor, two scan directions, bias dependence.

## Topic 4: Tunnelling spectroscopy

**What the paper does.** Line spectroscopy, 2 mV lock-in, setpoint 1 V, 2 nA; patterned regions set by a 5σ threshold.
**What standard practice requires.** Attention to the tip-height factor in dI/dV differences [C-010].
**Assessment.** Lock-in settings, smoothing and threshold are reported, and the large depletion is robust. Gap: setpoint effect not discussed; the threshold energy sign differs between Fig. 2 and App. D.
**Claims affected.** C-02, C-05, C-06.
**What would close it.** Normalised conductance or constant-height spectra.

## Topic 5: Controls, statistics and availability

**What the paper does.** Names a Te-flux control; data on request.
**What standard practice requires.** Controls shown; data deposited.
**Assessment.** Gap: no control data, no trial counts, no code.
**Claims affected.** A-01, B-07, B-08.
**What would close it.** Deposit of raw topographs, I-V sweeps and analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 5 |
| P-2 | Uncertainties, noise floor | departs | D-02, D-03 |
| P-3 | Field calibration | departs | B-04, B-10 |
| P-4 | Controls shown | departs | A-01, B-08, B-01 |
| P-5 | Alternatives tested | departs | C-05, F-01 |
| P-6 | Processing described | complies | Topics 3, 4; robustness not shown |
| P-7 | Tier-3 evidence | departs | F-01, F-05 |
| P-8 | Consistency of labels and values | departs | synthesis section 4 |
| P-9 | Trial and sample counts | departs | B-05, E-01 |
| P-10 | Drift correction | not enough detail to tell | Topic 3 |
| P-11 | Lock-in against intra-cell contrast | departs | D-01 |
| P-12 | Setpoint effect | departs | C-02 |
| P-13 | Control variables separated | departs | B-03 |

## Effect on verdicts

No verdict changed.
