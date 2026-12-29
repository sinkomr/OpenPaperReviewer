# Phase 5: Methods deep-dive

## Topic 1: Fitting of widths and extraction of D

**What the paper does.** Central mask plus single 2D Gaussian; bulk widths fitted by 2Dt + sinusoid to 103 ps, monolayer by a line to 53 ps with a per-frame mask (SI S6-S13).

**What standard practice requires.** A stated fit model and window, shown to give stable results, with defined uncertainties. Widths and D are only comparable between samples under the same analysis.

**Assessment.** Gap. The model differs between samples; bulk D_ZZ (1.8-3.5) and monolayer D_ZZ (7-27) depend on it; the ratios do too. The widths are printed frame by frame, which made this check possible. The factor 2 is consistent: the plotted curves show sigma is the rms width (measured half-maximum widths of 1.5 ps curves in Figs. S7 and S14 equal 2.355 sigma), as in Eq. S2, although the text calls it a "1/e width".

**Claims affected.** B-06, B-08, C-04, C-06, D-01, D-03.

**What would close it.** One pipeline for both, injection-recovery at the measured noise, window and mask sensitivity.

## Topic 2: Excitation density and nonlinearity

**What the paper does.** Gives one fluence, 36 mJ/cm2 (S3).

**What standard practice requires.** Absorbed density and a fluence series, because annihilation broadens profiles and forms halos [C-007] [C-006].

**Assessment.** Gap (see A-07).

**Claims affected.** A-07, C-01, C-03, C-04, D-01.

**What would close it.** Fluence series with D and lifetime against density.

## Topic 3: Separation of electronic and thermal signals

**What the paper does.** Assigns by sign and kinetics, separates by fit shape (toy model S4-S6).

**What standard practice requires.** An independent discriminator such as a second probe wavelength [C-010].

**Assessment.** Gap. The mask idea is reasonable and is illustrated openly, but the toy model is noiseless and concentric; the monolayer has a 50 nm offset.

**Claims affected.** B-01, B-10, B-11, B-12, C-01.

**What would close it.** Probe far from resonance; synthetic tests with noise and offset.

## Topic 4: Crystal-axis assignment and samples

**What the paper does.** Polarization argument plus transport elongation; one bulk spot and one monolayer region.

**What standard practice requires.** An independent axis determination and replication (reviewer judgement, unverified).

**Assessment.** Gap. Sample preparation (encapsulation, sealed cell) is sound.

**Claims affected.** A-04, D-01, E-05.

**What would close it.** Polarized Raman; several flakes; bulk thickness.

## Topic 5: Theory and comparison with experiment

**What the paper does.** GW-BSE, exciton-phonon BTE to 100 fs, D(Q) from v^2 tau/2.

**What standard practice requires.** A thermal average of D over the population before comparison (reviewer judgement from the Einstein relation).

**Assessment.** Gap. The first-principles dispersion is a sound input; the text states the simulation is not a full description of diffusion.

**Claims affected.** D-04, D-07, D-08, D-10.

**What would close it.** Momentum-resolved thermally averaged D for both axes.

## Topic 6: Availability and reporting

**What the paper does.** No data or code statement; SI is complete; wavelengths differ between text and SI.

**What standard practice requires.** Data and analysis code, consistent instrument parameters.

**Assessment.** Gap for data and code; sound that fitted frames are shown.

**Claims affected.** A-06, B-09.

**What would close it.** Deposit image stacks and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data, code, SI | departs | Topic 6 |
| P-2 | uncertainties into ratios | departs | D-01; Topic 1 |
| P-3 | calibration and resolution | not enough detail to tell | pixel size and IRF given; optical point-spread not discussed |
| P-4 | controls and nulls | departs | Topic 2; B-04, B-05 |
| P-5 | fit stability | departs | Topic 1 |
| P-6 | evidence in proportion | departs | D-03, D-04, E-05, E-06 |
| P-7 | internal consistency | departs | A-06, B-09, B-11, B-12 |
| P-8 | replication | departs | Topic 4 |
| P-9 | excitation density | departs | Topic 2 |
| P-10 | independent heat separation | departs | Topic 3 |
| P-11 | independent axis assignment | departs | Topic 4 |
| P-12 | thermal average of D | departs | Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 changes are logged in 07_verification.md.)
