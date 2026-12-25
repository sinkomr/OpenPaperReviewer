# Verification log

Done in a fresh context: yes
Web access: yes

Source texts were read from the copies downloaded earlier in this run (arXiv, PMC, Nature); the two abstracts (C-008, C-009) were fetched again from OpenAlex. All 12 records were looked up with `verify_citations.py`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Long et al., arXiv:2601.14526 | full_text | error | misattributed | title given was not that of the arXiv record read; changed. Support for the review's statements holds |
| C-006 | de las Heras et al., arXiv:2512.04819 | full_text | error | misattributed | year 2026 changed to 2025; d-wave restriction of the result added to D-02 and I-3 |
| C-010 | Bergeret and Tokatly, arXiv:1211.3084 | full_text | error | misattributed | year 2013 changed to 2012 |
| C-013 | no entry: an id used in A-04, A-06 and P-12 for the Nature paper | abstract | error | other | replaced by C-012 |

Valid: C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-011, C-012 (9 sources). Their quotations were found in the source text (C-008 and C-009 in the abstracts).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | d = 0.2784, 0.2851 nm | 0.27836, 0.28511 nm | 0.15406/(2 sin θ), θ = 16.065°, 15.675° | yes |
| B-02, I-4 | 2 uohm cm; pristine 18-66 | 1.98; 17.6-66 | R × 1.1 um × 10 nm / 150 nm, R = 0.27, 2.4, 9 ohm | yes |
| B-06 | resistances differ 10 to 30 fold | 9 to 33 | 2.4/0.27, 9/0.27 | yes, roughly |
| C-02, I-1 | 2.6, 4.7, 8, about 22 ohm | 2.6, 4.7, 7.8, 22.9 | pixel colours of Fig. 4 against its colour bar | yes; isolated single points at high current read near zero (wording corrected) |
| C-04 | 7-10 times normal resistance; sixfold current scale | 6.5-9.6; 6.1 | 2.6/0.40, 2.6/0.27; 43/7 | yes |
| C-03 | widths 8.7, 7.5, 7.4 mT; side/centre 0.66 | same | 4.9+3.8, 11.3−3.8, 12.3−4.9; 4.6/7 | yes |
| C-03 | 12.5 mT; 235 nm; 430 nm | 12.53; 235; 427 | Φ0/(W L), W = 1.1 um | yes |
| D-02, D-03 | 2.9, 156, 221 nm | 2.95, 155.9, 220.5 | sqrt(ħD/(n π kB T)) | yes |
| D-04 | 50, 1.7 orders | 50, 1.70 | 150/3 | yes |

## 3. Quotations

All 28 claim texts were matched against `paper.txt`: 26 exactly and D-01 as words only (checked by eye, its number is right). C-03 was not matched because the sentence breaks across pp. 4-5; checked by eye and verbatim. Other quoted strings in the phase files that did not match the paper are quotations from sources, checked in section 1.

## 4. Consistency

`claims.json` was rebuilt from the blocks. A-04 and A-06 carried the non-existent id C-013 in their basis. `run.json` said `partial` while every source was confirmed; it now says `all` after the corrections above. After the change to C-03 the blocks, Appendix A and `claims.json` agree; counts are 7 Supported, 6 Partially Supported, 13 Unsupported, 2 Contradicted; 4 Critical, 12 Major, 5 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | Fig. 4 is the strained junction (caption, p. 4) and shows phase-coherent lobes | yes: its resistance and current scales do not match Fig. 3 | none; stays Critical | — |
| D-04 | Eq. (1) with E_ex from T_N is the estimate ref. [10] published for an antiferromagnet, and the ratio is insensitive to D upward or downward by modest factors | partly | answered in D-02 and I-3: precedent noted; it is not shown for a collinear altermagnet, and the 150 nm path is itself not established (B-02); stays Critical | — |
| D-05 | the conclusion claims only "possible evidence" (p. 5) | partly | answered: pp. 3-4 state it strongly, and no narrower triplet result is shown; stays Critical | — |
| E-01 | XRD shift, Hall loop and a pristine control (Figs. 2, 3b) | yes | none | — |
| A-03, A-04, A-06 | the XRD shift and Hall contrast are measured; ref. [21] links distortion to AHE | yes | none; C-013 replaced by C-012 | — |
| B-02 | zero-voltage I-V with temperature dependence, plus the pristine control | yes | none | — |
| B-06 | same nominal geometry, so a pinhole would be expected in both | yes: shorts are device-specific | none | — |
| C-02 | I_c was taken at a resistance threshold; the lines follow an 8-10 ohm contour | no | answered with evidence; stays Contradicted, Major | — |
| C-03 | "period" means node spacing, observed 7.4-8.7 mT, and the paper attributes departures from Eq. (2) to non-uniform current | partly | verdict changed from Contradicted to Partially Supported, confidence High to Medium; severity stays Major | p. 4, "may be associated with a nonuniform current distribution", and Fig. 4 node spacings: a period near 8 mT survives as node spacing, not as agreement with Eq. (2) |
| D-01 | D can be derived from the transport data of ref. [36] | yes | none; no derivation or value is given | — |
| D-02, D-03 | follows ref. [10]; D is of plausible order | partly | precedent added; stays Unsupported, Major | — |
| D-06 | the introduction calls the mechanism "possible" (p. 2) | yes | none: pp. 3 and 5 state it as fact | — |
| E-02 | altermagnets have no net moment by definition | yes | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Citation id C-013 did not exist | C-012 | group_A, 01, claims.json | A-04, A-05, A-06 | no |
| 2 | C-03 judged Contradicted although observed node spacing is near 8 mT | Partially Supported; block and I-1 rewritten | group_C, 06, claims.json | C-03 | yes |
| 3 | C-02 did not consider a threshold definition of I_c | added | group_C, 06 | C-02 | no |
| 4 | "at least 2.6 ohm everywhere" ignored isolated low points | reworded | group_C, 00 | C-02, C-04 | no |
| 5 | I-3 called the 3 nm estimate ferromagnet-type and cited C-004, which applies it to an antiferromagnet; d-wave restriction of C-006 omitted | reworded | group_D, 06 | D-02, D-04 | no |
| 6 | "films are usually dirtier" rested on one study | narrowed to that study | 06 | B-02 | no |
| 7 | C-011 comparison did not say the c value is a bulk one | stated, with that study's film values | group_A, 06, citations.json | A-02 | no |
| 8 | Titles and years of C-001, C-006, C-010 | matched to arXiv records | citations.json, 06 | — | no |
| 9 | Citation-verification field inconsistent | `all` | run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008, C-009 and C-012 were read as abstracts only. The paper's background references are not sources of this review and were checked as records only (refs. 28 and 37 not checked).
