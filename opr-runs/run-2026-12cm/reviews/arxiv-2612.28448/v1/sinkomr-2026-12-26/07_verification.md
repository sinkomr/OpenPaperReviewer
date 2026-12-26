# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | [14] Khaidukov et al. 2021 | metadata | could not open | none | stays unverified; E-05 remains Cannot Evaluate |
| C-002 | [15] Yamaga et al. 2012 | metadata | could not open | none | stays unverified; E-04 rests on the paper's own Table 2 |
| C-003 | [16] Martin et al. 2023 | metadata | could not open | none | stays unverified; D-06 remains Cannot Evaluate |
| C-004 | [26] van Wijngaarden et al. 2010 | metadata | could not open (not attempted beyond the record) | none | no verdict rests on it |
| C-008 | [34] Förster 1948 | abstract | could not open the full text | none | stays unverified; no verdict rests on it |

Valid: C-005, C-006, C-007 (3 sources). No Critical or Major finding and no Contradicted verdict rests on an outside source. The quotations for C-005 (preprint in the work folder), C-006 and C-008 (abstracts fetched again from OpenAlex) and C-007 (saved Europe PMC XML) were matched again. The Phase 4 searches for open copies of [14]–[16] were not repeated.

Record check (`verify_citations.py` on `citations.json`): 7 match; C-005 differs in year only (Crossref 2026, OpenAlex 2025). The volume, 169 in the OpenAlex record against 161 in the paper, was confirmed. No source was marked as an error.

## 2. Numbers

Recomputed with new code (own site lists, own fit routine) or from the tables and page renders.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01: LiYF4 5% at 32 µs | data 1.03, curve 0.84 | curve 0.838; data about 1.03 | eq. 5, s = 6.5, C 2.806e4, W 112.7, c 0.05; Fig. 9a | yes |
| F-01: late-time data/curve, 5% | 1.6, 0.76 (1.3), 1.4 | same | 0.0033/0.0021; 0.0088/0.0115; 0.0020/0.0014 (values read from Fig. 6, seen again) | yes, within reading accuracy |
| F-01, Topic 3: 10% scale error | best s moves by 1; C_CR about 3× | s 9/8/7 at 0.9/1.0/1.1; C_CR ratios 3.2 and 2.9 (LiYF4), 3.3 and 3.1 (KY3F10) | synthetic eq. 5 data at s = 8, refit (40 µs sampling) | yes |
| Topic 3: fixed s = 6, 10% error | C_CR 20 to 30% | +31%/−21% (LiYF4), +30%/−20% (KY3F10) | as above | yes |
| D-08, Topic 3: concentration 36% high | C_CR lower by 1.8× (s = 6), 2.2× (s = 8) | 1.80, 2.22 (LiYF4); 1.83, 2.22 (KY3F10) | as above | yes |
| D-08: RMS at s = 6 over minimum | 3 and 1.8 | 3.2 and 1.8 | 0.0149/0.0046; 0.0075/0.0041 (Fig. 7) | yes |
| D-08: KY3F10/K2YF5 at s = 8, 10 | about 4 and 9 | 4.2 and 8.8 | (6.304e5/2.25e5)(3.91/3.72)^8; (8e6/1.5e6)(3.91/3.72)^10 (plot readings) | yes |
| D-08: LiYF4/K2YF5 | 0.7 to about 1.5 | 0.71, 0.69, 1.5 at s = 6, 8, 10 | 1.634e4/2.3e4; 1.543e5/2.25e5; 2.3e6/1.5e6 | yes |
| C-08: RMS ratios, K2YF5 | 1.6 to 1.9 | 1.86, 1.81, 1.56 | Table 4 / Table 2 | yes (rounded) |
| C-05 | errors 0.3 to 0.6% of C_CR; C_CR changes up to 90× | 0.59, 0.43, 0.26%; 90.6× | 5.93e3/1.009e6; 120/2.806e4; 1.62e3/6.304e5; 2.541e6/2.806e4 | yes (0.26 rounds to 0.3) |
| E-04 | 59.5, 12.7, 3.9%; 51, 5.6–5.8, 0.8% | 59.5, 12.7, 3.9; 51.1, 5.6–5.8, 0.8–0.9 | 1 − η = W τ_avg | yes |
| D-04 | 61.2, 6.48, 0.43 µs; 0.94, 0.78, 0.62 at 15 µs | computed | 1/C_CR; eq. 5 | yes |
| D-09 | 1.48, 8.57 | 1.48, 8.58 | 2.12×0.70; 2.25×3.81 | yes |
| D-07 | KY3F10/LiYF4 1.075 | 1.075 | sum of (3.72/r)^6 within 50 Å | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text with `build_claims.py --paper`: 22 exact, 14 as words only (symbols and numbers lost in extraction), 2 not found (E-02, E-06). E-02 (extraction writes "ef f") and E-06 (hyphenated line break) were checked by hand and are verbatim. The claim texts of the Major findings (C-08, F-01) were read against the paper and are correct. One short quotation in the D-03 block was not verbatim and was fixed. Locations of the claims checked agree.

## 4. Consistency

No difference found between the blocks and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Major) | "Consistent" means one framework follows all hosts; early-time residuals are noted (Sec. 3.2.3); quantitative limits are stated (Sec. 4) | partly | answered with evidence; severity stays Major; confidence High to Medium | — |
| D-08 (Major) | The claim does not order K2YF5 and LiYF4; the paper calls them similar and KY3F10 larger, and that contrast holds at every exponent checked | no: the narrowing rested partly on an ordering the paper does not claim | verdict lowered to Supported (severity Major to none); s = 6 and composition kept as a caveat in Sec. 4 of the synthesis | Sec. 3.2.5 ("similar for K2YF5 and LiYF4, but is larger for KY3F10") and Sec. 4 (LiYF4 against KY3F10; "host-dependent fitted effective coupling strengths"; particle size may contribute). The conclusion survives because KY3F10 stays largest at s = 6, 8 and 10 (Fig. 7, Table 2, Fig. 8), by far more than the concentration uncertainty moves C_CR |
| C-08 (Major) | A lower RMS does not establish a better physical description (Sec. 3.2.6); both fits have structured residuals, so the data do not distinguish "clearly" | partly | answered with evidence (same parameter count, same direction at all fit starts); severity stays Major; confidence High to Medium | — |

Re-rating on the rubric's tests: F-01 and C-08 are headline claims of which a narrower form stands, so Major. D-08's remaining points leave the claim as written standing.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 narrowed on grounds the claim as written does not depend on | Supported; finding I-2 removed, caveat moved to synthesis Sec. 4; summary, Sec. 2, Sec. 8, Sec. 9 and Appendix A updated; former I-3 renumbered I-2 | group_D.md, 06_synthesis.md | D-08 | yes |
| 2 | Confidence of two judgement-dependent findings set High | Medium | group_C.md, group_F.md, 06_synthesis.md | C-08, F-01 | no |
| 3 | Quotation from Sec. 4 missing words | "largely before the resolved fit window" | group_D.md | D-03 | no |
| 4 | Reference [16] also bears on C-04 | added to `used_for` | citations.json | C-04 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [14] (C-001): E-05, the K2YF5 yields and continuum exponent quoted by the paper. [15] (C-002): the LiYF4 yields in E-04 and part of A-04 and D-06. [16] (C-003): the earlier s = 8 result, part of A-04 and D-06. [26] (C-004) and [34] (C-008): part of C-01. No Critical or Major finding and no Contradicted verdict rests on any of them.
