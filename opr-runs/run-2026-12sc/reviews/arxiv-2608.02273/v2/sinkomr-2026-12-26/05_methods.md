# Methods deep-dive

## Topic 1: LED mapping and identification

**What the paper does.** 63 LEDs, one per unit cell, reimaged by an Offner relay; S21 fits; cost matrix; stable matching iterated with frequency and optics models (Sec. 2.1).

**What standard practice requires.** A stated confidence criterion and a check of the map against something independent [C-018].

**Assessment.** Sound design: metal kept away from the array, a thermal-contraction-aware collimator, and joint fitting of optics offset and frequency model. Gaps: "high-confidence" is undefined; no accuracy figure; spillover not quantified; the matching step does not minimize total cost [C-011]. The agreement of post-trim and expected spacings is a useful end-to-end check that the paper could state.

**Claims affected.** B-01, B-03, B-05, B-06, D-01.

**What would close it.** Define the confidence criterion; report the fraction of trimmed resonators landing within a tolerance of target; compare with a minimum-cost assignment.

## Topic 2: Trimming control and collision metric

**What the paper does.** Laser ablation of tines with a corrected linear model; cumulative nearest-neighbour spacing before and after, with two simulated scatter cases (Sec. 2.2, Fig. 5).

**What standard practice requires.** Usable pixels under a collision criterion, and residual frequency error [C-001] [C-002].

**Assessment.** Sound and informative: the full cumulative curve is shown, which lets a reader apply any criterion. Gaps: no criterion, yield or residual histogram; correction terms not given.

**Claims affected.** C-02, D-03, D-04, D-07.

**What would close it.** Counts at a stated number of linewidths; histogram of measured minus target frequency; correction coefficients.

## Topic 3: Noise comparison

**What the paper does.** S_xx for 643 pixels in two runs dated 2026-03-06 and 2026-04-02; per-pixel differences split into trimmed and untrimmed (Fig. 6).

**What standard practice requires.** Matched, stated measurement conditions and quality factors as well as noise [C-001].

**Assessment.** The trimmed/untrimmed split is a good control for a direct trim effect on frequency noise. It cannot test what caused the common shift. Conditions, selection rule and estimator are not stated; the spectral shape changed between runs, and in Fig. 5 (top) untrimmed resonators have deeper dips in the later sweep.

**Claims affected.** E-01, E-02, E-03, E-04.

**What would close it.** State readout power, temperature and loading; bin the change by pre-trim δx; repeat a run with no trim in between; give the roll-off fit.

## Topic 4: Detector performance metrics

**What the paper does.** Reports fractional-frequency noise only.

**What standard practice requires.** Quality factors and, for a detector, responsivity or NEP [C-001].

**Assessment.** Gap: Q_i is already extracted by the S21 fits (Sec. 2.1) but not reported before and after. The dip depths in Fig. 5 (top) show no visible degradation, but are not a Q measurement.

**Claims affected.** E-02.

**What would close it.** Q_i and Q_c distributions before and after, and responsivity or NEP on a subset.

## Topic 5: Sample size, selection and availability

**What the paper does.** One device for all results; no data or code statement.

**What standard practice requires.** Stated selection and, for process maturity, several devices.

**Assessment.** One array is enough to demonstrate the technique, not to show repeatability. No data or analysis code is offered.

**Claims affected.** C-02, F-01.

**What would close it.** A table per array (identified, matched, trimmed, usable); release of the frequency lists and noise spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Counts and values agree | departs | A-02, A-03, D-01 |
| P-3 | Figures show what text says | complies | Topic 2; B-03 |
| P-4 | Comparison without the effect | complies for trimming; departs for mapper coupling | E-02, E-05, B-02 |
| P-5 | Alternative causes tested | departs | Topic 3; E-03 |
| P-6 | Conclusions match results | departs in part | A-01, A-06, F-01 |
| P-7 | Processing and selections described | not enough detail to tell | Topic 3; B-05 |
| P-8 | Number of devices adequate | departs for generality | Topic 5; F-01 |
| P-9 | Exclusions disclosed | departs | E-01 |
| P-10 | Uncertainties given | departs | Topics 1, 2 |
| P-11 | Yield under a collision criterion | departs | D-07 |
| P-12 | Q and noise before and after | departs for Q | Topic 4 |
| P-13 | Residual frequency error | departs | Topic 2; D-04 |
| P-14 | Independent check of mapping | departs, with indirect support | Topic 1 |
| P-15 | Matched noise conditions | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed.
