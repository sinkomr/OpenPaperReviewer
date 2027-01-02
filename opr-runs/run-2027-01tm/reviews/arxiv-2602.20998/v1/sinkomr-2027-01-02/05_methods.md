# Phase 5: methods deep-dive

## Topic 1: Extraction of the fine structure

**What the paper does.** Exponential background, smoothing, then an 8th-order polynomial over 2.5-9 T (Supp. Note 1, Supp. Fig. 3); smoothed data for Figs. 1c, 1h, 3b.

**What standard practice requires.** Stated parameters and a check that features survive other choices [C-002 uses the exponential step alone].

**Assessment.** Gap: no smoothing window, no polynomial range for high-field data, no variation of either. Sound: the three-step example is shown, and at 70 deg the bumps are visible before the polynomial step and fade with temperature.

**Claims affected.** B-01, C-01, F-03

**What would close it.** Same features with other backgrounds, unsmoothed, with repeat sweeps.

## Topic 2: Extremum marking, indices and frequencies

**What the paper does.** Markers placed on selected curves; arbitrary indices; lines in Fig. 3d.

**What standard practice requires.** Stated selection rule, extrema with uncertainties, free intercept, enough periods per frequency.

**Assessment.** Gap: no rule; lines drawn through the origin; F4 points do not correspond to marked features on the labelled sample; spacing not periodic in 1/B for the S74 high-field sets. Sound: F2 in W049 is reproducible from the plotted points.

**Claims affected.** C-01, C-02, C-03, C-04, C-06, F-02

**What would close it.** A table of extrema per dataset and an algorithmic search.

## Topic 3: Lifshitz-Kosevich mass analysis

**What the paper does.** Amplitude against T at fixed fields; one-parameter damping fits.

**What standard practice requires.** Temperatures spanning substantial damping, a noise floor, all measured temperatures consistent with the fit, reference mass at the same orientation [C-001].

**Assessment.** Gap at high field: 0.5-1.5 K only, 8 K trace inconsistent. Sound at low field: 2-12 K with amplitudes falling several-fold, and the arithmetic reproduces.

**Claims affected.** D-01 to D-05

**What would close it.** Extend to 8 K and above at 23-30 T with repeats.

## Topic 4: Angle-dependent magnetoresistance and fraction assignment

**What the paper does.** Rotation in the bc plane, 1-9 T; second derivative; baselines by eye (Supp. Note 2); Loess residuals.

**What standard practice requires.** Full rotation, symmetry check about the crystal axes, angle calibration and uncertainty, a test of assignments against chance [C-004].

**Assessment.** Gap: dips differ between +theta and -theta, sub-unity dips have no mirror partners, no angle uncertainty. Sound: the main dips at 0, 44 and 64 deg are clear, field-independent and seen in several flux samples.

**Claims affected.** E-02 to E-09

**What would close it.** Aligned rotation of a second crystal over 360 deg.

## Topic 5: Samples, batches and replication

**What the paper does.** W049 (9 and 18 T), S74 (35 T), both XD#040; S167, W054 and four more flux samples in the supplement.

**What standard practice requires.** The number of samples searched and showing each effect, across batches.

**Assessment.** Gap: the fine structure is shown in one batch, under non-overlapping conditions in its two crystals. Sound: comparison samples are shown for AMR.

**Claims affected.** B-04, B-05, E-01, E-05

**What would close it.** A second batch.

## Topic 6: Second-harmonic probe

**What the paper does.** R_2w of S74 at 0.3-0.5 K.

**What standard practice requires.** Current, frequency and phase, current dependence, field symmetrization [C-002].

**Assessment.** Gap: none given.

**Claims affected.** B-02, B-03

**What would close it.** Those parameters and a current series.

## Topic 7: Labels, units and availability

**What the paper does.** Figure labels and captions; data statement.

**What standard practice requires.** Consistent units and captions; data where the statement says.

**Assessment.** Gap: Fig. 1d axis reads Ohm cm where Supp. Fig. 2c shows mOhm cm for S74; the Fig. 1d caption says theta=70 deg for a panel labelled theta=0; Supp. Note 3 title says ba plane for bc data; "Source data are provided" with no file on arXiv; no excitation current or code.

**Claims affected.** C-04, D-01

**What would close it.** Corrected labels and posted data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties on values | departs | C-02, C-03, E-02; Topic 2 |
| P-3 | control without the effect | departs | E-01; Topic 5 |
| P-4 | ordinary alternatives tested | departs | B-01, C-01, E-03 |
| P-5 | processing fully stated | departs | Topic 1 |
| P-6 | features survive processing | not enough detail to tell | B-01, B-02 |
| P-7 | evidence for tier-3 claims | departs | D-01, E-07, F-03 |
| P-8 | samples and values consistent | departs | B-05, C-04; Topic 7 |
| P-9 | numbers recomputable | departs | C-03, C-04, E-04 |
| P-10 | samples and batches per result | departs | Topic 5 |
| P-11 | rule for marking extrema | departs | Topic 2 |
| P-12 | fan intercept and periods | departs | C-03, C-04 |
| P-13 | LK range and consistency | departs | D-01 |
| P-14 | reference mass orientation | departs | D-05 |
| P-15 | symmetry of magic angles | departs | E-03 |
| P-16 | 2-omega origin shown | departs | B-03 |

## Effect on verdicts

No verdict changed.
