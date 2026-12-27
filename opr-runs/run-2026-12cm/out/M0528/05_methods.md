# Methods deep-dive

## Topic 1: Length and temperature calibration

**What the paper does.** Uses a "nominal" 49 nm per pixel (p. 8) and labels data by the chamber set point (Fig. 1, p. 7).

**What standard practice requires.** A measured pixel scale and temperature at the sample; the pair-diffusion study [C-011] measured the sample temperature with a thermometer.

**Assessment.** Gap. Neither is measured. D is flat where water predicts a factor 2.87. One rescaling of 1.92 would bring both retracked isolated-sphere values near the water value (C-05).

**Claims affected.** B-01, C-03, C-05.

**What would close it.** Stage micrometer image; fluorescence or thermocouple thermometry in the cell.

## Topic 2: Geometry of the sample

**What the paper does.** No cell, medium, salt or height above a wall is reported (Methods).

**What standard practice requires.** Height control or a wall model, and screening of charge [C-011].

**Assessment.** Gap. Wall drag and electrostatic forces are open.

**Claims affected.** C-03, E-05.

**What would close it.** Report them; repeat at two heights and with added salt.

## Topic 3: Tracking

**What the paper does.** Two centroid records, compared at 23 °C (p. 8, S6); S3 shows overlapping images at small gaps.

**What standard practice requires.** Localisation noise and bias measured with fixed beads or synthetic images; noise handled in inference [C-010, C-012].

**Assessment.** Gap. Raw gaps from the two records are uncorrelated; isolated Dy differs by 1.75; noise amplitude is not given. Showing the image overlap and the two-record comparison openly is a sound feature.

**Claims affected.** C-01, D-02, E-07, E-08.

**What would close it.** Synthetic-image tests with known trajectories through both trackers.

## Topic 4: Projection

**What the paper does.** Treats the motion as planar and shows the ring radius is no height coordinate (S7).

**What standard practice requires.** An axial measurement or a bound on its effect; blinking with short free times limits it [C-011].

**Assessment.** Gap. Negative projected gaps are frequent; free windows are about 1 s.

**Claims affected.** F-01, E-05.

**What would close it.** 3D tracking, or 3D simulation projected through the pipeline.

## Topic 5: Drift and α estimation

**What the paper does.** Occupancy-weighted regression of C − D⊥/ρ on the scaled hydrodynamic divergence, bootstrap over releases.

**What standard practice requires.** Noise-robust estimators and recovery tests with realistic imperfections [C-012]; lags chosen for each moment [C-005].

**Assessment.** Gap in systematics; resampling over whole releases is sound.

**Claims affected.** A-03, A-04, E-05, E-06.

**What would close it.** Full-pipeline synthetic recovery at α=1 with noise, projection and exclusions.

## Topic 6: Field fit and predictor

**What the paper does.** Scaled Brenner-Faxén or Rotne-Prager form on training releases, Fokker-Planck forward solution, held-out scoring (S5, S8).

**What standard practice requires.** A pair form valid near contact and goodness of fit reported.

**Assessment.** Sound split and scoring. The form is chosen differently at the two temperatures, fit R² is 0.18-0.42, a sphere-wall form is one of the options for a sphere pair, no equations for either form are given, and the field is extended to negative gaps.

**Claims affected.** D-02, D-05, D-10.

**What would close it.** State the formulas; compare with exact two-sphere mobilities; score a constant-D baseline.

## Topic 7: Availability

**What the paper does.** Data and code on reasonable request (p. 10).

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap. Centroid choices cannot be checked by a reader.

**Claims affected.** E-07.

**What would close it.** A public repository with both centroid records.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code obtainable | departs | Topic 7 |
| P-2 | Systematic uncertainties | departs | E-06 |
| P-3 | Scale, temperature, tracker calibration | departs | Topics 1, 3 |
| P-4 | Controls and synthetic nulls | not enough detail to tell | C-01, D-09 |
| P-5 | Alternatives tested | departs | C-03, E-05 |
| P-6 | Processing steps stated | departs | A-02, Topic 6 |
| P-7 | Robust to processing choices | departs | A-03, E-07, D-10 |
| P-8 | Conclusions match results | departs | C-03, D-02 |
| P-9 | Internal consistency | departs | B-03, E-02; 607 against 608 releases |
| P-10 | Numbers recompute | departs | D-03, F-03 |
| P-11 | Resampling unit | complies | Methods, Tables 1, 2 |
| P-12 | Localisation noise and drift bias | departs | E-05, Topic 5 |
| P-13 | D estimator bias | complies | A-05 |
| P-14 | Wall and charge | departs | Topic 2 |
| P-15 | Unscaled two-sphere theory | departs | B-04 |
| P-16 | Lag choice per moment | departs | A-03, A-04 |

## Effect on verdicts

No verdict changed.
