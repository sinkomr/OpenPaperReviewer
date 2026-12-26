# Review of "Bridging ambient- and high-pressure superconductivity in La2LnNi2O7 films"

| | |
|---|---|
| Paper | arXiv:2608.17745v1 |
| Notices on the paper | none found (arXiv page; Crossref record of the published version, doi:10.1038/s41563-026-02695-3) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1; the published Nature Materials version was not opened.

## 1. Summary

The paper reports ambient-pressure superconductivity in strained La2LnNi2O7 films, pulsed-field transport on a La2SmNi2O7 film, and cubic-anvil measurements to 20 GPa on Sm and Nd films. The ambient results and the field data largely stand. The headline pressure result stands only in a narrower form (B-01, E-01): the onset of a resistive downturn rises to 67 K (Sm) and 73 K (Nd) at 16 GPa, but the main part of the Sm transition moves down, from a derivative peak near 35 K to near 20 K, and no zero-resistance temperature or field response is given under pressure. The link between onset Tc and the resistivity exponent holds under pressure only from about 4 GPa (F-03), and the fall of Tc with Ln substitution is not isolated as an effect of compression (B-03).

**In plain language.** The films superconduct near 41 K without pressure. Squeezing them makes part of the electrical resistance start to fall at a higher temperature, but in one of the two films much of the fall then happens at a lower temperature than before. So "pressure raises Tc to about 70 K" is true only for where the drop begins. Some explanations drawn from the data need more evidence.

## 2. What the paper establishes

- Epitaxially locked, layered La2SmNi2O7 films about 4 nm thick, with Sm favouring the layer between bilayers (A-01, A-02), and an ozone anneal that turns an insulating film into a superconducting one (A-03).
- Onset 41 K and zero resistance near 6 K for La2SmNi2O7 (B-01), and R_H that changes with the c-axis length across seven compositions (B-04).
- At 59 T, a low-temperature resistivity close to T^1.9 in that film (C-01, C-02), from a pulsed-field dataset covering both field orientations.
- Across the five superconducting compositions, higher onset goes with a smaller resistivity exponent (C-05).
- DFT trends for La3Ni2O7 with lattice constants (F-04, F-05).
- Methods done well: two compositions under pressure up to 20 GPa in a cubic-anvil cell with a liquid medium, derivative curves shown at every pressure, and fit exponents given in two windows at ambient pressure.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The pressure-enhanced Tc is an onset, not the transition as a whole (E-01)

Derivative peaks marked in ED Fig. 6 (read ±3 K) for Sm are 35, 38, 34 and 28 K at 0, 1, 4 and 8 GPa, then 23, 21 and 20 K as the lower feature; the upper feature, 46-60 K, is weaker or comparable. For Nd the main peak rises from 36 K to about 51 K at 8 GPa, then falls to about 45 K with a shoulder above. The abstract's 67-73 K are onsets of gradual downturns, without a stated criterion or field test under pressure; resistance comes close to zero only far below them. The data support a rising upper onset and, for Nd up to 8 GPa, a rising bulk of the transition. They do not show that the film's Tc as a whole reaches 67-73 K. Resolve with zero-resistance, midpoint and onset temperatures at each pressure and the field or current response of each step.

#### I-2: The exponent-Tc relation under pressure holds only from about 4 GPa (F-03)

From 4 to 20 GPa both films follow it (at 16 GPa, Sm α = 1.49 and Nd 1.17). From 0 to 4 GPa onsets rise while the exponent also rises on net (Sm 1.66 to 1.81, Nd 1.49 to 1.64). The single fit window (70-120 K, 73-120 K for two Nd curves) starts at or near the upper onset, where rounding can lower α, and no uncertainties are given. The paper notes that the range can affect α (p. 9) but not the low-pressure exception. Resolve with fits from a higher starting temperature, with uncertainties.

#### I-3: The Ln series does not isolate lattice compression (B-03, A-04)

Onset falls broadly from Pr to Eu/Dy as c shrinks, but La, with the largest c, does not superconduct. Oxygen content is not measured; the same anneal lowers c for Eu and raises it for Sm and Nd (ED Fig. 1c); in-plane constants are reported for Sm only. The paper names these confounders (pp. 5-6), yet the abstract and Methods attribute the change to compression. Resolve with oxygen and cation analysis and replicate films.

## 4. Minor and cosmetic points

- **Cuprate comparison (C-03, Contradicted).** The study of non-superconducting La1.7Sr0.3CuO4 opened here reports a highly correlated Fermi liquid, with A about 2.5 nΩ·cm/K² and A/γ0² about five times the Kadowaki-Woods value [C-001], so comparable A cannot imply weak correlation. The paper's cited source could not be read beyond an abstract on the Hall effect [C-007]. No conclusion rests on the sentence.
- **Earlier pressure work (F-01, Contradicted).** The statement that no experiment had examined pressure evolution is outdated: ref. 51, acknowledged in the closing Note, reports onset up to 61.5 K at 9 GPa in strained films on the same substrate (preprint version) [C-002]. Revise and compare.
- **Film and bulk (E-08).** Values agree near 12-15 GPa, but at 8 GPa bulk La2PrNi2O7 has onset near 22 K [C-004] against 54 K in the Sm film.
- **c/a trend (E-09).** Two films and La3Ni2O7 films on other substrates [C-003] cannot isolate c/a; the paper leaves this to future work (p. 9).
- **Pairing (E-07, C-04).** A higher onset does not show stronger pairing; the bosonic-pairing remark is not supported by resistivity.
- **Exponent under pressure (E-04).** The Sm exponent only reaches 1.49 at 16 GPa, far from unity.
- Eu shows only a marginal downturn (B-02). The R_H threshold equals the Dy value and La is an exception (B-05); the d-band reading is not tested (B-06).
- 86 T is an extrapolation with no fit expression (D-01). The ratios 2.26 and 1.39 T/K imply Tc = 38 K, not stated (D-02). A 4 nm film gives a (1−T/Tc)^1/2 law from orbital effects too (D-03).
- Nd resistivity rises from 0 to 1 GPa (E-02); no decompression data (E-03); Nd two-step is a shoulder (E-05); Tc_high and Tc_low lack a criterion (E-06).
- The a-axis compression is about 3.4 %, not 4-5 % (F-02). La3Ni2O7 comparison does not isolate composition (F-06).
- "µ0 is vacuum permittivity" (p. 7) should read permeability. Ref. 6 prints ref. 4's volume and pages; ref. 25's first author is "Zhou" in the record, "Zhuo" in the paper. ED Fig. 2 caption refers to panel a for the red line that is in panel c. Y is listed among lanthanides.

## 6. References

Refs 24, 18 support their use; ref. 31 and ref. 4 in part; ref. 51 supports the Note but not the introduction; ref. 26 could not be read beyond its abstract. Nakamae et al. was brought in by the review. Refs 1 and 17 and the other background references were checked only by record or not at all.

## 7. Methods

Sm structural characterization and the pulsed-field dataset are sound. The series lacks composition and oxygen data; Tc under pressure lacks a stated criterion; fits lack uncertainties and, under pressure, a second window; pressure calibration and reversibility are not described; one film per composition; data only on request. The uncertainty and data-sharing points follow [C-010] and [C-011]; the fit-window and replication points are judgement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Onset, midpoint and zero-resistance temperatures at every pressure, with field or current dependence of each step (I-1).
2. Exponent fits with uncertainties from windows well above each onset (I-2).
3. Oxygen and cation analysis and replicates for the Ln series (I-3).
4. Among the minor points: films of one composition at several c/a under pressure (E-09), a Kadowaki-Woods estimate (C-03) and a comparison with ref. 51 (F-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ambient onset 41 K | established |
| C-02: normal state tends toward T² | established |
| E-01: Tc enhanced to 67-73 K at 16 GPa | established in part |
| B-03: Ln-substitution compression lowers Tc | established in part |
| F-03: Tc tracks exponent in both cases | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | coherent bilayer film | 1 | Supported | none | High |
| A-02 | Sm site preference | 1 | Supported | none | Medium |
| A-03 | ozone annealing | 1 | Supported | none | High |
| A-04 | c-axis as chemical pressure | 2 | Unsupported | Major | Medium |
| B-01 | ambient onset | 1 | Supported | none | High |
| B-02 | superconductivity across the series | 2 | Partially Supported | Minor | High |
| B-03 | Ln substitution lowers Tc | 2 | Partially Supported | Major | High |
| B-04 | Hall coefficient against c | 2 | Supported | none | High |
| B-05 | R_H threshold | 2 | Partially Supported | Minor | High |
| B-06 | hole-like d band | 2 | Unsupported | Minor | Medium |
| C-01 | power law at 59 T | 2 | Supported | none | Medium |
| C-02 | tends toward T2 | 2 | Supported | none | Medium |
| C-03 | weakly correlated transport | 2 | Contradicted | Minor | Medium |
| C-04 | bosonic-fluctuation pairing | 3 | Unsupported | Minor | Medium |
| C-05 | exponent and Tc across Ln | 2 | Supported | none | Medium |
| D-01 | upper critical fields | 2 | Partially Supported | Minor | Medium |
| D-02 | quasi-two-dimensionality | 2 | Partially Supported | Minor | Medium |
| D-03 | paramagnetic pair breaking | 2 | Unsupported | Minor | Medium |
| E-01 | Tc enhanced to 67-73 K | 2 | Partially Supported | Major | High |
| E-02 | resistivity falls with pressure | 1 | Partially Supported | Minor | High |
| E-03 | no severe damage | 1 | Partially Supported | Minor | Medium |
| E-04 | exponent approaches unity | 2 | Partially Supported | Minor | High |
| E-05 | two-step transitions | 2 | Partially Supported | Minor | High |
| E-06 | Tc_high and Tc_low trends | 2 | Partially Supported | Minor | Medium |
| E-07 | squeezing enhances pairing | 2 | Unsupported | Minor | Medium |
| E-08 | coincidence with bulk | 2 | Partially Supported | Minor | Medium |
| E-09 | c/a trend under pressure | 2 | Unsupported | Minor | Medium |
| F-01 | no prior pressure study | 2 | Contradicted | Minor | High |
| F-02 | compression of both axes | 1 | Partially Supported | Minor | High |
| F-03 | Tc and transport exponent in both cases | 2 | Partially Supported | Major | High |
| F-04 | DFT trends | 1 | Supported | none | Medium |
| F-05 | Fermi surface change | 2 | Supported | none | Medium |
| F-06 | two-step origin | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nakamae et al., cond-mat/0212283 | full_text | corrected |
| C-002 | Li et al., arXiv:2507.10399 (ref. 51) | full_text | confirmed |
| C-003 | Osada et al., arXiv:2506.15319 (ref. 31) | full_text | confirmed |
| C-004 | Wang et al., arXiv:2407.05681 (ref. 4) | full_text | confirmed |
| C-005 | Li et al., arXiv:2501.14584 (ref. 24) | full_text | confirmed |
| C-006 | Zhou et al., arXiv:2412.16622 (ref. 18) | full_text | confirmed |
| C-007 | Hwang et al. (ref. 26) | abstract | unverified |
| C-008 | Liu et al., arXiv:2501.08022 (ref. 19) | full_text | confirmed |
| C-009 | Wang et al., arXiv:2504.16372 (ref. 22) | full_text | confirmed |
| C-010 | JCGM 100:2008 | full_text | corrected |
| C-011 | Wilkinson et al. 2016 | full_text | confirmed |

## Appendix C: Limits of this review

- The published version was not read (publisher page HTTP 503).
- Values read from plots carry about ±1 K (Fig. 4a) to ±3 K (derivative peaks).
- Sources were read as preprints; ref. 26 only as an abstract; ref. 17 not opened.
- Raw data are not available; DFT results were not reproduced.
- Ad hoc checklist items P-19 and P-21 have no verified benchmark.
