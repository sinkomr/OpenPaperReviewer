# Phase 5: Methods deep-dive

## Topic 1: joint phase extraction

**What the paper does.** Marginal likelihood over a uniform common phase with per-site Gaussian noise and a floor (p. 10).

**What standard practice requires.** A joint estimator whose bias and dependence on noise model and phase coverage are examined; three-cloud common-phase fitting is established [C-001], as is Bayesian differential estimation [C-006].

**Assessment.** Sound. Refits for this review from the plotted points reproduce Fig. 4c (23, 92, 66 mrad; 77 mrad fitted) and Fig. 5c (0.606 rad). Gap: estimator comparison and withheld-population check are only in unsupplied material, and the sites-1,3,5 subset of the five-site record has two nearly equal optima (Topic 2), which the paper does not report.

**Claims affected.** A-05, A-06, D-02, D-03, E-02.

**What would close it.** The supplementary comparisons, or code.

## Topic 2: statistics of the short records

**What the paper does.** 28-shot (five-site) and 30-shot (guided) records, whole-shot resampling.

**What standard practice requires.** Stated record selection, and an idea of how variable a standard error from about 30 shots is.

**Assessment.** Gap. Procedure used for this review: marker centres were read from the vector paths of Figs. 4b and 5b, sites paired by their common abscissa, and axis scales taken from tick marks; the likelihood was fitted by expectation-maximisation on a 360-point phase grid with several random starts and a 2 % floor. Results: five-site bootstrap (1000 resamples, several starting phases each) half 16–84 % widths 90 mrad (sites 1, 3, 5) and 42 mrad (all five), standard deviations 115 and 47; paper 90 and 43. The sites-1,3,5 likelihood has two optima (D about +50 and −1 mrad at a 2 % floor). Guided 16–84 % range 0.51–0.72 rad (paper 0.48–0.72). Guided shot-shuffle test (sites 2 and 3 permuted, 500 trials): observed log-likelihood 169.5, null median 149.5, maximum 159.9. A separate Monte Carlo of the three- against five-site comparison with the same likelihood (parameters fitted to Fig. 4b; 1500 records for true spreads, 60 records of 150 resamples for bootstrap ratios) gave ratios of true spreads of 2.3 (uniform common phase; 2.0 with equal noise at all sites) and 1.3 (the record's common phases), and a median bootstrap standard-deviation ratio of about 2.4 (16–84 % 1.5–3.6) for uniform phases.

**Claims affected.** D-01, D-02, E-01, E-02.

**What would close it.** Paired comparisons over repeated records and all settings.

## Topic 3: magnetic calibration

**What the paper does.** Computes the Zeeman action along trajectories for a finite coil pair; fits one offset x_c to the slopes; predicts curvature.

**What standard practice requires.** Coil geometry, currents, background field, and calibration uncertainty carried into the prediction.

**Assessment.** The β² slope law and its size (0.90 of a uniform-gradient estimate) are sound. Gaps: x_c has no uncertainty; coil parameters are unsupplied; the plotted curvature change is linear in β (C-09); the curvature errors are too large to discriminate the model from zero (C-07).

**Claims affected.** C-04, C-06, C-07, C-09.

**What would close it.** Coil parameters and longer records.

## Topic 4: site-resolved detection

**What the paper does.** Site-specific regions of interest after time of flight.

**What standard practice requires.** Demonstrated separation of all outputs, or a cross-talk estimate.

**Assessment.** Sound for three sites (Fig. 2a). Gap for five (A-04).

**Claims affected.** A-04, D-01, D-03.

**What would close it.** Flight time, averaged image with regions, cross-talk bound.

## Topic 5: guided interrogation and systematics

**What the paper does.** 64 µm waist guide with delta-kick collimation; one 150 ms record.

**What standard practice requires.** Characterisation of guide forces and light shifts, visibility and its decay, a reference measurement [C-007].

**Assessment.** Readout is shown (Topic 2). Gap for any use as a force measurement: no reference, source scan or visibility value. The paper states that matched references could subtract guide forces.

**Claims affected.** E-02, E-05, F-01.

**What would close it.** Source-on/source-off records at 150 ms.

## Topic 6: data and supplementary material

**What the paper does.** "Source data are provided with this paper."

**Assessment.** Gap: neither data nor Supplementary Information accompany the arXiv version.

**Claims affected.** C-09, D-05, F-05.

**What would close it.** Posting both.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | F-05; Topic 6 |
| P-2 | Uncertainties on headline values | complies | B-01, D-03, E-02 |
| P-3 | Calibration carried through | departs | C-04, C-09; Topic 3 |
| P-4 | Null comparison | departs | C-07; Topic 5 |
| P-5 | Alternatives tested by measurement | not enough detail to tell | C-08; Topic 5 |
| P-6 | Processing described and robust | not enough detail to tell | A-04, B-01 |
| P-7 | Evidence proportionate | departs | C-07, D-01, F-01 |
| P-8 | Values recompute and agree | complies | B-02, C-05, D-03, E-03, E-04 |
| P-9 | Record selection and shot numbers | departs | D-01; Topic 2 |
| P-10 | Scatter against noise | complies | A-02, B-03; Topic 2 |
| P-11 | Joint fit against prior three-cloud work | departs | A-06 |
| P-12 | Estimator dependence examined | not enough detail to tell | Topic 1 |
| P-13 | Outputs separated | departs (five sites) | A-04 |
| P-14 | Slope order of magnitude | complies | C-01, D-06 |
| P-15 | Guide forces characterised | departs | E-02; Topic 5 |

## Effect on verdicts

No verdict changed.
