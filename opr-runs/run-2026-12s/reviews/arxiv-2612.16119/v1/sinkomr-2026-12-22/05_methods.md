# Methods deep-dive

## Topic 1: Static field imaging
**What the paper does.** Lorentzian ODMR fit per pixel, Δf = 2γB, high-pass filtering, vortex localisation, correlation functions (Methods II, VI).
**What standard practice requires.** Stated field projection for the NV orientation and a length calibration (unverified judgement).
**Assessment.** Sound for locating vortices and counting flux quanta; gap in the calibration budget and between ED Figs. 5 and 7.
**Claims affected.** A-03, D-02.
**What would close it.** State orientation, projection, pixel scale and their uncertainties.

## Topic 2: Relaxometry and decoherence
**What the paper does.** T1 and echo T2 with off-flake rate subtracted.
**What standard practice requires.** Decay functions, delay times, repetitions, contrast normalisation and the background data (unverified judgement).
**Assessment.** Gap: none of these is given, and no raw decay curve is shown; Γ1 goes negative after subtraction (ED Fig. 15).
**Claims affected.** C-02, D-01, E-01.
**What would close it.** Representative decays, fit form and on/off-flake rates.

## Topic 3: Temperature, field and sample identity
**What the paper does.** Tc from the ODMR linewidth midpoint in the same setup; two flakes.
**What standard practice requires.** Thermometry under optical and microwave load (unverified judgement).
**Assessment.** Partly sound: Tc is measured in situ. Gap: about 30 mW over 20 µm × 20 µm with no heating estimate; the sample of ED Fig. 14 is not named; Fig. 4a density implies about 1.5 G.
**Claims affected.** C-06, D-02, D-06, E-06.
**What would close it.** Power dependence of Tc and T*, sample labels, measured residual field.

## Topic 4: Spatial controls
**What the paper does.** Vortex/far masks (Fig. 4a), difference maps with a 15 K reference.
**What standard practice requires.** The control shown over the range where the effect occurs [logic].
**Assessment.** The 15 K reference is a sound control for creep. The far-region control stops below the noise peak.
**Claims affected.** B-04, C-01, D-01.
**What would close it.** Far-region Γ1 through 100 K.

## Topic 5: Joint fit and statistics
**What the paper does.** 353 points, 22 parameters, Γ1 error-weighted, Γ2 unweighted, covariance errors, multiple starts.
**What standard practice requires.** Weighting by the measurement uncertainties for a χ² and covariance errors [C-026, unverified]; propagation of fixed inputs.
**Assessment.** Multiple starting points and a test without the free-vortex term (Table IV) are sound practice. Gap: χ² not reproducible, fixed inputs not propagated, alternatives for the jitter term not fitted.
**Claims affected.** C-03, C-04, E-01, E-02, E-03, D-08.
**What would close it.** Weighted refit, per-data-set residuals, correlation matrix, sensitivity to λ0, df, z0.

## Topic 6: Data and code availability
**What the paper does.** Both on reasonable request.
**What standard practice requires.** A repository with identifier (unverified judgement).
**Assessment.** Gap.
**Claims affected.** E-02.
**What would close it.** Deposit rates, maps and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code availability | departs | Topic 6 |
| P-3 | Uncertainties stated | departs | A-03, D-03 |
| P-4 | Fixed inputs propagated | departs | E-02, E-03 |
| P-5 | Scale calibrations | not enough detail to tell | Topic 1 |
| P-6 | Null controls | departs | D-01, C-01 |
| P-7 | Protection against expectation | not enough detail to tell | C-01 |
| P-8 | Alternatives measured | departs | D-04, D-05 |
| P-9 | Processing described | not enough detail to tell | Topic 2, D-08 |
| P-10 | Unprocessed data shown | departs | Topic 2 |
| P-11 | Processing robustness | not enough detail to tell | B-03, D-08 |
| P-12 | Conclusions matched | departs | D-04, E-05 |
| P-13 | Independent evidence | departs | C-03, D-04 |
| P-14 | Values against others | departs | E-05, D-02 |
| P-15 | Consistent samples and values | departs | C-03, C-06, E-04 |
| P-16 | Statistics recompute | departs | E-01 |
| P-17 | Figures match text | departs | D-02, D-03 |
| P-18 | Separate data | complies | B-01 (frames differ; ED Fig. 6 repeats Fig. 2a frames at shared temperatures, as expected) |
| P-19 | Replication stated | departs | B-04 |
| P-20 | Effects with uncertainties | departs | D-09 |
| P-21 | Analysis choices | not enough detail to tell | Topic 5 |
| P-22 | Scatter fits noise | not enough detail to tell | D-08 |
| P-23 | NV projection | not enough detail to tell | A-03 |
| P-24 | Heating | not enough detail to tell | Topic 3 |
| P-25 | Weighting and chi-squared | departs | E-01 |
| P-26 | BKT and thickness | departs | D-07 |
| P-27 | Density against field | departs | D-02 |

## Effect on verdicts
No verdict changed.
