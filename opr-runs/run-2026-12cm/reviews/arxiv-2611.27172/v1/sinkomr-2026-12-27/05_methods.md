# Methods deep-dive

## Topic 1: Imaging, tracking and localization error
**What the paper does.** Confocal 3D stacks at 0.58 fps and a 2D mid-plane at 21.54 fps; Crocker-Grier tracking (p. 7).
**What standard practice requires.** Static and dynamic position errors measured and corrected before reading an exponent from a short-time MSD [C-001].
**Assessment.** Gap. No error figure, exposure time or correction is given. A static error would raise apparent subdiffusion and bend the conditional velocity away from t^-1 at short lags.
**Claims affected.** B-02, C-04, E-02.
**What would close it.** MSD of immobilized particles under identical settings; corrected MSD.

## Topic 2: Conditional velocity field and vorticity
**What the paper does.** Rotates each source velocity onto a fixed axis, averages tracer velocities of the same window into bins, takes a central difference, symmetrizes (pp. 7-8).
**What standard practice requires.** Pair correlations of this kind are the basis of two-point microrheology [C-002].
**Assessment.** Sound as a construction, and well described: rotation, bin sizes and weighting are stated, and the field has the lobed symmetry of a point force (Fig. 2b). The gap is interpretive: an equal-window conditional velocity carries 1/t by definition.
**Claims affected.** B-08, B-04, E-01, E-03.
**What would close it.** Lagged (non-overlapping window) correlations.

## Topic 3: Correlation magnitudes and units
**What the paper does.** Plots C(r,t) in sigma^2 s^-2 (Fig. 1b).
**What standard practice requires.** Consistency with the single-particle bound and pair mobility.
**Assessment.** Gap: values exceed the bound by about 7 to 280 times.
**Claims affected.** A-04.
**What would close it.** Stated definition, lag and normalization; raw values.

## Topic 4: Model and fitting
**What the paper does.** Point force in the unsteady Stokes equation with an fBM conditional velocity (Eqs. 1-7); nu fitted, r-dependent.
**What standard practice requires.** Parameters fixed independently, absolute comparison, fit uncertainties.
**Assessment.** The asymptote (Eq. 6) follows from Eq. 5. Gaps: the leading term depends on fBM extrapolated to microseconds; Eq. 7 with stated constants is 13 to 33 times the data; the spatial exponent does not match the two plotted radii.
**Claims affected.** C-01, C-03, C-05.
**What would close it.** An overlay of Eq. 7 with fixed constants; fit code.

## Topic 5: Controls
**What the paper does.** A second density (0.08) and Langevin dynamics without hydrodynamics (p. 5, p. 8).
**What standard practice requires.** A control that removes only the claimed ingredient.
**Assessment.** Partly sound: removing coupling is a useful null and four replicas are stated. Gap: it cannot separate fluid memory from instantaneous coupling, and the stated N and box give Phi = 0.011.
**Claims affected.** D-02, D-03, D-04, E-05.
**What would close it.** Stokesian or Rotne-Prager dynamics at the correct density.

## Topic 6: Statistics, uncertainty and availability
**What the paper does.** Standard errors from time and ensemble averaging on the plots; H = 0.43 +/- 0.02.
**What standard practice requires.** Numbers of movies, particles and independent pairs; exponent and fit uncertainties; data or code.
**Assessment.** Gap: none of the counts, no exponent uncertainty, no availability statement. How overlapping windows were treated in the standard error is not stated.
**Claims affected.** B-02, C-04, B-07.
**What would close it.** Those disclosures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties given and propagated | departs | B-02, C-05; Topic 6 |
| P-3 | control where effect vanishes | not enough detail to tell | D-02; Topic 5 |
| P-4 | alternatives tested by measurement | departs | B-08, B-04, E-05 |
| P-5 | processing described and robust | not enough detail to tell | A-01, A-06; Topic 2 |
| P-6 | evidence proportionate to claims | departs | E-01, B-03 |
| P-7 | numbers consistent and recomputable | departs | A-04, C-01, C-03, D-03 |
| P-8 | sample size and replication stated | departs | Topic 6 |
| P-9 | localization errors quantified | departs | C-04; Topic 1 |
| P-10 | correlations against physical bound | departs | A-04; Topic 3 |
| P-11 | lagged test of memory | departs | B-08 |
| P-12 | absolute model prediction | departs | C-01, C-05 |
| P-13 | control density and coupled control | departs | D-03, E-05 |

## Effect on verdicts
No verdict changed.
