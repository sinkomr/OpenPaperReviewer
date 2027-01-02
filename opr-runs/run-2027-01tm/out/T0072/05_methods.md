# Phase 5: Methods deep-dive

## Topic 1: Williamson-Hall analysis

**What the paper does.** Pearson VII fits, CeO2 width removed in quadrature, weighted linear fit of β cos θ on 4 sin θ, negative intercepts dropped (p. 9-10). Only the resulting sizes are plotted (Fig. 4a).

**What standard practice requires.** Sample widths clearly above instrumental width, shown peak fits and WH plots, uncertainty and exclusion counts (unverified judgement; Phase 1 ad hoc items P-23, P-24).

**Assessment.** Gap. The equations are the usual ones and the instrumental standard is a sound choice, but the output is about 0 nm over most of both series and the raw widths do not change. CeO2 width, reflections used, fits, excluded count and any microstrain value are missing.

**Claims affected.** D-02, D-03, D-04, D-06, D-07, F-03, F-05.

**What would close it.** Publish widths against shot number with the CeO2 widths, example WH fits and the exclusion count.

## Topic 2: TXM imaging and transmission curves

**What the paper does.** Per-pulse transmission images normalized by the qbpm pulse energy; curves at four exposures and two thicknesses (Fig. 3); model in Fig. 8.

**What standard practice requires.** Flat-field frames, a stated integration region, measured scale and resolution, model and data on one axis (unverified judgement, P-25, P-26).

**Assessment.** Sound in part: per-pulse incident-energy normalization and no-sample frames for beam statistics are mentioned, and the raw scatter is shown. Gap: the integration region and normalization to 1 are not defined, values exceed 1 (to about 1.15) without comment, the resolution label is below the pixel limit, and the model is never overlaid.

**Claims affected.** A-05, B-03, B-04, B-06.

**What would close it.** Define the normalization, show flat-fielded frames and an overlay.

## Topic 3: Beam size and fluence

**What the paper does.** Gives 15 µm (p. 3) and 50 µm (p. 8) for the spot; uses a flat top of radius 25 µm in COMSOL and a Gaussian in the removal model.

**What standard practice requires.** A measured profile at the sample, used in all calculations (unverified judgement, P-25).

**Assessment.** Gap. Fluence could differ by an order of magnitude between the two stated sizes.

**Claims affected.** A-04, C-02, C-03, F-05.

**What would close it.** A knife-edge or imaged profile with its size and fluence.

## Topic 4: Thermal model

**What the paper does.** 0.5 ns source, latent heats, no mass transport (p. 8-9).

**What standard practice requires.** Sourced material constants and a complete energy budget (unverified judgement, P-27).

**Assessment.** Sound for the threshold question: the limits (no mass transport, no convection) are stated, and the 0.5 ns source is justified by slow heat flow. Gap: constants are unsourced, the atomization step uses a formation enthalpy, and the gas heat capacity is missing.

**Claims affected.** C-02, C-03, C-04 (vapor temperatures only for the atomization step).

**What would close it.** A table of constants with sources and a sensitivity run.

## Topic 5: Consistency of geometry, samples and conditions

**What the paper does.** Reports the setup twice (Sec. 2 / Methods and Fig. 6).

**What standard practice requires.** One value per quantity (C-CONSISTENCY 1).

**Assessment.** Gap: spot 15 vs 50 µm; thickness 40 vs 43 µm; exposure 20 vs 29 %; CRL radius 300 vs 200 µm; distance 23.3 vs 24.8 m; detector geometry vs angular range; run numbers 2019-1st-NCI-037 (Fig. 3) vs 2020-2nd-NCI-028 (acknowledgments), with the SEM images dated 2019. Which data come from which run and sample is not stated.

**Claims affected.** A-03, A-04, D-03, E-01.

**What would close it.** A table of samples and shots: run, thickness, exposure, which figures.

## Topic 6: Replication, controls and availability

**What the paper does.** Shows one series per condition; no damage-free reference series; no data or code statement.

**What standard practice requires.** Stated number of independent spots and available data [checklist C-STATISTICS, C-AVAILABILITY].

**Assessment.** Gap. Two thicknesses and four exposures give some internal variation, which is a strength, but the 72 %/100 % ordering suggests spot-to-spot spread that is not quantified.

**Claims affected.** B-01, D-04, F-02.

**What would close it.** Repeat spots, and deposit data and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topics 1, 2 |
| P-3 | consistent values | departs | Topic 5; A-04 |
| P-4 | recomputable numbers | departs | A-03, A-05, D-02 |
| P-5 | figures show text | departs | B-04, B-05 |
| P-6 | distinct panel data | complies | Figs. 4b,c differ in relative intensities; Fig. 5 panels differ |
| P-7 | effect-absent comparison | departs | B-06, Topic 6 |
| P-8 | alternatives measured | departs | B-02, B-03, F-02 |
| P-9 | processing described | not enough detail to tell | Topic 2 |
| P-10 | raw data shown | complies | Fig. 4b,c, Fig. 5 |
| P-11 | processing robustness | departs | Topic 1 |
| P-12 | evidence for tier 3 | departs | F-02, F-04 |
| P-13 | independent lines | departs | B-02, F-01 |
| P-14 | conclusions match results | departs | F-03 to F-06 |
| P-15 | values beyond limits | departs | D-02, A-05 |
| P-16 | number of samples | departs | Topic 6 |
| P-17 | effect sizes with uncertainty | departs | D-04, E-03 |
| P-18 | exclusions disclosed | departs | Topic 1 |
| P-19 | scatter fits measurement | departs | D-02 (Fig. 4a) |
| P-20 | uncertainties stated | departs | Topic 1 |
| P-21 | uncertainties propagated | departs | Topics 3, 4 |
| P-22 | calibration described | not enough detail to tell | CeO2 named; qbpm "previously"; TXM scale not given |
| P-23 | widths above instrumental | departs | Topic 1 |
| P-24 | size consistent with widths and rings | departs | D-02 |
| P-25 | measured beam used consistently | departs | Topic 3 |
| P-26 | model overlaid on data | departs | B-04 |
| P-27 | complete energy budget | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
