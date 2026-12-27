# Review of "Ultrafast Imaging Reveals Energy Transport Anisotropy Grows from Bulk to Monolayer Black Phosphorus"

| | |
|---|---|
| Paper | arXiv:2611.17731, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

Citation verification: all. Sources were read as arXiv preprints, not the published versions.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images photoexcited carriers and excitons in one bulk and one monolayer region of encapsulated black phosphorus and reports that the armchair:zigzag diffusion anisotropy grows from bulk to monolayer, is smaller than the exciton dispersion implies, and is reduced by exciton-phonon scattering. The images do show faster spreading along one axis in both samples. They do not establish a change in the ratio: the quoted values are 6.6 ± 2.2 and 5.5 ± 0.8, the two samples are fitted with different models, and fitting both with the same straight line through the first point, using the widths printed in the SI, gives 6.5 for the monolayer and 7.6 for the bulk (with a free intercept, 9.1 and 8.8). With the same model and time window, the monolayer ratio is never the larger. This is the most important reason. The measured monolayer ratio also cannot be distinguished from the effective-mass ratio of 7.8.

**In plain language.** Light creates moving energy carriers in a layered material, and the paper films how fast they spread in two directions. Spreading is clearly faster one way than the other. The data are not precise enough to say that this difference gets stronger when the material is one layer thick, or why.

## 2. What the paper establishes

- Encapsulated bulk and monolayer samples were prepared and imaged with picosecond resolution (A-01, A-05, E-04).
- In bulk, the bright signal spreads several times faster along one axis than the other (B-07). Over the full record the armchair value, about 16-22 cm2/s, holds across the fit models tried here, though shorter windows give up to 30 (B-06).
- The monolayer signal also spreads faster along one axis in every fit window (C-06).
- Acoustic oscillations are seen in the integrated bulk signal (B-03).
- The computed exciton dispersion is strongly anisotropic, and scattering from the lowest exciton reaches larger momenta along zigzag (D-05, D-06).
- Methods done well: the SI prints every fitted frame with its width, and illustrates the masking method on a toy model (B-13). That openness made the checks below possible.

Also standing: A-02, A-03, C-02, C-07, D-14, E-03.

## 3. Main problems

### 3.1 Critical

#### I-1: The growth of anisotropy from bulk to monolayer is not shown (D-01, D-02, C-06, C-04)

Quoted ratios: 45.5/6.9 = 6.6 ± 2.2 (the text says 6.7) and 16.5/3.0 = 5.5 ± 0.8 (the abstract says 5.3). The difference is 1.1 ± 2.4. Bulk widths are fitted with a line plus sinusoid to 103 ps, monolayer widths with a line to 53 ps (SI S10, S13). With a line through the 1.5 ps point for both, the SI widths give bulk 17.0/2.2 = 7.6 and monolayer 45.5/7.0 = 6.5; with a free intercept, bulk 8.8 and monolayer 9.1. Matching the window as well:

| Window from 1.5 ps to | 5 | 10 | 22 | 34 | 53 |
|---|---|---|---|---|---|
| Bulk ratio | 3.1 | 3.2 | 4.3 | 5.6 | 6.7 |
| Monolayer ratio | 1.7 | 2.4 | 3.4 | 4.7 | 6.5 |

The authors could reply that the bulk widths oscillate (Fig. S9) and need the sinusoid, and that the text says only "moderately larger" (p. 4). The quoted values still overlap, and the title and abstract state an increase. The monolayer zigzag value runs from 27 to 7 cm2/s as noisy late frames are added. Both axes are larger in the monolayer (factors 2.8 and 2.3), so the armchair rise alone does not change the ratio. The SI's argument that the strong armchair signal helps fix the zigzag width is not shown (C-08, Minor).

![Monolayer widths and fitted values against fit window](figures/monolayer_fit_window.png)

*What to look at. The zigzag points level off after about 22 ps, so the fitted zigzag value and the ratio depend on the last delay included. Plot redrawn by this review from the widths printed in Figs. S14 and S15 of Hart et al., arXiv:2611.17731; fitted values (right) from lines through the 1.5 ps point; no data altered.*

Resolved by: one pipeline for both samples, several flakes, a fluence series, and an uncertainty on each ratio.

#### I-2: Neither the reduction below the dispersion anisotropy nor its cause is shown (D-03, D-04, E-06)

The paper's masses give 4.16/0.53 = 7.8, inside 6.6 ± 2.2, and it states no other dispersion-only prediction. The authors' best support is the simulation: its spread ratio of 2.46 squares to 6.1, below 7.8. That is a ratio after 100 fs from an 8 Å packet, not a fitted diffusivity ratio; ballistic thermal spreading alone would give about 2.8 (the square root of 7.8); and no run removes the anisotropic scattering. The quoted peak diffusivities (27 armchair against at most 2.2 zigzag) are not thermal averages and, at face value, give a ratio of 12 or more. The general statement that anisotropy cannot be inferred from dispersion may well be true, but this study does not show it.

Resolved by: a measured ratio with errors small enough to separate it from a stated dispersion-only prediction, and a thermally averaged calculation with and without the anisotropic scattering.

### 3.2 Major

#### I-3: Excitation density is unknown and, as stated, implausible (A-07)

36 mJ/cm2 at 630 nm is 1.1e17 photons/cm2, or about 6e14-6e15 excitons/cm2 for an assumed 0.5-5% absorbance, against about 2.7e15 atoms/cm2 and a low-temperature annihilation threshold near 6e12 /cm2 [C-006]. A µJ unit would give 6e11-6e12, which would largely remove the concern. No fluence series is shown, so annihilation and halo broadening [C-007] are not excluded.

#### I-4: Fitted diffusivities are less certain than quoted (B-06, B-08, C-03)

Over the full record, bulk D_ZZ is 1.8-3.5 cm2/s and the bulk ratio about 5.5-9, depending on the sinusoid term; shorter windows give larger D and smaller ratios. The monolayer armchair value rests on frames with signal near the noise after 16 ps.

#### I-5: Theory and experiment do not agree as described (D-07, D-08)

The 27 cm2/s is a peak at finite momentum. A thermal estimate with the paper's 25 fs and mass gives about 2 cm2/s, 20 times below 45.5.

#### I-6: The device conclusion goes beyond two regions (E-05)

One bulk spot and one monolayer region do not establish monolayers as the optimal geometry over thickness.

## 4. Minor and cosmetic points

- B-11, B-12: Fig. S12 gives heat diffusivities of 1.3 ± 0.2 cm2/s along armchair and 0.7 ± 0.1 along zigzag. This is the reverse of the p. 3 statement, and several times the 0.1-0.4 cm2/s, faster along zigzag, that p. 7 calls consistent [C-003] [C-004]. Both sentences need correcting; p. 4 already calls the heat fit order-of-magnitude only.
- A-04: the armchair axis is taken from the transport data and literature, not measured; the 90° series (Fig. S2), with an opposite-signed early signal, deserves explanation.
- D-11: the layer-dependence argument is offered as intuition and is not shown (ref 38 read as a preprint) [C-005].
- C-08: the shared peak is constrained; the zigzag width is not shown to be.
- A-06: 600/750 nm in the text, 630/730 nm in the SI.
- B-09: 5.3:1 should be 5.5:1.
- B-01, C-01: carrier and heat assignments not tested independently.
- B-02: the 15 ps decay is of a mixed-sign integrated signal.
- B-04, B-05: photoelastic mechanism untested; Fig. S3D covers only ±0.25 µm.
- B-10: ratio 1.9 ± 0.4 follows from the quoted errors.
- B-14, B-15: no convergence plot; 9 and 12.5 GHz are not the 49 GHz peak.
- C-05: 6.9 ± 2.1 against 3.0 ± 0.3.
- D-09: the 25 fs averaging is not shown. D-10: monolayer theory cannot validate bulk analysis.
- D-12: Liao et al. report about 1.3e4 cm2/s, not about 1300 [C-002].
- D-13: refs 50, 51 are theory and transistor papers; the microscopy was SEM; He is ambipolar.
- E-01, E-02, E-07: overstated background and outlook.

## 6. References

Refs 10 and 11 support their use [C-003] [C-004]. Ref 8 supports the values but not "hole transport" [C-001]. Ref 9 does not support the armchair value [C-002]. Refs 50 and 51 do not support theirs [C-011] [C-012]. Ref 38's preprint supports the dispersion but contains no few-layer series [C-005]; its published version was not read. Surrente et al. [C-006] was brought in by the review.

## 7. Methods

Sample protection is sound and fitted frames are shown. Gaps: different fit pipelines for the two samples, no window or fluence test, shape-only heat separation, one region per sample, no independent axis determination, no thermal average in the theory comparison, no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (1-3):

1. One analysis pipeline applied to both samples, with window and mask sensitivity and injection-recovery tests.
2. Several flakes and higher signal-to-noise monolayer data, with ratio uncertainties.
3. Thermally averaged exciton diffusivity tensor, with and without momentum-dependent scattering.
4. Corrected fluence, absorbed density, fluence series.
5. Second probe wavelength to separate heat; polarized Raman for axes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-04: both samples imaged | established |
| B-06: bulk diffusivities | established in part |
| C-06: monolayer ratio 6.7 | established in part |
| D-01: anisotropy grows | not established |
| D-02: driven by armchair exciton D | established in part |
| D-03: smaller than dispersion suggests | not established |
| D-04: attributed to phonon scattering | not established |
| E-05: monolayer optimal | established in part |
| E-06: dispersion insufficient | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | encapsulated flakes | 1 | Supported |  | High |
| A-02 | orthogonal regions | 1 | Supported |  | Medium |
| A-03 | excited signal out of phase | 1 | Supported |  | Medium |
| A-04 | armchair axis assignment | 2 | Partially Supported | Minor | Medium |
| A-05 | monolayer identification | 1 | Supported |  | Medium |
| A-06 | pump and probe wavelengths | 1 | Contradicted | Minor | High |
| A-07 | pump fluence | 1 | Unsupported | Major | Medium |
| B-01 | carrier and heat assignment | 2 | Partially Supported | Minor | Medium |
| B-02 | 15 ps decay | 1 | Partially Supported | Minor | Medium |
| B-03 | acoustic mode spectrum | 1 | Supported |  | Medium |
| B-04 | photoelastic mechanism | 2 | Unsupported | Minor | Medium |
| B-05 | spectra confined to spot | 1 | Unsupported | Minor | High |
| B-06 | bulk diffusivities | 2 | Partially Supported | Major | High |
| B-07 | faster antidiagonal spread | 1 | Supported |  | High |
| B-08 | bulk ratio 5.5 | 2 | Partially Supported | Major | High |
| B-09 | abstract value 5.3 | 1 | Contradicted | Minor | High |
| B-10 | bulk heat diffusivity | 2 | Partially Supported | Minor | Medium |
| B-11 | heat spreads faster along zigzag | 2 | Contradicted | Minor | High |
| B-12 | heat consistent with literature | 2 | Contradicted | Minor | High |
| B-13 | mask toy model | 1 | Supported |  | High |
| B-14 | convergence with exclusion | 1 | Unsupported | Minor | Medium |
| B-15 | oscillation frequencies match | 1 | Partially Supported | Minor | Medium |
| C-01 | monolayer contrast assignment | 2 | Partially Supported | Minor | Medium |
| C-02 | weak heat explained | 1 | Supported |  | Low |
| C-03 | monolayer armchair D | 2 | Partially Supported | Major | Medium |
| C-04 | monolayer zigzag D | 2 | Unsupported | Major | High |
| C-05 | zigzag comparable to bulk | 1 | Partially Supported | Minor | High |
| C-06 | monolayer ratio 6.7 | 2 | Partially Supported | Major | High |
| C-07 | heat not quantifiable | 1 | Supported |  | Medium |
| C-08 | 2D fit constrains zigzag | 2 | Partially Supported | Minor | Medium |
| D-01 | anisotropy grows with thinning | 2 | Unsupported | Critical | High |
| D-02 | growth driven by armchair exciton D | 2 | Partially Supported | Major | Medium |
| D-03 | smaller than dispersion predicts | 2 | Unsupported | Critical | Medium |
| D-04 | attribution to phonon scattering | 2 | Unsupported | Critical | Medium |
| D-05 | exciton masses | 1 | Supported |  | Medium |
| D-06 | scattering reaches larger Q along zigzag | 1 | Supported |  | Low |
| D-07 | armchair order-of-magnitude agreement | 2 | Unsupported | Major | High |
| D-08 | scattering sufficient | 2 | Unsupported | Major | High |
| D-09 | 25 fs relaxation time | 1 | Cannot Evaluate | Minor | Medium |
| D-10 | bulk strategy validated | 2 | Unsupported | Minor | High |
| D-11 | layer-dependence argument | 2 | Unsupported | Minor | Medium |
| D-12 | literature diffusivity range | 1 | Contradicted | Minor | High |
| D-13 | TEM and hole transport, refs 50 51 | 1 | Contradicted | Minor | High |
| D-14 | values lower than previous | 2 | Supported |  | High |
| E-01 | mobility background | 1 | Partially Supported | Minor | Medium |
| E-02 | stroboSCAT unique | 2 | Unsupported | Minor | Medium |
| E-03 | monolayer comparison lacking | 2 | Supported |  | Low |
| E-04 | both samples imaged | 1 | Supported |  | Medium |
| E-05 | monolayer optimal geometry | 2 | Partially Supported | Major | Medium |
| E-06 | dispersion insufficient | 2 | Unsupported | Critical | Medium |
| E-07 | device outlook | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He 2015 | full_text (preprint) | confirmed |
| C-002 | Liao 2017 | full_text (preprint) | confirmed |
| C-003 | Luo 2015 | full_text (preprint) | confirmed |
| C-004 | Jang 2015 | full_text (preprint) | confirmed |
| C-005 | Qiu 2021 | full_text (preprint) | confirmed (dispersion only) |
| C-006 | Surrente 2016 | full_text (preprint) | confirmed |
| C-007 | Kulig 2018 | full_text (preprint) | confirmed |
| C-008 | Ling 2015 | full_text (preprint) | confirmed |
| C-009 | Ge 2015 | full_text (preprint) | confirmed |
| C-010 | Weaver 2023 | full_text (preprint) | confirmed |
| C-011 | Qiao 2014 | full_text (preprint) | confirmed |
| C-012 | Liu 2014 | full_text (preprint) | confirmed |
| C-013 | Xia 2014 | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- Cited sources were read as arXiv preprints; published versions were not opened. The findings on D-12 and D-13 rest on preprints.
- Ref 38's published version could not be reached (browser check).
- Refits use widths transcribed from the SI figure titles, unweighted, not the raw images; they test the fit choices, not the width extraction.
- A few points plotted in Fig. S9 differ, by eye, from the widths printed in Figs. S7/S8; the refits give 16.5 cm2/s for bulk armchair as quoted, but 2.4-2.9 rather than 3.1 for zigzag at the same frequency.
- Image data and code are not available.
- The absorbance range used for the density estimate is an assumption.
- Novelty (E-03) rests on one web search. The search also returned the paper under review; no review of it was read.
