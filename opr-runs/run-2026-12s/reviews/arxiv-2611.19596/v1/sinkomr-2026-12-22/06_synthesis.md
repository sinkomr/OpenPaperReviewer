# Review of "Scaling laws in machine learning on non-ideal experimental data enable inverse design of radiative-cooling coatings"

| | |
|---|---|
| Paper | arXiv:2611.19596v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a pipetting robot that cast and optically measured 11,520 pigment-polymer coating spots, then trained three neural models on 10 to 10,000 of them. The dataset and the steady fall of model error with training size are shown. The stronger readings are shown only in part. The "scaling law" rests on four sizes, with no reported repeats and no described test set; design quality improves from small to large training sets but not beyond 1,000 for the diffusion model; and radiative-cooling performance is never measured. No finding makes a headline claim fail outright. The most important gap is that the learning-curve analysis lacks a stated held-out set, repeats and a baseline.

**In plain language.** A robot made thousands of small paint spots and a computer learned how recipe relates to the light each spot absorbs. Giving the computer more examples made it better. How reliably this can be turned into a forecast is not yet shown. Whether the designed paints would cool anything was not tested.

## 2. What the paper establishes

- An automated platform made and measured 11,520 spots over nine settings at close to 1,000 per day (A-01, A-02).
- Parameter predictions tighten with more data for most parameters, casting speed being the clear exception (C-01), and the diffusion model is less accurate than the direct inverse network at every size (C-09).
- The designed coatings do not beat the best spot already in the dataset, and the visible band is where they miss most (D-05, D-06). Both are stated in the paper.
- The top diffusion-model recipes agree on little solvent and much polymer solution (E-04).
- Designed coatings were actually cast and measured, and their thickness estimate is consistent with the recipes (D-07). Pigment sizes and the 6 um target choice are as stated (B-01, D-01).
- Cited computational scaling studies report what they are cited for (F-01); the one opened thickness source agrees in part (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The learning-curve evidence is thinner than the scaling statements (C-02, C-04, C-06)

Each curve has four points with no reported repeats, and the test set is not described (Sec. 4.7). Four spots share each mixture, so a split by spot could leak composition. A refit of the printed and plotted values gives exponents of 0.206, 0.194 and 0.195 with standard errors of 0.004, 0.010 and 0.023; the diffusion-model slope falls from about 0.26 in the first decade to 0.11 in the last. Casting speed is essentially unpredictable, which puts a floor of order 0.03 under the nine-parameter mean (calculation, assuming uniform speed values). No replicate coatings measure how noisy the data are. Resolution: a mixture-grouped held-out set, repeated draws, more sizes and a baseline.

#### I-2: The attribution to data alone and the forecasting use are not tested (C-05, C-08)

Three models with similar slopes do not show that architecture is unimportant; a published equivariant network changed its slope [C-002]. Data quality is never varied. No forecast is checked out of range and no cost is analysed. Fitting the first three diffusion-model points would predict about 0.075 at 10,000 samples, against 0.10 measured.

#### I-3: Design improvement is coarse and stops following the learning curves (D-02, D-03)

Inverse-network totals are 0.63, 0.33, 0.37, 0.30; diffusion-model totals are 0.51, 0.42, 0.28, 0.32, lower being better (Fig. 5c,e). The infrared term improves; the visible term does not. The diffusion-model total rises from 1,000 to 10,000, and at 10,000 it does not equal the sum of its two plotted components (0.318 against 0.300). The best designs miss the target by about twice as much as the best existing spot (0.15). The paper calls the trend "less smooth" because of variability, which no replicate measures. Resolution: replicated casts over several training draws, and baselines.

#### I-4: Radiative-cooling performance and emissivity are not measured (B-05, D-08)

The infrared signal is specular light through the coating and back off an aluminium film, with baselines subtracted using unstated parameters. It is not the emissivity of a coating in use. The visible measurement covers 0.5 to 0.9 um only, and designed coatings read about 0.2 "absorptivity" there; if that applied to all sunlight it would be of order 200 W/m2 absorbed (an assumption-laden estimate). Resolution: integrating-sphere solar reflectance and thermal emittance on the intended substrate, or a temperature test.

#### I-5: The diffusion model's diversity and parameter importance are overstated (E-02, E-03)

The ten selected recipes are close to one another, and no selection by cost or ease of fabrication is carried out. Violin widths have no units or ranges, and casting speed appears narrow although the paper finds it barely affects the spectrum. Resolution: a worked selection, and a sensitivity analysis with range-normalised distributions.

## 4. Minor and cosmetic points

- "High fidelity" has no threshold or baseline (D-04); the paper itself says the designs did not surpass the best existing spot.
- The exclusion rule's effect on training data is not stated (A-03); no SHAP results are shown (A-04).
- Power laws on experimental band gaps were reported in 2018, from compiled handbook data [C-006] (A-05).
- The 15 degree probe geometry does not exclude light returned via the mirror, and visible values go below zero (B-02).
- "DMAc peaks" lack a reference spectrum; several may be polymer bands, and the expected strong carbonyl band is not evident (B-03). The background reference pages for this could not be opened, so it is a point for an expert to check. The tape origin of the 1740 cm-1 band is untested (B-04).
- "Linear relationship" should read linear on log-log axes (C-03).
- Fig. 4 labels parameter errors "Absorptivity MAE", and one bar reads 0.18 where its height is 0.13 (C-07).
- Broader diffusion-model scatter at small sizes is not shown to be useful coverage (E-01); similar top recipes do not show few design directions exist (E-05).
- Dm and BaSO4 near 5 uL in Fig. 6a conflict with the 6.5 uL minimum and with Fig. 6b (E-06).
- The 50% porosity value could not be checked (F-03).

## 6. References

Of seven references read for, [7], [11] and [12] support their use; [35] and [50] support it in part; [33] and [36] could not be opened. Relevant uncited work: Zhang and Ling, npj Comput. Mater. 4, 25 (2018) [C-006].

## 7. Methods

The platform and the act of casting and measuring the designs are sound and clearly described. Gaps: parameter ranges and replicates; hemispherical optics; baseline parameters and raw spectra; test set, repeats and baselines for the learning curves; no data or code statement.

## 8. What would settle the open questions

1. Re-evaluate all models on a fixed mixture-grouped test set with repeated draws, more sizes and constant and nearest-neighbour baselines (I-1, I-2).
2. Cast designs and the best existing spot in replicate (I-3).
3. Measure solar reflectance (0.3 to 2.5 um) and thermal emittance of the designs (I-4).
4. State sampling ranges, candidate numbers and filtering, and show a selection example (I-5).
5. Release spectra, recipes, splits and code; show reference spectra for the band assignments.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: 11,520 coatings over nine parameters | established |
| C-02: all models show power-law scaling | established in part |
| C-04: exponents nearly identical | established in part |
| C-05: data, not architecture, governs performance | established in part |
| C-06: scaling persists in non-ideal experimental data | established in part |
| C-08: framework for forecasting return | established in part |
| D-02: larger datasets give spectra closer to target | established in part |
| D-08: inverse design of radiative-cooling coatings | established in part |
| E-02: selection among candidates by cost and ease | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | throughput | 1 | Supported | none | High |
| A-02 | 11,520 coatings over nine parameters | 2 | Supported | none | High |
| A-03 | non-ideality retained in training | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | WR and RV excluded after SHAP | 1 | Unsupported | Minor | High |
| A-05 | open question for experimental data | 2 | Partially Supported | Minor | Medium |
| B-01 | particle size below 1 um | 1 | Supported | none | High |
| B-02 | VIS probe sees only the coating | 1 | Unsupported | Minor | Medium |
| B-03 | DMAc peak assignment | 1 | Unsupported | Minor | Medium |
| B-04 | 5.75 um background from tape | 1 | Unsupported | Minor | Medium |
| B-05 | baseline-corrected spectrum used as emissivity | 2 | Partially Supported | Major | Medium |
| C-01 | predictions improve with D except DS | 1 | Supported | none | High |
| C-02 | power-law scaling in all models | 2 | Partially Supported | Major | High |
| C-03 | linear relationship wording | 1 | Contradicted | Cosmetic | High |
| C-04 | exponents nearly identical | 2 | Partially Supported | Major | High |
| C-05 | performance governed by data, not architecture | 2 | Partially Supported | Major | Medium |
| C-06 | scaling persists in non-ideal experimental data | 2 | Partially Supported | Major | Medium |
| C-07 | Fig. 4 MAE values | 1 | Partially Supported | Minor | High |
| C-08 | framework for forecasting return | 2 | Partially Supported | Major | Medium |
| C-09 | DM errors larger than Inverse NN | 1 | Supported | none | High |
| D-01 | 6 um target threshold | 1 | Supported | none | High |
| D-02 | larger datasets give spectra closer to target | 2 | Partially Supported | Major | High |
| D-03 | scaling translates into design | 2 | Partially Supported | Major | High |
| D-04 | high-fidelity reproduction of target | 2 | Unsupported | Minor | High |
| D-05 | designs do not surpass best sample | 1 | Supported | none | High |
| D-06 | mismatch largest in VIS | 1 | Supported | none | High |
| D-07 | thickness of designed coatings | 1 | Supported | none | Medium |
| D-08 | inverse design of radiative-cooling coatings | 2 | Partially Supported | Major | Medium |
| E-01 | DM mitigates mode collapse | 1 | Partially Supported | Minor | Medium |
| E-02 | selection among DM candidates | 2 | Partially Supported | Major | High |
| E-03 | violin width shows parameter constraint | 2 | Unsupported | Major | Medium |
| E-04 | convergence to low DMAc high PVDF | 1 | Supported | none | High |
| E-05 | limited number of design directions | 1 | Unsupported | Minor | Medium |
| E-06 | Fig. 6a values | 1 | Partially Supported | Minor | Medium |
| F-01 | scaling reported in computational materials science | 1 | Supported | none | High |
| F-02 | thickness of reported paints | 1 | Supported | none | Medium |
| F-03 | porosity 50% from [33] | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Merchant et al. 2023 | full_text | confirmed |
| C-002 | Batzner et al. 2022 | full_text | confirmed |
| C-003 | Ohnishi et al. 2025 | full_text | confirmed |
| C-005 | Hestness et al. 2017 | full_text | confirmed |
| C-006 | Zhang and Ling 2018 | full_text | confirmed |
| C-007 | Song et al. 2022 | full_text | confirmed |
| C-008 | Mandal et al. 2018 | none | unverified |
| C-009 | Li et al. 2021 | none | unverified |
| C-010 | Zhang et al., TabSyn | full_text | confirmed |
| C-011 | PVDF solvent study (PMC10007550) | full_text | confirmed |
| C-012 | NIST WebBook, DMAc spectrum | none | unverified |
| C-013 | Cai et al. 2017 | none | unverified |

## Appendix C: Limits of this review

- Hosts for NIST, RSC, IAS and some publishers were refused, so [33], [36], the DMAc reference spectrum and the PVDF band review were not read.
- No data or code is available; refits use values printed on figures.
- Values read from figures carry the stated reading uncertainties.
- The literature search for prior experimental learning curves was short.
