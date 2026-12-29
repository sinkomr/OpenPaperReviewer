# Verification log

Done in a fresh context: yes
Web access: yes (hal.science blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Lebert et al. (Ref. 16) | full_text | error | unsupported | A-01 re-judged: the source also writes x = 0.1; only the x = 0.14 label differs |
| C-009 | Minola et al. (Ref. 21) | full_text | error | other | quotation replaced; "parallel channel" changed to "σ-incident channel" in E-03 |
| C-008 | Kirtley et al. (Ref. 4) | metadata | could not open | — | stays unverified; search for an open copy logged in Phase 4 |

Valid: C-002 to C-007, C-010, C-012 (8 sources). Newly opened in this phase: C-011 (Ref. 27, as arXiv:2609.22400v2), C-013 (Ref. 58), C-014 (Ref. 46), C-015 (Ref. 18), C-016 (Ref. 19). C-013 to C-016 were cited in the review without an entry.

Records: verify_citations.py gave 11 matches and 1 entry without an identifier (C-011, since given its arXiv id). Quotations were matched against the downloaded texts; C-001, C-004 and C-009 did not match plainly because of two-column layout and were read in place. The C-007 quotation was checked against the Europe PMC abstract. On the final run C-014 is reported as a first-author mismatch: the registry record lists the family name as "IV" (the author is Šimkovic IV), so the record is the right one.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, C-03, I-1: ω0 | 271, 233, 382, 406 meV | 271, 233, 382, 406 | √(ω_q² + Γ²) | yes; ω_q and Γ re-read from Figs. 12, 6e within reading error |
| I-1: Eq. B6 check | matches the plot | 191, 145, 330, 346 against 185, 148, 325, 350 | Eq. B6, re-derived from Eq. B5 | yes, within 6 meV |
| C-03: grazing, x = 0.18 | not stated | ω0 about 260 meV | Γ ≈ 220 solves Eq. B6 for ω_q = 140, ω_max = 176 | added |
| C-03 | 139, 111 meV; 49%, 39% | same | 287 − 148; 287 − 176 | yes |
| D-01: undoped excess | 20–25% | 25–32% | 359/287, 344/261, 411/328 | no; corrected |
| D-01: (0.125,0.125) | about 200 meV; factor 2 | about 190; 1.8 | Fig. 6b; 191/104 | no; corrected |
| D-02 | 204, 86, 46 meV | same | 359 − 155, 344 − 258, 411 − 365 | yes |
| B-04 | 12% | 12.1% | 4 sin² 10° | yes |
| D-07 | 0.19 → 0.13 eV | 0.36 − 0.17; 0.36 − 0.23 | Fig. 17a | yes |
| D-08 | 0.14 and 0.40 eV | same | Fig. 17b | yes |
| A-05 | 1.70, 2.07, 2.36 eV | same | Eq. B4 | yes |
| Topic 1 | 4 sin²β ≈ 1.4 at β ≈ 36° | 1.38 | | yes |

## 3. Quotations

build_claims.py matched 31 of 38 claim texts exactly and 2 (D-08, D-09) as words only. Those two and the five not found (B-02, D-04, D-06, E-01, E-02) were compared by hand with the layout text: all are verbatim, broken by hyphenation or columns. The paper quotations behind B-01, C-07, E-02 and E-03 were checked the same way.

## 4. Consistency

No difference was found before the changes below. claims.json was rebuilt from the registry and the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Sec. III reports the weak non-spin-flip signal itself; "only spin flip" means spin flip dominates | yes: the conclusion says "only" and drops the caveat | none (Major) | — |
| C-01 | The paper compares ω_max, says so, and ω_q is equally flat | partly | verdict lowered to Supported; severity removed | Sec. III C, App. B3, Fig. 12: the declared quantity and ω_q are unchanged at (0.5,0); a rise in the unreported ω0 is no softening, so the conclusion's "absence of softening" holds |
| C-03 | ω_max is declared; ω_q softens even more | yes, now stated in the block | none (Major); confidence High → Medium | — |
| D-01, D-02 | Sec. IV A already says "qualitative agreement" and "systematically overestimated" | yes: abstract and Sec. V drop the caveat | none (Major); numbers corrected | — |
| D-10 | Sec. IV A gives a hopping-path argument citing Refs. 17 and 57 | yes: an argument, not a test, and carried into Sec. V | none (Major) | — |
| E-02 | Sec. IV B states where the signal is present and weak at each doping; "residual" is the π_in one | no | verdict lowered to Partially Supported; severity lowered to Minor | Sec. IV B, first paragraph and the x = 0.10 sentence: the residual at x = 0.18 is as observed; only "re-emerging" needs tying to π_in along (h,h) |
| E-03 | The paper says more measurements are needed | no | severity lowered to Minor | Sec. IV B, last sentence, and Sec. V ("will require further investigation"): the limitation is stated and the conclusion does not build on the assignment |
| E-05 | Hedged suggestion on which nothing rests | no | severity lowered to Minor | Sec. V reports the Raman softening and its agreement with ED without the (h,h) assignment; withdrawing the sentence leaves every conclusion |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 16 said to use only x = 0.11 for the underdoped crystal | source also uses 0.1; claim about sample identity holds | group_A, ref_16, 05, 06, citations | A-01 | yes: Partially Supported/Minor → Supported |
| 2 | C-01 rated against ω0, which the paper does not claim | re-judged (defence pass) | group_C, 06 | C-01 | yes: Partially Supported/Major → Supported |
| 3 | D-01 numbers and "opposite nodal trends" (data are flat within error, as C-06 says) | corrected | group_D, 06 | D-01 | no |
| 4 | D-08 Contradicted although the 0.40 eV feature does not move | narrower statement holds | group_D, 06 | D-08 | yes: Contradicted → Partially Supported (Minor) |
| 5 | E-02, E-03, E-05 over-rated | see defence pass | group_E, 06 | E-02, E-03, E-05 | E-02 yes; severities of all three |
| 6 | Ref. 27 recorded as not readable | read from arXiv; values agree | ref_27, 01, group_E, 06, citations | E-04 | no |
| 7 | Refs. 18, 19, 46, 58 cited without entries or unread | opened and entered | group_D, group_E, group_F, 06, citations | D-05, E-04, F-02 | no |
| 8 | E-03 cited Ref. 21 for the "parallel channel" with an unrelated quotation | wording and quotation fixed | group_E, citations | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Ref. 4), on which F-03 (Cannot Evaluate, Cosmetic) rests. Published versions of most sources were not opened; preprints or manuscripts were read.
