# Phase 5: Methods

## Topic 1: Instrument response and optical chain

**What the paper does.** Binary LED drive, filtered excitation and collection; four mirror runs at increasing drive (Fig. S5).

**What standard practice requires.** A measurement in which the material effect is absent (core card C-CONTROLS).

**Assessment.** Sound for the RTN interaction maps. The benchmarks were not repeated with a mirror; their read windows carry input information only through sample or instrument memory, and the instrument term is about 0.7%, so this is a recommended addition. The quoted bound of 0.5% is exceeded in the figure (A-03).

**Claims affected.** A-03, A-04, B-04.

**What would close it.** Run all three tasks with the mirror or a fast phosphor at matched detector signal.

## Topic 2: Samples and replication

**What the paper does.** Film preparation in §4.1; two films and ageing in air compared for RTN maps (Fig. S4).

**What standard practice requires.** Number of films and runs behind each result (C-STATISTICS).

**Assessment.** Gap. Benchmarks are single runs; no sample ids for Figs. 2, 4, 5, 6; no morphology or emission spectrum for the film.

**Claims affected.** A-05, B-04, D-02, E-01.

**What would close it.** A table of film, run and date per figure, and one repeated benchmark.

## Topic 3: System-identification modelling

**What the paper does.** 40 EWMA features; ridge, quadratic ridge, XGBoost; chronological 90/10 split (§4.5); restricted-feature refits (Fig. S3).

**What standard practice requires.** Hold-out error reported numerically and attribution checked for stability (reviewer judgement).

**Assessment.** The chronological split is a strength. Gaps: no hold-out error values; Fig. S3 evaluated over all samples; filters longer than the record; correlated features behind SHAP and weight maps.

**Claims affected.** C-01 to C-07, F-04.

**What would close it.** Hold-out R²/RMSE per model and per τmax; a second run.

## Topic 4: Benchmark evaluation

**What the paper does.** NARMA2 with 5-fold shuffled CV, 1% trimming, best-of-grid; speech with stratified 5-fold, 10 shuffles.

**What standard practice requires.** Selection and exclusion disclosed where results are quoted (C-STATISTICS); input-only baselines (reviewer judgement).

**Assessment.** Gap. Trimming is disclosed in §4.6 and figure labels but not in the abstract; shuffled folds on a time series; NARMA2 input range and equation unstated; no input-only NARMA2 baseline. The speech comparison with a linear classifier on the input is adequate for its claim; a dimension-matched digital baseline would be an optional addition.

**Claims affected.** D-01, D-02, D-03, E-01.

**What would close it.** Untrimmed, block-CV errors; baselines.

## Topic 5: Time-resolved PL

**What the paper does.** fs-laser excitation at 5 kHz, ICCD, CW LED RTN; global biexponential plus offset, linearised per time step (§2.6).

**What standard practice requires.** Excitation conditions, gate settings, fit uncertainties and parameter correlations (reviewer judgement).

**Assessment.** Gap. There is no methods section for this experiment at all.

**Claims affected.** F-01 to F-04.

**What would close it.** A methods subsection with wavelength, fluence, spot, CW intensity, gate, and fit covariance.

## Topic 6: Availability

**What the paper does.** No data or code availability statement.

**What standard practice requires.** Data and code with identifiers or a reason (C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** All quantitative claims can only be checked from figures.

**What would close it.** Deposit raw PL traces, LED states, firmware and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainty and replication | departs | Topic 2; B-04, E-01 |
| P-3 | control for each benchmark | departs (partly bounded by Fig. S5) | Topic 1 |
| P-4 | trimming and selection disclosed | departs | D-02, D-03 |
| P-5 | internal consistency | departs | A-03, B-02, C-06, C-08 |
| P-6 | conclusions match results | departs | C-07, G-02, G-04 |
| P-7 | processing steps stated | departs | Topic 5; E-03 |
| P-8 | input-only baseline | departs for NARMA2; met for speech | D-01, E-04 |
| P-9 | like-for-like range comparison | departs | G-02, G-03 |
| P-10 | TRPL fit uncertainty and conditions | departs | Topic 5; F-01 to F-03 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in 07_verification.md.
