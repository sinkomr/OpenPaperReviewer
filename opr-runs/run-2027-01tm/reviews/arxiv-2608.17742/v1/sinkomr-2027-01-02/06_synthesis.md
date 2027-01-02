# Review of "Active learning molecular beam epitaxy of complex quantum materials"

| | |
|---|---|
| Paper | arXiv:2608.17742v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a random-forest, expected-improvement loop for MBE of Fe3Sn films: 17 earlier growths plus four guided ones. The growths and the scoring idea are reported, but the headline performance claims are not borne out by the paper's own figures. The "error halved" curve of Fig. 4(b) matches, point for point, the errors of the four individual samples Runs 18–21 shown in Fig. 4(a); it is not an average error measured as the model learned. Values read from Fig. 4(a) also show that the random forest predicts no better than the mean of the other samples. The optimum window, the feature ranking and the benchmark statement all rest on that model.

**In plain language.** A computer model was used to suggest how to grow a thin metal film. The graph said to show the model getting twice as accurate shows only how far off it was on four separate samples. Overall its guesses are no better than always guessing the average. The four suggested samples were not better than the best one made before.

## 2. What the paper establishes

- Fe3Sn-oriented films were grown on Pt(111)-buffered sapphire by a recipe used before, with the expected diffraction features in the one scan shown (A-01, A-04).
- A dataset of 17 earlier growths was extended by four (F-08).
- RHEED and XRD images were reduced to numbers, combined into one score (B-03; B-04 with reservations). Using several probes and automating their reduction is a sensible design.
- The Gaussian-process fit returned a constant, and the paper rightly identifies that as a collapsed fit (C-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The reported error reduction is not a learning curve (E-01, E-02, E-03)

Reading Fig. 4(a), predicted minus actual is +21.0, −13.3, −13.9 and +9.9 for Runs 18–21. Fig. 4(b), labelled "Mean Absolute Error" against growth iteration, reads 21.2, 13.3, 13.9 and 10.1. Each point is therefore one sample's error, not a mean. The Fig. 4(a) values are leave-one-out errors; the paper calls Fig. 4(b) the "absolute prediction error" tracked over the iterations and does not say how it was computed for Runs 18–20. Either way the four errors belong to four different samples, so the fall from 21 to 10 does not show that the model improved. The claim that the error was halved, the explanation of the Run 18 value as deliberate exploration, and the proof of protection against local optima are not established. What would resolve it: refit using only data available before each run and evaluate on a fixed held-out set.

![Fig. 4 of the paper: parity plot and "Mean Absolute Error" against growth iteration](figures/fig4.png)

*What to look at: the vertical distances of the four stars from the dashed line in (a) equal the four values in (b). From Fig. 4 of Bollampally et al., arXiv:2608.17742v1, CC BY 4.0; cropped.*

#### I-2: The surrogate shows no predictive skill, so the feature ranking is unsupported (D-05, C-05, C-06, C-07, C-01, C-04, C-08, D-07, D-08)

From the 21 pairs in Fig. 4(a): random-forest MAE 10.19 (paper: 10.16); predicting each sample by the mean of the other 20 gives 9.92; R² = −0.16; correlation 0.12. The paired bootstrap interval for the MAE difference is −2.1 to +2.9, so the data do not separate the forest from the mean in either direction. The best film (84.8) is predicted 63.5 while films scoring 48 and 53 are predicted 68–69. The parity points therefore do not cluster on the diagonal, and regimes cannot be told apart. The paper's own numbers also give GPR the lower error (9.92); it says so and sets that fit aside as collapsed, so the stated rule "based on the lowest LOOCV" error needs only that qualification. The GPR's flat output is that same mean; sharp phase boundaries are one explanation, but large scatter or a degenerate kernel fit are others that were not excluded [C-011]. The importances 0.41/0.37/0.22 come from this model, carry no spread, and sum to one whether or not inputs matter [C-013]. Conclusions about temperature and substrate quality as "gatekeepers", and about robustness to flux, are therefore not established. "Thermodynamics constraints" named in the abstract are not described anywhere. What would resolve it: more data with replicates, a model that beats the mean with an interval, and permutation importance on held-out data.

#### I-3: The optimum growth window has not been measured (D-01, E-04, D-02, D-03, D-04)

The "Plateau of Success" is a region of high expected improvement, which marks where a model expects gain or is unsure, not where films are good. No growth in Fig. 3(b) lies between 3.50 and 4.10 W, so the starred 3.6 W point does not appear to have been grown. The best film (84.8, 3.50 W, flux near 0.8) does lie inside the box, but one film does not show a robust window. Matching scores between Figs. 4(a) and 3(b) places Runs 18–21 at 3.40–3.46 W, with scores 47.9, 75.7, 73.4 and 62.5, none above the earlier 84.8. At 3.40 W alone, scores run from 48 to 79; flux differs between these growths, partly outside the box, and is not paired with scores, so robustness is neither shown nor refuted. No sharp edge is measured: films from 4.10 to 5.41 W mostly score 65–75, with two near 53. The map's 17 "historical" circles appear to be all 21 growths minus four above the axis range. What would resolve it: a table of proposals and results, and replicated growths across the window with phase identification.

#### I-4: The benchmark claim has no comparison behind it (F-05)

No baseline (random, human, GP-based optimisation) is run on this material, 17 of 21 growths were chosen by people, and the four guided ones did not improve the best film. The cited run counts of 24, 35 and 44 [C-001, C-003, C-004] are for other materials and targets. A statement that this sets a new benchmark is not established. What would resolve it: repeated head-to-head campaigns to a stated film-quality target.

### 3.2 Major

#### I-5: The run-count comparison with prior work does not separate like from unlike (F-04)

The paper contrasts its 21 growths with 24 to 44 growths for SrRuO3 and SrTiO3 optimised "outside an active learning framework". The counts are right [C-001, C-003, C-004], but those studies also choose each growth from an updated model, their targets differ, and the present growth and characterisation are manual too. Resolution: compare on one task with one stopping criterion, or drop the contrast. A smaller correction: TiN, given as a single-element example, is a binary compound (F-03) [C-002].

#### I-6: What was modelled is unclear (B-04)

For Growth Iteration 7, Fig. 2(a) gives RHEED 71.45%, EDS 3.06 and XRD width 0.49°. Eqs. (1)–(3) then give 0.5·71.45 + 0.25·99.3 + 0.25·94.8 = 84.2, but the only point at 4.22 W in Fig. 3(b) is 71.5, equal to the RHEED score alone. Separately, the model comparison is said to use 17 growths, yet 10.16 is the N = 21 value of Fig. 4(a) and 9.92 is reproduced by the 21-sample mean predictor (C-02, minor). Resolution: publish the table and say which column and rows were used.

#### I-7: The contribution is narrower than stated (F-01)

An RF/EI suggestion step was used for four manually grown films; closed-loop autonomy and a benefit over baselines are not shown. Random-forest surrogates in materials optimisation are already benchmarked [C-011].

## 4. Minor and cosmetic points

- C-01, C-02: RF did not have the lowest error (the paper explains why GPR was set aside), and the comparison used 21 growths, not 17.
- F-03: TiN is not a single-element film; say that the cited closed-loop examples are simple films.
- A-02: the cited assessment supports a metastable high-temperature compound; the ≈100 K width was not located, and bulk limits do not bound growth at 100–215 °C.
- A-03: stated ranges (flux 0.5–1.2, power 3.0–4.7 W) exclude points shown at flux 1.27 and 0.47 and at 4.93 and 5.41 W.
- A-05, B-02, B-05: EDS tolerance not derived from a measurement; linewidth needs instrumental correction; heater power avoids pyrometry but not temperature variation.
- B-01, F-07: processing code and data not checked.
- D-06: no data for Sn desorption or Pt alloying; not found in the cited preprint's main text.
- D-09: a regression forest does not normally use Gini impurity; [39] proposes a permutation correction.
- F-02, F-06: motivation overstated; outlook not testable.
- Fig. 2(c) caption labels the Fe3Sn surface (111) while the reflection is (0002).
- The flux ratio is not defined; near 0.8 for 3:1 films at these temperatures it is unlikely to be an atomic arrival ratio (expert judgement, unverified).

## 6. References

[17], [19], [20] support the run counts but not the framing. [18] is a binary (TiN), not a single element; [24] is Ag deposited from an effusion cell onto glass, not epitaxial growth. [28] supports metastability. [33] could not be judged for Sn desorption and Pt alloying. [27] supports the recipe. [39] supports in part. [26] was confirmed as a record only.

## 7. Methods

Sound: an established growth recipe and three complementary characterisation probes. Gaps: no baseline or uncertainty in model validation; incomplete target definition; no optimisation trace; uncorrected importances; undefined flux calibration; no repeat growths; single-reflection phase identification.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1–3):

1. Release in the paper a table of all 21 growths: flux, power, substrate quality, sub-scores, total, and for Runs 18–21 the proposal made beforehand.
2. Report forward errors for each model against a mean predictor, with intervals.
3. Grow replicates at fixed conditions and across the proposed window, with XRD phase identification.
4. Compare against random or human selection over equal budgets.
5. Permutation importance, calibrated fluxes and temperatures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: closed-loop SMBO demonstrated for MBE | established in part |
| F-08: fewer than twenty initial growths | established |
| C-08: RF captures non-linear transitions and constraints, with EI | established in part |
| E-04: optimum window bounded by sharp transitions identified | not established |
| E-01: error halved to ≈10% in four iterations | not established |
| D-01: Plateau of Success | not established |
| D-05: temperature and substrate quality dominate | not established |
| F-05: new benchmark for data efficiency | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Substrate and growth method | 1 | Supported | none | Medium |
| A-02 | Fe3Sn stability window | 1 | Partially Supported | Minor | Medium |
| A-03 | Stated input ranges | 1 | Contradicted | Minor | High |
| A-04 | XRD reflection and linewidth | 1 | Supported | none | Medium |
| A-05 | EDS tolerance | 1 | Unsupported | Minor | Medium |
| B-01 | Automated metric extraction | 1 | Cannot Evaluate | Minor | Medium |
| B-02 | XRD width and domain size | 1 | Partially Supported | Minor | Medium |
| B-03 | RHEED streaks and morphology | 1 | Supported | none | Medium |
| B-04 | Holistic score | 2 | Partially Supported | Major | Medium |
| B-05 | Heater power as input | 1 | Partially Supported | Minor | Medium |
| C-01 | Selection by lowest error | 2 | Partially Supported | Minor | High |
| C-02 | Comparison on 17 samples | 2 | Contradicted | Minor | High |
| C-03 | GPR error is kernel collapse | 1 | Supported | none | High |
| C-04 | Why GPR flattened | 2 | Unsupported | Major | Medium |
| C-05 | RF maps the landscape | 2 | Contradicted | Major | High |
| C-06 | Parity plot clustering | 1 | Contradicted | Major | High |
| C-07 | Regimes distinguishable | 2 | Contradicted | Major | High |
| C-08 | RF plus EI framework | 2 | Partially Supported | Major | High |
| D-01 | Plateau of Success | 2 | Unsupported | Critical | Medium |
| D-02 | Quality robust in window | 2 | Unsupported | Major | Medium |
| D-03 | Human guidance to the plateau | 1 | Unsupported | Minor | Medium |
| D-04 | Loop will go to the plateau | 2 | Unsupported | Major | Medium |
| D-05 | Temperature and substrate dominate | 2 | Unsupported | Critical | High |
| D-06 | Low and high temperature failure modes | 2 | Unsupported | Minor | Medium |
| D-07 | Substrate cannot be compensated | 2 | Unsupported | Major | High |
| D-08 | Robust to flux fluctuations | 2 | Unsupported | Major | High |
| D-09 | Importance measure | 1 | Partially Supported | Minor | Medium |
| E-01 | Error halved | 2 | Unsupported | Critical | High |
| E-02 | Run 18 spike as exploration | 2 | Unsupported | Major | Medium |
| E-03 | Proof against local optima | 2 | Unsupported | Major | High |
| E-04 | Window bounded by sharp transitions | 2 | Unsupported | Critical | High |
| F-01 | SMBO protocol demonstrated | 2 | Partially Supported | Major | Medium |
| F-02 | Continuous BO struggles | 2 | Partially Supported | Minor | Medium |
| F-03 | Prior work is single-element | 2 | Partially Supported | Minor | Medium |
| F-04 | Run counts of prior BO | 2 | Partially Supported | Major | Medium |
| F-05 | New benchmark | 3 | Unsupported | Critical | High |
| F-06 | Paves the way | 1 | Unsupported | Minor | Medium |
| F-07 | Open data and code | 1 | Cannot Evaluate | Minor | Medium |
| F-08 | Small initial set | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wakabayashi et al. (doi:10.1063/1.5123019) | full_text | confirmed |
| C-002 | Ohkubo et al. (doi:10.1016/j.mtphys.2020.100296) | abstract | confirmed |
| C-003 | Wakabayashi et al. (doi:10.1038/s41524-022-00859-8) | full_text | confirmed |
| C-004 | Wakabayashi et al. (doi:10.1063/5.0132768) | full_text | confirmed |
| C-005 | Zheng et al. (doi:10.1038/s41524-025-01805-0) | full_text | corrected |
| C-006 | Shen et al. (doi:10.1038/s41524-022-00917-1) | full_text | confirmed |
| C-007 | Sankar et al. (doi:10.1038/s41467-025-67111-x) | full_text | confirmed |
| C-008 | Cheng et al. (doi:10.1063/5.0094257) | full_text | confirmed |
| C-009 | Altmann et al. (doi:10.1093/bioinformatics/btq134) | abstract | confirmed |
| C-010 | Hutter (doi:10.1007/978-3-642-25566-3_40) | metadata | unverified |
| C-011 | Liang et al. (doi:10.1038/s41524-021-00656-9) | full_text | confirmed |
| C-012 | Varoquaux (doi:10.1016/j.neuroimage.2017.06.061) | full_text | confirmed |
| C-013 | Strobl et al. (doi:10.1186/1471-2105-8-25) | abstract | confirmed |

## Appendix C: Limits of this review

- The authors' code and data repository was not opened: the request to add it to the session was refused. It could confirm or overturn the readings in I-1, I-2, I-3 and I-6.
- Scores, predictions and conditions were read from figures by pixel position or by eye (about ±0.3 score points in Fig. 4(a)); flux values per growth are not paired with scores in the paper.
- The random forest was not refitted.
- Sources were read as preprints, in relevant passages only, or as abstracts, as listed in Appendix B; [26] was not read.
- No supplementary material exists for the paper.
