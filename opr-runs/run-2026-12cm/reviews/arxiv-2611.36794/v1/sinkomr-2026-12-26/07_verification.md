# Verification log

Done in a fresh context: yes
Web access: yes (publisher hosts that refused, and hosts blocked by the network policy, were not retried by other routes)

## 1. Sources

No source was found in error. None of the sources opened failed to say what the review attributes to it. Sources left at abstract or record level are listed in section 7.

Valid: C-001, C-002, C-004 (3 sources confirmed; C-001 reopened and C-002 reread in this phase; the abstract of C-004 reread). The abstracts of C-003, C-005 and C-006 and the record of C-007 were reread and match the Phase 4 notes. C-008 (correction notice on reference 45) was added to the table, record only.

Record lookup: C-003 and C-008 were flagged on the first author. For C-003 this is name parsing (Chieh-Chih George Yeh). C-008 is the correction notice itself, by the authors of C-004. All other records match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, floor points in Fig. 7 | 43 of 90; 57 % of 75 | 43; 57 % | floor points by panel: 13 (L3S1) + 14 (L2S2) + 16 (L1S3); 43/75 = 0.573 | yes |
| D-01, time unit | factor 4 | 4 | 2000 τ / 4 τ = 500 frames; lag axes end near 250, half the frames | yes, as an inference |
| E-04, total ORC at ε̃m = 1 | +0.27; +0.71 without 0.50 | +0.26; +0.69 | Spearman over 21 and 18 points, values re-read from Figs. 6, 7, S14 | yes, within reading error |
| E-04, L-particle ORC | +0.44; +0.74 | +0.45; +0.74 | same | yes |
| E-04, within composition | L3S1 −0.93; L1S3 −0.14 | −0.93; −0.14 | Spearman, n = 7 | yes |
| D-03, 0.50 against 0.85 in L1S3, ε̃m = 1 | 52 against 53 | 52 against 54 | log-axis positions in Figs. 7 and S14 | yes, a tie |
| F-02, coverage | about 0.2 for row (c) at 11-31 G, higher elsewhere | 0.20-0.27; others 0.29-0.73 | own threshold on a 300 dpi render, two thresholds | yes, threshold-dependent |
| F-06, dipolar energy ratio | 3.2 | 3.20 | (2.21/1.50)^3 | yes |
| A-02 | 2.414 | 2.414 | 1/(√2 − 1) | yes |
| Topic 4, sign change of LS dipolar term | ãS ≈ 0.268 | 0.268 | (1 − a)/(1 + a) = 1/√3 | yes |
| New in Phase 7: HexL at ε̃m = 1 | not stated before | +0.69 over 21 points; −0.31, −0.45, −0.31 within compositions | fractions estimated from the colour scale of Fig. 5 | approximate |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 25 exactly and 6 when numbers and symbols are ignored (B-04, B-05, D-01, D-05, E-02, E-03). D-02 and F-04 were not found because a figure or page break splits the sentence; both were read by hand on pp. 19-21 and 24-26 and are verbatim. The six symbol matches were also read by hand. Other short quotations inside blocks were not matched one by one.

## 4. Consistency

`claims.json` was built from the registry and blocks by `build_claims.py` (0 problems). The verdict table in the synthesis was updated for the four claims changed below; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Times used for the ordering are resolved; floor values still rank lowest | no | severity lowered (Major to Minor); verdict kept | Fig. 7, ε̃m = 1 and 2: the size-ratio and composition ordering is read from values mostly well above the floor, so it survives marking the floor points as limits |
| D-03 | 0.50 is plotted, its source stated, and it is longest or tied at every condition | partly | verdict raised to Supported (was Partially Supported, Major) | Fig. 7 caption and panels, Fig. S14: the only exception is a tie within reading error with 0.85 in one of 15 conditions; no evidence of a protocol difference is shown |
| E-01 | The claim is only a correlation; Figs. 5 and 7 at ε̃m = 1 hold field fixed | no | answered with evidence; Major kept | — (at fixed field the pooled value holds, but within composition it is negative) |
| E-02 | T1 is reported correctly in the results; only the list in the conclusions is wrong | no | severity lowered (Major to Minor) | p. 22 and Fig. 8 give the T1 result, and the abstract does not name T1; the conclusion stands for HexL and S1 as far as E-01 allows |
| E-04 | The claim says "across the simulated dataset" (pooled) | partly | answered; Major kept, since the predictor reading does not hold at fixed field | — |
| E-05 | "Tend to" admits exceptions; pooled and 0.50 trends agree with it | no | verdict lowered (Contradicted to Partially Supported); Major kept | p. 23 pooled values and Figs. 6-7 at 0.50: the statement survives as a pooled tendency, not for composition changes |
| F-02 | 0.4 was the loading target; fields of view vary | yes, in F-02 | none | — |
| F-06 | Mixed clusters in row (c) are visible at 31 G, unlike the mostly large-particle clusters elsewhere | yes, in F-06 (one image, unmatched, no metric) | none | — |
| F-07 | Experiments agree in trend with the simulations | yes, Topic 5 and F-07 | none | — |
| F-08 | "Clusters" means mixed clusters in the simulations | yes, in F-08 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 rated Major although the ordering conclusions survive it | severity Minor; moved to minor points | group_D, synthesis | D-01 | no |
| 2 | D-03 treated the 0.50 maximum as doubtful; the block omitted that 0.50 exceeds all ratios at ε̃m = 2 in every composition | Supported; notes on provenance and 0.85 kept | group_D, synthesis | D-03 | yes |
| 3 | E-01 implied field strength produces the hexagonal-order correlation; at ε̃m = 1 it is still about +0.69 | text rewritten with the fixed-field and within-composition values | group_E, synthesis, methods | E-01 | no |
| 4 | E-02 severity | Minor | group_E, synthesis | E-02 | no |
| 5 | E-05 rated Contradicted although its pooled and size-ratio parts hold | Partially Supported | group_E, synthesis | E-05 | yes |
| 6 | C-004 marked unverified although its abstract supports the platform statement | confirmed; C-007 and C-008 added | citations.json, synthesis | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-003 (reference 37, abstract only): A-03; the provenance and protocol of the 0.50 data (D-03 note, Topic 2); what the paper says reference 37 reports on curvature (E-04) and clustering (B-01).
- C-005 (reference 46, abstract only): A-04.
- C-006 (reference 20, abstract only): whether the arrangement of Fig. 9(b) is described there (F-04).
- C-007 (reference 65, record only): no statement rests on it.
- C-008 (correction to reference 45, record only): what was corrected is unknown.

No Contradicted verdict or Critical finding rests on an unverified source.
