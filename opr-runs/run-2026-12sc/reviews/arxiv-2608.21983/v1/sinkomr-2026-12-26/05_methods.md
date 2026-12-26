# Phase 5: Methods deep-dive

## Topic 1: 1D decay-rate detection (1D-DRF)

**What the paper does.** Fits P = A e^(−t/τ) at each frequency, subtracts a rolling 15th percentile plus 1.5 rolling MAD, and takes contiguous positive channels as candidates (Sec. III A).

**What standard practice requires.** T1 spectroscopy with Lorentzian fits of resolved resonances is established [C-004].

**Assessment.** Sound as a way to get a rate spectrum; gap in the detection rule. For Gaussian noise the boundary is about 0.46σ above the median, so about a third of channels pass. No offset term is in the decay model, and no fit-quality cut is described.

**Claims affected.** A-05, C-02, D-02.

**What would close it.** False-positive rate from repeated or synthetic traces; results at several multipliers.

## Topic 2: 2D image-based detection (2D-CV)

**What the paper does.** Gaussian background (80, 10 px), one-sided residual, global 85th-percentile mask, column occupancy above 0.14 (Sec. III B).

**What standard practice requires.** A stated physical threshold and a check of other thresholds, as in [C-001].

**Assessment.** The steps are fully specified and deterministic, and the choice of a global rather than per-column threshold is well reasoned. Gap: 15% of pixels are marked by construction, so ρ_th = 0.14 sits at the map average. The background filter reflects any structure wider than 10 px into the background and narrower structure, whatever its cause, into D. Much of D is at the latest delays (Fig. 7).

**Claims affected.** A-04, B-04, C-02.

**What would close it.** Defect-free and injected-defect maps; scan of σ_f, θ, ρ_th; occupancy computed with and without the late-time region.

## Topic 3: Loss quantification and cross-method comparison

**What the paper does.** Both candidate lists are quantified by one Lorentzian fit on the 1D-derived excess spectrum (Sec. III D); matches within 25 MHz; A ≥ σ_local.

**What standard practice requires.** Independent estimates or known truth for a validation; a chance-coincidence baseline.

**Assessment.** A shared fit is a reasonable way to compare candidate lists on one scale, and the paper states it openly. It cannot also serve as independent validation. With about 40 candidates per 700 MHz a ±25 MHz window matches by chance with high probability. The excess spectrum is thresholded before fitting, which trims each line. Lost factor of 2π in Eqs. A11–A15. Eq. 19 lacks division by the span.

**Claims affected.** A-07, A-09, B-01, B-03, D-04.

**What would close it.** Independent 2D fits; a shuffled-frequency control; a tolerance set by fitted linewidths.

## Topic 4: Treatment comparison and statistics

**What the paper does.** 28 untrimmed and 24 ABAA-trimmed qubits; t-tests on counts; means for loss; SEM and area stratification.

**What standard practice requires.** Paired or randomised design, or at least same wafer as in [C-003]; qubit as unit of replication; intervals.

**Assessment.** Sound: per-qubit points are plotted for counts and loss, group sizes are stated, junction dimensions were measured and compared with Welch tests, and area stratification was attempted. Gap: no test or interval for the loss ratio; a skewed, outlier-dominated variable summarised by means; peak-level histograms treat peaks as independent; chips, wafers, cooldowns and assignment are not stated.

**Claims affected.** C-02, D-02, D-03, D-05, E-01, E-07, E-08.

**What would close it.** Before-and-after measurement with untreated controls; per-qubit bootstrap; disclosure of chip and cooldown per qubit.

## Topic 5: Consistency of figures and units

**What the paper does.** Figs. 4, 10 and 11 present fitted I distributions.

**Assessment.** Gap: Figs. 4 and 11 disagree in position and range of the 1D distribution by about a decade; 2D candidates with fits (893) are fewer than half the candidates counted; "weighted count" is undefined. In Fig. 9 and Fig. 8 the time axis runs to 500 µs; the raw map stays bright to about 400 µs although background T1 is 85–91 µs. The delay spacing is not stated, so a non-uniform delay list may explain this; it also affects the meaning of "pixels" in σ_t and of column occupancy as a fraction of time.

**Claims affected.** D-05, B-01.

**What would close it.** One histogram definition, and a statement of the delay list and shot number.

## Topic 6: Availability

**What the paper does.** Links a code repository [32]; no data statement.

**Assessment.** Code link given (not opened in this review); data gap.

**Claims affected.** A-10.

**What would close it.** Deposit of swap maps and per-candidate tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | code available | complies | A-10 (repository not opened) |
| P-3 | same samples and values | complies | C-01, E-06 |
| P-4 | numbers recompute | departs | A-07, D-01, D-03 |
| P-5 | figures match text | departs | D-05, E-07 |
| P-6 | panels mutually consistent | departs | D-05, Topic 5 |
| P-7 | control comparison | departs | D-02; untreated group exists but differs in devices |
| P-8 | randomisation or blinding | not enough detail to tell | E-08 |
| P-9 | alternatives measured | departs | B-03, B-04, E-01 |
| P-10 | evidence proportionate | departs | D-02, E-08 |
| P-11 | independent evidence | departs | B-03, D-04 |
| P-12 | conclusions match results | departs | A-09, F-02 |
| P-13 | values beyond limits | complies | no value found beyond an established limit |
| P-14 | processing described | departs | most steps given; delay list, Fig. 4 weighting missing (Topic 5) |
| P-15 | raw data shown | complies | Figs. 6–8, one qubit |
| P-16 | robustness to processing | departs | A-04, A-05 |
| P-17 | unit of replication | departs | D-05 |
| P-18 | effect sizes with intervals | departs | C-02, D-02 |
| P-19 | choices disclosed | complies | Table I, footnote 1 |
| P-20 | scatter fits noise | not enough detail to tell | no repeated scans (C-03) |
| P-21 | uncertainty stated | departs | D-01, B-02 |
| P-22 | uncertainty propagated | departs | no fit uncertainties on I |
| P-23 | calibration described | departs | frequency axis and readout not described |
| P-24 | fit model valid | not enough detail to tell | A-08 |
| P-25 | ground-truth validation | departs | B-03, B-04 |
| P-26 | threshold robustness | departs | A-04, A-05 |
| P-27 | density per bandwidth | departs | C-02 |
| P-28 | same devices or wafer | not enough detail to tell | E-08 |

## Effect on verdicts

No verdict changed.
