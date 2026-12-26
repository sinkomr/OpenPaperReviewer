# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Fukushima et al. (ref. 39), arXiv v1 | full_text | error | unsupported | A-03, C-06, D-02 redone; corrected |
| C-010 | Mu et al. (ref. 29), arXiv | full_text | error | unsupported | E-02, I-4, ref_29 redone; corrected |

Valid: C-002 to C-009, C-011 to C-015 (13 sources). Records: `verify_citations.py` gives 15 matches (a first run flagged preprint/publication year differences; the preprint year was added to seven reference strings). C-007's quotation was confirmed against the OpenAlex abstract, C-015's against the arXiv abstract page. The JCGM 100 mention in Topic 2, never opened, was removed. The publisher correction on ref. 23 comes from the Phase 1 record lookup, is background only and was not rechecked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 | Hc2 term 0.055 (2 T), 0.10 (3.5 T) | 0.055, 0.096 | 5.5 × H × 0.005; slope read from Fig. S2(b) about (33.5 − 22)/2 T = 5.75 | yes (magnitude); sign claim corrected |
| D-02 | "40% or more of A6" | 43%, 130% | 0.055/0.128; 0.10/0.077 | yes, wording replaced |
| D-02 | H6/H0 0.4-0.65% over 0.5-2.6 K | points at 2.4-2.6 K are about 0.2-0.4% | [39] Fig. 5a | no; restated as 0.5-2.2 K |
| C-06 | Hc2-line circles of the size of [39]'s signal | about 0.06, 0.28, 0.10 at 2.4, 1.6, 0.8 K | [39] Fig. 4: six-fold δHc2 (0.4-0.6% of Hc2) × ratio of its two axes; circles about -0.09, ≤ -0.2, -0.11 | yes (rough) |
| D-07, I-3 | 0.11 Tc, 0.25 Tc | 0.107, 0.25 | 0.3/2.8; 0.7/2.8 | yes |
| C-03 | two-fold about 0.14 at 2 T | 0.14 | fit +0.27 at 0° (Fig. 3(b), 300 dpi) − 0.128 | yes |
| C-02 | 0.10 ± 0.024 | 0.096 ± 0.024 | 0.068 + 0.028; √(0.022² + 0.010²) | yes |
| C-05 | 2-4 errors | 4.4, 2.1 | 0.022/0.005; 0.017/0.008 | yes |
| B-01 | jump 0.99 | 0.99 | (45 − 22.6)/22.6 | yes |

Fig. 4(a) was re-rendered at 400 dpi: the Hc2 ordering (a above a*) and the dark circles on the line are as described.

## 3. Quotations

`build_claims.py --paper`: 27 claim texts exact, 1 (E-06) as words only, 0 not found; E-06 was compared by eye with the abstract and summary text. Quotations from sources recorded in the citations table were matched mechanically against the fetched texts (C-007 separately, see above).

## 4. Consistency

`claims.json` was built from the registry and the blocks after all corrections. Synthesis Appendix A was updated for D-07, D-08 and E-02; the count of Major findings was changed from nine to eight.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | Interior points also turn faintly negative at 1.3-1.5 K | yes: within the stated ±0.02 | none | — |
| D-02 | With the Fig. 4(a) ordering the Hc2 term is negative and cannot make the positive signal | no | answered: that supports D-01, but the SM does not argue it, and the negative points on the line remain Hc2-like; Major kept | — |
| D-04 | "Node-like" already covers deep minima, and Ce(T), C(H) and ARPES agree | partly | answered: origin from field and temperature dependence still rests partly on the confounded high-field map; Major kept | — |
| D-05 | ARPES reports over 80% anisotropy and Ce/T is far from BCS | yes | none: ARPES is surface sensitive (the paper's own p. 1) and these data give no bulk bound | — |
| D-06 | The 0.1 T reversal is repeated over many points | yes (C-04) | none: "strong" still rests on small values | — |
| D-07 | The claim says only "more likely"; ARPES puts the minimum along a, and no reversal with H is seen at 0.3 K | partly | verdict lowered (Unsupported to Partially Supported); Major kept, since the node direction must be presented as open | p. 4 (ARPES comparison) and Fig. S3: they favour nodes along a, though the calorimetry alone does not decide |
| D-08 | d-wave theory expects a reversal with H if 0.3 K were quasiclassical; none is seen | partly; the reply that an Hc2 term hides it was wrong (term near zero up to 1 T, at most about 0.06 at 2 T against 0.128) | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | p. 4 and Fig. S3: the constant sign does count against the quasiclassical reading; the paper words it as support only, so a caveat suffices and D-07 carries the node-direction narrowing |
| E-01 | Specific heat is weighted by heavy bands and ARPES names the β sheet | yes | none | — |
| E-02 | ARPES, cited in the next sentences, shows band-selective anisotropy | no | verdict lowered (Unsupported to Partially Supported); Major kept, since "responsible for the unconventional behavior" is not shown | p. 5, "recent APRES study showed that gap anisotropy is significant only in the β band": band dependence of the gap stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said negative A6 on the Hc2 line agrees with [39]'s ordering (Hc2 larger along a*). With Hc2 larger along a*, a mid-transition signal is positive; the negative circles agree with Fig. 4(a)'s ordering. D-02 meanwhile used the positive sign, contradicting C-06. | Sign stated as depending on the unresolved ordering; magnitude kept; noted that [39] Fig. 4's calorimetric axis is ambiguous in sign | 03 A, C, D; 05; 06; ref_39 | A-03, C-06, D-02 | no |
| 2 | H6/H0 range overstated in temperature | 0.5-2.2 K | 03 D; 06 | D-02 | no |
| 3 | [29] said to find s-wave by 51V NMR too; its superconducting-state data are Sb NQR only | Removed; [29] now "Supports" the paper's use | 03 E; 06; ref_29 | E-02 | with #6 |
| 4 | D-08's verdict leaned on an Hc2 term hiding a reversal | Re-judged | 03 D; 06; ref_44; ref_45 | D-08 | yes: Partially Supported, Minor |
| 5 | D-07 (defence pass) | Re-judged | 03 D; 06; ref_44 | D-07 | yes: Partially Supported, Major |
| 6 | E-02 (defence pass) | Re-judged | 03 E; 06 | E-02 | yes: Partially Supported, Major |
| 7 | Unopened JCGM 100 mention | Removed | 05 | none | no |

Final sweep: after corrections, a search of the phase files found no remaining use of either erroneous attribution.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The published version of ref. [39] was not reachable; statements about it rest on arXiv v1.
