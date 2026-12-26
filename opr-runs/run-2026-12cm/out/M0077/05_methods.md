# Phase 5: Methods deep-dive

## Topic 1: Jump tracking and detection
**What the paper does.** PI feedback on each plunger; DBSCAN step detection with a 36 ms stability requirement and a ±0.016 e threshold (Sec. II, App. A, Fig. 5).
**What standard practice requires.** A statement of detection efficiency against step size, for example from injected steps (unverified judgement, P-24).
**Assessment.** Sound in outline and well illustrated; gap: no efficiency or false-positive rate near threshold, although many events sit in the first bins.
**Claims affected.** A-07, C-02, C-08.
**What would close it.** Injected-step tests and the parameters used.

## Topic 2: Coincidence analysis
**What the paper does.** 20 ms window chosen from Fig. 6; a time-shifted correlation in Fig. 7; raw coincidence counts quoted.
**What standard practice requires.** Chance coincidences estimated and removed, as in Wilen et al. [C-002].
**Assessment.** Gap. The background is shown (Figs. 6, 7) but not subtracted; it is of the same order as the signal. Rates of both sensors and the live time needed to compute it are not given.
**Claims affected.** B-01, B-04, B-06, B-08, B-09, D-05.
**What would close it.** Excess counts per pair and sign quadrant with Poisson errors.

## Topic 3: Cross-talk
**What the paper does.** Cut along lines of the capacitive coefficient (5–10%).
**What standard practice requires.** Independent coefficient measurement and robustness to cut width (unverified judgement, P-23).
**Assessment.** Plausible and visibly effective; width, coefficients and removed count unstated.
**Claims affected.** B-02, B-08.
**What would close it.** A table per pair.

## Topic 4: Controls
**What the paper does.** Dark intervals between pulses; several laser powers; five dot pairs.
**What standard practice requires.** A null condition (P-6).
**Assessment.** The dark interval and power series are sound controls that tie jumps to illumination. No test of light reaching the front face by a path other than through the substrate, which bears on where the carriers originate.
**Claims affected.** A-01, A-04, C-04.
**What would close it.** Blocked or deliberately misaligned fibre; below-gap wavelength.

## Topic 5: Simulation comparison
**What the paper does.** Poisson simulation at the oxide interface, rescaled to the data (Sec. IV, Fig. 4).
**What standard practice requires.** Geometry and parameters stated; competing models compared (P-4, P-8).
**Assessment.** Gap: parameters not stated, only one depth compared, no fit statistic.
**Claims affected.** C-01, C-02, D-01, D-06.
**What would close it.** Multi-depth comparison and a model description.

## Topic 6: Consistency and bookkeeping
**What the paper does.** Counts are printed on the histograms, which makes recomputation possible; this is good practice.
**Assessment.** Gaps: the sign fractions are unlabelled unweighted means (C-03); the dark bias statement conflicts with the counts (C-04); Fig. 4c laser-on bins (about 390) differ from Fig. 3 (2136); the laser power(s) of Figs. 3 and 4 are not identified; App. C shift ranges are wrong; "Fig. 3(a)" should be 4(a); error bars in Fig. 2 undefined.
**Claims affected.** B-05, C-03, C-04, C-07, D-01.
**What would close it.** Corrected text and a table of data sets per figure.

## Topic 7: Availability
**What the paper does.** No data or code statement.
**Assessment.** Gap: the coincidence analysis could be redone by a reader from the jump list (time, height, sensor).
**Claims affected.** B-01, B-06.
**What would close it.** Deposit the jump list and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | analysis detail | departs | Topics 1, 3 |
| P-3 | stated uncertainties | departs | A-05, B-06, C-05 |
| P-4 | propagated assumptions | departs | C-02, C-06 |
| P-5 | charge calibration | complies | A-03 |
| P-6 | null control | complies | Topic 4 |
| P-7 | choices fixed in advance | not enough detail to tell | Topic 2 |
| P-8 | alternatives tested | departs | B-09, C-01 |
| P-9 | processing described | not enough detail to tell | Topic 3 |
| P-10 | raw data shown | complies | Figs. 1d, 5 |
| P-11 | robustness to choices | departs | B-02, B-03 |
| P-12 | conclusions matched | departs | D-05 |
| P-13 | established limits | complies | A-05, A-06 |
| P-14 | same values everywhere | departs | C-07, Topic 6 |
| P-15 | numbers recompute | departs | B-06, C-03, C-06 |
| P-16 | figures match text | departs | B-05, C-07, D-01 |
| P-17 | separate data differ | complies | Figs. 2–4 |
| P-18 | sample sizes | departs | pulses and live time unstated; one device |
| P-19 | effect sizes | departs | C-04 |
| P-20 | exclusions disclosed | departs | B-02, C-02 |
| P-21 | scatter vs counting | not enough detail to tell | error bars undefined, A-05 |
| P-22 | accidentals subtracted | departs | B-04, B-06 |
| P-23 | cross-talk validated | departs | B-02 |
| P-24 | detection efficiency | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
