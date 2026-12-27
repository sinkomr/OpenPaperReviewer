# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the network policy: publisher and repository hosts for [18], [19], [20] and the 2016 FePt study)

## 1. Sources

No source ended as error or could not open. `citations.json` holds all entries.

Valid: C-001 to C-011 (11 sources). Record lookup (`verify_citations.py`): 10 of 11 matched on the first run; C-010 differed only in year (preprint 2022, journal 2023). The reference text now states both, and the rerun gave 11 matches. C-001 and C-002 are the only sources behind the Major finding and the F claims; their relevant passages were searched again. The recorded quotations of C-001, C-002, C-007 to C-011 were matched mechanically in the saved full texts; those of C-003 to C-006 were compared with abstracts fetched again from OpenAlex or Crossref. C-003 to C-006 were reached as abstracts only. No Critical finding exists and no Major finding or Contradicted verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 (Contradicted) | switching at 0° about 1.52 and 1.62 mA | 1.50 and 1.60 mA | log axis of Fig. 6(g) calibrated on the 0.3 and 1 mA ticks; 90° line reads 1.77; Fig. 5 at 180° shows +1.61 and −1.51 | yes, within reading error |
| C-04, synthesis | η about 46% at 100 μV | 47% | Fig. 7(a): (1.8 − 0.65)/(1.8 + 0.65) | yes, within reading error |
| E-03, synthesis | η* about 26% | 26% | (1.8 − 1.05)/(1.8 + 1.05) | yes |
| D-02 | Idep(3 K) 1.26, 2.01, 2.69 mA; ratio 2.1 (2.8 with 50% Tc) | same | Idep(0)·(Tcb/Tc)^1.5·(1 − (3/Tcb)^2)^1.5 | yes |
| D-02 | Ic/Idep rises from 0.3–0.5 to 0.7–0.75 | 0.28–0.37 to 0.67–0.69 | 0.35/1.26, 0.35/0.94; 1.8/2.69, 1.8/2.60 | partly; wording corrected |
| B-01 | −0.6, +2.7, +3.2% | −0.6, +2.5, +3.2% | (I+ − I−)/(I+ + I−) from the block's readings | yes, within rounding and reading error |
| A-10, B-03 | 37%, 35% | 36.9%, 35.0% | 1.55/4.2; 1.12/3.2 | yes |

## 3. Quotations

All 36 claim texts were matched against `plain.txt` with `build_claims.py`: 29 exact, 2 as words only (A-02, B-02), 5 not found (A-06, A-12, D-02, E-02, E-03). The seven were checked by hand in the layout text; all are verbatim apart from the rendering of subscripts and symbols, and correctly located.

## 4. Consistency

`claims.json` was built from the registry and the blocks. A-05 was changed in this phase in its block, the synthesis table and the group summary together. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Major) | The sentence says the behaviour "is observed" in all three and only illustrated by 28 nm, so the other data exist; the Results section (p. 8) states the constant efficiency for W–N(28)/FePt only, and the abstract does not mention temperature. | partly | answered with evidence: note added to the E-04 block | —. The p. 8 wording does not support the general statement, and no 18 or 24 nm temperature data appear anywhere. Severity re-rated on the rubric tests: the conclusion names temperature as one of three ways of setting the operating range, and that conclusion must be narrowed or given data, so Major stands. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 was judged Partially Supported from abstracts that give no threshold, with the full texts unread (rule 8) | Cannot Evaluate, Minor kept | group_A.md, ref_18.md, 06_synthesis.md, claims.json | A-05 | yes |
| 2 | E-04 literature line said only that the Mo2N/FePt temperature dependence "differs between thicknesses" | states that η rises with temperature in both, from different values | group_E.md | E-04 | no |
| 3 | D-02 range of Ic/Idep slightly high | about 0.3–0.4 to about 0.7 | group_D.md | D-02 | no |
| 4 | C-010 reference year differed from the preprint record; C-002 use in the checklist not listed | both recorded | citations.json | B-01, F-01 | no |
| 5 | Citation verification said partial although every entry is confirmed | set to all | 06_synthesis.md, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the table. C-003 to C-006 were read as abstracts only; the statements that would need their full texts (the 40 nm threshold, A-05; the structure and smoothness of the W–N films, A-01 and A-12) are judged Cannot Evaluate.
