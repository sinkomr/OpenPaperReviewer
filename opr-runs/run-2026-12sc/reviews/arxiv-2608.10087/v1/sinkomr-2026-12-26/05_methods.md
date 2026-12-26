# Methods

## Topic 1: Field-sweep mapping with a single-delay proxy
**What the paper does.** Post-selected ground state, X, 10 µs, readout; 4096 bins per sweep, 64 shots each (p. 2, Fig. 1).
**What standard practice requires.** Time resolution matched to the dynamics; compare [C-009].
**Assessment.** Sound for locating strong resonances: up and down ramps share each cycle, unshifted neighbouring dips act as an internal control against lag and gate offset, and the raw maps are shown. Gap: temperature, readout fidelity and the offset procedure are not given.
**Claims affected.** A-02, A-03, B-01.
**What would close it.** State temperature, readout errors and the offset-fitting step.

## Topic 2: Classification of sweeps (Fig. 4c,d)
**What the paper does.** Plots left, right and both fractions with binomial-sized error bars; no rule is given.
**What standard practice requires.** A stated detection rule and exclusive categories with counts [unverified judgement].
**Assessment.** Gap. The plotted fractions sum to as much as 1.16. A rough check for this review on the embedded rasters (50 rows per panel; left position tracked from the up sweep; right position offset by the best-fit 0.49-0.57 V; mean darkness in a ±0.12 V window above a threshold) gave at 0.5 V/s left only 5, right only 22, both 19, none 4 of 50 (threshold 80; 5-7, 21-22, 19-20, 1-5 for thresholds 60-100). The "both" fraction rises from none at 10 and 5 V/s to about 0.4 at 0.5 V/s, not monotonically in between. The counts do not reproduce the plotted values under either reading of "left" and "right". This check is crude, is not the paper's rule, and no verdict rests on it.
**Claims affected.** C-04, D-01.
**What would close it.** Release the per-sweep table and code.

## Topic 3: Kinetic model and fit
**What the paper does.** One exponential clock starting at Vsym; two free parameters (Eq. 1).
**What standard practice requires.** Stated inputs, goodness of fit, uncertainty including inputs [unverified judgement].
**Assessment.** Gap. tau scales with the branch separation (tau = separation / 0.153 V/s from the dashed curves), which is not stated; the text positions give 4.6 s and the raster positions 3.3 s. The approximation of a voltage-independent rate is acknowledged. One defect, one run.
**Claims affected.** C-05, D-01, D-02.
**What would close it.** Refit with stated inputs; a voltage-dependent rate or a hold-at-fixed-voltage measurement.

## Topic 4: Controls and replication
**What the paper does.** Two long records, one interleaved run, one device.
**What standard practice requires.** A control for drift between compared conditions [C-001 for the switching context].
**Assessment.** Sound for the rate dependence (interleaving). The 50 versus 10 V/s comparison on p. 3 is confounded with time. No second device or cooldown.
**Claims affected.** B-02, B-05, B-06.
**What would close it.** A second cooldown or device; counts for all resonances.

## Topic 5: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Data and analysis code.
**Assessment.** Gap; it matters because C-04 and D-01 cannot be settled without them.
**Claims affected.** C-04, C-05, D-01.
**What would close it.** Deposit sweeps, classification and fit code.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | noise against features | complies | A-03 |
| P-2 | numbers follow from inputs | departs | C-04, D-01 |
| P-3 | processing described | departs | Topic 2 |
| P-4 | control without effect | complies | B-01, C-03 |
| P-5 | defect identity | complies | B-04 |
| P-6 | sample size and selection | departs | B-02, B-06 |
| P-7 | ordinary alternatives | complies | B-01, C-01 |
| P-8 | voltage calibration | not enough detail to tell | Topic 1 |
| P-9 | fixed-bias relaxation | departs | D-02 |
| P-10 | time resolution | complies | A-02 |
| P-11 | uncertainty of inputs | departs | D-01 |
| P-12 | novelty against literature | departs | E-01 |
| P-13 | fit inputs and quality | departs | D-01 |
| P-14 | data and code | departs | Topic 5 |

## Effect on verdicts
No verdict changed.
