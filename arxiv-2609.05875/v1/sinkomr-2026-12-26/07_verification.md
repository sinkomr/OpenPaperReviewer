# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 19 of 19 DOIs in the table as received matched. All quotations from arXiv copies were matched mechanically against the downloaded texts. The abstract quotations for C-001, C-010, C-015, C-016, C-018 and C-019 were matched against OpenAlex or Europe PMC. Sources behind Major findings were reopened for the passages that matter.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kageyama et al. (2024), Ref. [40] | full_text | error: the review's description was incomplete | other (Table I, 550 nm to 310 nm, omitted) | statement rewritten; E-04 re-judged; status corrected |
| C-020 | Rice (1968), record only | metadata | could not open (only the record was seen) | other | statement dropped; status removed |

Valid: C-001 to C-008 and C-010 to C-019 (18 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-04, synthesis | ratio about 3-6; estimates 40-65 Ω/K | about 4-7; estimates about 40-60 | 234/39 = 6.0 (x = 0.55); 304/44 = 6.9 (0.60); 213/55 = 3.9 (0.70 vs estimate at 0.72); read from a crop of Fig. 4b | no, corrected |
| A-02, I-1 | MR at 20 K of -1, -5, -8 % | -0.6, -5.0, -8.4 % | fit script on the Fig. 3 vector points | yes |
| C-01, Topic 2 | exponent 0.74 (0.2-1.3); A1 = 8.9 µΩ cm/K; rms 0.0018 vs 0.0046 | same | fit script, to 8 K (0.2 is also the lower end of the search grid) | yes |
| C-03 | exponents 0.8-0.9 | 0.78-0.89 | fit script, to 5.5 and 6.5 K | yes |
| B-08 | exponent 1.8 (1.2-2.5) | 1.78 (1.18-2.53) | fit script, below 5.1 K | yes |
| B-04 | mean slope 1.3 µΩ cm/K | 1.35 | (47.2 - 43.7)/(3.4 - 0.8) | yes |
| B-05 | factor 5.6-6.5 | same | 0.96/0.17; 1.11/0.17 | yes |
| F-02 | factor 12 and 6 | 12; 6 | 305/25; 160/25 | yes |
| F-04, I-5 | about 5.5 kΩ per layer, kF·l about 5 | 5.5 kΩ, 4.7 | 0.33 mΩ cm / 6 Å; 25.8/5.5 | yes |

## 3. Quotations

All 43 claim texts were compared mechanically: 39 exact. B-07, D-05 and G-04 matched as words only and D-02 did not match; all four were checked by hand and are verbatim (the differences are subscripts and a hyphen lost at a line break).

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | A0 at x = 0.60-0.90 is below the CVT value at 0.48; Te-rich antiferromagnetic crystals show T² | partly | answered with evidence; Major kept | — |
| B-04 | the sentence is local to the nematic side and no conclusion uses it | no | severity lowered to Minor | abstract and Discussion conclusions concern x > xc; p. 10 leaves the nematic-side linear regime unexplained |
| C-05 | the paper itself reports T² below xc, so the claim means the Te-rich side | no | that reason removed; Major kept for narrow windows and growth method | — |
| C-06 | no return to T² at x = 0.70 and 0.80 argues against a fan | partly | answered; Major kept (growth method, x = 0.90 not shown) | — |
| D-02 | [21] finds Korringa behaviour over a wide interval | no | answered; Major kept | — |
| D-03 | "regime" means the composition range, which contains x = 0.58 | no | verdict lowered to Partially Supported; Major kept, since the headline D-06 needs low-temperature data | Fig. 4a: x = 0.58 lies in the T-linear composition range; the narrower statement holds for composition only |
| D-05 | [17] argues field insensitivity from pnictide elastoresistivity | yes, D-05 block | confidence Medium (abstract only for [23]) | — |
| D-06 | the wording is "can be taken as evidence" | yes | none | — |
| E-04 | [40] Table I shows 550 nm falling to 310 nm with S substitution | no | verdict lowered to Unsupported, confidence Medium; Major kept | [40] Table I (source, not the paper): a shorter wall is not a smaller domain, and no Te substitution is imaged |
| E-05 | the claim says "likely" | yes | wording on E-04 adjusted; Major kept | — |
| F-01 | "approximately"; the nematic-side regime is treated as separate | partly | answered; Major kept | — |
| F-04 | p. 10 states the reduced-plasma-frequency alternative | partly | answered; Major kept because the paper then asserts α ≫ 1 | — |
| G-03 | an outlook sentence; [17] shows enhanced pairing near xc | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [40] described without its Table I | rewritten; C-009 corrected; reference verdict Contradicts to Supports in part | group_E, ref_39, ref_40, synthesis, citations | E-04, E-05 | yes: Contradicted to Unsupported |
| 2 | "regime" read only as a temperature range | narrower reading credited | group_D, ref_21, synthesis | D-03 | yes: Contradicted to Partially Supported |
| 3 | B-04 rated Major although no conclusion rests on it | Minor; moved from the major issues to section 4; issues renumbered | group_B, synthesis | B-04 | severity only |
| 4 | Planckian ratio 3-6 | about 4-7 | group_F, synthesis | F-04 | no |
| 5 | Replies of the authors not addressed | added | group_A, C, D, F, synthesis | A-03, C-05, C-06, D-02, F-01, F-04 | no |
| 6 | Confidence High on a source read as abstract | Medium | group_D, ref_23, synthesis | D-05 | no |
| 7 | Ref. [1] volume stated from records alone | dropped from synthesis | checklist file, synthesis, citations | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the table. Ref. [18] was read as an abstract, so the paper's FeSe statements attributed to it remain unchecked and no verdict rests on them. Refs. [25] and [26], mentioned as the paper's support for T² in antiferromagnetic crystals, are reported as the paper's statement and were not relied on.
