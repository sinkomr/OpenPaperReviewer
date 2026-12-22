# Verification log

Done in a fresh context: yes
Web access: yes (checks used the source PDFs downloaded in this run and the record lookup script)

## 1. Sources

List of sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Imamura et al., PRX 14, 011045 (2024) | none | could not open (not attempted) | — | added as unverified; no finding rests on it |
| C-016 | Kitagawa et al., Nature 554, 341 (2018) | none | could not open (not attempted) | — | added as unverified; no finding rests on it |
| C-017 | Shragai et al., Nature 652, 1166 (2026) | metadata | could not open (not reopened) | — | added as unverified; no finding rests on it |

Valid: C-001 to C-014 (14 sources). Quotations for C-001, C-006, C-007 and C-012 did not show the statement attached to them; each was replaced with a passage from the opened source that does. Record lookup: 11 matched; C-011 and C-012 differ only in preprint against journal year; C-005 returned HTTP 429 and was confirmed from the opened arXiv version. The passages behind the Major findings (C-002, C-003, C-005) were reread.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, E-06, I-2 | B* = 1.09 T + 1.8 T | 1.095 ± 0.028, 1.76 ± 0.44 | unweighted line through the twelve digitized points | yes |
| A-05 | B*/T 1.39 to 1.17 | same | point by point | yes |
| D-02, I-5 | gc² = 0.10 ± 0.31; gab 2.78 | 0.10 ± 0.31; 2.78 | g = 2.399·11.2/(0.6717 B*), linear fit in g², Fig. 2c values | yes |
| B-02, I-1 | 82 and 120 mJ/mol-K | about 76 and 113 | pixel reading of Figs. 5a, 4a, less background | within the stated 15 |
| B-01, I-1 | model 47, 168, 2×10⁻⁴ mJ/mol-K | 47, 169, 2.2×10⁻⁴ | A R x²eˣ/(1+eˣ)², x = 2.86·0.6717 B/T | yes |
| A-05 | 1.28 T/K | 1.276 | 2.399/(2.8·0.6717) | yes |
| C-05 | tail 0.06 J/mol-K | 0.059 | x = 6.06 | yes |
| C-01 | hump 0.30 J/mol-K | 0.303 | 0.083·8.314·0.439 | yes |
| E-07 | intercept "1.5 K in gµB B" | 3.5 K (1.4 K is that divided by 2.4) | 2.86·0.6717·1.8 | no, corrected |
| Sec. 2, Topic 5 | seventeen orientations | sixteen | legends of Figs. 2b, 3b | no, corrected |

## 3. Quotations

All 33 claim texts were matched against plain.txt: 31 exact. C-04 and E-06 are split across pages in the text extraction and were checked by hand; both are verbatim.

## 4. Consistency

No mismatch between blocks, synthesis table and claims.json before or after the changes (claims.json rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | the paper says "approximately linear" | partly | none: headline proportionality from the boundary still has to be narrowed | — |
| B-01 | the T-dependent amplitude is shown openly | yes | none: the universal-scaling conclusion does not carry that limit | — |
| B-02 | below 11 K there are ordering anomalies and an upturn | yes, partly | none: the high-field mismatch at 6.7 K remains | — |
| D-02 | values are approximate; strong anisotropy and the c-axis statement do not need them | no | verdict and severity lowered | Fig. 2c shows the anisotropy directly; p.7 needs only a small gc |
| E-01 | claim is hedged; p.2 gives the expectation, p.6 the window | partly | answered with evidence; Major kept | — |
| E-02 | p.2 states the perturbative expectation and Fig. 1c shows a different field dependence | no: the review said it was never stated, which was wrong | verdict and severity lowered | p.2 (flux gap unchanged, Majorana gap ∝ hx hy hz/K²), Fig. 1c, p.6: the qualitative difference stands |
| E-06 | the relation stays continuous and roughly linear to 8 K | partly | verdict lowered to Partially Supported; Major kept | Fig. 1c (B* continuous to 7.9 K, within about 19%); p.3 "approximately linear": continuity survives, proportionality does not |
| E-07 | worded as a non-detection; growth of A is discussed on p.6 | partly | none: offset and low-temperature mismatch are not addressed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 said the expected field dependence is never stated; p.2 states it | rewritten; Unsupported/Major to Partially Supported/Minor | group_E, synthesis | E-02, E-01 | yes |
| 2 | D-02 severity and verdict too strong: gab and strong anisotropy hold, conclusions stand | Unsupported/Major to Partially Supported/Minor; issue I-5 moved to minor points | group_D, synthesis | D-02 | yes |
| 3 | E-06 rated Contradicted although a narrower form holds, as in A-05 | Partially Supported; Major kept | group_E, synthesis | E-06 | yes |
| 4 | E-07 intercept converted wrongly | 3.5 K | group_E | E-07 | no |
| 5 | seventeen orientations | sixteen | 05_methods, synthesis | — | no |
| 6 | four source quotations did not show the point | replaced | citations.json | F-01, F-03, F-04 | no |
| 7 | Refs. [3], [13], [32] mentioned but not in the citations table | added as unverified | citations.json, synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (T* points of Ref. [3], read only from the paper's Fig. 1c), C-016 (part of the F-04 citation list), C-017 (reference triage only). No Critical or Major finding and no Contradicted verdict rests on them.
