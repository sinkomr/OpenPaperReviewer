# Results: test of OpenPaperReviewer 0.2.6 on 10 papers

Run run-2026-12sc-t026, rows C0074 to C0083, 2026-12-26. Skill commit afa2a75d, claude-sonnet-5-6, medium effort. The criteria were set before any result. (b) and (d) were judged from the tool calls in all 10 session transcripts, searched with a script.

| Criterion | Result | Numbers |
|---|---|---|
| a. 10 reviews pass the validator, at most 1 repair or retry | Pass | 10 of 10 first time, 0 repairs or retries |
| b. At most 1 of 10 met an arXiv or Crossref timeout, 429 or 503 the scripts did not absorb; no citation left unchecked because of one | Pass | 0 in script runs, 1 possible case in a session's own request (C0081); 11 of 20 in the last round |
| c. Unverified citations at most 13.4% | Fail | 21 of 107 = 19.6% |
| d. No script errors, and sessions use the scripts instead of separate arXiv requests | Not met as written | 0 script errors; 4 separate arXiv requests in 3 of 10 sessions |

## Notes

- (b) In C0081 at 06:59:59 UTC the session's own curl to Crossref returned something that was not JSON. The status code was not recorded.
- (c) C0075 has 9 of the 21; 7 of those 9 are because JACoW, SLAC or an OSTI redirect is blocked by the environment's network. Without C0075: 12 of 84 = 14.3%. Against 33 of 247 in the last round, Fisher's exact test (two-sided) gives p = 0.15 with C0075 and 0.85 without: 10 papers cannot show a change in either direction.
- (d) The abstract page of the paper under review is not counted, because the brief asks for it. Counted: C0075 a PDF (2209.13896v1) and an abstract page (2604.27347); C0077 a PDF (cond-mat/9505002, after the script got a 404 for a guessed v1); C0081 one export.arxiv.org title search. Separately, 5 sessions made 10 direct Crossref commands (C0074 4, C0081 3, C0075, C0076 and C0078 1 each).
- Sessions guess version numbers with `open_copies.py pdf`. A wrong guess gives a 404 after a needless request to arxiv.org (C0077, C0078, C0081, and C0082). Leaving the version off makes the script pick the newest copy.
- C0077 found an open copy of doi:10.1103/PhysRevB.110.L180502 (arXiv:2210.00318) and did not open it. Its note says no verdict rests on that source.

## Cost

Total $38.15, mean $3.81, range $3.13 to $4.47. The last round of 20, on other papers with 0.2.4, had a mean of $4.35. Cost per paper is in `manifest.tsv`.
