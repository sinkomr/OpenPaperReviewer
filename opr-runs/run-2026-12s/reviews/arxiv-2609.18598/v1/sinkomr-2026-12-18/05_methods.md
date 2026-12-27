# Phase 5: Methods deep-dive

## Topic 1: The XRD objective, I(003)/I(006)

**What the paper does.** The agent is told to maximise the height ratio of the 003 and 006 reflections, computed by a generated skill that takes the maxima inside windows around reference positions (p. 5; Fig. 2a caption). XRD is a Rigaku SmartLab XE, 2θ 10–120°, 0.01° step (p. 12). Only one pattern (600 °C) is shown.

**What standard practice requires.** A diffraction ratio used as an order parameter is defined by height or integrated area with a stated background treatment, shown on the raw patterns, and read against possible overlapping reflections and instrument lines [C-006 and C-007 (unverified judgement; neither source was shown to address the ratio)].

**Assessment.** Gap. The definition is incomplete (height or area, windows, floor), four low values equal 0.001 exactly, and the one pattern shown does not reproduce its table value (C-03: the 003 peak is ≈ 2.6 × 10^2 counts, so 0.001 would need ≈ 2.6 × 10^5 counts in the 006 window, above the tallest peak shown). Peaks at ≈ 19° and ≈ 38.5° that could come from other phases or from the substrate are not excluded. The ratio is a reasonable first proxy; the rest of the paper's results lean on it, so the gaps carry over.

**Claims affected.** A-02, C-01, C-03, C-04, C-05, C-06, E-01.

**What would close it.** Patterns of the films at 600, 630, 650, 670, 700 and 750 °C; the ratio recomputed from background-subtracted integrated areas; the skill's code.

## Topic 2: Substrate temperature and run order

**What the paper does.** Temperature is the only variable, on a 10 °C grid from 200 to 750 °C, one film per temperature in 18 sequential runs, with a fixed deposition time of 1.5 h and fixed power and gas (p. 12). The measurement and accuracy of the substrate temperature are not stated.

**What standard practice requires.** The substrate temperature is calibrated against the film position, because the microstructure of sputtered coatings depends strongly on substrate temperature (zone models; shown for metal coatings, not for LiCoO2) [C-008 (abstract opened in Phase 7)]; sequential campaigns repeat one condition to separate drift from effect.

**Assessment.** Gap. The window is 40 °C wide and the threshold bracket 20 °C, which is small against typical setpoint-to-substrate offsets. The order of the runs is confounded with the temperature groups: five of six plateau runs (iterations 2–9) precede all window runs (10–17). The one later plateau run (750 °C, iteration 14) is 6.4 above the earlier plateau mean, so a drift of that order cannot be excluded; it is smaller than the 22 difference between window and plateau. A drift of the Li-rich target (the target is Li1.2CoOx) over a campaign is possible but not examined. The deposition parameters are otherwise specified clearly.

**Claims affected.** C-04, C-05, C-06, E-03.

**What would close it.** The temperature calibration; a repeated film at one plateau and one window temperature in randomised order.

## Topic 3: SEM image analysis

**What the paper does.** A pixel size of 5.0 nm; a generated skill gives bright-area fraction, particle count and equivalent diameter from a brightness threshold (Fig. 2a, 2c). Said to agree with a manual analysis (p. 5), not shown.

**What standard practice requires.** Fixed and reported imaging settings; a stated, tested threshold; checks of sensitivity to the threshold and to charging, since the film is an insulator on sapphire [C-009 (unverified judgement)].

**Assessment.** Gap. Accelerating voltage, detector, contrast and brightness settings, and the threshold are not stated; no sensitivity analysis. The descriptors are internally consistent (Fig. 2c against the Notes: 6.4 %, 4.6 %, 6.3 %, 263 particles, 128, 49). They separate 250–320 °C from 400–630 °C films but not ordered from failed films (F-01).

**Claims affected.** B-02, F-01, F-02, F-03, E-01, E-02.

**What would close it.** Imaging conditions, the threshold, a sensitivity test, and composition (EDS) of the bright features.

## Topic 4: Evaluation design for an agent campaign

**What the paper does.** One campaign of 18 runs, one material, one controlled variable, one model (GPT-5.5). No repeat, no verify-only or falsify-only schedule, no non-LLM baseline under the same budget; the authors state that a matched comparison with BO was precluded (p. 10).

**What standard practice requires.** Agent studies with non-deterministic models are repeated: the paper's own cited source reports "significant run-to-run variability" [C-001]. A claim that a component helps needs an ablation or baseline under the same budget.

**Assessment.** Gap for the claims of efficacy (D-02, D-04, F-01, E-05); sound as a single worked demonstration, which is how the paper presents most of the Results.

**Claims affected.** D-02, D-04, E-05, F-01, G-01.

**What would close it.** Several campaigns per condition, with a BO or space-filling baseline, scored on the number of runs to reach a fixed ratio.

## Topic 5: Prediction, judgement and the understanding document

**What the paper does.** The agent commits to a numerical prediction before each run, which is logged; after the run it judges supported or refuted by a category (success or failure), with no numerical tolerance (p. 12). The understanding is rewritten each iteration. Every prompt and response is logged; three of 18 records and four versions of the understanding are reproduced.

**What standard practice requires.** Pre-registration of predictions is good practice; the success criterion should be defined numerically and the judge independent of the proposer [rule: P-7].

**Assessment.** Sound in parts: committing to predictions before measuring and publishing all 18 rows of Table S1, including three refuted ones, makes the record checkable. Gaps: the judge is the proposer; the criterion is undefined (a prediction of 2.0 against a measured 0.001 is "failure" and supported); "supported" for deviations of up to a factor of 2000 (D-07); the falsify rule is not applied to iteration 14 (D-01); 15 of 18 records are not shown.

**Claims affected.** D-01, D-07, D-08, C-02.

**What would close it.** A numerical success threshold fixed in advance and a count of supported/refuted judgements under it; the full logs.

## Topic 6: Replication, uncertainty and statistics

**What the paper does.** No uncertainty on any ratio, temperature or fraction; each condition once; the Discussion says differences in the window "may lie within run-to-run variation" (p. 10).

**What standard practice requires.** An uncertainty on each headline quantity and a repeat at the optimum [JCGM 100 as in the core card C-UNCERTAINTY].

**Assessment.** Gap (stated by the authors for the window; not for the window-versus-plateau difference). The campaign's own scatter among nominally similar films (window sd 3.0, plateau sd 3.0 on a mean of 58 and 36) gives an indication, from different temperatures, of about 5–8 %. The size of the window-plateau difference (22) is large compared with that, which is why the main qualitative finding is plausible despite the missing repeats.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Three repeats at 670 and 720 °C.

## Topic 7: Consistency between sections and techniques

**What the paper does.** Counts, temperatures and ratios agree between the Results, Table S1, Fig. 2b, Fig. 3 and the Notes (recomputed; 15/3, 61.6 at 670 °C, bright fractions). Discrepancies found: the factor-of-eight statement of the Table S1 caption against the table (D-07); the falsify rule against iteration 14; the Note's four-region list against the main text's (E-03); the displayed 600 °C pattern against its table value (C-03). No duplicated panels were seen: SEM insets (400, 670, 730 °C) differ, and Fig. 3 is a replot of Table S1 data with the agent's regions.

**Assessment.** Mostly consistent; the discrepancies are in the points named, of which one (C-03) touches a result.

**Claims affected.** C-03, D-01, D-07, E-03.

**What would close it.** Corrections of the caption and rule; the pattern and the skill output for the 600 °C film.

## Topic 8: Availability of data and code

**What the paper does.** "The data and code for this study are available on request to the corresponding author." (p. 13). The Supplementary Information reproduces Table S1, four versions of the understanding and three iteration records.

**What standard practice requires.** Data in a repository with an identifier [FAIR principles, core card C-AVAILABILITY].

**Assessment.** Gap. The raw patterns, SEM images, skill code, prompts and the logs on which the claims about the agent's reasoning rest are not deposited; several claims here (C-03, B-02, D-08, F-01) could be settled by them.

**Claims affected.** B-02, C-01, C-03, D-08, F-01, G-01.

**What would close it.** Deposit of the raw data, the skills, the prompts and the per-iteration logs.

## Topic 9: What is done well

The deposition and instrument parameters are given completely enough to repeat (p. 12). All 18 outcomes are listed, including the three predictions that were refuted. The authors state the main limitations: one variable, one material, single visits, no matched BO comparison, skills checked only by self-test, and the LLM's judgements (p. 10). The agent's records show the predicted values before the outcome, which makes the claim that predictions were committed in advance checkable from the logs once released. The discovery that 650 °C, far from the agent's prior, gives the highest ratio is shown in the table and in Fig. 2b whatever the interpretation.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | B-01; Topic 1, 8 |
| P-3 | Uncertainty on headline quantities | departs | C-04, C-05; Topic 6 |
| P-4 | Uncertainty carried through | not applicable | no derived quantity with a propagated uncertainty |
| P-5 | Calibration described | departs | A-01; Topic 2 |
| P-6 | Control comparison | departs | D-02; Topic 4 |
| P-7 | Protection against expectation | departs | D-07; Topic 5 |
| P-8 | Alternatives tested | departs | E-01, E-02, E-04; Topic 3 |
| P-9 | Every processing step described | departs | A-02, B-01; Topic 1 |
| P-10 | Unprocessed data shown | departs | C-03, C-04; Topic 1 |
| P-11 | Robustness to processing choices | not enough detail to tell | B-02, B-03; Topic 3 |
| P-12 | Evidence in proportion to the claim | departs | D-02, E-05 |
| P-13 | Independent lines of evidence | departs | C-01, E-01, F-01 |
| P-14 | Conclusions matched to results | departs | E-01, E-02, E-05 |
| P-15 | Values beyond limits | not enough detail to tell | C-03 (the floor of 0.001) |
| P-16 | Same samples and values everywhere | complies | C-02, D-03, D-06; Topic 7 |
| P-17 | Numbers recomputable | departs | D-07 |
| P-18 | Figures show what the text says | departs | C-03, F-03 |
| P-19 | Separate measurements, separate data | complies | Topic 7 |
| P-20 | Sample size, unit of replication | departs | C-04, C-05; Topic 6 |
| P-21 | Effect sizes with uncertainty | departs | C-05, C-06 |
| P-22 | Analysis choices disclosed | departs | D-08 |
| P-23 | Scatter fits the measurement | not enough detail to tell | C-05; Topic 6 |
| P-24 | Ratio definition and validation | departs | A-02; Topic 1 |
| P-25 | Overlapping reflections excluded | departs | C-03; Topic 1 |
| P-26 | Temperature calibration and drift | departs | C-04, C-05; Topic 2 |
| P-27 | SEM conditions and threshold | departs | F-01; Topic 3 |
| P-28 | Campaign replicates | departs | D-02; Topic 4 |
| P-29 | Baseline or ablation | departs | D-02, D-04; Topic 4 |

## Effect on verdicts

No verdict changed.
