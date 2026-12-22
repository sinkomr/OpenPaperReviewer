# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has result error. Four were not opened beyond the record or abstract and stay unverified.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Parkin 1991 | abstract | could not open (abstract does not settle the point) | — | stays unverified |
| C-009 | Strohmeier 1990 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-010 | Nogués and Schuller 1999 | metadata | could not open | — | stays unverified; 1/t law taken from C-002 |
| C-011 | Roy et al. 2023 | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Record lookup (`verify_citations.py`): 11 of 11 match. Quotations for C-001, C-002, C-005, C-006 and C-007 were found in the downloaded texts; C-003 and C-004 abstracts were re-read from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07, I-2: metallic share in Fig. 5b | 8% (10% without satellite) | 7.4% (9.3%) | Independent colour-trace digitization of a 600 dpi render, common linear baseline: areas metal 443, oxide 4317, satellite 1265 | yes, within reading error |
| A-07: oxide and consumed Co | 30% → 2 nm, 1.1 nm; 8% → 3.7, 2.1; 10% → 3.4, 1.9 | 1.96, 1.11; 3.67, 2.08; 3.39, 1.93 | d = 1.2 ln(1 + 1.76(1−f)/f); tox = d/1.76 | yes |
| A-07: Fig. 5a at 0 s | about 70 at.% oxide | 70.5 oxide, 29.5 metal | read from Fig. 5a | yes; added to the block because it is the authors' best reply |
| B-07: inactive Co per stack | 2.4, 3.1, 3.9, 2.4 nm | 2.43, 3.14, 3.89, 2.38 | 2t(1 − MS/1422), Table 1; M0 = 1400–1450 shifts values by up to 0.34 nm | yes |
| B-07: MS predicted by Table 1 thicknesses (added) | — | 533, 978, 1126, 1244 | 1422(ttop + tbot)/2t | 4 and 6 nm disagree with 863 and 961 |
| B-06: Eq. 2 reading | plotted δ = x/2, total 4δ ≈ 3.0–3.2 nm; δ ≈ 1.0 with tox | x = 1.51 (175 K table), 1.60 (300 K); x/2 = 0.76–0.80 | line fit of MS·t against t; M0 = 1434 ± 104, 1430 ± 98 | yes |
| D-05 | ratios 1.9, 3.7; 25, 13 Oe | 1.91, 3.73; 25.1, 12.9 | 48·2.2/4.2, 48·2.2/8.2; a 1.15 nm reference gives the paper's 14 and 7 (13.1, 6.7) | yes |
| C-04: step shares | 0.49/0.51 (4 nm), 0.55/0.45 (6 nm) | about 0.5/0.5 for both | Fig. 9b, c | 6 nm value corrected |
| B-03 | Fig. 7a about 811 | about 810 | read from Fig. 7a | yes |
| Fig. 11 shifts at 380 K | up to 18 Oe | 18, 9, 0, 0 | read from Fig. 11 | yes |

## 3. Quotations

All 33 claim texts were matched against the flat text: 30 exact, D-05 as words only, B-03 and B-08 not found mechanically. B-03 (Table 1 row, p. 11) and B-08 (p. 4, broken across columns) were checked by hand and are verbatim. D-05's numbers match p. 9–10.

## 4. Consistency

No pre-existing mismatch was found between blocks, synthesis table and `claims.json`. After the changes below, `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The sentence is only a tentative "may be associated", and also names roughness | no | severity lowered Major → Minor | p. 4: the attribution is hedged and no conclusion rests on it; the sample-volume gap remains under B-07 (I-1) |
| A-07 | Fig. 5a independently plots 29.5% metal at 0 s | partly | answered with evidence; block now states it. Two panels disagree and the text calls 30% the fitted share. Kept Major | — |
| B-06 | The caption says the fit included tox = 1.1 nm | yes | none: including tox in any form of the fit does not return the plotted 0.77 nm with a 3 nm total | — |
| B-07 | Every stack lacks Co and the end stacks agree at 2.4 nm | partly | severity lowered Critical → Major; headline flag set to no; verdict stays Contradicted | Abstract and title state the oxide asymmetry, not constancy (constancy is on p. 7 and in Sec. 4), so it is not a headline claim under the Phase 2 definition. Table 1 shows MS well below bulk in all four stacks and p. 7 gives the 2 and 10 nm check, so loss of magnetic Co in every stack survives |
| B-08 | It is stated openly as an assumption | yes | none: the Abstract uses the result without the caveat | — |
| B-09 | The oxide is only on top (Fig. 5a), so the top layer must be thinner | yes | none: sign is plausible, size is not determined | — |
| C-04 | The paper says it cannot assign the steps, and two decoupled layers give two steps | yes | none: the Abstract states separate layer switching without that limit | — |
| D-01 | p. 8 says "tentatively attribute" | yes | none: Abstract and Sec. 4 drop the hedge | — |
| D-02 | The paper leaves the 2 nm sign open and proposes field-cooled loops | yes | none: the attribution is still stated as fact on p. 9 and in the Abstract | — |
| D-05 | The shifts of thick layers are within the field offset, so dilution still holds | no | severity lowered Major → Minor | p. 9–10, "within the field offset", and Fig. 11 (offsets up to about 18 Oe): corrected predictions of 25 and 13 Oe are of that order, so dilution stands qualitatively once the ratios are corrected |
| E-01 | XPS shows the oxide only on top, so it must make the layers differ | yes | none: its share against seed-layer effects is untested | — |
| E-02 | p. 10 advises capped references and field-cooled loops | yes | none: the Abstract states the causal claim without qualification | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 judged Contradicted, but the 4 nm value (235 K) is 1 K from the upper step (236 K), and only the 6 nm value is near neither of its steps | Supported, severity none, confidence Medium | group_C, 05, synthesis, claims.json | C-03 | yes |
| 2 | B-07 rated Critical although loss of Co in every stack stands, and flagged headline although not in title or abstract | Major; headline no | registry, group_B, synthesis, claims.json | B-07 | no |
| 3 | A-05 severity too high | Minor | group_A, synthesis, claims.json | A-05 | no |
| 4 | D-05 severity too high; origin of 3.5 and 7 (a 3 nm stack) not stated | Minor; note added | group_D, synthesis, claims.json | D-05 | no |
| 5 | A-07 did not mention that Fig. 5a also gives 30% | added | group_A, synthesis | A-07 | no |
| 6 | C-04 step shares for 6 nm read as 0.55/0.45 | about 0.5/0.5 | group_C | C-04 | no |
| 7 | Synthesis issues renumbered (I-1 to I-6); Critical section now empty; A-05 and D-05 moved to minor points | rewritten | synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Parkin, Ir coupling range), C-009 (Strohmeier, the paper's cited overlayer method), C-010 (Nogués and Schuller) and C-011 (Roy et al.), all only in the statement that they could not be judged. No verdict or severity rests on them.
