# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 13 of 13 records match. C-010's title was not found in the reference text by the script and was compared by hand (the reference gives a shortened form of the record's title).

Every recorded quotation of C-001 to C-012 was matched mechanically against the downloaded text. The statements attached to C-001, C-002, C-003, C-004 and C-008, on which Critical or Major findings or a Contradicted verdict rest, were checked against the source text. The relevant sections were searched, not read end to end.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Colao Zanuz et al. 2025 | full_text | error | unsupported | patched: E-06 attributed to it that count, not strength, scales with area; it reports the area scaling of mode density only. E-06 rests on Fig. 10, so its verdict stands |
| C-013 | Otsu 1979 | metadata | could not open | none | kept as unverified; only a remark on the title of reference [20] uses it |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources). C-001's other statements (rare resonant modes, constant total number, rearrangement on thermal cycling, 0.5 MHz threshold with robustness check, area scaling of density) are supported.

The mismatch reported for reference [21] was re-checked by a Crossref query: no McRae paper in Applied Physics Letters 117 appeared among the results.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 medians | 2.8 and 2.5-2.7 kHz | 2.80 and 2.53-2.70 | second, independent reading of the 28 + 24 markers in the Fig. 5 image | yes |
| D-02, D-03, I-1 Welch p | 0.17; 0.14-0.22 | 0.18-0.20 (all); 0.16-0.25 (no outlier) | second reading, with trimmed values raw and scaled to 3.1 kHz | yes; ranges widened to cover both readings |
| D-02, D-03 Mann-Whitney p | 0.2-0.4 | 0.26-0.33 (all); 0.35-0.44 (no outlier) | same, normal approximation; first reading gives down to 0.23 | yes; upper end now 0.45 |
| D-03 | 4.33 kHz; 28-31% | 4.33; 28.4% (31.1% from 4.5) | (28 x 6.9 - 76.4)/27; 1 - 3.1/4.33 | yes |
| A-07 | factor 2 pi lost; I = pi^2 g^2 = v^2/4 | same | v = 2 pi g, gamma2 = 2 pi gf, Delta = 2 pi df in A9 gives pi g^2 gf/(df^2 + gf^2); integral pi^2 g^2 | yes |
| A-05 | boundary 0.46 sigma; 33%; about 150 runs | 0.464; 32.8%; 153 | -1.036 + 1.5; 400 simulated white-noise traces of 698 channels, window 50 | yes |
| A-04 | mean occupancy 0.15 | 0.15 | 1 - 0.85 | yes |
| B-03 | 0.94; 0.71 | 0.948; 0.716 | 1 - (1 - 50/700)^N, N = 40, 17 | yes |
| B-01 | about 2100 candidates against 893 | 2105; 1D 1993 | 28 x 40.8 + 24 x 40.1; 28 x 38.7 + 24 x 37.9 | yes |
| C-02 | +/-8 and +/-9; 22% | 8.2 and 9.3; 21-24% | 2.01 x sqrt(s1^2/28 + s2^2/24) | yes |
| D-05 | 1D bulk and range differ between Figs. 4 and 11 | same | re-read of both figures | yes; Fig. 10 added as a third witness |
| E-07 | matched-area ratios | same | re-read of Fig. 11 lower panels | readings agree; their interpretation did not allow for the design balance in Fig. 10 (correction 2) |

The pooled Fig. 11 ratio matches raw peak counts in bins checked (for example 71 and 52 give -0.15), so the differential curves are not normalised by group size.

## 3. Quotations

All 37 claim texts were compared with the paper: 31 exact, A-07 as words only, and A-03, A-05, A-11, E-04 and E-05 not matched by the script because of hyphenation, two-column layout and symbols. All six were checked by hand in the layout text and are verbatim and correctly located. The D-04 remark on the arXiv listing's wording matches the saved listing page. One paraphrase was corrected: B-03 spoke of "few-MHz linewidths the paper quotes"; the paper gives about a MHz for a chevron (Sec. III B 1).

## 4. Consistency

Before the corrections, scrutiny blocks, synthesis tables and `claims.json` agreed (`build_claims.py`, no problems). After them `claims.json` was rebuilt from the blocks and the synthesis tables were edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The counts agree independently of the shared fit, and the shared fit is stated openly | partly | verdict lowered to Partially Supported; severity Critical to Major | Fig. 3 and Sec. IV B: mean counts 38.7/40.8 and 37.9/40.1. A narrower consistency survives, in counts; loss strengths stay unvalidated (Sec. III D) |
| B-04 | Temporal persistence should reach shallow features (App. D, E); 2D detections have longer T1 | yes | none | — |
| D-02 | Means are printed and the tail differs | yes: the sample means are D-01; a treatment decrease is not shown | none | — |
| E-01 | Pooled histograms show fewer strong fits | yes, in D-05 | none | — |
| E-07 | Two of three matched designs show fewer strong fits once design balance is allowed for, and loss strength shows no trend with area | no | verdict Contradicted to Partially Supported; severity Critical to Major; confidence Medium | Fig. 11 lower panels (0.0579 and 0.0588, 10^11-10^12 Hz^2, both pipelines) read against the Fig. 10 balance trace; App. F and Fig. 10 (r = -0.01, -0.06). The claim survives as a partial, not consistent, reproduction |
| E-08 | Geometry checks and the tail pattern | yes: no design isolates annealing | none | — |
| A-09 | The sentence is about isolating crossings directly, which uses no fit; Sec. III D states the shared spectrum | no | verdict Contradicted to Partially Supported; severity Major to Minor | Sec. VI (the whole sentence), Sec. III B (localization without fitting) and Sec. III D (quantification stated). Only a restriction to localization is needed |
| A-04, A-05 | These are detection rules, not formal tests | yes: the paper calls them statistical significance | none | — |
| B-01 | Agreement of mean counts and histogram shapes | yes | none | — |
| C-02 | "Statistically unchanged" is what the tests show | yes: the interval is about 20% and is not stated | none | — |
| D-03 | A different test may have been used | yes: none is named and no per-qubit test reaches 0.05 | none | — |
| D-04 | Both pipelines' histograms show the shift | yes | none | — |
| D-05, E-02, E-03, F-01, F-02 | Pooled tail; I depends on v^2 in the model | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 rated as not standing in any form | narrower statement given | group_B, synthesis, claims.json | B-03 | yes: Unsupported/Critical to Partially Supported/Major |
| 2 | E-07 read raw ratios against zero, although Fig. 10 gives each design's balance | block and I-2 rewritten against the balance | group_E, synthesis, claims.json | E-07 | yes: Contradicted/Critical to Partially Supported/Major |
| 3 | A-09 ignored that the sentence concerns localization | narrowed; moved from Major to Minor points (former I-8 removed) | group_A, synthesis, claims.json | A-09 | yes: Contradicted/Major to Partially Supported/Minor |
| 4 | E-06 misattributed a comparison to C-001 | statement restricted to what the source reports | group_E, citations.json, synthesis Appendix B | E-06 | no |
| 5 | B-04 said the 1D curves peak in much the same place | peak positions given | group_B | B-04 | no |
| 6 | p-value ranges slightly narrow | widened | group_D, synthesis | D-02, D-03 | no |
| 7 | B-03 quoted linewidths the paper does not give | reworded | group_B | B-03 | no |
| 8 | Appendix C said one Fig. 5 marker was hidden | notes both readings and the other figure readings | synthesis | D-02, D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: the one erroneous statement (E-06) was replaced, and C-001 is now recorded as corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Otsu 1979), only the remark that reference [20] is by its title a histogram threshold-selection method. No verdict rests on it.

Counts after verification: 9 Supported, 14 Partially Supported, 11 Unsupported, 2 Contradicted, 1 Cannot Evaluate; severities 4 Critical, 13 Major, 11 Minor.
