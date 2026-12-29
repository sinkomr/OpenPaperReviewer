# Review of "Evolution of anisotropy fields and Curie temperature in ultra-thin self-intercalated Fe5GeTe2 epitaxial films probed by multimode X-ray magnetic circular dichroism"

| | |
|---|---|
| Paper | arXiv:2612.29772, v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports XMCD on Fe5GeTe2 films 11, 6 and 5 nm thick. The measurements show an in-plane easy axis in all three, an anisotropy field HK that is about half as large at 5 nm (0.54 T against 1.15 to 1.18 T), and remanent ferromagnetism at 372.5 K in all three. The explanation of the HK drop is not established: the orbital-moment anisotropy values lack saturation correction and errors, their printed sign definition conflicts with the accompanying text, and their steps between samples do not track HK. Curie temperatures for the two thicker films are only lower bounds, the critical exponent of the thinnest film is not determined by the data, and several comparisons with earlier work do not match the cited sources as read.

**In plain language.** The films stay magnetic above about 100 °C, even the thinnest one. In the thinnest film it takes about half as much magnetic field to tip the magnetization out of the film plane. The paper's data do not show its reason for that change, so the reason is still unknown.

## 2. What the paper establishes

- All three films have an easy axis in or near the plane (C-01).
- HK is roughly halved at 5 nm (C-02); this is visible directly in the raw loops.
- All three films show remanence at a nominal 372.5 K (D-01).
- The normalized XMCD of the 5 nm film and the use of electron yield, not fluorescence yield, for sum rules are correctly reported (B-01, A-03); the moments are of the size found in earlier work (B-08); the stated caveat on the B and C Curie temperatures is right (D-04); the unit-cell counts are right (A-01).

Methods done well: two detection modes, two incidence angles, fluorescence yield for low-field loops.

## 3. Main problems

Labels: facts carry a source id; "review calculation" marks arithmetic done here; anything called likely is judgement.

### 3.1 Critical

#### I-1: The orbital-moment explanation of the HK drop is not established (C-07)

Three problems. First, the paper defines ΔmL = mL(normal) - mL(70°) and reports +0.06, -0.02, -0.05 µB at 11, 6 and 5 nm. Under Bruno's relation the easy axis has the larger orbital moment [C-001, C-002], so with that definition the predicted HK trend is the reverse of Table 1. The sentences after the formula use the opposite sign and are consistent with the data if the values are really mL(70°) - mL(normal). The order may be a misprint; without the normal-incidence spectra a reader cannot tell. Second, under either sign ΔmL changes by 0.08 µB from 11 to 6 nm while HK changes by 0.03 T, and by 0.03 µB from 6 to 5 nm while HK changes by 0.61 T; the paper absorbs the first step in an unquantified surface term. Third, the values themselves are not shown to be intrinsic (I-2). Review calculation: shape anisotropy gives µ0Ms of about 0.6 T, so the 5 nm film sits near the pure shape value and the 6 and 11 nm films carry about 0.5 T more; that extra in-plane term is lost, and its origin is not identified. **Would resolve it:** saturation-corrected angle-dependent sum rules with the dipole term and a stated sign, or an independent measurement of the anisotropy constants.

### 3.2 Major

#### I-2: Sum-rule quantities lack the corrections and errors needed to compare them (B-07, C-06)

Electron-yield saturation can change mL by more than 100 %, even its sign, for films of about 5 nm, depending on angle and thickness [C-003]. No correction, hole number, integration procedure or NI spectrum is given, and ΔmL has no uncertainty. The moment difference between 5 and 6 nm is about 1.1 times the combined quoted errors (review calculation). Fluorescence-yield peak ratios do show roughly 10 % less dichroism at 5 nm. **Would resolve it:** published spectra, corrections and error budget; replicate films.

#### I-3: Curie temperatures of the thicker films are not determined (D-02)

At 372.5 K the 6 and 11 nm films keep 30 to 37 % of their low-temperature remanence, so their TC is only bounded from below. "Nearly constant" across thickness is not shown. **Would resolve it:** data through the transition for all films.

#### I-4: The critical exponent and the 3D conclusion are not supported (D-05, D-06)

Review calculation on digitized Fig. 4b points: the log-log slope for 362.2 to 372.5 K changes from 0.26 to 0.90 as TC moves from 372.55 to 375 K. A free least-squares fit in that window gives β near 1.0, fitting better than any fixed 3D value. The quoted ±0.02 does not reflect this. **Would resolve it:** isotherm analysis with data above TC.

#### I-5: Self-intercalation is inferred, not shown, for these films (E-01)

No structural or composition data are given for the three films and there is no control. Earlier diffraction evidence is for 18 and 38 nm films [C-004]. That the same recipe keeps TC high at 5 nm is shown; that intercalation is the reason is a plausible inference. **Would resolve it:** structure of the 5 nm film.

## 4. Minor and cosmetic points

- The paper says the 6 and 11 nm HK values are half those of the films in ref. [43]. The preprint of [43] implies about 1.1 T at 50 K for its 12 nm film (from Keff and Ms), comparable to 1.15 to 1.18 T [C-005]. This rests on a plot reading of a preprint. The abstract and conclusion do not use the comparison (C-04).
- The 18 % moment reduction at 5 nm and its attribution purely to thickness are not established; PFY suggests about 10 % (B-06).
- TEY depth quoted as 5-10 nm is high: a 1/e depth of about 2 nm is quoted for metallic Fe, and the authors' earlier preprint gives 3-5 nm (A-02).
- PFY remanence does not rise from 6 to 11 nm (B-02).
- The oxide explanation for the 11 nm film is plausible but not quantified (B-03); ΔM = 0.15 µB is a difference between samples (B-04).
- Fig. 2 marks Fe oxide in sample A while the text says none is seen (B-05).
- Only the 38 nm HK is in the preprint of [58] (C-03); the graphene film of [62] has perpendicular anisotropy at low temperature (C-05).
- Fig. 4b gives about 32 %, not 50 %, for sample C (D-03).
- The β comparison inherits the unconstrained fit (D-07).
- The "13 percent" model number needs unstated inputs (D-08).
- Sample A's µB scale in Fig. 4b disagrees with Table 1 by about 16 % (D-09).
- TEY/PFY agreement does not hold for the 11 nm film (E-02).
- Thickness range of the earlier record is 18 and 38 nm, not 18-36 nm (E-03); the 2 nm TC from [43] could not be checked (E-04).
- Ref. [69] (Arrott 1957) does not supply the 3D Heisenberg exponent.
- "HK = -2|Keff|/µ0MS" has a sign error. Fig. 3 and 6 labels say TFY, the text PFY. The temperature of the Fig. 3 loops is not stated.
- Data availability, supplementary data and caption links are template text.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[63] and [68] support their use (abstract and preprint). [71] supports the bulk exponent. [58] supports in part (thicknesses, one HK value). [62] supports in part. [75] supports in part (not the printed sign order). [43] contradicts the factor-of-0.5 comparison, as read in its preprint. [69] does not support its use. [75] was read as an abstract only; its sign convention was confirmed in two later full texts.

## 7. Methods

Two detection modes and two geometries are sound choices. Gaps: no structure or composition of the measured films; uncorrected, undocumented sum rules; no comparison of HK with µ0Ms; the printed ΔmL sign order conflicts with the text; no data through the transition; no uncertainties on ΔmL or HK; no data deposit.

## 8. What would settle the open questions

1. Saturation-corrected NI and grazing sum rules, shown, with errors (smallest set for I-1, with item 2).
2. Magnetometry giving Ms and anisotropy constants for each film.
3. Structure and composition of each film.
4. Isotherms through TC.
5. Replicate films at each thickness.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: in-plane easy axis | established |
| C-02: HK drops about 50 % at 5 nm | established |
| D-01: TC above 370 K | established |
| B-07: 1.34 µB, slightly lower | established in part |
| D-02: TC nearly constant | established in part |
| E-01: intercalation preserves M and TC | established in part |
| C-07: HK drop driven by ΔmL | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Unit-cell count | 1 | Supported | none | High |
| A-02 | TEY probing depth | 1 | Partially Supported | Minor | Medium |
| A-03 | Sum rules on TEY only | 1 | Supported | none | Medium |
| B-01 | Normalized XMCD of sample A | 1 | Supported | none | High |
| B-02 | Trend of PFY XMCD with thickness | 1 | Partially Supported | Minor | High |
| B-03 | Oxide explains low TEY signal of the 11 nm film | 2 | Partially Supported | Minor | Medium |
| B-04 | Size of the underestimation | 2 | Unsupported | Minor | High |
| B-05 | No oxidation in sample A | 1 | Contradicted | Minor | High |
| B-06 | 18 % reduction is purely a thickness effect | 2 | Unsupported | Minor | Medium |
| B-07 | Effective moment of 1.34 µB at 5 nm, slightly lower | 2 | Partially Supported | Major | Medium |
| B-08 | Moments change little and lie in the literature range | 1 | Supported | none | Medium |
| C-01 | In-plane easy axis | 1 | Supported | none | High |
| C-02 | HK drops by about half at 5 nm | 2 | Supported | none | Medium |
| C-03 | Agreement with 38 and 18 nm films | 1 | Partially Supported | Minor | Medium |
| C-04 | HK half that of films without intercalation | 2 | Contradicted | Minor | Medium |
| C-05 | Very small HK on graphene | 1 | Partially Supported | Minor | Medium |
| C-06 | Orbital moment anisotropy values | 2 | Unsupported | Major | Medium |
| C-07 | HK drop driven by orbital moment anisotropy | 3 | Unsupported | Critical | Medium |
| D-01 | TC above 370 K in all films | 2 | Supported | none | Medium |
| D-02 | TC nearly thickness independent | 3 | Partially Supported | Major | High |
| D-03 | Remanence fractions at 372.5 K | 1 | Contradicted | Minor | High |
| D-04 | TC values for B and C are rough | 2 | Supported | none | High |
| D-05 | Fitted TC and β for sample A | 2 | Unsupported | Major | High |
| D-06 | Thinnest film behaves as 3D | 3 | Unsupported | Major | High |
| D-07 | β compared with other work | 2 | Unsupported | Minor | High |
| D-08 | Coordination model predicts a 13 % drop | 2 | Unsupported | Minor | High |
| D-09 | Scaling of remanence to µB | 1 | Partially Supported | Minor | Medium |
| E-01 | Self-intercalation preserves magnetization and TC | 3 | Partially Supported | Major | Medium |
| E-02 | TEY/PFY agreement shows homogeneity | 2 | Partially Supported | Minor | High |
| E-03 | Record TC in earlier work | 1 | Contradicted | Cosmetic | Medium |
| E-04 | TC of stoichiometric films | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Miura and Okabayashi, arXiv:2209.04070 | full_text | confirmed |
| C-002 | Ikeda et al., arXiv:1706.08183 | full_text | confirmed |
| C-003 | Nakajima et al. (1999) | abstract | confirmed |
| C-004 | Silinskas et al. [58], preprint | full_text | confirmed |
| C-005 | Ribeiro et al. [43], preprint | full_text | confirmed |
| C-006 | Lv et al. [62], preprint | full_text | confirmed |
| C-007 | Ruosi et al., arXiv:1310.5998 | full_text | confirmed |
| C-008 | Liu et al. [63] | abstract | confirmed |
| C-009 | Li et al. [71], preprint | full_text | confirmed |
| C-010 | Campostrini et al. [68], preprint | full_text | confirmed |
| C-011 | Arrott [69] | abstract | confirmed |
| C-012 | Bruno [75] | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of [43], [58], [62], [68], [71] were not opened; findings C-04 and C-03 rest on preprints.
- [43] published: publisher and HAL could not be read, so its 2 nm values are unchecked (E-04). [63] repository copy blocked. [75], [69], Nakajima: abstract only. [72], [28], [64] not opened.
- Values from Figs. 3, 4 and [43] Fig. 4 are read from plots; refits use digitized points, not the authors' data.
- The spin-orbit constant in the C-07 magnitude estimate is recalled and unchecked; the verdict does not depend on it.
- No raw data or supplementary material exists to check the sum-rule analysis.
