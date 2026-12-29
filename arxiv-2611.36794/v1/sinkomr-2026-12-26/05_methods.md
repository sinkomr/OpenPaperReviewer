# Phase 5: methods

## Topic 1: persistence time from FSAC

**What the paper does.** Φ(t̃) averaged over particles; τ̃char at Φ = 1/e; saved every 4 τ over 2000 τ (pp. 8, 14; Figs. 7, S9-S14).

**What standard practice requires.** A sampling interval shorter than the shortest quoted time, stated units, and limits reported as limits (unverified judgement).

**Assessment.** Sound for the slow state points, where curves cross 1/e well inside the window and several decades are shown. Gap: fast points are censored and plotted at 1; lag unit disagrees with the saving interval; no repeats. Φ keeps a finite plateau of 0.02-0.13, which is not discussed.

**Claims affected.** D-01, D-02, D-05, E-01, E-04.

**What would close it.** Finer saving for fast points, a stated unit, limits marked, correlations redone with censoring handled.

## Topic 2: provenance of the ãS = 0.50 series

**What the paper does.** Takes 0.50 persistence data from reference 37 (caption of Fig. 7) and shows no 0.50 FSAC curves.

**What standard practice requires.** One protocol across a comparison, or a demonstrated overlap (unverified judgement).

**Assessment.** Gap: the size-ratio maximum depends on the one series not shown to be produced the same way [C-003].

**Claims affected.** D-03, D-05, F-07, F-08.

**What would close it.** Rerun 0.50 in the present pipeline; show its FSAC curves.

## Topic 3: descriptor-dynamics statistics

**What the paper does.** Spearman ρ pooled over ratio, composition and ε̃m (pp. 14, 22-23; Fig. 8). ORC values are reported only as three numbers.

**What standard practice requires.** Scatter plots, n, and control of shared drivers (unverified judgement).

**Assessment.** Sound: a rank statistic suits the monotonic, wide-ranging times, and ε̃m and xS are shown beside the descriptors for comparison. Gap: confounding by ε̃m and composition; at ε̃m = 1 the total-ORC correlation computed from the figures is +0.27.

**Claims affected.** E-01, E-04, E-05.

**What would close it.** Within-ε̃m and within-composition correlations.

## Topic 4: simulation model and classifier

**What the paper does.** Implicit-solvent pair potentials with sedimentation offset; HOOMD-blue BD with 10^4 particles; contact-topology classifier.

**What standard practice requires.** All parameters needed to rerun (ãd, friction per species, initial condition), and a classifier tested on known structures (unverified judgement).

**Assessment.** Sound: the potentials, cutoffs and offset geometry are written out and consistent (the LS sign change at ãS ≈ 0.268 follows from Eq. 8), and the system is large. Gap: ãd is not given; whether small particles have a smaller friction coefficient is not said; with a thin depletant the time step (root-mean-square step about 0.014 aL per axis) could be comparable with the well width 2ãd, which cannot be judged without ãd. The contact tolerance 0.075 aL is not varied.

**Claims affected.** A-05, B-03, D-03.

**What would close it.** Input files, a time-step check, a tolerance scan.

## Topic 5: microscopy under field

**What the paper does.** One image per ratio and field, four ratios, 0-31 G, fluorescence plus bright field (Fig. 10).

**What standard practice requires.** Matched loading, a measured cluster statistic, replicates, stated waiting time, and dipolar strength stated per sample, since it scales with particle volume and field [C-001].

**Assessment.** Sound: in-situ imaging with a gaussmeter-measured field over four values, and large fields of view with insets; the breakup of the 0.76 domains is plain. Gap: coverage visibly unequal, large-particle size differs between samples (inferred), no quantification. Panels show distinct content; no repeated images were seen by eye.

**Claims affected.** F-02, F-05, F-06, F-07, F-08.

**What would close it.** Per-panel particle counts, cluster-size distributions, replicates, ε̃m estimate per sample.

## Topic 6: SEM motif imaging

**What the paper does.** Dried droplets on silicon, 5 nm Pt, 20 kV; one patch per motif (Fig. 9).

**What standard practice requires.** Calibrated scale, stated particle pair, frequencies, and a preparation that preserves the in-fluid arrangement (unverified judgement).

**Assessment.** Gap: outline sizes do not match the listed populations; drying can rearrange particles, as the paper says; patches are selected.

**Claims affected.** F-03, F-04.

**What would close it.** Per-panel pair and calibration, in-fluid motif counts.

## Topic 7: availability

**What the paper does.** States that all data and code are in the paper and supplement.

**What standard practice requires.** A repository with data and code (C-AVAILABILITY).

**Assessment.** Gap: neither is present.

**Claims affected.** G-01.

**What would close it.** Deposit inputs, scripts, derived tables and raw images.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | G-01; Topic 7 |
| P-2 | analysis repeatable | departs | Topic 4 |
| P-3 | uncertainties | departs | C-02, F-06 |
| P-4 | calibrations consistent | departs | F-02, F-03; Topic 6 |
| P-5 | comparison without effect | not enough detail to tell | F-07 |
| P-6 | alternatives tested | departs | E-01, E-05, C-03 |
| P-7 | censoring stated | departs | D-01 |
| P-8 | independent evidence | departs | F-07 |
| P-9 | conclusions match results | departs | E-02, F-08 |
| P-10 | consistency of samples | departs | F-02, A-04; ãS = 0.15 in C-02 |
| P-11 | numbers recomputable | departs | E-04 |
| P-12 | figures match text | departs | B-05, F-04 |
| P-13 | replicates stated | departs | D-03, F-06 |
| P-14 | n and pooling | departs | E-01, E-04; Topic 3 |
| P-15 | examples chosen by rule | departs | B-01, F-03 |
| P-16 | times resolved | departs | D-01; Topic 1 |
| P-17 | one protocol | not enough detail to tell | D-03; Topic 2 |
| P-18 | fixed-parameter test | departs | E-01, E-04, E-05 |
| P-19 | dipolar strength matched | departs | F-06; Topic 5 |
| P-20 | SEM represents monolayer | departs | F-03; Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
