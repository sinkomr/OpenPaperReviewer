# Methods deep-dive

## Topic 1: facet identification by SPA-LEED
**What the paper does.** Line profiles along the step train at one energy (138 eV), with spot spacings compared with those expected for (775), (332), (553) (Fig. 2(c)); (331) is mentioned without positions.
**What standard practice requires.** Facet orientation and step morphology are obtained from the variation of spot profiles with electron energy [C-012].
**Assessment.** Sound for (775) at 0.32 ML and reasonable for (553) at 0.56-0.64 ML, where the profiles are periodic with the expected spacing. Gap for (332) and (331): no energy dependence, no full indexing.
**Claims affected.** B-09, B-12, B-13, C-08, C-14.
**What would close it.** Reciprocal-space maps (k against energy) at 0.48 and 0.96 ML, or STM.

## Topic 2: diffraction scales and labels
**What the paper does.** Prints 15.7 and 22.6 %SBZ; labels a streak period "1/3".
**What standard practice requires.** Axis values agree with printed numbers and periods are stated against a named reference.
**Assessment.** Gap, without effect on ratios: at 400 dpi the Fig. 2(c) spacings read 14.7 ± 0.3 (printed 15.7) and 20.7 ± 0.6 (printed 22.6), 6-8% low. The "1/3" period is three step-spot spacings, about 47 %SBZ.
**Claims affected.** A-02, A-04, B-06.
**What would close it.** Check the k calibration of Fig. 2(c); define the "1/3" reference.

## Topic 3: coverage calibration and area bookkeeping
**What the paper does.** Two quartz microbalances; no uncertainty or independent check.
**What standard practice requires.** Calibration reference and uncertainty.
**Assessment.** Gap. The geometric budgets at 0.48 and 0.64 ML recompute correctly, but depend on assumed local coverages. Ref. 6 gives 0.24 ML for the (775) facet [C-002] and Ref. 29 proposes three sub-chains [C-003].
**Claims affected.** B-08, B-10, B-11.
**What would close it.** Coverage uncertainty and a calibration against a known reconstruction.

## Topic 4: EELS acquisition and fitting
**What the paper does.** 20 eV; Gaussians plus exponential and linear backgrounds; dispersion fit per Ref. 54; Eq. (1) for intensities.
**What standard practice requires.** Resolution measured, fit parameters and uncertainties given.
**Assessment.** Sound: raw spectra for a full k series and all coverages are shown, and the plasmon peak is visible before fitting. Gap: stated momentum resolution disagrees with the cited instrument work [C-006]; fitted parameters are not listed; perpendicular series only at 0.56 ML; the low-k points lie above the fit curves in Fig. 4(a).
**Claims affected.** A-06, C-02, C-04, D-02.
**What would close it.** A table of fit parameters and measured resolutions.

## Topic 5: line widths and damping
**What the paper does.** HWHM against energy with a guide line.
**What standard practice requires.** Instrumental and momentum-window contributions removed before assigning a decay channel (unverified judgement, P-16).
**Assessment.** Gap: no deconvolution and no estimate of competing broadening; part of the dispersion lies outside the drawn continuum.
**Claims affected.** D-03, D-04, D-05, D-07.
**What would close it.** Deconvolved widths and a computed loss function.

## Topic 6: data availability and replication
**What the paper does.** Data "included in the paper", more on request; one preparation per coverage as far as stated.
**What standard practice requires.** Deposited spectra and profiles; stated number of preparations.
**Assessment.** Gap. Coverage trends rest on an unstated number of preparations.
**Claims affected.** B-11, C-06, C-16.
**What would close it.** A data repository and replicate statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | coverage calibration uncertainty | departs | Topic 3 |
| P-3 | uncertainties on derived values | departs | D-03 |
| P-4 | fit and resolution parameters | departs | Topic 4 |
| P-5 | processing described and robust | not enough detail to tell | Topic 4 |
| P-6 | numbers recomputable | departs | C-02; B-08 complies |
| P-7 | raw spectra shown | complies | Topic 4 |
| P-8 | figures show what text says | departs | Topic 2; B-09 |
| P-9 | text and figures agree | departs | B-04, B-15, D-01, C-02 |
| P-10 | controls and references | departs | C-12, B-03 |
| P-11 | alternatives tested | departs | B-09, B-14, D-05 |
| P-12 | citations say what is claimed | departs | A-03, A-06, D-06 |
| P-13 | replication stated | not enough detail to tell | Topic 6 |
| P-14 | energy dependence for facets | departs | Topic 1 |
| P-15 | all facet peaks indexed | departs | B-09, B-12 |
| P-16 | widths corrected | departs | Topic 5 |
| P-17 | abstract matches results | departs | B-13, B-15 |

## Effect on verdicts

No verdict changed.
