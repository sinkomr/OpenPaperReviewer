# Phase 5: Methods

## Topic 1: model fitting and identifiability

**What the paper does.** For each line it fits five drive capacitances and a factor k to self- and cross-Rabi data (Sec. III, Table I).

**What standard practice requires.** A check that the fitted parameters are determined by the data, for instance by profile likelihood [C-005].

**Assessment.** Gap. The capacitances act through three effective amplitudes per line; after calibration only two ratios and k are fixed. For both lines a continuous family gives identical curves (checks/ sections 3, 8). No uncertainties or correlations are reported.

**Claims affected.** C-01, C-02, C-04, B-03, D-02.

**What would close it.** Fix capacitances from electromagnetic simulation, or report only identifiable combinations with uncertainties.

## Topic 2: drive calibration and the factor k

**What the paper does.** Calibrates each line to a 20 MHz self-Rabi rate with the coupler far detuned, keeps source settings for the cross measurement (App. A), and fits k.

**What standard practice requires.** Absolute or relative line transmission measured and applied, including its frequency dependence [C-002].

**Assessment.** The fixed-source protocol is sound. Gap: the source amplitudes, which would determine k, are not given; kXY1 times kXY2 is 0.80.

**Claims affected.** B-05, C-05.

**What would close it.** Report the source amplitudes and line transmission.

## Topic 3: data processing

**What the paper does.** Fits traces and then the circuit model (Sec. III).

**What standard practice requires.** Disclosure of weights, data selection and every scale factor.

**Assessment.** Gap. The deposit shows fit weights (datasets balanced in the full XY1 fit, cross weight 4 in the XY1 reduced-model fits and in the XY2 fits), hand-chosen slices and a 0.96 factor on the plotted Q2 curves [C-007]; none is in the paper.

**Claims affected.** B-04, E-03.

**What would close it.** Describe the processing and plot unscaled curves with residuals.

## Topic 4: independent characterization and numerics

**What the paper does.** Fixes couplings from qubit and coupler spectroscopy and ZZ measurements (Apps. H, I), and compares the analytic expansion with Floquet numerics (App. K).

**What standard practice requires.** Parameters fixed independently of the effect under study, and a check of the approximation.

**Assessment.** Sound. This is what makes B-02 secure. The numerics exceed the analytic XY1 curve by about 10–13 % below the dip (A-04).

**Claims affected.** A-04, A-05, B-02, B-08.

**What would close it.** State the maximum analytic-numeric deviation and uncertainty on the fitted couplings.

## Topic 5: comparison of circuit models

**What the paper does.** Compares target-only, target-plus-coupler and full models (App. F).

**What standard practice requires.** Removing each element in turn before calling it required.

**Assessment.** Gap. No model with victim capacitances and no direct coupler capacitance was tried; it reproduces the Table I curves exactly. The target-plus-coupler fit ends on all its bounds.

**Claims affected.** C-03, C-04.

**What would close it.** Add that model and report residuals for all.

## Topic 6: replication and design validation

**What the paper does.** Measures one two-qubit device; extrapolates design rules from the model (Sec. IV).

**What standard practice requires.** Prediction from parameters fixed in advance, tested on a structure built to differ.

**Assessment.** Gap. Designed capacitances place the XY1 null at 2.85 GHz and give none for XY2 (checks/ section 2). One device, no error bars.

**Claims affected.** C-05, D-01, D-02, D-03.

**What would close it.** Electromagnetic extraction, then a second device or layout with a changed drive capacitance.

## Topic 7: data and code availability

**What the paper does.** Deposits data, notebook and numerics on Zenodo [C-007].

**What standard practice requires.** Material that regenerates the reported values.

**Assessment.** The open deposit is sound practice and made this review's degeneracy and processing checks possible to cross-check. Gap: saved outputs differ from Table I.

**Claims affected.** E-03.

**What would close it.** A deposit version that reproduces Table I and the figures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | complies | E-03; Topic 7 |
| P-2 | Analysis repeatable | departs | E-03; Topic 3 |
| P-3 | Uncertainties on headline quantities | departs | B-01, C-01; Topic 1 |
| P-4 | Drive calibration described | departs | B-05; Topic 2 |
| P-5 | Control where effect absent | complies | B-01 |
| P-6 | Alternatives tested by measurement | departs | B-03, C-04, B-07 |
| P-7 | Analysis choices disclosed | departs | B-04; Topic 3 |
| P-8 | Independent devices or cooldowns | departs | Topic 6 |
| P-9 | Conclusions match results | departs | B-06, C-05, D-05 |
| P-10 | Independent lines of evidence | departs | D-01; B-01 has raw traces and fits |
| P-11 | Figures, text, captions agree | departs | A-04, A-06, B-09 |
| P-12 | Parameters identifiable | departs | C-01; Topic 1 |
| P-13 | Absolute line amplitudes calibrated | departs | B-05; Topic 2 |
| P-14 | Induced drive channels treated and credited | departs | A-03 (treated, earlier work uncited) |
| P-15 | Design prediction tested in advance | departs | C-05, D-01; Topic 6 |

## Effect on verdicts

No verdict changed in this phase.
