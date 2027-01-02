# Phase 5: Methods deep-dive

Sources cited here are listed in the citations table. Numbers from the deposit (C-001) were computed for this review.

## Topic 1: Temperature assignment

**What the paper does.** Does not describe thermometry, sweep direction or how temperatures were assigned (pp. 2-3). The deposit stores Tcell, Tblock and time for each reading [C-001].

**What standard practice requires.** The measured temperature of each reading, a stated sensor position and an uncertainty.

**Assessment.** Gap, decisive. Fig. 4a traces match the deposited phase (sign reversed, plus a constant) when placed on an evenly spaced temperature grid, not on the recorded readings; the deposited 50/50 plotting column (4.5, 14, 44 GPa) is such a grid and differs from Tcell by up to 63 K at 44 GPa. Fig. 2 and Fig. 4b use Tcell. Where Tcell and Tblock differ (3-5 K in AC, 6.7 K in the 60 GPa RF run) no uncertainty is given.

**Claims affected.** C-02, C-03, E-01, B-05.

**What would close it.** Replot every figure against recorded temperature with the processing script published.

## Topic 2: Double-modulation susceptibility

**What the paper does.** Assigns Tc from phase (20/80) and amplitude (50/50) [Figs. 3, 4a].

**What standard practice requires.** A signal in amplitude and phase that follows modulation amplitude or bias field (unverified judgement, P-24).

**Assessment.** Gap. The 50/50 runs show a clear peak and phase dip in raw data (sound, and a useful positive control). The 20/80 runs at 43-60 GPa show no broad maximum in amplitude, only small steps, and the phase has several slope changes of similar size.

**Claims affected.** A-05, C-01, C-02.

**What would close it.** Both channels, a bias-field test, and a run without sample.

## Topic 3: AC susceptibility

**What the paper does.** χ′ and χ″ at 16-39 GPa with baselines removed [Fig. 2].

**What standard practice requires.** Consistent χ′ and χ″ from a stated baseline (P-23, unverified judgement).

**Assessment.** χ′ sound: straight baseline, clear onset, reproduced from the deposit. χ″ gap: the baseline follows the data and is curved, and the peak extends about 4-5 K above the χ′ onset at 31 GPa. No Tc is read from χ″.

**Claims affected.** B-01, B-02.

**What would close it.** χ″ with the stated baseline, or the actual baseline procedure.

## Topic 4: RF transmission

**What the paper does.** Step-like changes at 0.1, 25, 48 and 60 GPa [Fig. 4b].

**What standard practice requires.** Field dependence or a comparison channel, as in the cited source [C-013].

**Assessment.** Gap: sign differs between runs (0.1 GPa against 48/60), the 25 GPa transition range is not deposited, a step of comparable size and opposite sense at 284 K in the 48 GPa run is outside the plot, the plotted 60 GPa trace extends past the deposited one, no null run.

**Claims affected.** C-04, C-05.

**What would close it.** Null run, field dependence, repeated loadings, full ranges.

## Topic 5: Statistics and uncertainty

**What the paper does.** Error bars in Fig. 5 without definition; no count of samples or runs.

**What standard practice requires.** A stated uncertainty budget and number of independent loadings.

**Assessment.** Gap.

**Claims affected.** B-04, B-05, C-03.

**What would close it.** A table of runs: loading, pressure, method, Tc, uncertainty.

## Topic 6: DFT charge estimate

**What the paper does.** PBE with experimental cells; planar charge from PDOS [pp. 3-4, Fig. 6].

**What standard practice requires.** The integration definition and sensitivity tests (unverified judgement).

**Assessment.** Gap. The qualitative caveat is stated, but the values conflict with Eq. 2 (D-01).

**Claims affected.** D-01, D-04.

**What would close it.** PDOS, formula, alternative charge analysis.

## Topic 7: Data availability

**What the paper does.** Deposits four sets of workbooks and project files [C-001].

**What standard practice requires.** Data for every figure with a description.

**Assessment.** Sound in making raw lock-in records public; gaps listed in C-06.

**Claims affected.** C-06.

**What would close it.** Missing sets and a readme.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | complies | C-06; Topic 7 |
| P-2 | analysis reproducible | departs | B-02; Topic 1 |
| P-3 | same values everywhere | departs | C-03, C-05 |
| P-4 | numbers recompute | departs | A-03, C-05, D-03 |
| P-5 | figures match text | departs | B-02, C-02 |
| P-6 | distinct data | complies | B-05 |
| P-7 | null control | departs | C-04; Topic 4 |
| P-8 | alternatives tested | departs | C-02, D-04 |
| P-9 | fixed Tc rule | departs | A-05 |
| P-10 | evidence for record | departs | C-03, E-01 |
| P-11 | methods agree | departs | C-05 |
| P-12 | conclusions match results | departs | D-04, D-09 |
| P-13 | values beyond records | departs | E-01 |
| P-14 | processing described | departs | B-02; Topic 1 |
| P-15 | raw data | complies | Topic 7 |
| P-16 | robustness to processing | departs | C-02 |
| P-17 | sample number | not enough detail to tell | Topic 5 |
| P-18 | effect against background | departs | C-01 |
| P-19 | run selection disclosed | not enough detail to tell | C-04 |
| P-20 | scatter and error bars | not enough detail to tell | B-04 |
| P-21 | uncertainties | departs | Topic 5 |
| P-22 | thermometry and pressure | departs | Topic 1; A-02 |
| P-23 | χ′ and χ″ consistent | departs | Topic 3 |
| P-24 | amplitude, phase, field test | departs | Topic 2 |
| P-25 | RF field dependence | departs | Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in 07_verification.md.
