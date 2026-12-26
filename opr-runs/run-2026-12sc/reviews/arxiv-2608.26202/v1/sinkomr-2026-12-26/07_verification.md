# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Fatigoni et al. 2024 | full_text (arXiv v2) | could not open (published version; Springer retried, page has no loop-gain text) | — | stays unverified; A-01 stays Cannot Evaluate |
| C-006 | Irwin & Hilton 2005 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-007 to C-010 | paper refs 1, 3, 4, 10 | metadata | not opened (record check only) | — | added to the table; no finding rests on them |

Valid: C-002, C-003, C-004, C-005 (4 sources; quotations and the statements attached to them compared with the downloaded preprint texts). C-011 (Ullom et al.) is listed as removed.

Record lookup: C-001, C-002, C-005, C-006 and the DOIs or arXiv id of C-007 to C-011 found and agreeing. C-003 and C-004 first reported a first-author mismatch because the reference text began with the collaboration name; the text now begins with the first author.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, B-05 rank tests | p ≈ 0.05, 0.09, 0.44 | 0.051, 0.092, 0.450 | Mann-Whitney, tie-corrected, on Fig. 10 bin counts re-read at 300 dpi | yes |
| B-06 rank test | p ≈ 0.04 | 0.036 | α10 vs α11, same method | yes |
| B-07 rank tests | p < 0.001 each pair | ≤ 0.0001 | α14/α7, α15/α8, α16/α9 | yes |
| I-3, C-01 ratio | 9 | 9 | α = (T/w)(1−f); (1−0.1)/(1−0.9) | yes |
| I-3 widths | 2.1 and 42 mK | 2.07 and 42.4 mK | w = 0.51 K/(2α); width = 4.394 w | yes |
| A-02, I-4 | 5.4; 2.8; 1.9 | 5.41; 2.80; 1.93 | 541/100; 541/193; 5.41/2.80 | yes |
| D-01, E-01 | factor about 25 | 25.4 (24.9 on wafer 2) | 670/26.4; 658/26.4 | yes |
| D-06 intervals | 115-380; 375-730 | 115-375; 375-730 | order statistics 2 and 8 of 9; 3 and 11 of 13 | yes |
| A-05 | 0.0024 | 0.0024 | 0.006/2.5 | yes |
| B-09 | "~310 mm" | seen on Fig. 1 at 300 dpi | — | yes |

Histogram counts for all 16 designs sum to Table 1's N.

## 3. Quotations

All 33 claim texts were matched against paper_plain.txt: 32 exact, 1 (B-09, "~310 mm", a figure label) as words only and checked on the page image, 0 not found. Source quotations of C-001 to C-005 were found in the preprint texts.

One statement about a source was inexact: ref_11 said the preprint contains no "loop"; it contains "feedback loop" for the SQUID readout. It has no "loop gain".

## 4. Consistency

Verdict, severity and confidence of the scrutiny blocks and the synthesis table were compared before the changes below; no difference was seen. claims.json was built from the registry and the blocks. Section 1 of the synthesis said "four designs" and listed three; corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Offered only as "suggest" and "the leading theory"; the α results do not depend on it | partly | answered with evidence: severity kept at Major (headline claim, a narrower form stands) | — |
| B-02 | Released α3 and α4 arrays are being made and will select the architecture | partly | severity lowered Major → Minor | Sec. 5, "Results from these arrays will inform the TES architecture selected"; the screen needs a caveat, no conclusion is finalised on it, and the recommendation's gap is rated under E-02 |
| B-05 | Design rationale; fit may miss a two-step broadening; no result claims α7-α9 softened | partly | confidence High → Medium; verdict and severity kept (the proximity rationale carries into D-03) | — |
| B-06 | Design rationale; Sec. 4 claims nothing from steps alone | yes (I-2) | none: D-03 relies on the strain mechanism | — |
| B-07 | "Stack order" may mean only where the Au sits | yes: Sec. 2.2 itself describes the added step, and the wafers differ | none | — |
| C-01 | One procedure for all designs, so ranking holds | yes (I-3) | none: the comparison with the target of 100 still needs the definition | — |
| D-03 | Hedged "suggests"; α12 and α13 are clearly lowest | yes (D-02 Supported; I-2) | none | — |
| E-02 | Hedged "may", "could"; released arrays are pending | partly | answered in I-4; kept Major (headline recommendation with no budget behind it) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 severity too high after the defence pass | Major → Minor | group_B, synthesis | B-02 | no (severity) |
| 2 | B-05 confidence High although the fitted α cannot be checked (C-01) | High → Medium; caveat added | group_B, synthesis | B-05 | no |
| 3 | "four designs" listing three | "three designs" | synthesis | D-01 summary text | no |
| 4 | Text-search statement about ref [11] | reworded | ref_11 | A-01 | no |
| 5 | Sources cited but missing from the table (refs 1, 3, 4, 10; Ullom) | added C-007 to C-011 | citations.json, synthesis | none | no |
| 6 | Reference text of C-003, C-004 did not begin with the first author | reformatted | citations.json | A-05, A-06 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-001 (published version of [11]): whether it reports the high loop gain it is cited for (A-01). The review's statements about the preprint were checked against its text.
- C-006 (Irwin & Hilton): the benchmark of checklist item P-11; no verdict rests on it.
- C-007 to C-010: record checks only; nothing rests on them.
