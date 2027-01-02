# Methods deep-dive

## Topic 1: Half-cell and pouch-cell electrochemistry

**What the paper does.** 80:10:10 electrodes, about 2 mg/cm2, against Na metal, NaClO4 in EC:PC with 5 % FEC, 30 °C (pp. 20–21); one pouch cell against hard carbon (Fig. 4G, H). The electrode recipe, electrolyte, separator, temperature and calendering are reported.

**What standard practice requires.** Windows, loading, cell balance and replicate statistics, because metrics depend on them [C-001].

**Assessment.** Gap: no window for the 12-sample screen or the 1 C and 20 C tests, no number of cells, no scatter, no pouch-cell construction. The first charge of R3-4 exceeds its sodium content.

**Claims affected.** C-01, C-04, C-05, C-06, C-12.

**What would close it.** A table of window, loading and number of cells for every value; mean and spread of at least three cells; pouch-cell mass budget.

## Topic 2: Surrogate model and its validation

**What the paper does.** 10-fold cross-validation, a representative split, later literature records, and 12 syntheses. Holding back later-collected records is a sound design.

**What standard practice requires.** Leakage checks and trivial baselines [C-002].

**Assessment.** Gap: fold grouping not stated; no baseline; R2 on the 12 cathodes is negative; code, data and hyperparameters not given.

**Claims affected.** A-03, A-04, A-07, A-08, C-03, F-01.

**What would close it.** Release of the dataset and code; grouped folds; rank metrics.

## Topic 3: Selection rule and campaign design

**What the paper does.** LaSAN and DANTE propose, Ψ filters, four are made per round.

**What standard practice requires.** A control arm and a fixed, stated selection rule.

**Assessment.** Gap: Ψ constants, search grid and the choice of four are unstated; no control arm.

**Claims affected.** B-01, B-02, B-05, F-01.

**What would close it.** Publish constants and code; run a baseline arm.

## Topic 4: Diffraction

**What the paper does.** Ex situ Cu-Kα XRD; in situ XRD at 0.2 C. Rietveld results are in the supplement.

**What standard practice requires.** Difference curves and fit indices judged together with the plot [C-003].

**Assessment.** Gap in the main text: unindexed reflections; lattice-parameter signs inconsistent between text and Fig. 7.

**Claims affected.** B-06, D-02, E-03, E-04.

**What would close it.** Refinement tables and refined parameters against time.

## Topic 5: STEM, EDS and GPA

**What the paper does.** Atomic-resolution HAADF/ABF, EDS maps and one GPA map of one region; post-cycling images. The atomic-resolution layer images are of good visual quality.

**What standard practice requires.** A stated strain component and reference for GPA [C-005, record only]; several particles.

**Assessment.** Gap: single region; GPA component, reference and settings unstated; no instrument settings.

**Claims affected.** D-03, D-04, D-05, D-06, E-07.

**What would close it.** Line profiles, statistics over particles, GPA settings, uncycled reference images.

## Topic 6: Spectroscopy

**What the paper does.** O K-edge mRIXS and transition-metal XAS; Mn XANES/EXAFS after cycling.

**What standard practice requires.** Quantified oxygen-redox intensity [C-004].

**Assessment.** XAS comparisons are clear; mRIXS is qualitative and the instrument is not named; no valence standards shown.

**Claims affected.** E-01, E-02, E-08.

**What would close it.** Integrated intensities, standards, instrument description.

## Topic 7: Availability

**What the paper does.** Data on request; says source data and a supplement are provided, neither is in the submission; no code.

**What standard practice requires.** Data and code deposited.

**Assessment.** Gap.

**Claims affected.** B-06, C-06, C-09, C-11, C-12.

**What would close it.** Upload of the supplement, dataset and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | code and analysis detail | departs | Topics 2, 3 |
| P-3 | uncertainties stated | departs | Topics 1, 4; A-09 |
| P-4 | uncertainty propagation | departs | E-04, C-02 |
| P-5 | instrument calibration | not enough detail to tell | Topics 4, 6 |
| P-6 | controls | departs | Topic 3 (Cu-free control present for electrochemistry) |
| P-7 | blinding or fixed analysis | not enough detail to tell | Topic 3 |
| P-8 | alternatives measured | departs | D-06, E-05 |
| P-9 | processing described | departs | Topics 5, 6 |
| P-10 | unprocessed data | departs | Topic 7 |
| P-11 | robustness to processing | not enough detail to tell | D-05 |
| P-12 | evidence for tier-3 claims | departs | C-04, C-05, C-06 |
| P-13 | independent evidence | departs | D-04 |
| P-14 | conclusions match results | departs | E-08, C-14 |
| P-15 | values beyond limits | departs | C-04, D-05 |
| P-16 | consistent values | departs | B-01, A-05, E-04 |
| P-17 | recomputable numbers | departs | C-02, E-04 (A-06 complies) |
| P-18 | figures show what text says | departs | E-07, E-04, D-03 |
| P-19 | separate data for separate measurements | complies | Figs. 6, 7 panels viewed differ |
| P-20 | sample numbers | departs | Topic 1 |
| P-21 | effect sizes with uncertainty | departs | Topic 2 |
| P-22 | analysis choices disclosed | departs | A-05, B-03 |
| P-23 | scatter plausible | not enough detail to tell | Fig. 4; A-09 |
| P-24 | cell reporting | departs | Topic 1 |
| P-25 | leakage and baseline | departs | Topic 2 |
| P-26 | Rietveld reporting | not enough detail to tell | Topic 4 |
| P-27 | oxygen redox quantified | departs | Topic 6 |
| P-28 | GPA reporting | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
