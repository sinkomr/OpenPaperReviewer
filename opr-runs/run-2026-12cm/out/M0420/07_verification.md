# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: 16 of 17 entries matched their public record by identifier; C-017 has none. Quotations: those of C-001 to C-006, C-009 and C-011 to C-013 were matched against the source text, and those of C-007, C-008, C-010 and C-014 against the abstract (OpenAlex). Re-opened for the findings that rest on them: C-001 (text and Fig. 6 image), C-003, C-007, C-008, C-009.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Lockwood and Cottam 1988 | abstract | could not open | — | stays unverified; F-03 stays Cannot Evaluate |
| C-016 | Cottam and Lockwood 2019 | abstract | could not open | — | stays unverified; no verdict rests on it |
| C-017 | Li, PhD thesis 2024 | none | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-014 (14 sources). No source was found in error. The searches for open copies of C-015 to C-017 are those logged in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, Methods Topic 5: offset of open circles from [15] | 0.47–0.50 cm-1, 123–323 K | 0.49–0.51 | open circles (Fig. 1E) minus red points (Fig. 6 of [15] preprint), both re-read, 11 temperatures | yes, range widened to 0.47–0.51; a 343 K open circle with no counterpart was added |
| C-04: Tg(3) PM row at 0 K | 109.44 against 110.0 plotted | 109.44, 110.0 | 109.9 − 0.46; curve start in Fig. 1E | yes |
| B-06: Table 2 Tg(3) row "matching" [15] | match | [15] curve about 109.54 at 0 K, 106.0 at 345 K; row gives 109.44, 105.87 | Eq. (4), hc/k = 1.4388 cm K | to about 0.1; wording changed |
| B-01, B-04: Eg deficit at 5 K | 1.30 cm-1 | 1.32 | 109.06 − 107.74 (pixel reading) | yes |
| B-01: Tg(1) departure | 0.18 | 0.19 | 98.57 − 98.38 | yes |
| I-1: Eg, 80 to 5 K, G term and spin term | −0.41, +0.08 | −0.41; spin term at most 0.15 | 0.33 − 0.736; 9.7 × 1.6/107.3 = 0.145 | yes; the G-term change needs no assumption about <S^z>0 |
| C-04, Methods: S(0) needed | 1.55–1.74 | about 1.4–1.8 | (red start − (Ω − G)) × Ω/C: 1.79, 1.4, 1.75, 1.65 | no; corrected |
| Methods Topic 3: Tg(3) net departure | +0.45 | about 0 against the plotted baseline | plot implies Ω ≈ 110.45, G ≈ 0.45; −5.05 + 0.83 + 4.11 | only against the tabulated PM row; note added |
| B-09 | 1.2%, 0.18%, 0.08–0.3% | same | 1.30/109.05; 0.18/98.4; 0.14/184.4 and 0.55/184.4 | yes |
| A-05: crossed Eg intensity | 3b² sin²2(θ+φ) | same | sum over the two Eg tensors | yes |

## 3. Quotations

All 37 claim texts were compared with the paper's text. The claim script matched 7; its other 30 failures come mostly from dropped ligatures. Allowing for those, 35 matched. B-04 and C-03 were checked by hand against the text and p. 5 and are verbatim. No mislocation was found among the Critical and Major findings.

## 4. Consistency

The synthesis Appendix A had 17 rows of citation entries appended to the claim table; they were removed. No claim differed in verdict, severity or confidence between block, table and `claims.json` after the changes below; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | The agreement is only claimed as qualitative (Conclusions); Ω and G may change in the ordered phase through magnetostriction or new decay channels | partly | answered in I-1; severity kept: Eq. (4) contains neither effect and its spin term cannot soften | — |
| B-01 | Departures are visible in all four modes | yes | none | — |
| B-03 | Tg(1) departure is real and Tg(2) points lie below the curve | yes | none | — |
| B-05 | 50–70 K points fall steadily below a same-instrument baseline | partly | answered in I-3; kept: no same-instrument 80–90 K point, doublet unresolved | — |
| C-02 | Curves follow the data | yes | none | — |
| C-03 | Tyablikov-type correlators are proportional to <S^z> (p. 5) | yes | none; the paper names the zeroth effective field | — |
| C-04 | TN (p. 3) and the approximation (p. 2) are given, so <S^z>(T) follows | no | answered: block and I-1 corrected; kept Major, S and uncertainties are missing and one row misses its curve | — |
| C-08 | Eg alone shows the coupling | yes | none | — |
| B-06 (was Major, Contradicted) | The circles are [15]'s data on this instrument's scale | partly | verdict lowered to Partially Supported; severity lowered to Minor | Fig. 1E: the shifted circles agree with this study's filled points at 103–140 and 260 K, so stating the shift leaves every conclusion standing; the Tg(3) drop is judged separately (B-05) |
| E-04 (was Major) | The mechanism is offered as tentative | no | severity lowered to Minor | p. 7, "tentative frameworks for consideration"; Abstract and Conclusions offer it for discussion only; C-08 rests on Fig. 1, not on the Mössbauer argument |
| F-01 (was Major) | The sentence concerns analysis of SPC, and p. 4 credits [18] | no | severity lowered to Minor | Abstract and Conclusions (p. 8) make no priority claim, and p. 4 acknowledges earlier similar observations, so rewording the introduction leaves every conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 rated Contradicted, Major, for an unstated constant shift | Partially Supported, Minor; 343 K point noted | group_B, ref_15, synthesis | B-06 | yes |
| 2 | E-04 rated Major | Minor | group_E, synthesis | E-04 | severity only |
| 3 | F-01 rated Major; p. 4 of the paper not used | Minor; p. 4 added to evidence and basis | group_F, synthesis | F-01 | severity only |
| 4 | "The paper gives no TN" | TN about 90 K is given; S and <S^z>0(T) are not | group_C, 05_methods, synthesis | C-04 | no |
| 5 | S(0) range 1.55–1.74 | about 1.4–1.8 | group_C, 05_methods | C-04 | no |
| 6 | Tg(3) net departure +0.45 shown without saying it is against the mis-stated PM row | note added | 05_methods | C-01, C-04 | no |
| 7 | B-05 compared values across two frequency scales | rewritten | group_B | B-05 | no |
| 8 | Citation rows inside the claim table | removed | synthesis | — | no |
| 9 | C-007 quotation did not include the moment direction the review uses | quotation extended | citations.json | E-04 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 and C-016 (abstracts only): the MnF2 percentages (F-03, Cannot Evaluate) and the correlator form in [8]. C-017 (thesis [18], not opened): what that thesis shows (B-05, B-08). The published version of [15] (C-001 was read as a preprint): the B-06 shift. Values from [15] and from this paper were read from figures, not from data files.
