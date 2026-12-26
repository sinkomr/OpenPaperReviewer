# Phase 5: Methods

## Topic 1: absolute energy calibration

**What the paper does.** Truncated template fit to saturated 55Fe pulses, linear extrapolation to zero (p. 18); LED comparison for detector D (p. 21).

**What standard practice requires.** A scale checked inside the linear range, with its systematic carried onto quoted eV values [C-006, C-002].

**Assessment.** Gap. The method is described and its Kβ offset reported, which is sound; but the headline values carry only statistical errors, although two methods differ by 36 % (2.94 against 2.16 eV).

**Claims affected.** D-02, E-05, E-06, E-08, E-10, E-12.

**What would close it.** A line inside the linear range on at least one detector, per-channel comparison with LED, and a total uncertainty on the headline values.

## Topic 2: optimum-filter resolution and selection

**What the paper does.** 1D and 2D filters on noise traces; best configuration per detector (pp. 15, 19–20).

**What standard practice requires.** Stated number of configurations and noise traces, cuts, and template sample [C-001, C-002].

**Assessment.** Gap. Template size is inconsistent (several hundred against 11), the choice of best configuration is not quantified, and Table 1 and Fig. 10 exchange E and F. The 2D-filter arithmetic is consistent with Table 1.

**Claims affected.** C-01, E-03, E-04, E-07.

**What would close it.** Template counts, configuration list, corrected figure or table.

## Topic 3: threshold and stability

**What the paper does.** 5σ thresholds; a one-sentence stability statement (pp. 19, 24).

**What standard practice requires.** Trigger efficiency, noise-trigger rate and stability over time, as in Ref. [8] [C-001].

**Assessment.** Gap. Neither is shown; the 2D-filter trigger is not yet studied [C-002].

**Claims affected.** E-01, E-12, F-04.

**What would close it.** Efficiency curves and time series for the deployed detectors.

## Topic 4: veto compatibility

**What the paper does.** Two example events and a noise-power difference with COV bias on and off, one TES and one COV crystal (pp. 22–23).

**What standard practice requires.** A triggered average or coincidence analysis with a limit, on all channels to be run; this is review judgement.

**Assessment.** Gap for pulse cross-talk and for the COV side; the noise comparison for the tested channel is sound.

**Claims affected.** F-01, F-02, F-03, F-04.

**What would close it.** Coincidence-averaged traces for all deployed channels and crystals.

## Topic 5: simulation, screening, data availability

**What the paper does.** Geant4 with screening inputs (p. 13, Table 2); data on request (p. 27).

**What standard practice requires.** A component budget with systematics, and data a reader can obtain.

**Assessment.** Screening is tabulated with upper limits and unscreened parts disclosed, which is sound. No component rate table or systematic for the Technical Run; data only on request.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** A budget table and a data deposit for Table 1.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties on headline numbers | departs | E-05, E-06, Topic 1 |
| P-3 | Controls and nulls | departs | F-01, F-03, Topic 4 |
| P-4 | Selections disclosed | not enough detail to tell | C-01, E-05, Topic 2 |
| P-5 | Processing described, robust | departs | D-02 |
| P-6 | Internal consistency | departs | C-01, E-03, A-04 |
| P-7 | Evidence in proportion | departs | E-01, E-10, F-04 |
| P-8 | Independent units stated | departs | F-01, C-02 |
| P-9 | Threshold measured | departs | E-12, Topic 3 |
| P-10 | Scale cross-check with systematic | departs | D-02, D-03, Topic 1 |
| P-11 | 2D filter details | not enough detail to tell | E-12, Topic 2 |
| P-12 | Fitted quantity in transition fit | departs | A-04 |

## Effect on verdicts

No verdict changed.
