# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Gusev et al., PRB 109, 035302 (2024) | full_text | error | unsupported | the review said it prints md nd/τdh = mh nh/τhd; its sentence prints the product form, its Eq. (3) implies the ratio form. F-10 and the ref. [21] card patched; F-10 verdict stands |
| C-003 | Ziman, textbook | none | could not open | — | stays unverified; no Contradicted verdict or Critical severity rests on it |
| C-008 | Zaremba, PRB 45, 14143 (1992) | metadata | could not open | — | stays unverified; F-02 rests on the paper's own equations |

Valid: C-001, C-002, C-004, C-006, C-007, C-009 (6 sources); C-005 is corrected.

Record lookup: C-001, C-002, C-004, C-005, C-007, C-008, C-009 match (C-009's title compared by hand). C-006 is a DataCite DOI unknown to Crossref; confirmed from the Zenodo record itself. Quotations of C-001, C-002, C-004, C-005, C-007, C-009 were matched mechanically in the text files; that of C-006 in the record description. A text search of the ref. [30] preprint found neither α ≈ 3 for resistivity nor a factor 5–6.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | 3.1–3.6 at 0.35 T | 3.1–3.6 | 2.1–2.45 kΩ / (1.95 kΩ/T × 0.35 T = 0.68 kΩ) | yes |
| D-01, I-1 | low-field 3.6–4.5 (A), 4.0–5.3 (B) | 3.6–4.5, 3.8–5.4 | slope × Pe over every temperature column | B range corrected |
| E-01 | n = 2.18 ± 0.03, 2.23 ± 0.04 | same; 1.9–2.5 over sub-ranges | refit of ρi + cTⁿ | yes |
| E-02 | n = 0.9 ± 0.3, 1.3 ± 0.3; slopes 1.7–2.9 | same; B at 0.35 T: 1.4 ± 0.3; T² rms 27.5 vs 20.4 Ω (A) | refit of a + cTⁿ | yes; qualifier added |
| F-02, I-3 | α = kd, β = 0 at K3 = K4 = 0 | same | λ1 = K1, λ2 = K2 in Eqs. (5), (6); K1 < K2 swaps them | yes |
| F-06, I-3 | rms 0.5–1.6 / 0.4–1.4% (A); 1–5 / 1–3% (B) | A 0.5–1.6 / 0.4–1.4; B 1.1–6.3 / 1.0–3.4 | two-carrier fit at all temperatures | B corrected to 1–6% |
| F-08 | Fig. 5a slope 2.2–2.4 implies offset-dependent T² | constant + cT² fits Fig. 5a | K1 2.6→10.2; c = 7.6/2400 gives 3.5, 5.3, 7.3 at 20, 31, 40 K; c·100 = 0.3, as plotted at 10 K | no: reasoning corrected |
| F-13 | a/c = (r − 1)²/(4r), r = µ1/µ2 (α ≈ β) | f(1−f)(x−1)²/x | σi = ni e µi in Eqs. (8), (9); α ≠ β in general | formula corrected; conclusion holds |
| F-13 | a/c 4.4 (8 K), 0.8 (50 K) | 4.42, 0.81 | f, x from the fit | yes |
| B-02 | ≈ 28 | 27.9 | mh v²/ε | yes |
| B-05 | 3.23×10¹¹ cm⁻² | same | 0.95×10¹¹ × 3.4 | yes |
| F-03 | 0.036 | 0.036 | 15/418 | yes |
| F-11 | A rises about fourfold | 4 | qs doubles, U0² falls by 4 | yes |
| C-01, C-02 | 148, 99, 46, 17%; 886→617 Ω | same within 1 Ω | deposit at 0.29 T | yes |

Fig. 3a was viewed: colour bar runs purple (10 K) to red (50 K) with red highest, opposite to Fig. 2a; axis reads kΩ. Fig. 5a was viewed at 600 dpi.

## 3. Quotations

All 40 claim texts were matched against `pdftotext` output: 34 exact, 1 as words only (F-12), 5 not found (C-02, D-01, D-04, E-03, F-13). The six were compared by hand with the layout text and are verbatim up to line breaks, hyphenation and typeset symbols (F-13 writes a/c as a stacked fraction).

## 4. Consistency

Before correction no difference was found between blocks and the synthesis table. After correction `claims.json` was rebuilt from the registry and blocks, and the C-03 and F-06 rows of the synthesis table were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Point-by-point ρxy/B near zero field reaches about 8–11 | yes, D-01 Alternatives (offset growing with T) | none; stays Major | — |
| E-02 | Fig. 3b's own construction (difference from 10 K) follows a T² line | partly: a T² law differenced from 10 K would give log slopes above 2, and the free fit gives about 1 | T² fit quality added; stays Major | — |
| F-02 | A typographical error; Figs. 2c,d come from correct code | yes, but no code or correct form is available | none; stays Major, as the fit behind a headline comparison cannot be reproduced | — |
| F-06 | The failing model lacks intravalley scattering; the reviewer's fit has it | no | verdict Contradicted → Unsupported; stays Major (the only discriminating test) | Sec. V, p. 6 |
| F-08 | Fig. 5a itself follows constant + T² | no | reply accepted for the T² shape and text rewritten; stays Major because "universal mechanism" must be weakened in a headline claim | Fig. 5a answers the offset objection only |
| F-09 | ρ(0) follows T², so the gases behave as degenerate | yes: the stated regime is partially degenerate at elevated T | none; stays Major | — |
| F-13 | The listed limit 1/τdh ≫ 1/τhd gives the result; Fig. 3b was also computed numerically | partly | derivation restated; stays Major: λ1/λ2 needed is above about 28, Fig. 5a gives about 5, and the numerical curves use fitted rates (F-12) | — |
| G-02 | Figs. 2c,d and 4c,d look like the data | yes (F-05, G-02) | none; stays Major | — |
| G-03 | Several observables are described together | yes: three free rates per temperature and no shown failing model | wording updated with F-06; stays Major | — |
| G-04 | Interaction resistivity is 5–6 times impurity resistivity in this system and ρ(0) rises sixfold | yes: that covers the temperature dependence, not the field effects, which need only two carrier types | none; stays Major | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [21] misquoted on the momentum relation | restated; C-005 marked corrected | group_F, ref_21, citations.json, synthesis | F-10 | no |
| 2 | F-06 judged Contradicted with a model that differs from the one the paper describes | Unsupported; wording of summary, I-3 and G-03 adjusted | group_F, group_G, synthesis | F-06, G-03 | yes (F-06) |
| 3 | C-03 judged Contradicted although the error is in the figure, not in the quoted method statement | Partially Supported | group_C, synthesis | C-03 | yes |
| 4 | F-08 and I-2 said the T² of the rates depends on an unstated offset | Fig. 5a is consistent with constant + cT²; remaining points stated | group_F, synthesis, methods | F-08 | no |
| 5 | F-13 assumed α ≈ β | general two-carrier formula used | group_F | F-13 | no |
| 6 | E-02 omitted how much worse a T² fit is | added | group_E, synthesis | E-02 | no |
| 7 | Sample B ranges taken from a subset of temperatures; F-07 spread of K2 understated | recomputed | group_D, group_F, methods, synthesis | D-01, F-06, F-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The one corrected statement (C-005) appears only in its corrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Ziman): the textbook support the paper gives for A-03 and its simplified model in F-06; neither verdict rests on it. C-008 (Zaremba): the paper's theoretical basis (F-01, F-02, F-05) and the benchmark named on checklist card P-9; no finding rests on it.
