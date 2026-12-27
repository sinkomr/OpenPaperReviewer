# Phase 5: Methods

## Topic 1: Strain measure and time base

**What the paper does.** Global strain from crosshead travel (Sec. 2.1); DIC maps matched to mechanical data from video.

**What standard practice requires.** Specimen-gauge strain, and a stated synchronization method (unverified judgement).

**Assessment.** Gap. DIC mean Eyy is 1.7 to 2.1 times the axis strain at 2-3 % and below it at yield; reference length unstated (about 150 mm implied by the sampling).

**Claims affected.** A-02, C-04, B-01.

**What would close it.** Virtual-extensometer strain on every curve and the synchronization procedure.

## Topic 2: DIC settings and noise

**What the paper does.** DICe with VSG; good matte speckle preparation and settings held constant between the two passes (Secs. 2.1, 3).

**What standard practice requires.** Report subset, step, strain window, pixel size and static noise floor (unverified judgement).

**Assessment.** Sound surface preparation and two-pass consistency; gap in all numerical settings and noise. The striped Exy fields suggest a bias term.

**Claims affected.** B-03, C-07, D-04.

**What would close it.** A settings table and static and translation tests.

## Topic 3: PCA definition and sign

**What the paper does.** Eqs. 2-4, projections plotted on [-1, 1], boxes on each map's maximum.

**What standard practice requires.** Stated centring and scaling, and a rule for the arbitrary sign of singular vectors [C-003].

**Assessment.** Gap: the rescaling that gives the outputs their range is unstated, centring cannot be confirmed from the outputs, and there is no sign rule.

**Claims affected.** C-01, C-02, D-01, D-02.

**What would close it.** Code release, or exact equations including centring, scaling and sign rule.

## Topic 4: Controls and nulls

**What the paper does.** Compares PCA with the offset criterion and with the last strain map.

**What standard practice requires.** A null in which the signature should be absent and a simple baseline (time-averaged map, noise-only series).

**Assessment.** Gap. The raw single map is the only baseline.

**Claims affected.** C-07, D-02, D-04.

**What would close it.** Static-series PCA, synthetic uniform-strain images, time-mean map.

## Topic 5: Sample size and selection

**What the paper does.** One specimen per condition, stated openly (Sec. 4).

**What standard practice requires.** Replicates and a selection rule fixed in advance.

**Assessment.** Gap for any claim about thermal effects or predictive ability; the paper's statement of the limitation is clear.

**Claims affected.** A-03, C-04, C-05, D-01.

**What would close it.** Three or more specimens per condition and a blind prediction test.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and code, or a reason why not.

**Assessment.** Gap.

**Claims affected.** C-01, D-01.

**What would close it.** Deposit strain fields, load records and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | C-04; Topic 2 |
| P-3 | Null or control | departs | C-07; Topic 4 |
| P-4 | Processing stated and robust | departs | C-01, C-06; Topic 3 |
| P-5 | Conclusions match results | departs | D-02; C-05 |
| P-6 | Internal consistency | departs | A-01, A-02; Topic 1 |
| P-7 | Replicates and selection | departs | Topic 5 |
| P-8 | Gauge-section strain | departs | A-02; Topic 1 |
| P-9 | DIC settings and noise | departs | Topic 2 |
| P-10 | Sign convention | departs | D-01; Topic 3 |
| P-11 | Centring consistent with outputs | unclear: consistent only with an unstated rescaling | C-01 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed C-01 and C-07; see 07_verification.md.
