# Review of "Constraining the Superconducting Gap of Monolayer FeSe/SrTiO3 via Statistical Analysis and Tip-Height-Dependent Tunneling Spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.03978v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses 0.3 K tunneling spectroscopy on monolayer FeSe/SrTiO3, with the tip height varied, to argue that the superconducting gap lies between 6 and 13 meV. The measurements are informative: conductance is near zero within a few mV, the decay rate rises to about twice its high-bias value near zero bias, and low-bias conductance sits at defects. The gap interval does not follow (C-03). The paper's own decay-rate curve is near 2 only within about ±2.5 mV and is about 1.2 at 4–6 mV, the 6 and 13 meV boundaries are not features of the data, and a κ near 1 cannot set an upper bound on a gap. The Supporting Information, on which several robustness claims rest, was not available.

**In plain language.** The authors try to measure the energy needed to break electron pairs in an atomically thin superconductor. Their data show that very little current flows at very low energies. They do not show that the value must lie in the range they quote.

## 2. What the paper establishes

- A U-shaped suppression with many weak features at 0.3 K, without a single clear pair of coherence peaks (A-02, A-04, A-06).
- κ/κN close to or below 1 above 13 mV, consistent with single-electron tunneling (B-04, B-09).
- The Andreev scaling relation and the principle that height dependence separates processes (B-02, B-03).
- Low-energy conductance confined to defects, and extended conductance from about 7 mV (D-01, D-02).
- Literature gap values are reported correctly for the sources opened (A-08).

Method strengths: many-bias, many-height spectroscopy at 0.3 K; a planned temperature, electron-temperature and noise check (data not supplied); a clearly defined correlation analysis.

## 3. Main problems

### 3.1 Critical

#### I-1: The gap interval of 6–13 meV is not derived from the data (C-03)

κ(V) has no quantified feature at 6 or 13 mV; κ is near 1 through much of 6–12 mV and about 1.15 at 5 mV, so κ ≈ 1 does not mean "above the gap". Features near ±15.5 mV, assigned to gaps in earlier work [C-002, C-003], are not excluded. A model of G(V) and κ(V) with candidate gap functions that rejects values outside the interval would resolve this.

### 3.2 Major

#### I-2: The decay-rate curve does not show Andreev dominance up to 6 meV (B-05, B-06, B-07)

Read from the vector curve of Fig. 2b, κ/κN exceeds 1.8 only for about ±2.3 mV; it dips to 1.07 near +2.8 mV (1.28 near -2.7 mV), recovers to about 1.7 near ±3.5 mV, and is 1.1–1.3 at 4.5–6 mV (median 1.18 for 4–6 mV). The text says it is nearly constant at about 2. In the authors' favour, κ/κN is above 1.5, mostly Andreev, up to about ±4 mV apart from the dips; it is not so from 4 to 6 mV. Dips at conductance peaks can occur with higher-order Andreev processes [C-007], but the paper does not discuss them. A digitised re-fit of Fig. 2a, assuming equally spaced heights, gives 1.5–2.2 near zero depending on which curves are fitted. The closest spectra are at about 0.34 G0, where higher-order terms can matter [C-006], and the in-gap conductance is about 30 times below a single-channel s-wave estimate [C-010] (the gap narrows roughly as 1/N for N channels); suppression of lowest-order Andreev reflection is one possibility (hypothesis, not tested).

#### I-3: The mixed-process regime and the energy scales lack uncertainties and a criterion (B-08, C-04)

From 6 to 13 mV κ/κN is about 1.0–1.16, comparable in size to the deficit (down to 0.8) seen above 13 mV. The faint error bars there are smaller than the excess but undefined. The boundaries are drawn as lines with no stated rule, and carry no uncertainty.

#### I-4: A full gap with a 6 meV minimum is stated more strongly than shown (C-01, C-02)

The 0.3 K spectrum is at zero only within about ±3.5 mV and has a peak at ±4.5 mV. A full gap with a low-energy scale of roughly 3.5–6 meV is supported.

#### I-5: The anticorrelation is not separated from a set-point effect (D-05)

Constant-current stabilisation can force pixels with extra low-bias weight to show less conductance elsewhere [C-009]. The map stabilisation is not stated and no normalised or set-point-varied control is shown. The anticorrelation is about as strong against 13–18 mV as against 6–13 mV, so it is not specific to the gap-edge region.

#### I-6: The method is not yet demonstrated to constrain a gap (E-01)

No test on a known gap or simulated data. The claim holds as: height-dependent spectroscopy is a useful complementary probe.

## 4. Minor and cosmetic points

- Bulk Tc is given as ~6 K with "more than an order of magnitude"; the cited source reports 8 K [C-011] (A-01).
- The 4.2 K curve has shoulders, not prominent peaks, near ±9 mV (A-05).
- Maps do not single out 6 meV (D-03); anticorrelation is weak over most of the region (D-04, block medians -0.02 to -0.11); "positive correlations" in the gap-edge region do not hold for separated positive-bias pairs (D-06).
- Supporting Information is missing, so film quality, noise/thermal analysis, exponential fits and reproducibility cannot be judged (A-03, A-07, B-01, B-10).
- The dashed lines in Fig. 2 sit at about ±13.9 mV, while the text and caption give 13 (C-04).
- Map rows in Fig. 3b are not labelled by bias sign.
- The faint error bars in Fig. 2b are not defined.

## 6. References

The opened sources ([2], [20], [22], [26], [29]–[32], [37]) broadly support their uses; [2] gives 8 K for the bulk Tc, not ~6 K. [28] and [36] were not read. The method references also show that κ depends on coupling and gap symmetry, which the paper does not apply to its reading (it defers quantitative analysis, p.7). A set-point reference [C-009] would be expected.

## 7. Methods

Sound: height-dependent spectroscopy design; direct imaging of defect states. Gaps: heights, fit window, noise floor and κN not given; junction transparency and pairing symmetry not treated; map stabilisation not stated; no data or code; Supporting Information absent.

## 8. What would settle the open questions

1. (Smallest set for I-1) Joint modelling of G(V) and κ(V) for candidate gap functions, with stated uncertainties and a criterion for the bounds.
2. Post the heights, raw I-V-z data, noise floor and Figs. S1–S8.
3. Repeat κ(V) restricted to weak coupling (GN well below 0.1 G0, where signal allows) and above Tc.
4. Recompute map correlations with a different set-point or normalised conductance.
5. Test the analysis on a superconductor of known gap (Pb, already used for calibration).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: Andreev-dominated below 6 meV | established in part |
| B-08: mixed tunneling 6–13 meV | established in part |
| B-09: quasiparticle tunneling above 13 meV | established |
| C-02: full gap, minimum about 6 meV | established in part |
| C-03: gap between 6 and 13 meV | not established |
| D-01: defect-localised below 6 meV | established |
| D-02: extended at higher energy | established |
| E-01: statistical analysis as a general approach | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc enhancement | 1 | Partially Supported | Cosmetic | Medium |
| A-02 | Square Se lattice | 1 | Supported | none | Medium |
| A-03 | Film quality and doping | 1 | Cannot Evaluate | Minor | High |
| A-04 | No clear coherence peaks | 1 | Supported | none | Medium |
| A-05 | Peaks in the 4.2 K spectrum | 1 | Partially Supported | Minor | High |
| A-06 | Fine structure at 0.3 K | 1 | Supported | none | Medium |
| A-07 | Features are not noise | 2 | Cannot Evaluate | Minor | High |
| A-08 | Literature gap ranges | 1 | Supported | none | Medium |
| B-01 | Exponential tip-height dependence | 1 | Cannot Evaluate | Minor | Medium |
| B-02 | Andreev scaling in weak transmission | 1 | Supported | none | High |
| B-03 | Method separates processes | 1 | Supported | none | High |
| B-04 | κ near unity above 13 meV | 1 | Supported | none | Medium |
| B-05 | Rise to nearly two | 2 | Partially Supported | Major | High |
| B-06 | κ constant near two below the gap | 2 | Contradicted | Major | High |
| B-07 | Andreev-dominated below 6 meV | 2 | Partially Supported | Major | Medium |
| B-08 | Mixed tunneling 6–13 meV | 2 | Partially Supported | Major | Medium |
| B-09 | Quasiparticle tunneling above 13 meV | 1 | Supported | none | Medium |
| B-10 | Reproducibility of the κ scales | 2 | Cannot Evaluate | Minor | High |
| C-01 | No quasiparticle states below 6 meV | 2 | Partially Supported | Major | High |
| C-02 | Fully open gap, minimum about 6 meV | 2 | Partially Supported | Major | Medium |
| C-03 | Gap lies between 6 and 13 meV | 2 | Unsupported | Critical | Medium |
| C-04 | Scales without peak assignment | 2 | Partially Supported | Major | Medium |
| D-01 | Defect-localized conductance below 6 meV | 1 | Supported | none | Medium |
| D-02 | Extended conductance at higher energy | 1 | Supported | none | High |
| D-03 | Maps support a 6 meV minimum scale | 2 | Partially Supported | Minor | Medium |
| D-04 | Pronounced anticorrelation | 2 | Partially Supported | Minor | Medium |
| D-05 | Redistribution by defect states | 2 | Unsupported | Major | Medium |
| D-06 | Positive correlations in the gap-edge region | 2 | Partially Supported | Minor | Medium |
| E-01 | Statistical analysis as a general approach | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2016 [26] | full_text | confirmed |
| C-002 | Fan et al. 2015 [20] | full_text | confirmed |
| C-003 | Zhang et al. 2020 [22] | full_text | confirmed |
| C-004 | Ko et al. 2021 [29] | full_text | confirmed |
| C-005 | Ko et al. 2022 [30] | full_text | confirmed |
| C-006 | Maksymovych et al. [31] | full_text | confirmed |
| C-007 | Ko et al. 2023 [32] | full_text | confirmed |
| C-008 | Sukhachov et al. 2023 [37] | full_text | confirmed |
| C-009 | Macdonald et al. 2016 | full_text | confirmed |
| C-010 | Beenakker, review of N–S transport | full_text | confirmed |
| C-011 | Hsu et al. 2008 [2] | abstract | confirmed |

## Appendix C: Limits of this review

- Supporting Information (Figs. S1–S8) not available.
- No raw data: values are read from the figures; Fig. 2 from vector paths, Fig. 3d by inverting its colour map.
- Heights in Fig. 2a unknown; the re-fit assumes equal spacing and is indicative only.
- [28], [36] and most background references not read. Preprint copies were used for journal articles.
- Verification: one identifier (for [22]) was wrong in the draft and has been corrected.
- Set-point size estimate assumes the maps used the Fig. 3a stabilisation.
