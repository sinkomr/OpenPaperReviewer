# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Yin et al., Cryst. Growth Des. 26, 7247 | abstract | error | misattributed | author list was garbled; fixed from the record. The abstract also says the NMR is consistent with the powder phase diagram and that powder magnetization data exist, which the review had left out; added (B-13, D-08, synthesis) |
| C-002 | Inorg. Chem. 65, 16860 | abstract | error | misattributed | reference had no authors; added from the record |

Valid: C-003 to C-010 (8 sources). C-011 (record of the article at the locator of ref. 10, cited in Phase 1) was missing from the table; added after checking.

Access and checks: record lookup (verify_citations.py) on all entries. The quotations of C-003, C-004, C-006, C-007 and C-009 were matched mechanically against the downloaded texts. For C-003 the Y-phase relaxation passage was read (no linear-T law stated); C-004 was searched for "supersolid" (no match). C-001 and C-002 abstracts were read again through Crossref. The record lookup reports a publisher correction for C-011; only the locator is used. ACS publisher pages were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06 raw slopes per T | 0.045, 0.078, 0.063, 0.063, 0.038, 0.034, 0.075, 0.023 | same | e.g. (0.38-0.225)/2 = 0.078; (0.76-0.675)/2.5 = 0.034 | yes |
| D-06 slope uncertainty | about 0.028 | 0.028 | 0.04·√2/2 | yes |
| C-10 rate ratio at 8 T | 6 | 6.0 | 3.6/0.6 | yes |
| C-10 activation prediction | 6e6 | 6.1e6 | exp[7.5(3.333-1.25)] = e^15.6 | yes |
| C-10 local exponent | 1.8, "as for 6 T" | 1.83 (8 T); 1.42 (6 T) | ln6/ln2.67; ln(2.4/0.9)/ln2 | 6 T no; corrected |
| B-10 frustration ratio | 23-29; 15-18 | 22.7-27.5; 14.8-17.9 | 52.3 or 34 over 2.3 or 1.9 | yes, to rounding |
| B-03 Curie-Weiss | 51 K; 34 K | 51 K; 34 K | (50-1.53·15)/0.53; (50-1.71·15)/0.71 | yes |
| C-09 | Delta/T 3.4-7.7 | same | 7.73/2.3; 7.73/1 | yes |

Figure values behind Critical and Major findings (Figs. 3-9) were looked at again; they agree with the review within reading error.

## 3. Quotations

All 52 claim texts were matched with build_claims.py: 50 exact. A-05 and D-09 were not matched mechanically (neither is Critical). D-09 was checked by hand: it is verbatim, split by a page break. A-05 was checked by hand: it is verbatim, broken in the extracted text by the adjacent equation. Quotations inside the blocks of Critical and Major findings agree with the text.

## 4. Consistency

No difference between blocks, synthesis table and claims.json was found before the changes below; claims.json was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 | the text calls the features "plateau-like" and says magnetization must verify them; 1.6 K and powder averaging smear plateaus | yes (D-08) | none; Critical kept: introduction and abstract drop the caveat, and smearing does not give a slope maximum. Published powder magnetization, unread, noted | — |
| B-09 | wording is "suggesting" and "candidate"; single crystals are said to be needed; gapless 1/T1 is what a supersolid would give | yes (B-09) | none; Critical kept: gapless relaxation does not single out a supersolid, so no narrower supersolid statement is supported | — |
| B-13 | the 4 T peak is gone, the 8 T state differs, and HC1 is said to be imprecise | partly | verdict Unsupported → Partially Supported; severity Critical → Major | Sec. III.B ("HC1 is not precisely determined"); Figs. 2a, 3, 4a: a field-induced change between 0.5 and 8 T survives, its location and TN→0 do not |
| B-06 | peaks or steps are marked at 0.5, 1, 2 T | yes | none | — |
| B-08 | 2 and 4 T are linear down to 0.3-0.4 K | yes | none | — |
| C-01 | splitting at 8 T; single crystals split above 9 T | yes | none | — |
| C-02 | Fig. 4a shows three features at 8 T | no | answered in the block; verdict kept, since the range 4-18 T and Fig. 6a do not show them | — |
| C-03 | the 8 T onset is abrupt | yes | none | — |
| C-04 | the P1 position starts to fall near 2 K | yes (text defines TN by the split) | none | — |
| C-05 | the paper says the dome is "not well established by our data" | no | severity Major → Minor | end of Sec. IV.B (p.4-5); abstract and summary do not rest on a dome |
| C-07 | Fig. 9 error bars overlap or touch at every field | partly | verdict Contradicted → Partially Supported; Major kept (about 1 K differences and Fig. 5 against Fig. 9) | — |
| C-08 | the rate drops steeply below Tx | yes | none | — |
| C-10 | Fig. 7b fits are linear over a stated limited window | partly | verdict Contradicted → Partially Supported, since the review itself states a narrower form that holds; Major kept | — |
| D-03 | the gap rises above 18 T and the shift saturates | yes | none | — |
| D-06, D-07, D-09 | derivative is called a guide to the eye; points agree with 1/3, 2/3 within error | yes | none; the abstract states them without the caveat | — |
| E-01 | dashed lines are guides | yes | none: the caption says boundaries are determined by the data | — |
| E-02 | "proposed", and Sec. VI says powder NMR cannot fix spin configurations | no | severity Major → Minor | Fig. 9 caption; end of Sec. VI; the supersolid and plateau conclusions are judged under B-09 and D-08 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-13 rated as not standing in any form | defence pass | group_B, synthesis, claims.json | B-13 | yes; Critical → Major |
| 2 | C-05 ignored the paper's caveat | severity lowered | group_C, synthesis, claims.json | C-05 | no; Major → Minor |
| 3 | C-07 did not allow for overlapping error bars | restated | group_C, synthesis, claims.json | C-07 | yes |
| 4 | C-10 verdict did not match the narrower form it states | verdict changed | group_C, synthesis, claims.json | C-10 | yes |
| 5 | E-02 ignored the paper's caveats | severity lowered | group_E, synthesis, claims.json | E-02 | no; Major → Minor |
| 6 | 6 T exponent misstated | 1.4 | group_C | C-10 | no |
| 7 | C-02 did not mention Fig. 4a | added | group_C | C-02 | no |
| 8 | favourable content of C-001 omitted; published magnetization not flagged | added | group_B, group_D, ref_new, synthesis | B-13, D-08 | no |
| 9 | C-001, C-002 reference text; C-011 missing | fixed and added | citations.json, synthesis | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was removed; the two corrected entries changed only in author text).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. The paper's ref. 37 (unpublished) could not be read and no finding rests on its content. C-001 and C-002 were read as abstracts only.
