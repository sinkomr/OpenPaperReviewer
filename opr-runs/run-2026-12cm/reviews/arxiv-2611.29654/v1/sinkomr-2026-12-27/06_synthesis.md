# Review of "Elastic crumple pair potentials"

| | |
|---|---|
| Paper | arXiv:2611.29654 v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives two kinds of crumple pair in a bent polyester sheet through loops while measuring boundary force and tracking the crumple tips, and reads from the loops a non-monotonic "pair potential". The loops, jumps and bistability are well documented and reproduce from the deposited raw data. Two things limit the potential. First, its attraction or repulsion is the sign of the force after subtracting a chosen straight line that no measurement fixes, and with the paper's own rule the long-range repulsion does not appear on the unbinding branch of three of the four O-valley sheets. Second, the plotted O-valley energies are about ten times smaller than the integral of the paper's own force curves.

**In plain language.** Sharp creases in a thin sheet can snap between being close together and far apart, and the paper records this carefully. Whether the creases "push" or "pull" on each other depends on a correction the authors had to choose. The energy numbers for one of the two crease pairs look too small by a factor of ten.

## 2. What the paper establishes

- A working setup that measures boundary force and crumple positions together (A-02); displacement and distance traces reproduce from the deposit.
- Hysteretic, coincident jumps in force and separation, repeatable within a mounted sheet (B-01, B-05).
- S-ridge energies that reproduce, stated with a suitable caution that the data are inconclusive (C-03, C-06).
- A phenomenological energy with the O-valley fold topology, offered as qualitative (D-01).
- An alternate subtraction line that preserves the qualitative features (C-07), though it is a narrow test.
- A fair statement that little prior work addresses multiple crumples (A-01), bound S pairs moving together (D-03), and loop data useful for reduced models (D-05).
- Every processing step is described, alternatives including no subtraction are shown, and all plotted trials are deposited.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The sign of the interaction depends on the subtracted line and on the sheet (C-01, C-04, C-05)

The effective energy is the integral of F minus a line. On a stable O-valley branch D rises with u, so the slope of energy against D has the sign of F minus the line. The force itself is positive throughout, and with no subtraction the energy rises monotonically (Fig. 28). The paper says it does not know how much of the slope is background; its conclusions and abstract nevertheless state attraction and repulsion. The one alternative line, which preserves the pattern (C-07), also crosses the loop. Recomputed with the paper's rule, the mean subtracted force on the unbound branch (unbinding/binding) is −11/−35 mN for O7 trial 1, 0/−23 for O6 trial 1, +16/−10 for O18 and +6/−7 for O28 trial 1, against a stated noise of 8 mN [C-001]. Negative means repulsion; the binding branches do show it on every sheet, though within noise for O28. The S-ridge data are called inconclusive in the body, but the abstract's "pair potentials" includes them. What would resolve it: a measured background (a loop on the same mounted sheet without the pair) or a direct restoring-force probe at fixed boundary position.

#### I-2: O-valley energies are about ten times too small (C-02)

Fig. 20 integrates to about 21 µJ up to the jump, and Fig. 28 minus the subtracted line gives about 20 µJ, where Fig. 4B shows about 2.3 µJ. The deposited data give 22.5 µJ for O7 trial 1 [C-001]. Figs. 6–10 and 25 share the low scale; S-ridge values are correct. The curve shapes and the qualitative conclusions are unchanged by a common factor; the potential's magnitude, which a reduced model would use, is not. What would resolve it: corrected axes and the plotting script.

![Recomputed and published O-valley energy](figures/ovalley_energy.png)

*What to look at: the vertical scales. Left, cropped from Fig. 4B of Gimeno, Hamm and Hanna, arXiv:2611.29654v1; right, this review's integral of the deposited O7 trial 1 unbinding data.*

## 4. Minor and cosmetic points

- "Tens of microns" for boundary motion: Fig. 3 shows 180–680 µm (B-02).
- The data DOI on p.9, 10.5281/zenodo.18673738, resolves to an unrelated paper [C-011]; the data are at 10.5281/zenodo.18673839 [C-001].
- Alignment errors of 1–2 mm exceed the measured boundary travel; "half a percent" fits only the long sheet dimensions (A-03).
- Jump rates quoted as typical hold for the main-text sheets only (B-03).
- No paused-run trace supports the stability statement (B-04).
- The inference from figure 17 of [14] is not shown (C-08).
- The minimum in the unstable region is not special to the quartic: with E = U + U'²/(2c), it appears wherever folds exist (D-02).
- The background-relief mechanism is a model-based suggestion (D-04).
- The model comparison is qualitative, clear only for the O-valley, with no fitted parameter; a fit of one loop that predicts another would test it (D-01).
- The absolute crumple separation at D = 0, about 32–41 mm for O-valleys, is not stated.
- The deposited load-cell table applied directly gives O-valley forces about 0.12 N below Fig. 3A (methods, Topic 1).
- p.27: the S-ridge line "ends at us = 0.3" should read −0.3 (cosmetic).

## 6. References

[10], [17], [40], [18] and [19] support their use (the last two from abstracts). Zenodo DOIs are not covered by the record lookup and were checked from the Zenodo records. [14] supports its general use; its figure 17 could not be read. All 17 DOI records checked match.

## 7. Methods

Tracking, displacement and disclosure of processing are sound. Gaps: no measured background, the O-valley energy scale, unstated number of sheets and selection, no uncertainties on energies, an unreadable force conversion, and a wrong data DOI.

## 8. What would settle the open questions

1. A background measurement or a fixed-boundary probe of the restoring force at several separations (resolves I-1).
2. Corrected O-valley energies with the analysis script (resolves I-2).
3. A per-sheet table of jump positions, force drops and branch signs.
4. A quantitative model fit (optional, D-01).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: little prior work on multiple crumples | established |
| A-02: quasi-1D setup with force and tracking | established |
| B-01: coincident jumps | established |
| C-04: O-valley attraction, forbidden range, repulsion | established in part |
| C-05: non-monotonic pair potentials (abstract) | established in part |
| D-01: phenomenological energy reproduces observations | established (qualitatively) |
| D-05: input to reduced descriptions | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | little prior work | 2 | Supported | none | Medium |
| A-02 | setup | 1 | Supported | none | High |
| A-03 | alignment error | 1 | Partially Supported | Minor | High |
| B-01 | jumps | 2 | Supported | none | High |
| B-02 | tens of microns | 1 | Contradicted | Minor | High |
| B-03 | jump rates | 1 | Partially Supported | Minor | Medium |
| B-04 | paused state | 1 | Cannot Evaluate | Minor | High |
| B-05 | repeatability | 1 | Supported | none | High |
| C-01 | indirect pair potential | 3 | Partially Supported | Major | Medium |
| C-02 | O-valley energies | 2 | Contradicted | Major | High |
| C-03 | S-ridge energies | 2 | Supported | none | High |
| C-04 | O-valley attraction and repulsion | 3 | Partially Supported | Major | Medium |
| C-05 | abstract pair potentials | 3 | Partially Supported | Major | Medium |
| C-06 | S-ridge inconclusive | 2 | Supported | none | Medium |
| C-07 | alternate subtraction | 2 | Supported | none | High |
| C-08 | figure 17 inference | 2 | Cannot Evaluate | Minor | High |
| D-01 | model | 2 | Supported | none | Medium |
| D-02 | minimum in unstable region | 1 | Contradicted | Minor | High |
| D-03 | S pair moves as unit | 1 | Supported | none | Medium |
| D-04 | background relief | 2 | Unsupported | Minor | Medium |
| D-05 | value for reduced models | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gimeno et al., data record, Zenodo 18673839 | full_text | confirmed |
| C-002 | Hamm et al. 2004 | abstract | confirmed |
| C-003 | Boudaoud et al. 2000 | abstract | confirmed |
| C-004 | Walsh et al. 2011 | abstract | confirmed |
| C-005 | Hunt et al. 2020 | full_text | confirmed |
| C-006 | Xu and Virgin 2019 | abstract | confirmed |
| C-007 | Hutton et al. 2024 | full_text | confirmed |
| C-008 | Gimeno et al. 2026 | full_text | confirmed |
| C-009 | Aharoni and Sharon 2010 | abstract | confirmed |
| C-010 | Gimeno et al., video record, Zenodo 18673732 | full_text | confirmed |
| C-011 | Zenodo record 18673738 | full_text | confirmed |

## Appendix C: Limits of this review

- Every cited source was opened, several as abstracts only. Figure 17 of [14] was not seen; Boudaoud, Walsh, Xu, Aharoni and Hamm were read as abstracts.
- Videos V1, V4 and V5 were sampled as still frames; V2, V3, V6, V7 were not examined.
- The force conversion used here (load-cell table) does not reproduce the absolute O-valley force; comparisons rest on line-subtracted forces.
- The recomputation used this review's own smoothing and cut rules, so values differ slightly from the authors'.
- MATLAB fit objects in the deposit were not read.
