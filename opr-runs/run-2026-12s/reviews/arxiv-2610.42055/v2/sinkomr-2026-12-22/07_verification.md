# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, not the reasoning of Phases 0 to 6)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | H. Wang et al., arXiv:2610.18470 | full_text | error | unsupported | patched: "stable 33 h operation" (C-05 block) is now "over 33 h without net loss"; the rate rises from about 5 to 8 Mcps in its Fig. 3(a) |
| C-011 | Watanabe et al. (1953) | metadata | could not open | n/a | kept, unverified; B-04 stays Cannot Evaluate |
| C-012 | Breskin (1996) | metadata | could not open | n/a | kept, unverified |
| C-013 | Yang et al. (2026) | metadata | could not open | n/a | kept, unverified |
| C-014 | Thirolf et al. (2019) | metadata | could not open | n/a | kept; only the record's author list is used |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources).

Method: `verify_citations.py` matched all 14 records (first author, year, title). Quotations of C-001 to C-009 were matched mechanically against text extracted from the downloaded preprints. C-010 was compared with the saved database entry. For the sources behind Major findings (C-001, C-002, C-003, C-010) the passages the review relies on were also read; Figs. 2 and 3 of C-003 were rendered.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, E-04 | 1.9 nW | 1.92 nW | 13.2e6 x 1.34e-18 / (0.2x0.8x0.6x0.6x0.8x0.2) | yes |
| E-02, I-2 | 0.38 nW at exit | 0.38 nW | 1.9 x 0.2 | yes |
| A-04, I-3 | 2.9 and 60 nm/° | 2.86 and 59.9 | Daimon formula, minimum deviation, A = 60° | yes |
| B-06, I-3 | 1.0 to 1.15 nm | 1.03 to 1.14 nm | 0.358° x 2.86; 0.358° x 3.19 (Eq. 3) | yes |
| A-03 block | 149.1 nm, 294 nm | 149.07, 294.0 | Eq. (3) at 43.8° and 55° | yes |
| E-01 | 0.76 | 0.758 | 0.251^(1/5) | yes |
| E-04 | ratio 10 | 10.0 | sqrt(2π) x 0.152 / 0.038 | yes |
| A-02 | 0.9 pW | 0.94 pW | 1.4e4 x 10 / 0.2 x 1.34e-18 | yes |
| A-07 | ratio near 300 | 307 | 4.3e6 / 1.4e4 | yes |
| E-03 | 2.5 | 2.52 | 6.3e3 / 2.5e3 | yes |

Figure values re-read at 300 dpi: Fig. 3 (pump peaks, baseline, upper axis), Fig. 4 (fit curve), Fig. 5(a), Fig. 6(a) and (c).

## 3. Quotations

All 38 claim texts were matched against the plain-text extraction: 33 exact, 1 as words only (F-05), 4 not found (A-03, B-01, B-06, F-02). The five were checked by hand: the differences are hyphenation at line breaks or a column break. All are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`; no problems reported. The synthesis tables were updated to the blocks. Appendix B source names, which were cut off mid-word, now give the full references.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (was Critical) | 2.5 is not an arbitrary max over min: the low value is where the scan starts, near 32 °C, so it is the gain from the unheated state to the best temperature | no | verdict lowered (Unsupported to Partially Supported), severity Critical to Major, confidence High to Medium | Fig. 6(a, c), Sec. 3.4, p. 5: first point about 2.5e3 cps at 32 °C, same level after cooling. The ratio survives as a gain within that scan; 4.8 nW remains only an untested extrapolation, since the state of the 1.9 nW measurement is not given |
| E-01 | Each factor is listed with a value and the product is stated as approximate | yes | none | — |
| E-02 | Sec. 3.5 says the power is generated in the crystal | yes: Sec. 4 says "delivering", so the conclusions ignore it | none | — |
| A-04 | The index data used may differ | yes: Fig. 3 axis and Eq. (3) also give about 3 nm/° | none | — |
| B-06 | 0.6 nm is offered as an instrumental upper bound | yes: the bound from the same data is about 1.1 nm | none | — |
| A-03 (was Major) | The claim states no accuracy; the calibration places both known lines near their wavelengths; calculated-angle gaps do not enter the fit to measured points | no | verdict lowered to Supported, severity removed, confidence Medium | Sec. 2.3, last paragraph, p. 3, and Eq. (3): 148.7 and 295 nm for 148.4 and 296.8 nm. The claim stands as written; the missing uncertainty is kept as a note |
| C-04 | "points to" is hedged | yes: heating not excluded, and the damage and annealing statements lean on it | none | — |
| C-05 | The loss over three scans and the photographs show it | yes, Topic 5 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 reasoning treated 2.5 as unrelated max over min and missed that the minimum is the scan's starting point | block, summary, synthesis, methods topic 2 | group_E.md, 05_methods.md, 06_synthesis.md, claims.json | E-03 | yes; Critical to Major |
| 2 | A-03 rated Major for a missing accuracy that changes no conclusion | block, synthesis (main problem removed, note added, I-5 renumbered I-4) | group_A.md, 06_synthesis.md, claims.json | A-03 | yes, to Supported |
| 3 | F-01 marked Contradicted although the statement is true and only the citation is wrong ([16] shows 10 µW) | verdict Partially Supported, confidence Medium (preprint of [15] read) | group_F.md, ref_15.md, 06_synthesis.md, claims.json | F-01 | yes |
| 4 | C-003 long run described as stable | "without net loss" | group_C.md, citations.json | C-05 | no |
| 5 | I-4 (was I-5) said another group "reported exactly this" | now states what [18] reported (fast fall at high UV power) | 06_synthesis.md | C-04 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (B-04, Cannot Evaluate; the pure-O2 remark is marked as recollection); C-012 (PMT quantum efficiency source, not opened); C-013 (C-05, C-07: the cited colour-centre study, not opened); C-014 (author omitted from reference [21], from the record only). No Critical finding remains, and no Contradicted verdict or Major severity rests on an unverified source.
