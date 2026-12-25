# Verification log

Done in a fresh context: yes
Web access: yes (limited by the session's network rules)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Halder et al. 2018 | full_text | error | unsupported | E-02 cited it for "rotation data"; it has no rotation series. Sentence reworded to what it reports. C-07 definition of Hs2u made precise. |
| C-003 | Aqeel et al. 2021 | full_text | error | unsupported | Cited (D-06, Methods Topic 2) for yield depending on the cycling window, which it does not vary. Reworded. |
| C-004 | Lee et al. 2022 | full_text | error | unsupported | Same attribution; it supports cycle-number dependence only. Reworded. |
| C-006 | Bannenberg et al. 2019 | full_text | error | unsupported | E-01 used it as work on oblique fields; it covers [111], [110] and [001] only. Removed from E-01; E-01 still rests on the paper and C-001. |
| C-007 | Leonov and Pappas 2023 (ref. [26]) | metadata | could not open | none | Publisher host not reachable; arXiv title search returned nothing. Added to the table as unverified; no finding rests on it. |

Valid: C-001, C-005 (2 sources).

Record lookup (`verify_citations.py`, Crossref): 7 of 7 match. For C-002, C-003 and C-005 the script did not find the title string in the reference text; first author and year agree, and the titles agree on reading (differences are capitals and markup). A Crossref search for correction or retraction notices returned none for all seven DOIs (the query for C-004 failed once and succeeded on retry).

The quotations of C-001 to C-006 were found in the downloaded texts by a match that ignores line breaks. Fig. 3F of C-001 was viewed: it shows low-temperature skyrmion intensity at rotation angles 0, 10, 20, 30 and 40°.

## 2. Numbers

No finding is Critical or Major. Checked: the figures behind the two Contradicted verdicts and others from the Minor findings.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-10 | Hc1 changes by 8 mT, 18 % | 8 mT, 18 % | 44 − 36 = 8; 8/44 = 0.182 | yes |
| D-06 | Hcyc 0, 2, 7, 7 mT below \|Ht2d\| at 0–30° | 1.5, 2.8, 7.2, 7.2 mT | line positions on a 600 dpi render of Fig. 4, 2.70 pixels per mT | 20° and 30° yes; 0° and 10° corrected to 1 and 3 |
| C-01 | cone range 20–26 mT | 21–27 mT | differences of the Ht1 and Ht2 line positions, same render | yes, within reading error |
| E-10 | < 1 mT at 20° | 0.90 mT | 14 × (1/cos 20° − 1) | yes |
| E-10 | about 3 mT at 15° | 2.9 mT | 83 × (1/cos 15° − 1) | yes |
| E-06 | several hundred cycles per field step | 240 per integration | 120 Hz × 2 s | yes |

E-01 is a comparison of statements and derives no number.

## 3. Quotations

All 37 claim texts were compared with the paper's text: 27 match exactly, 2 (C-03, E-09) match when numbers and symbols are ignored, and 8 (C-01, C-06, C-07, C-09, D-01, E-06, E-08, E-10) were not matched mechanically. The 8 were compared by eye and agree apart from the rendering of symbols; E-10 joins two sentences with an ellipsis. The 2 symbol cases were checked against the same text and agree. The abstract in `00_extraction.md` matches sentence by sentence (letters only). None of the unmatched claims carries a Critical or Major finding.

## 4. Consistency

`claims.json` was built from the registry and blocks by `build_claims.py`. Verdict, severity, confidence and tier of all 37 rows of the synthesis table agree with it after the E-01 change.

## 5. Defence pass

There is no Critical or Major finding, so no defence-pass entry is required. No severity was changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| none | — | — | — | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 treated the high-symmetry study [17] as a study under oblique fields, contrary to the review's own E-08 finding | [17] removed from the E-01 reasoning, basis and synthesis point | group_E.md, 06_synthesis.md, ref_17.md, citations | E-01 | No. Confidence High to Medium: the verdict now rests on the rotation of an already formed state [14], and whether that counts as "studied" is a judgement. |
| 2 | E-02 cited [16] for rotation data | Reworded | group_E.md | E-02 | No |
| 3 | [27] and [29] cited for dependence of yield on the cycling window | Reworded: cycle-number dependence from [29]; window dependence is the reviewer's expectation | group_D.md, 05_methods.md, ref_27.md, ref_29.md | D-06 | No |
| 4 | [16] definition of Hs2u paraphrased loosely | Now "additional small peak in dM/dH, not tracked in Re χ" | group_C.md | C-07 | No |
| 5 | Cycling-field offsets at 0° and 10° read as 0 and 2 mT; 0° window as 4 mT above the range | 1, 3, 7, 7 mT; about 3 mT | group_D.md, 00_extraction.md, 06_synthesis.md | D-06 | No |
| 6 | Source records left notices unchecked; ref. [26] had no citation entry | Notice search recorded; C-007 added | ref_14, 16, 17, 24, 27, 29, 06_synthesis.md, citations.json | none | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for the statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. [26]), named in Appendix C of the synthesis as not opened; no verdict or severity rests on it. Records of the paper's other references are as Phase 1 reports them; they were not rechecked, and the review cites none of them for a finding.
