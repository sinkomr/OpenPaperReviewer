# Methods deep-dive

## Topic 1: Snapshot analysis and selection

**What the paper does.** Thresholded images, sublattice flip, rooted-cluster search, six-class rule (Methods; ED Table 1). Fig. 4 removes shots with merged clusters.

**What standard practice requires.** A described rule (met), and for selected ensembles a comparison under the same selection with a model lacking the effect (review judgement; not verified against an outside benchmark).

**Assessment.** Sound for classification. Gap for Fig. 4: no non-interacting null. A toy null of this review reproduces the sign pattern.

**Claims affected.** D-02, D-03, D-04.

**What would close it.** Overlay shots from the two single-defect runs at random, apply the same cut and compare ρ_s.

## Topic 2: Counts, sample size and uncertainty

**What the paper does.** Captions give 1000 shots (Figs. 2, 3, ED 12), 500 (Fig. 4, ED 9, 10); defect-free post-selection.

**What standard practice requires.** Retained counts and the definition of error bars.

**Assessment.** Gap: the Δx data are mostly consistent with N ≈ 370-430 per time point (one point fits 600); error-bar definition not stated; pooled weights carry no uncertainty.

**Claims affected.** C-04, C-05, C-07, C-08.

**What would close it.** A table of retained shots and pooled counts per class and Δx.

## Topic 3: Simulation inputs and validation

**What the paper does.** TDVP, χ = 256, 128 disorder samples, widths 5 %/15 % of a.

**What standard practice requires.** Disorder widths from measured trap parameters [C-002, C-006]; convergence checks [C-007].

**Assessment.** Convergence shown for single-spinon-type observables (sound). Gap: widths do not follow from the stated trap frequencies and temperature; no disorder-free comparison; late-time multi-spinon probabilities exceed the data.

**Claims affected.** A-05, B-05, B-07, C-06.

**What would close it.** Rerun with derived widths and with none.

## Topic 4: Effective model

**What the paper does.** Semi-infinite chain with alternating hopping, second-order term and linear tension (Eq. 15).

**What standard practice requires.** A plotted model curve reproducible from the stated parameters.

**Assessment.** The derivation is explicit (sound) and the tension value checks. Gap: the plotted curve is not reproduced by the semi-infinite chain; a chain of about 10 sites reproduces it.

**Claims affected.** B-06.

**What would close it.** State the chain length, and show the semi-infinite curve.

## Topic 5: Calibration and controls

**What the paper does.** Pair spectroscopy for V0, Rabi/Ramsey times, addressing contrast, imaging fidelity; vacuum run and static-string runs; Δx = 7a run.

**What standard practice requires.** Calibrations and null runs.

**Assessment.** Sound: the calibrations are thorough and the null runs are informative. Small gaps: the 7a background is reported as absent; how the Rydberg detection fidelity (> 0.99) was measured is not described.

**Claims affected.** C-02, C-04, E-02, E-03.

**What would close it.** Report the background counts.

## Topic 6: Availability

**What the paper does.** No data or code statement found.

**What standard practice requires.** Data and analysis available or a stated reason.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit the snapshots; they would let others run the tests of Topics 1 and 2.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties and origin | departs | Topic 2 |
| P-3 | calibrations carried through | departs | A-05; Topic 3 |
| P-4 | null comparisons | complies | Topic 5 |
| P-5 | alternatives tested | departs | B-06, C-10, D-03 |
| P-6 | processing and selection described | departs | Topic 1 |
| P-7 | raw beside processed | complies | Figs. 2a, 4a snapshots |
| P-8 | conclusions match results | departs | C-10 |
| P-9 | independent lines of evidence | not enough detail to tell | experiment and TDVP share the analysis pipeline |
| P-10 | numbers consistent | departs | C-04, C-07, E-02 |
| P-11 | sample sizes after selection | departs | C-05 |
| P-12 | scatter fits shots | complies | with N ≈ 400, Fig. 3 |
| P-13 | disorder from trap parameters | departs | A-05 |
| P-14 | SPAM and dephasing quantified | complies | Methods |
| P-15 | selection null model | departs | D-02 |
| P-16 | bond-dimension convergence | complies | A-06 |

## Effect on verdicts

No verdict changed.
