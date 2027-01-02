# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009, C-010, C-012 (9 sources).

- Record lookup: 7 matched. C-003 showed a year mismatch (arXiv record 2025, reference text gave only the 2026 journal year); the reference text now gives both. C-012 is "not found" by design: the missing registration is the finding, and the handle lookup was repeated with the same answer.
- Quotations in the citations table were matched mechanically against the downloaded copies for C-001 to C-005 and C-008 to C-010.
- Re-read for Major findings: [19] text and Fig. 4c (arXiv v2), [23] text and Fig. 4b (arXiv v4), [18] thickness passage.
- C-003 and the other preprint copies were read as arXiv versions; published versions were not opened. The [18] supplement was not reached.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-6 | Rxx(12.10 K) 0.5 to 1.0 Ohm; factor 10 to 20 | 0.65 Ohm (line 0.25 to 1.06); factor about 14 (5 to 25) | pixel read at 1200 dpi; 1.05e-3/1.3 = 0.8e-3 against 10e-3 to 12e-3 | partly: range widened |
| B-02 | offset that removes the mismatch | about 0.2 K | Rxx = 1.05e-3/(2 x 11e-3) = 0.05 Ohm, reached near 11.9 K | added |
| B-02 | panels e and g consistent | width about 0.5 mm | 23e-3 x 0.5e-3 / (1.414 x 15e-3) = 5.4e-4 m | yes |
| D-05, I-7 | 64.3/16.61 = 3.9; 33 to 44 is 2.0 to 2.6 times | same | source text and Fig. 4c: 64, 42, 33, 25e-3 | yes |
| E-02 | about 6 and 24e-3; 4 to 10 times | same | [23] Fig. 4b: 6.0 and 23.7 at the same temperature; [18]: about 10 times | yes |
| E-01, I-1 | Spearman -0.84, -0.81, -0.65, -0.47 | -0.85, -0.80, -0.65, -0.47 | independent reading of Fig. 4a | yes |
| E-04, I-1 | 5.3 to 14.5 at ΔT 1.4 to 1.8 K, factor 2.7 | 6.0 to 14.5, factor 2.4 | independent reading of Fig. 4b; values near 5.3 lie at ΔT 1.85 to 2.1 K | no: corrected |
| F-04, I-4 | R^2 0.48, 0.49, 0.51; rms 2.6e-3 | 0.48, 0.49, 0.51; 2.6e-3 | 27 points read again; Eq. (4) recomputed | yes |
| F-05 | 9.23, 6.04, 3.63, 2.66, 1.31 | same; negative above about 9.2 K | Eq. (4) with x = 4(0.41)(125.44) ΔT | yes |
| F-04 | Sample #3 product 2.4 to 9.4 | same | 2.37 x 2.5^1.5 = 9.4; Fig. 2d is flat from 5 to 6.5 K | yes |
| C-01 | ratio about 23 | 23.5 | 23 x 0.41^1.5 = 6.04; 0.63 x 0.55^1.5 = 0.257 | yes |

## 3. Quotations

All 34 claim texts were compared mechanically: 13 exact, 16 as words only, 5 not found (A-01, B-02, C-01, F-02, F-05). The five were checked by hand against the layout text and are verbatim apart from symbol rendering and line breaks. The numbers in the words-only texts of the Major claims agree with the paper.

## 4. Consistency

No claim differed between its block and `claims.json` on the mechanical check. The citation-verification line in the synthesis and `run.json` said partial although every cited source is confirmed; both now say all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | panels e and g agree; panel f may be another run with a small temperature offset | no | answered in the block; Major kept, as the paper states no offset or current for panel f | — |
| C-03 | p. 4: inversion is inherently broken at the interface; FeTe is far weaker at equal ΔT | yes | none | — |
| D-05 | the R^2 rule may exclude 64.3e-3; "comparable" may mean same order (p. 7 usage) | no | answered in the block; verdict and Major kept, confidence High to Medium | — |
| E-01 | Fig. 4a falls clearly over the whole range | yes | none | — |
| E-02 | a factor of 4 to 10 is small beside the whole span, so not "primary" | no | answered in the block; kept | — |
| E-03 | three nominally alike SnTe films span tenfold with ΔT | yes, B-05 | none | — |
| E-04 | "universal" is qualified by comparable inversion breaking | yes | number corrected | — |
| F-03 | the model derives the effect of disorder | yes | none | — |
| F-04 | one curve follows films of several materials | yes | none | — |
| G-01 | ΔT orders the earlier Bi2Te3 results with the new ones | yes | none | — |
| G-02 | offered only as a consideration for engineering | yes | none | — |

Re-rated on the rubric's tests, all eleven stay Major: nine are headline claims judged Partially Supported, and B-02 and D-05 each leave a substantial conclusion in need of evidence or narrowing. No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 reading and factor stated too narrowly; no authors' reply | new reading, factor about 14 (5 to 25), reply and narrower statement | group_B.md, 06_synthesis.md | B-02 | no |
| 2 | spread at fixed ΔT misread | 6.0 to 14.5e-3, factor 2.4 | group_E.md, 06_synthesis.md | E-04, E-01 | no |
| 3 | D-05 did not address the selection rule or the sense of "comparable" | reply added; confidence Medium | group_D.md, 06_synthesis.md, claims.json | D-05 | no (confidence only) |
| 4 | E-02 did not address "primarily" | reply added | group_E.md | E-02 | no |
| 5 | C-003 reference year; verification line; render resolution in limits | fixed | citations.json, 06_synthesis.md, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review cites. The paper's own references that were not opened support no statement of the review.
