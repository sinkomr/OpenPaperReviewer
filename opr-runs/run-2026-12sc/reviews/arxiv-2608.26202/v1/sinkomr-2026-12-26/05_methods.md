# Methods deep-dive

## Topic 1: α extraction
**What the paper does.** Fits a sigmoid to R(T); downward sweeps; median per flavor (Sec. 3).
**What standard practice requires.** α stated at a resistance fraction and bias, as in [12] (at set fractions of R_n) [C-002].
**Assessment.** Gap. No curve, fit form, evaluation point, current, sweep rate or exclusion rule. For a logistic transition, α = (T/w)(1-R/R_n), a factor 9 between R/R_n = 0.1 and 0.9 (this review).
**Claims affected.** C-01, C-02, C-03, D-01 to D-06, E-02.
**What would close it.** Representative R(T) with fits per flavor; α at a stated R/R_n; the rule for excluded fits.

## Topic 2: Controls and confounding between wafers
**What the paper does.** α1 is a control on wafer 1 (Ti-first). Wafer 2 (Al-first) has no unmodified device.
**What standard practice requires.** A baseline that shares process and wafer with each variant, as in the single-wafer study of [12] [C-002].
**Assessment.** Sound for α2-α9 (same-wafer control). Gap for α10-α16.
**Claims affected.** B-06, B-07, D-03.
**What would close it.** Flat Al-first devices on wafer 2, and one-factor comparisons.

## Topic 3: Statistics
**What the paper does.** Histograms of every device with medians and N (Fig. 10, Table 1).
**What standard practice requires.** N with its unit, spread or interval, and chip or wafer replication.
**Assessment.** Showing full distributions is sound, and Table 1, the Fig. 10 labels and the histogram counts agree. Gap: one wafer per stack; chips not identified; no interval on medians. Large contrasts (α4, α12, α13) do not depend on this; small ones (α2, α5, α7-α11) do. Rank tests in Phase 3 used counts read from Fig. 10 with bin ties, uncorrected for multiple comparisons; they are indicative.
**Claims affected.** B-05, B-06, D-06.
**What would close it.** Bootstrap intervals from per-device values; chip identity.

## Topic 4: Transfer to operating detectors
**What the paper does.** Measures unreleased devices and plans released arrays.
**What standard practice requires.** Loop gain and noise measured on released, biased devices before choosing a design.
**Assessment.** Gap, partly addressed by the planned arrays.
**Claims affected.** B-02, E-02, E-03, E-04.
**What would close it.** Released α1, α3, α4 with α, loop gain and noise spectra at the proposed bath temperature.

## Topic 5: Availability
**What the paper does.** No data or code statement; no R(T) data.
**What standard practice requires.** Data for the main results or a stated reason.
**Assessment.** Gap.
**Claims affected.** C-01, C-05.
**What would close it.** Per-device table of α, T_c, R_n.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Uncertainties quoted | departs | Topic 3; C-04, D-06 |
| P-3 | Thermometry calibration | not enough detail to tell | Topic 1 |
| P-4 | Matched controls | departs | Topic 2 |
| P-5 | Alternatives tested | departs | B-03, B-06, C-03 |
| P-6 | Processing described | departs | Topic 1 |
| P-7 | Independent evidence | departs | E-02, D-07 |
| P-8 | Conclusions match results | departs | E-02 (E-01 complies) |
| P-9 | Internal consistency | departs | B-01, B-09 (Table 1 and Fig. 10 agree) |
| P-10 | N and scatter | complies | Topic 3 |
| P-11 | α evaluation point | departs | Topic 1 |
| P-12 | R(T) curves shown | departs | Topic 1 |
| P-13 | Length-dependent proximity | departs | B-03 |
| P-14 | Comparison with published structures | departs | B-05 |
| P-15 | Transfer to released devices | departs | Topic 4 |

## Effect on verdicts
No verdict changed.
