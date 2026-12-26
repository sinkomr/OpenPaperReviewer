# Review of "Engineering of titanium transition edge sensor wafers for the BA4-90/150 receiver of BICEP Array"

| | |
|---|---|
| Paper | arXiv:2608.26202v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the transition steepness α of 16 unreleased Ti TES designs (one control, 15 variants) on two wafers, to reduce loop gain in BICEP Array detectors. The measured spread is real as reported: median α runs from 26 to 670, three designs reach medians of 106 to 193 (α4, α16, α3) and two Au-bar designs reach 57 and 26. What does not hold as written is much of the explanation of why. The three designs with Au on top of the Ti, said to soften α, have medians above the control. The Al-first wafer has no unmodified control, so strain, proximity and stack order are not separated. The step from "α3 is about 2.8 times softer" to "α3 could satisfy requirements" has no noise or loop-gain budget behind it. α itself cannot be checked, because no R(T) curve, fit or evaluation point is given.

**In plain language.** The team made many versions of a very sensitive thermometer-like light sensor, trying to make its switch from superconducting to normal less abrupt. Several versions did become much less abrupt. The reasons offered for why are mostly untested, and one is at odds with the paper's own numbers. Whether the chosen version is good enough for the telescope has not yet been shown.

## 2. What the paper establishes

- Under one analysis procedure, median α differs by a factor of about 25 between designs, and by that factor within wafer 2 alone (D-01, E-01).
- α12 and α13 (Au bars under Ti) have the lowest fitted α, with every device in the lowest histogram bin (D-02).
- Among the medians, α4 (105.6) is closest to the target of 100 (D-04). Shrinking the Ti area (α2 to α4) lowers median α steadily on one wafer with a matched control.
- The α1 control is about 5.4 times above the target (A-02).
- Methods done well: every device's α is shown in histograms with medians and N, and the counts and medians agree with Table 1. Wafer 1 carries its own control.
- Standard relations used are sound (A-03, A-04, B-08, E-03), as are the r-constraint statement and the band choice (A-06; A-07 at low confidence).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The noise diagnosis that motivates the work is not shown (A-01)

No noise, loop-gain or NET data are given. The cited work [11], read as its arXiv preprint (v2), is about readout electronics: it reports about 9% NET improvement from faster multiplexing and does not mention TES loop gain. The published version could not be opened, so the citation itself is not judged wrong. The paper presents this as "the leading theory" (Sec. 1); as a stated hypothesis it stands, but its evidence is not given, so this is Major and not Critical. Resolved by the spectra and loop-gain estimates, or the passage in [11] that has them.

#### I-2: The design mechanisms are not supported, and one is contradicted (B-05, B-06, B-07, D-03)

- Au on top (α7, α8, α9): medians 670, 651, 591 against 541 for the control on the same wafer (Table 1). The text says this "softens α". Rank tests on counts read from Fig. 10 (this review, uncorrected) give p ≈ 0.05, 0.09, 0.44: no softening of the fitted α (without R(T) curves, a broadening the sigmoid fit misses cannot be excluded). The measured values stand; the mechanism as designed did not work, and the paper does not say so.
- Steps (α10, α11): no flat Al-first device exists. Six steps gave 658, two gave 502. α13, without extra steps, is lower (26) than α12, with them (57).
- α14-α16 against α7-α9: they are said to isolate stack order, but they differ in Au position, added step (by Sec. 2.2's own description), deposition order and wafer.
- So the attribution of the α12/α13 result to proximity plus strain plus Al-first order is open. This matters for the integrated wafer, because the wrong ingredient could be carried forward.

#### I-3: α cannot be reconstructed from what is shown (C-01)

No R(T) curve, fit function, evaluation point, bias current or exclusion rule. For a logistic transition, α = (T/w)(1 - R/R_n), so the same data give a factor of 9 between R/R_n = 0.1 and 0.9. At midpoint with T_c ≈ 0.51 K (this review's assumption), α = 541 means a 10-90% width of 2.1 mK and α = 26 means 42 mK. A two-step transition fitted by one sigmoid would give a misleading α. Ranking between designs survives if all were fitted alike; comparison with the design target of 100 depends on the definition.

#### I-4: From unreleased R(T) screening to a design that meets requirements (E-02)

α3 lowers median α by 2.8, while the control is 5.4 above target. The remaining factor of about 1.9 is assigned to a warmer focal plane, for which no data, bath temperature, optical load or required loop gain are given. Release changes stress and thermal path, and the operating current changes the transition. α3 remains a reasonable candidate to test, and the paper says released α3 and α4 arrays are being made, whose results will select the architecture (Sec. 5). The remaining gap is that "could satisfy requirements" rests on no stated budget.

## 4. Minor and cosmetic points

- Transfer of α from unreleased, unbiased devices to released detectors is not shown (B-02). The paper defers the architecture choice to released arrays (Sec. 5), so a caveat is enough.
- σ(r) "on the order of 0.001 by 2034" is not in the cited [9] (preprint), which gives about 0.006/2.5 ≈ 0.0024 for BICEP Array with delensing (A-05).
- 16 "modified" architectures are 15 plus a control (B-01). Fig. 1 scale bar "~310 mm" is evidently µm (B-09).
- The "within 17%" sweep agreement names no quantity and shows no up-sweep data; its explanation is untested (C-02, C-03).
- T_c 504-515 mK has no per-flavor values or uncertainty (C-04). R_n is said to be characterized but never given (C-05).
- Unsupported without data, though plausible: contact-share mechanism for size reduction, where length-dependent proximity effects are an alternative (B-03; Sadleir et al. 2010); G_int kept high (B-04); a lower limit on α (D-05); α3 easier to make than α4 (D-07).
- "Robust factor of three" is 2.8 from 9 devices (D-06).
- Bath-temperature experiments and arrays in fabrication cannot be evaluated (E-04, E-05).

## 6. References

[12] George et al. supports its use (preprint read). [5] supports its use. [9] supports delensing but not the 0.001/2034 figure (preprint). [11] could not be judged: the preprint lacks the statement. [10] and [13] had no open copy. Records of refs 1, 3, 4, 5, 9-13 match; 2, 6, 7, 8 were not checked. Ref. 7 cites a whole proceedings volume by its editors.

## 7. Methods

α extraction is under-described (gap). Same-wafer control is sound on wafer 1 and missing on wafer 2. Full distributions are shown (sound), with one wafer per stack and no intervals on medians (gap). Transfer to released, biased detectors is untested (gap, partly addressed by planned arrays). No data statement (gap).

## 8. What would settle the open questions

1. Representative R(T) curves with fits for every flavor, with R/R_n, current and exclusion rule. (Smallest set for the Major findings, with 2 and 3.)
2. Loop gain and noise on released α1, α3, α4 at the proposed bath temperature, against a stated requirement.
3. One Al-first wafer with a flat control, steps only, planarised Au under, and Au under with steps.
4. The loop-gain and noise analysis of fielded detectors behind the premise.
5. Per-flavor T_c and R_n with uncertainties; up-sweep medians.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: high loop gain aliases noise in existing receivers | not established (not evaluable from this paper) |
| D-01: α spans ~26 to ~670 | established |
| D-02: α12 and α13 lowest | established |
| D-04: α4 closest to target | established |
| E-01: α tunable over an order of magnitude | established |
| E-02: α3 could satisfy requirements | established in part (a candidate; requirement not shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High loop gain aliases noise in existing receivers | 2 | Cannot Evaluate | Major | Medium |
| A-02 | Design target and factor-of-five excess | 1 | Supported | none | Medium |
| A-03 | Loop gain and the two levers | 1 | Supported | none | Medium |
| A-04 | Steep transition drives aliased noise | 1 | Supported | none | Medium |
| A-05 | σ(r) goal by 2034 | 2 | Unsupported | Minor | Medium |
| A-06 | Best current constraint on r | 1 | Supported | none | Medium |
| A-07 | Band choice | 1 | Supported | none | Low |
| B-01 | Sixteen modified architectures | 1 | Partially Supported | Cosmetic | High |
| B-02 | Unreleased devices suffice to measure α | 2 | Partially Supported | Minor | Medium |
| B-03 | Size reduction shifts weight to the contacts | 2 | Unsupported | Minor | Medium |
| B-04 | Narrow contact keeps Gint high | 2 | Unsupported | Minor | Medium |
| B-05 | Au on top softens α | 2 | Contradicted | Major | Medium |
| B-06 | Steps strain the Ti and lower α | 2 | Unsupported | Major | High |
| B-07 | α14-α16 isolate stack order | 2 | Contradicted | Major | High |
| B-08 | Loop gain and time-constant separation | 1 | Supported | none | Medium |
| B-09 | Scale bar of Fig. 1 | 1 | Contradicted | Cosmetic | High |
| C-01 | α from a sigmoid fit | 2 | Cannot Evaluate | Major | High |
| C-02 | Sweep directions agree within 17% | 1 | Cannot Evaluate | Minor | High |
| C-03 | Cause of the sweep difference | 2 | Unsupported | Minor | Medium |
| C-04 | T_c band | 1 | Partially Supported | Minor | Medium |
| C-05 | T_c and R_n were characterized | 1 | Partially Supported | Minor | High |
| D-01 | α range | 1 | Supported | none | High |
| D-02 | α12 and α13 are lowest | 2 | Supported | none | Medium |
| D-03 | Proximity plus strain with Al-first is most effective | 2 | Unsupported | Major | High |
| D-04 | α4 is closest to target | 1 | Supported | none | High |
| D-05 | Too-low α not viable | 2 | Unsupported | Minor | Medium |
| D-06 | α3 gives a factor of three | 2 | Partially Supported | Minor | Medium |
| D-07 | α3 avoids α4's fabrication difficulty | 2 | Unsupported | Minor | Medium |
| E-01 | α tunable over an order of magnitude | 2 | Supported | none | High |
| E-02 | α3 could satisfy requirements | 2 | Partially Supported | Major | Medium |
| E-03 | Elevated bath temperature lowers loop gain | 1 | Supported | none | Medium |
| E-04 | Bath-temperature experiments were done | 1 | Cannot Evaluate | Minor | High |
| E-05 | Released arrays in fabrication | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fatigoni et al. 2024 (arXiv v2) | full_text | unverified |
| C-002 | George et al. 2014 (arXiv v1) | full_text | confirmed |
| C-003 | BICEP/Keck + SPTpol 2021 (arXiv v2) | full_text | confirmed |
| C-004 | BICEP/Keck 2021 (arXiv v1) | full_text | confirmed |
| C-005 | Sadleir et al. 2010 (arXiv v1) | full_text | confirmed |
| C-006 | Irwin & Hilton 2005 | metadata | unverified |
| C-007 | Kamionkowski & Kovetz 2016 (record check only) | metadata | unverified |
| C-008 | Seljak & Zaldarriaga 1997 (record check only) | metadata | unverified |
| C-009 | CMB-S4 Science Book 2016 (record check only) | metadata | unverified |
| C-010 | Irwin 1995 (record check only) | metadata | unverified |
| C-011 | Ullom et al. 2004 (not used) | metadata | removed |

No finding rests on C-007 to C-010.

The checklist cards' own benchmark sources were not cited in any finding.

## Appendix C: Limits of this review

- Published versions of [5], [9], [11], [12] and Sadleir et al. were not opened; preprints were read.
- [10], [13] not read (no open copy found). Ullom et al. 2004 was looked up and not used.
- No per-device data, R(T) curves, R_n or noise data exist to check. Values from Fig. 10 are histogram counts; rank tests on them are approximate.
- Statements on current dependence of α and on low-α drawbacks rest on recall where marked.
- No human has checked this review.
