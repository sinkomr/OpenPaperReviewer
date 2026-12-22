# Review of "Agent-authored deposition recipes for X-ray multilayer mirrors: schema-bound LLM control of a magnetron sputtering system with reflectivity-verified outcomes"

| | |
|---|---|
| Paper | arXiv:2609.12796, v2 |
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

The paper reports that a language-model agent wrote and ran sputtering recipes for a 30-bilayer Ru/C mirror (target period 6.85 nm) through a tiered tool bridge. The measured periods hold up: they reproduce from the plotted Bragg peaks. The first recipe missed by 20%, and two feedback steps brought single specimens to 2.26% and 0.79%. What is weaker is the explanation. The second improvement is not resolved above scatter with one specimen per recipe, which is the one Major finding. Two Minor points matter for interpretation: the cause of the 20% miss is not isolated (the paper says its planned control is missing), and the agent's dead-time model is not determined by the data and fails for Ru. No finding is Critical.

**In plain language.** An AI program wrote the instructions for a machine that coats very thin alternating layers. Its first coatings came out 20% too thick per layer pair; after it was told the measured thicknesses, later ones came close to target. The measurements look right. Why the first attempt missed, and whether the second adjustment really helped, is not yet shown.

## 2. What the paper establishes

- The bridge, tiers and division of human and agent actions are described in detail (A-01, A-03), on the authors' account.
- Mean periods of 8.254, 8.191, 6.695 and 6.796 nm for four specimens (C-01, C-04, C-05, D-03). A refraction-corrected fit to peak positions read from Fig. 5a (Cu K-alpha assumed) gives 8.256, 6.700 and 6.815 nm for runs 2, 4, 5; run 3's curve is not shown.
- The first offset is reproducible between two specimens and is mainly excess carbon (C-02, C-03).
- A separate single Ru film supports the finding that the 19.7 nm buffer came out near 13 nm (C-07, D-06).
- Both corrected specimens show eight Bragg orders, as the reference did (C-06).
- The metric and threshold are stated with a rationale, the missing control is stated, and the scope claim is narrow (B-03, B-04, B-05, F-05).
- Sixteen logged problems are tabulated (E-03); archive spread figures recompute (B-01); the agent retried the repeated fault pause (E-05); cited numbers checked are correct (F-02, F-03, F-04). No counterexample to the priority statement was found in a limited search (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The second improvement is not resolved above scatter (D-04)

2.26% to 0.79% is a change of 0.10 nm. The paper's own yardsticks are 0.8% (one replicate pair), 1.7% (three historical runs) and a 1.6-1.9% drift within each stack. Each corrected recipe has one specimen. The longer Ru dwell and higher Γ of run 5 support the direction, but at run 4's effective rates the dwell change predicts +0.18 nm against +0.10 observed, so something else moved by a comparable amount. The narrower statement established is that both corrected specimens fell within 3%, the second closer to target. Repeats of both recipes would settle it.

## 4. Minor and cosmetic points

- The cause of the 20% initial error is not isolated (B-02). The well-posedness check shows that the historical constants reproduce the April-May reference, from which they were derived, not that the chamber still delivered those rates. Dwells within 1% of the reference's gave periods 20% larger, with Ru thinner (1.19 against 1.47 nm) and C thicker (about 7.0 against 5.4 nm). Chamber drift, a software or settings difference, and a recipe setting that differs from the reference (some parameter names are silently ignored, S1) are all open. The paper states that the human-written control is missing (Sec. 6).
- The rate and dead-time model is not supported for Ru (D-01). thickness = r(t - t0) has three unknowns and the fits used hold one bilayer dwell per material; t0 = 6.07 s follows from holding the Ru rate near its recorded value. It predicts 1.47 nm of Ru where 1.29 nm was measured (13% short) and 19.7 nm for the single film where 12.82 nm was measured (35% short). Carbon fits, but also fits with no dead time (0.0525 nm/s, within 0.9%). The period correction stands as an outcome.
- The mirrors drift by 1.6-1.9% through the stack, above the 1% tolerance stated in Sec. 2.1, and the 3% pass level (0.21 nm) is twice the 0.1 nm level of the Abstract. This is not discussed (C-05 note, B-05).
- Run 4 passes by 0.05 nm (C-04).
- Measurement files appear to be attached inside the agent's writable project, so "could alter neither" is not shown for them; scores come from the authors' fits (A-04).
- The capability bound covers API commands; several process limits are operator rules (A-02).
- The profiler screen would have held back runs 4 and 5 and was overridden; disclosed only in Table S4 (B-06).
- "The remaining deficit of 2.3% was in Ru" is a net period figure; the Ru layer was 13% short (D-02).
- The Ru source "fallen a third" holds for long films; multilayer layers were 19-31% short (D-05).
- "Every multilayer execution ran every step" omits the aborted run 1 and stopped emulator run (E-01).
- Whether report errors ever entered a recipe cannot be checked (E-02).
- Sec. 7.4 puts two defects in the bridge; Table S3 lists three (E-04).
- No XRR wavelength, instrument, layer parameters or uncertainties are given.
- The reference's within-stack variation is given as 1.1% (S6.1) and 1.0% (S6.6).

## 6. References

[11], [21] and the preprint version of [25] support the statements checked against them. [23], [24], [7], [9], [10] were read by abstract (full text of [7] was retrieved and searched). [13] was read by abstract; [12] was not read beyond its record and a one-line summary. A reader might expect the overview arXiv:2608.29309 alongside [21].

## 7. Methods

Sound: peak-position periods; a tested refusal scope; logged amendments and a decision table; an independent single-film check. Gaps: no concurrent control; fit parameters and uncertainties absent; one bilayer dwell per material behind a two-parameter-per-material rule; no replicates at corrected recipes; recipes and logs not public.

## 8. What would settle the open questions

For the Major issue: item 3. Items 1-2 would settle the two main Minor points.

1. Deposit the human-written recipe in the current software alongside an agent recipe.
2. Single Ru and C films at three or more dwell times in one session.
3. Two or three repeats of the run 4 and run 5 recipes.
4. Publish recipes, instructions, logs, curves and fit files.
5. Report all fitted layer parameters with uncertainties, wavelength and instrument.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: agent authored and submitted native recipes | established |
| B-04: 3% threshold fixed before deposition | established |
| C-01: 20% error on the calibration as given | established |
| C-04: 2.26% after one iteration | established |
| C-05: 0.79% after a second | established |
| D-03: difference fell 20% to 2.26% to 0.79% | established |
| E-03: sixteen failure modes identified | established |
| F-05: result bounded to period, pair, chamber | established |

"Established" for A-01 and B-04 rests partly on the authors' private record (confidence Medium).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Agent authored and submitted native recipes | 2 | Supported | none | Medium |
| A-02 | Capability bounded by construction | 1 | Partially Supported | Minor | High |
| A-03 | Scope confines the calibration record | 1 | Supported | none | Medium |
| A-04 | Agent could not alter its scoring measurements | 1 | Partially Supported | Minor | Medium |
| B-01 | Archive defects and replicate spread | 1 | Supported | none | Medium |
| B-02 | Task well-posed from the constants | 2 | Partially Supported | Minor | High |
| B-03 | Missing human-written control | 1 | Supported | none | High |
| B-04 | Acceptance threshold fixed in advance | 1 | Supported | none | Medium |
| B-05 | Threshold no tighter than reproducibility | 1 | Supported | none | High |
| B-06 | Profiler screen before reflectometry | 1 | Partially Supported | Minor | High |
| C-01 | Twenty percent error on the calibration as given | 2 | Supported | none | High |
| C-02 | Excess was carbon | 2 | Supported | none | Medium |
| C-03 | Error was systematic | 1 | Supported | none | High |
| C-04 | First correction passes at 2.26% | 2 | Supported | none | High |
| C-05 | Second correction reaches 0.79% | 2 | Supported | none | High |
| C-06 | Bragg orders match the reference | 1 | Supported | none | High |
| C-07 | Buffer is 13 nm, not 19.7 | 2 | Supported | none | Medium |
| D-01 | Agent rate and dead-time model | 2 | Partially Supported | Minor | High |
| D-02 | Carbon accurate, deficit in Ru | 2 | Partially Supported | Minor | High |
| D-03 | Difference fell through two iterations | 2 | Supported | none | High |
| D-04 | Second correction reduced the residual | 2 | Unsupported | Major | Medium |
| D-05 | Ru source rate had fallen a third | 2 | Partially Supported | Minor | Medium |
| D-06 | Gamma shortfall from Ru | 1 | Supported | none | Medium |
| E-01 | Every multilayer execution completed | 1 | Partially Supported | Minor | High |
| E-02 | Inaccuracies never entered a recipe | 2 | Cannot Evaluate | Minor | High |
| E-03 | Sixteen failure modes identified | 1 | Supported | none | Medium |
| E-04 | Breakdown of defects by component | 1 | Partially Supported | Cosmetic | High |
| E-05 | Retry at repeated fault pause | 1 | Supported | none | Medium |
| F-01 | First native recipe authoring with structural score | 2 | Supported | none | Low |
| F-02 | Trapped-ion adversarial campaign numbers | 1 | Supported | none | High |
| F-03 | Cited ALD agent converges undersaturated | 1 | Supported | none | High |
| F-04 | Sputtering epitaxy comparison | 1 | Supported | none | Medium |
| F-05 | Result bounded to the case observed | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | arXiv:2606.27231 | full_text | confirmed |
| C-002 | arXiv:2601.09980 | full_text | confirmed |
| C-003 | arXiv:2602.22531 | full_text | confirmed |
| C-004 | arXiv:2506.05999 | abstract | confirmed |
| C-005 | doi:10.1063/5.0159406 | abstract | confirmed |
| C-006 | doi:10.1038/s41524-025-01805-0 | full_text | confirmed |
| C-007 | doi:10.1107/S1600576724001031 | abstract | confirmed |
| C-008 | doi:10.1016/j.softx.2020.100528 | abstract | confirmed |
| C-009 | arXiv:2608.29309 | full_text | corrected |
| C-011 | doi:10.59161/JCGM100-2008E | metadata | unverified |
| C-012 | doi:10.1038/sdata.2016.18 | metadata | unverified |
| C-013 | doi:10.1039/D6DD00177G | metadata | unverified |
| C-014 | doi:10.1002/sstr.202500173 | abstract | confirmed |

## Appendix C: Limits of this review

- Recipes, instructions, session records, process logs, notebook items and the data CSVs were not available.
- The XRR wavelength is not stated; Cu K-alpha was assumed for the independent peak fit. Peak positions were read from a figure (about ±0.02° in 2θ).
- Run 3 and run 6 curves are not shown.
- [12] was not opened beyond its record; [13], [23], [24] read by abstract; [1], [17], [27]-[29] not checked.
- The priority statement was tested by a short web search only.
