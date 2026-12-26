# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error, and none newly failed to open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010 (9 sources). Record lookup: 12 of 12 entries match. C-001, C-002 and C-003 quotations were matched again in the downloaded texts; the C-004 and C-008 abstracts (behind Major findings) and C-009 were reopened through OpenAlex; C-005, C-007 and C-010 rest on the Phase 4 quotations. C-006, C-011 and C-012 remain records only (unverified, not in error).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, per-class precisions | 0.930, 0.915, 0.931, 0.904 | 0.929, 0.914, 0.930, 0.903 | Fig. S2 re-rendered | yes, within 0.003 |
| B-03, F1 bound | 0.930 | 0.930 | 2×0.931×0.929/1.860 | yes |
| B-03, binomial error | 0.02 | 0.019 | sqrt(0.94×0.06/150) | yes |
| B-03, four-phase share for CNN recall | 58 % | 58 % | (1−0.975)/0.043 | yes |
| B-03, swapped-label test (added) | — | 0.918 | (14×.930+32×.915+51×.931+56×.904)/153 | — |
| D-02, Fe2O3 equivalent | 0.6, 46, 30, 25.0 % | 0.6, 45.7, 30, 25.1 | factors 0.407, 0.255, 0.0135; feed 159.69/625.65 = 25.5 % | yes |
| D-05, BiFeO3 at 800 C | about 54 % | about 54 % | 100 − 46.3, Fig. 5b | yes |
| A-05, parameters | about 0.11 M | 0.11 M | 14000×8 + 8 + about 2200; a 32-unit layer gives about 0.45 M | yes |
| B-06, top-15 range | 24.6-47.5 % | 0.246, 0.277, 0.33, 0.475 | Fig. 3a | yes |
| E-01, speed ratio | 35-fold | 35.2 | 862.4/24.5 | yes |
| E-03, plotted ranges | precision 0.934, recall 0.917-0.938 | about the same | Fig. S11 | yes |
| C-01, shift at 0.5 deg | "partial" | TiO2 near 0.01; others about 0.75-0.8 | Fig. 4b | no, corrected |

Fig. S8 (rendered at 900 dpi), Fig. S6 (rutile zero at 275 C) and Fig. 5b (575 C) were looked at again and bear out the findings, with one nuance on B-09 (below).

## 3. Quotations

All 41 claim texts were matched mechanically: 40 exact, and A-03 as words only (a Minor claim, difference in punctuation or line breaking). Quoted strings in the synthesis, methods, scrutiny and reference notes were matched against the paper; those not found are quotations from outside sources, plus C-02's claim, which is abridged with an ellipsis.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks with `build_claims.py --write` (0 problems).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | Precision and recall labels may be swapped; F1 is unchanged | no | answered with evidence; kept. The numerical effect is about 0.01; Major follows the headline rule for a claim that stands only in narrower form | — |
| B-07 (Major) | Departures are disclosed, and AutoAnalyzer's iteration would duplicate DARA (p. 28-29) | partly | answered in the block; kept | — (the abstract's comparison does not carry the caveat) |
| B-09 (was Major) | It is one pattern in one failure-mode paragraph; the headline and conclusions do not rest on the explanation | no | severity lowered to Minor; verdict stays Contradicted | p. 9, Pristine samples: the passage concerns one mixture, and the next case (Fig. S9) shows independently that a phase can be missed in a four-phase mixture, so the limitation on p. 17-18 stands; correcting a label would not lower the 0.935 score |
| C-01 (Major) | The limits on shift and displacement are stated (p. 18) | yes | none; the abstract lists these artifacts without the limit, and only CNN sensitivity is shown | — |
| C-02 (Major) | The body states the texture failure (p. 11, p. 18) | yes | none; the abstract still lists texture as tolerated | — |
| D-01 (Major) | The paper says performance is not perfect and explains the 550 C point (p. 12) | yes | none; 575 C and 275 C are not flagged and nothing validates the assignments | — |
| D-02 (Major) | The sentence on p. 4 only describes what DARA outputs | partly | none; the fractions are reported as results (p. 12) and offered to users (p. 17) with no validation | — |
| E-04 (was Major) | The paper states that the COD library goes beyond the benchmarked systems, that CNN precision falls, and that larger pools give more wrong combinations | no | severity lowered to Minor; verdict stays Partially Supported | p. 16 (Public models), p. 14 (Scaling), p. 18 (Discussion); the conclusion on expansion without retraining (p. 17-18; A-02) is architectural and survives |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-09 rated Major although no conclusion depends on it | Major → Minor; moved from main problems to minor points | group_B.md, 06_synthesis.md, claims.json | B-09 | no |
| 2 | E-04 rated Major although the paper states the limitation | Major → Minor; moved to minor points; passages added | group_E.md, 06_synthesis.md, claims.json | E-04 | no |
| 3 | "partial at 0.5 deg" did not hold for TiO2 | values per phase given | group_C.md | C-01 | no |
| 4 | B-09 did not mention weak intensity near 20.6 deg | nuance added; a small LiFePO4 content is not excluded | group_B.md | B-09 | no |
| 5 | B-03 and B-07 did not meet an obvious reply | reply and answer added | group_B.md, 06_synthesis.md | B-03, B-07 | no |
| 6 | C-009 note did not say what supports the use made of it | note added (abstract lists interpretation of R values) | citations.json | D-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 24; D-08, Cannot Evaluate), C-011 and C-012 (refs. 14, 15; A-03, Cannot Evaluate). No Major finding or Contradicted verdict rests on them.
