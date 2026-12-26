# Phase 5: Methods deep-dive

## Topic 1: Independence of the recovery and control data

**What the paper does.** Shows recovery and the no-Te control as RHEED insets (Fig. 4) and RHEED plus ARPES (Fig. S15).

**What standard practice requires.** Each condition is shown with data acquired under that condition (checklist card C-CONSISTENCY, question 4).

**Assessment.** Gap. The ARPES panels of S15b,c,d repeat Fig. 2a, Fig. 2b and S15a (rms 0.6 of 255 after rescaling, against 7.2 for two separate runs, Fig. 3d and 3e). The RHEED of S15b,c repeats Fig. 1d,e and that of S15d repeats S15a (rms 0.5-0.8, against 12 between Figs S15a and S3a). S15a itself repeats Fig. 1f and Fig. 2c. Method: panels extracted from the figures as embedded, rescaled to maximise normalised cross-correlation, linear grey-level fit, then differenced, in grey; guide lines, arrows and labels excluded.

**Claims affected.** E-01, E-02, E-03, E-05, E-06, F-01, D-04, D-06.

**What would close it.** Replace the panels with the data of the re-annealed films and deposit the raw files with time stamps.

## Topic 2: Composition

**What the paper does.** Infers Te loss from volatility, core-level shifts and band changes (pp. 12-14).

**What standard practice requires.** A composition measurement when the mechanism is a composition change (unverified judgement).

**Assessment.** Gap. Ta 4f and Te 4d were recorded at 100 eV, but no area ratio, fit or coverage estimate is given. An intensity ratio referenced to the as-grown film would bound the Te loss, with systematic error from photoelectron diffraction.

**Claims affected.** D-04, D-03, E-05.

**What would close it.** Fitted, flux-normalised Te 4d/Ta 4f area ratios for each state; ideally XPS or STM.

## Topic 3: RHEED analysis

**What the paper does.** Line profiles on one azimuth with arrows at shoulders (Figs 1g, S3b); lattice constant 3.70 ± 0.02 A.

**What standard practice requires.** Fitted positions with uncertainties, a stated reference and azimuth (unverified judgement).

**Assessment.** Main-streak constancy is well shown. Superstructure positions have no fit or error; the 340/500 C difference is 1-2 image pixels in a 36-pixel Bragg spacing. No calibration is described.

**Claims affected.** A-05, A-07, D-03.

**What would close it.** Peak fits with background, two azimuths, or LEED.

## Topic 4: ARPES and core levels

**What the paper does.** Same geometry across temperatures; s and p polarisation; time series; EDCs at Γ; 1-3 ML.

**What standard practice requires.** Matrix-element effects separated by polarisation and geometry [C-011]; processing stated.

**Assessment.** The forward transformation is sound and shown several ways. Gaps: the images appear heavily smoothed or interpolated and no processing is described; annealing times for Figs 1 and 2 are missing; core-level normalisation is not given. Fig. S2 and S6c use p-polarisation at 55 eV, a setting the Methods (p at 83 eV) do not mention.

**Claims affected.** A-02, A-03, B-05, B-06.

**What would close it.** A processing statement and raw spectra.

## Topic 5: Calculations

**What the paper does.** DFT, unfolding, kinematic diffraction and one "MLIP" structure (Figs S6-S14).

**What standard practice requires.** Code, functional, spin-orbit treatment, cell, k-points, relaxation and unfolding stated (unverified judgement).

**Assessment.** Gap: none of these appears in the article or the SI. The negative conclusion (no unique model) is stated with care.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** A computational methods section and structure files.

## Topic 6: Temperatures, durations, replication and availability

**What the paper does.** Nominal temperatures; durations only for Fig. 3 and S15 (30 min re-anneals).

**What standard practice requires.** Temperature measurement method, durations, number of samples and cycles; data in a repository (card C-AVAILABILITY).

**Assessment.** Gap. None of thermometry, repeats or cycle number is stated; data only on request (published version); no statement in v1. The text's "even after prolonged annealing" conflicts with the 30 min of Fig. S15.

**Claims affected.** E-04, E-05.

**What would close it.** A sample-and-anneal log and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 3; A-05 |
| P-3 | Recovery control with own data | departs | Topic 1; E-03 |
| P-4 | Processing described | departs | Topic 4 |
| P-5 | Evidence proportionate to claims | departs | E-05, F-01 |
| P-6 | Conditions consistent across sections | departs | E-04; Topic 4 |
| P-7 | Separate panels, separate data | departs | Topic 1 |
| P-8 | Samples and cycles stated | departs | Topic 6 |
| P-9 | Te:Ta measured | departs | Topic 2; D-04 |
| P-10 | RHEED periods with uncertainty | departs | Topic 3; A-07 |
| P-11 | Matrix elements separated | complies | Topic 4; B-03 |
| P-12 | DFT described to repeat | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
