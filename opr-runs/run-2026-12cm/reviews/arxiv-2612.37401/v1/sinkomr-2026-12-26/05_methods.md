# Methods deep-dive

## Topic 1: force and distance calibration

**What the paper does.** k_c by drainage on mica (p. 3); origin by far-field alignment (pp. 4, 6).

**What standard practice requires.** Calibration with radius and viscosity as inputs [C-012]; an origin with a stated uncertainty.

**Assessment.** Sound in design: the same-setup drainage calibration makes F/F0 largely insensitive to errors in R and η. Gap: k_c = 0.11 ± 0.05 N/m has no shown data; origin window and uncertainty are absent; nothing is propagated into Figs. 4 and 5.

**Claims affected.** A-02, A-03, E-02, E-04.

**What would close it.** Calibration curves, the fitted shifts, and an error budget: a relative force error e moves F_EHA/|F0| by (1 − F_EHA/|F0|)·e; an origin error δ by (1 − F_EHA/|F0|)·δ/d.

## Topic 2: comparison with theory

**What the paper does.** Compares with the weak-deformation formula only.

**What standard practice requires.** Beyond that limit, the coupled lubrication-elasticity problem is solved numerically [C-004].

**Assessment.** Gap, and the data are better than the paper shows. Reviewer calculation: thick incompressible half-space, axisymmetric Reynolds equation, implicit time stepping, no fitted parameter. Constant-speed approach gives:

| kappa_n | 0.01 | 0.03 | 0.1 | 0.3 | 1 | 3 | 10 | 30 | 100 |
|---|---|---|---|---|---|---|---|---|---|
| F_EHA/abs(F0), full | 0.021 | 0.056 | 0.141 | 0.268 | 0.438 | 0.586 | 0.719 | 0.809 | 0.877 |
| 2.2235 kappa_n | 0.022 | 0.067 | 0.222 | 0.667 | 2.22 | 6.67 | 22.2 | 66.7 | 222 |

The function is universal for this model. Grid refinement changes values at kappa_n of 0.1 or more by less than 0.1 %. Cantilever compliance of the size of the PDMS70 probe changes it by under 1.5 %. A full approach-retraction cycle with the cantilever reproduces the retraction maxima to within 6-26 % in height (9-27 % in a second solver written in Phase 7) and 0.04-0.10 µm in position (inputs: stated R, k_c, G, η, stage speeds; turnaround depth read from Fig. 2). It does not reproduce the fall that follows: from about 0.4-0.65 µm, depending on the set, the data lie more than a factor of 2 below the model.

![Data and theory](figures/theory_comparison.png)

The maximum changes little with turnaround depth (1.30 and 1.21 µN at −2 and −1 µm for PDMS20 at 1 Hz).

**Claims affected.** B-07, D-02, E-03, E-05.

**What would close it.** Plot the full solution on Fig. 5 and a cycle solution on Fig. 4b.

## Topic 3: processing and data selection

**What the paper does.** Subtracts far-field Stokes and cantilever drag; bins; plots medians (Fig. 4) or means (Fig. 5); shows only positive values.

**What standard practice requires.** Each step with parameters, and the selection rules.

**Assessment.** Positive-only plotting and truncated bars are disclosed. Gap: bin widths, background fit, velocity differentiation and the cut of Fig. 5 at kappa_n = 10 are not stated. Far-field retraction values of 5-15 nN are flat with d and up to tens of times the theory: about 0.05-0.15 nm of deflection on the stiff probe, probably a baseline residue (hypothesis; a no-substrate or mica difference trace would test it).

**Claims affected.** D-01, D-02, E-05.

**What would close it.** Methods detail and the mica residual F_EHA plotted as a null.

## Topic 4: material model

**What the paper does.** Static E from indentation, ν = 0.5, thick substrate.

**What standard practice requires.** For soft gels, check frequency dependence [C-002].

**Assessment.** Mostly sound. H = 100 µm is large against the hydrodynamic radius sqrt(2Rd) of about 10 µm at d = 1 µm. The extrapolated viscoelastic correction for 70:1 gel is a few per cent. Swelling in silicone oil is not discussed. The PDMS20 data sit 5-14 % above the full theory at kappa_n of 1-9; a modulus lower than quoted by some tens of per cent would do that (speculation).

**Claims affected.** A-01, E-02.

**What would close it.** Rheology of the gels after immersion.

## Topic 5: replication and availability

**What the paper does.** Calls Fig. 2 "typical"; data on request.

**What standard practice requires.** Number of runs, spots and samples; deposited data.

**Assessment.** Gap: no replicate counts; data not deposited.

**Claims affected.** all quantitative claims.

**What would close it.** State counts and deposit force curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 3 |
| P-3 | Uncertainties with origin | departs | A-01, A-02 |
| P-4 | Uncertainty propagation | departs | Topic 1 |
| P-5 | Calibration described | not enough detail to tell | A-01, A-02 |
| P-6 | Control comparison | complies | C-01, A-04 |
| P-7 | Alternatives tested | departs | Topics 1, 4 |
| P-8 | Processing steps described | departs | Topic 3 |
| P-9 | Robustness to processing | not enough detail to tell | Topic 3 |
| P-10 | Evidence proportionate | complies | groups C-E |
| P-11 | Conclusions match results | departs | D-02 |
| P-12 | Values within limits | complies | E-05 |
| P-13 | Consistent samples and values | complies | extraction §4 |
| P-14 | Numbers recompute | complies | B-02, B-03, E-01 |
| P-15 | Figures match text | departs | D-02 |
| P-16 | Replicates stated | departs | Topic 5 |
| P-17 | Selection disclosed | departs | Topic 3 |
| P-18 | Scatter fits uncertainty | not enough detail to tell | A-02, E-04 |
| P-19 | Independent k_c with uncertainty | departs | A-02 |
| P-20 | Origin uncertainty | departs | A-03 |
| P-21 | Cantilever acceleration | complies | D-06 |
| P-22 | Nonlinear comparison | departs | Topic 2 |
| P-23 | Frequency-dependent modulus | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
