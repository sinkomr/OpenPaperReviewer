# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Cardoso Paz et al., SSE 2021 ([40]) | metadata | could not open | — | kept as unverified; no Major finding or Contradicted verdict rests on it |

Valid: C-001 to C-009 (9 sources). Records of all 10 matched in `verify_citations.py`. Quotes of C-001 to C-004 were found in the downloaded texts; quotes of C-005 to C-009 were found in the OpenAlex abstracts, fetched again in this phase. C-001 was opened because A-01 rests on it: split C-V was run on all its MOSFETs, including the Hall-bar ones used for Hall measurements, from 300 K to 4 K. C-005 is cited only in the reference list of the review: its abstract does not bear on the Hall deviation the paper cites it for, and the review says so. C-002, Table II, and its 1.25 nm EOT were checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, Fig. 7a Hall 4 K, 0/2/4 V | 850, 1400, 2400 | about 850, 1335 and 1400 (two curves), 2410 | read from the axis | yes |
| D-01, Fig. 7b C-V 20 K, 0/2/4 V | 795, 990, 1900 | about 790, 995, 1910 | read from the axis | yes |
| D-01 gains, Hall | 1.65, 2.8 | 1.65, 2.82 | 1400/850; 2400/850 | yes |
| D-01 gains, C-V 20 K | 1.25 (26 %), 2.4 | 1.245 (25 %), 2.39 | 990/795; 1900/795 | 26 % corrected to 25 % |
| D-01, 1.2x at 2 V | 1190 | 1188 | 990 x 1.2 | yes |
| D-01, Fig. 9c, d C-V 10 K (added) | not stated | 1090, 2000; gains 1.37, 2.52 | 1090/795; 2000/795 | omission |
| D-03, Fig. 6b | 4 K 858, 20 K 808, ratio 1.06 | 859, 808, 1.06 | (825+862+890)/3; (815+800)/2 | yes |
| D-03, paper's own factors | 1.10 | 1.097 | 3.4/3.1 | yes |
| C-04, C-05, Fig. 6c | 50 K Hall 185–205, MOSFET 190–198, Hall-bar C-V 215; 100 K 90–110 vs 138–165 | same within reading error | read from the axis | yes |
| C-05 shift | 7.0 to 7.7e11 cm-2 | 6.95 to 7.65e11 | 2.228e-6 x (0.050, 0.055) / 1.602e-19 | yes |
| E-03, extrapolation | 2.9 % (2 V), 11.8 % (4 V) | 2.8 %, 12 % | 40/1420; 270/2255 (1440 vs 1400; 2120 vs 2390) | yes |
| E-03, linear | 14.5 %, 42.7 % | 14 %, 43 % | 185/1308; 845/1968 | yes |
| A-06 | 0.503 pF | 0.503 pF | 2.228e-6 F/cm2 x 2.26e-7 cm2 | yes |
| F-07 | 0.73, 0.63, 1.14 | 0.73, 0.63, 1.14 | ln(580/260)/ln 3; ln 2/ln 3; ln(1150/330)/ln 3 | yes |
| D-06 | 29 and 40 points | 29.4, 40.0 | 50.2 − 20.8; 56.5 − 16.5 | yes |
| A-05 | about 31 times | 30.9 | 250000/8100 | yes |

## 3. Quotations

All 36 claim texts were matched mechanically: 31 exact, 1 as words only (A-04, numbers as printed), 4 not found (B-01, D-04, E-01, F-09). The four were found by hand in the text; each is broken by a page, column or figure break or by symbols. The sentence quoted in D-01 from Sec. IV-B2 matches.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the changes below; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Contradicted, Major) | The claim is meant for 28 nm FD-SOI, as the paper says elsewhere; nothing depends on priority | partly | severity lowered to Minor; verdict kept (the abstract sentence is unrestricted and C-001 did this comparison) | p. 2, Introduction ("for the first time ... on 28 nm FD-SOI Hall bars") and Sec. VI, p. 8: the restricted claim is already stated, so no conclusion changes |
| D-01 (Contradicted, Major) | Methods are at 20 K and 4 K; forward-bias mobility keeps rising below 20 K | no: 10 K split C-V was missed | verdict lowered to Partially Supported, confidence Medium; severity stays Major | Fig. 9c, d: split C-V rises from 20 to 10 K by about 9 % (2 V) and 5 % (4 V), hardly at 0 V; Sec. IV-B2 states a temperature correction. Unmatched temperatures mean the data do not contradict equal gains, but do not show them (10 K gains 1.37, 2.5 against 1.65, 2.8) |
| D-03 (Contradicted, Major) | The 1.2x is the forward-bias value, visible in Fig. 7f | no | answered with evidence; kept | — (Fig. 7f mixes 2T and 4T, the second temperature is unlabelled, and the text cites Fig. 5, which gives 1.06). Severity stays Major: D-01 needs the factor |
| C-04 | Peak position, peak value and both slopes agree at 50 K (Fig. 6) | yes | none | — (conclusion (ii) claims the full curve, and no 50 K overlay shows it) |
| C-05 | Fig. 5d overlay at 20 K lies within Hall die spread; the shift is disclosed | partly | answered with evidence; kept | — (the die spread below about 1e12 is wide, and the conclusion does not carry the shift caveat) |
| E-03, E-04, F-09 | Extrapolation is closest at every bias and the 2 K values follow the trend in Fig. 9 | yes | none | — (the procedure is not described or tested) |
| F-01 | Fig. 4 shows matched transfer curves at 2 K | yes (B-03) | none | — (current matching is not split C-V) |
| F-03, F-04 | Temperature trend agrees; 2 K estimates approach Hall under forward bias | partly | 10 K values added; kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Split C-V at 10 K (Fig. 9c, d) was overlooked; "gains differ" stated too strongly | values added; wording changed to "not shown to match" | 00, 03 group D and F, 05, 06 | D-01, F-03, F-04 | D-01: Contradicted to Partially Supported |
| 2 | "About 26 %" gain | 25 % | 03 group D, 06 | D-01 | no |
| 3 | A-01 rated Major although no conclusion depends on it | Minor; I-5 moved to minor points | 03 group A, 06 | A-01 | no (severity only) |
| 4 | Fig. 7f defence and Fig. 5d die spread not addressed | added | 03 group C and D | D-03, C-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([40]), the plotted 28 nm benchmark values in F-05 (Supported, Low confidence).
