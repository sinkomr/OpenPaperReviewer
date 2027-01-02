# Phase 5: Methods deep-dive

## Topic 1: Surrogate validation

**What the paper does.** Leave-one-out cross-validation of RF and GPR (Sec. III A, D; Fig. 4).

**What standard practice requires.** A trivial baseline and an uncertainty on the error; small-sample cross-validation errors are very uncertain [C-012].

**Assessment.** Gap. No baseline; the leave-one-out mean gives 9.92 against RF 10.19 (from Fig. 4(a)); R² = −0.16. Single-sample errors are also presented as if they measured improvement over iterations.

**Claims affected.** C-01, C-02, C-05, C-06, C-07, E-01.

**What would close it.** Baselines, bootstrap or repeated-campaign intervals, and forward-in-time errors.

## Topic 2: Target definition

**What the paper does.** Weighted score, Eqs. (1)–(3).

**What standard practice requires.** A target reproducible from tabulated sub-scores, with the normalisation of each metric (expert judgement).

**Assessment.** Gap. Normalisation of the RHEED metrics is not given; Fig. 2(a) inputs give 84.2 against a plotted 71.5; the XRD and EDS terms vary little in the usual range, so half the weight carries limited information.

**Claims affected.** B-04, and every model claim.

**What would close it.** Table of metrics, sub-scores and totals for all growths.

## Topic 3: Sequential optimisation

**What the paper does.** EI on the RF mean and tree spread; four growths (Fig. 3(c), Sec. III D).

**What standard practice requires.** Best-found value against iteration and a random or human baseline [C-011].

**Assessment.** Gap. No proposal table, no optimisation trace, no baseline. The best loop result (75.7) is below the earlier best (84.8).

**Claims affected.** D-04, E-01, E-02, E-03, F-01, F-05.

**What would close it.** Proposal-and-result table and a controlled comparison.

## Topic 4: Feature importance

**What the paper does.** Impurity importances, three inputs (Fig. 3(d)).

**What standard practice requires.** Permutation or conditional importance with spread; impurity measures can be biased [C-009, C-013].

**Assessment.** Gap.

**Claims affected.** D-05, D-07, D-08.

**What would close it.** Held-out permutation importance with intervals from a model that beats the mean.

## Topic 5: Growth and characterisation

**What the paper does.** Co-evaporation on Pt-buffered sapphire; RHEED, θ–2θ XRD, EDS (Sec. II A).

**What standard practice requires.** Calibrated flux and temperature, wide-range and azimuthal XRD for phase purity and epitaxy (expert judgement), replicates.

**Assessment.** Sound in the recipe and in using three complementary probes; gap in calibration, replicates and phase identification. The flux ratio is not defined; a ratio near 0.8 yielding 3:1 films at ≤ 215 °C would need large Sn loss, which is not expected from Sn at these temperatures (expert recall, unverified), so the quantity may not be an atomic flux ratio.

**Claims affected.** A-01, A-03, A-05, B-02, B-05, D-06.

**What would close it.** Flux calibration by rate monitor, per-sample EDS and XRD, repeat growths.

## Topic 6: Availability

**What the paper does.** Names a code and data repository.

**What standard practice requires.** The 21-growth table and scripts.

**Assessment.** Not assessed: the repository was not opened in this run.

**Claims affected.** B-01, F-07.

**What would close it.** Reading the repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | not enough detail to tell | F-07; Topic 6 |
| P-2 | uncertainties on results | departs | Topics 1, 4 |
| P-3 | flux, temperature, EDS calibration | departs | A-05, B-05; Topic 5 |
| P-4 | baseline comparison | departs | C-05; Topic 1 |
| P-5 | processing repeatable | departs | B-01, B-04 |
| P-6 | conclusions match results | departs | Group F |
| P-7 | values consistent throughout | departs | A-03, B-04, C-02 |
| P-8 | replication | departs | D-02 |
| P-9 | CV spread and use | departs | E-01; Topic 1 |
| P-10 | properly specified GP | not enough detail to tell | C-04 |
| P-11 | importance bias checked | departs | D-05; Topic 4 |
| P-12 | optimisation trace and baseline | departs | Topic 3 |
| P-13 | phase purity and orientation | departs | A-01; Topic 5 |

## Effect on verdicts

No verdict changed.
