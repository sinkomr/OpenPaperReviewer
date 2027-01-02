# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Ghiasi et al. 2019 | full_text | error | other (quotation not verbatim) | quotation corrected; statement unchanged |
| C-013 | Jobic et al. 1992 | metadata | could not open | — | stays unverified; A-02 rests on the paper's distances and C-002 |
| C-014 | Sawatzky 1977 | metadata | could not open | — | stays unverified; named only as the method paper |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012 (11 sources).

Record lookup (`verify_citations.py`): 13 matches, 1 mismatch (C-005, year absent from the reference text; added). Titles the script could not compare (C-001, C-006, C-007, C-008, C-012) agree by hand with the returned records. Sources read again here: C-001, C-002, C-003, C-005, C-007, C-009 (local copies); abstracts of C-004, C-006, C-008, C-010, C-011 (OpenAlex). C-012's quotation was checked against its text extraction.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, C-05 | U = 3.7 eV (3.9 HAXPES) | 3.7 (3.86) | 777.9 − 772.7 − 2×0.75; 778.06 − 772.7 − 1.5 | yes |
| I-2 | satellite shift about 1.2 eV | 1.15 | (778.55 − 772.7) − 4.7 | yes |
| I-5, E-01 | gain 0.99 at Udd 5; adds 0.15 | 0.99; 0.15 | 7.99 − 7; 8.14 − 7.99 (Fig. 9 read again) | yes |
| I-6, F-01 | 1.14 against 0.21 electrons | 1.14; 0.21 | 8.14 − 7; 7.21 − 7 | yes |
| I-7, F-03 | margin "about 1 eV" | 1.0 against \|Δ\|; 0.75 against \|Δeff\| = 2.25 | 3.0 − 2.0; 3.0 − (2.0 + 0.25) | synthesis now says 0.75–1 |
| D-08 | dn 8.14 | 8.14 | 0.11×7 + 0.64×8 + 0.25×9 | yes |
| D-12 | 7.91 | 7.91 | 0.24×7 + 0.61×8 + 0.15×9 | yes |
| D-10 | Δ/Teg −1.7, −0.8, −0.7 | −1.67, −0.77, −0.74 | 2.0/1.2; 1.0/1.3; 2.0/2.7 | yes |
| B-02 | offsets 19.63–19.99 eV | 19.63–19.99 | eight differences from Tables I, II | yes |

## 3. Quotations

All 40 claim texts were matched against the plain extraction: 30 exact, 6 as words only, 4 not found by the script (C-03, C-04, D-12, G-02). All ten of the last two kinds were also matched letters-only by position; D-12's table row was checked by hand. Locations were checked the same way. Four were wrong or imprecise and are corrected (D-04, F-01, F-03, G-01).

## 4. Consistency

`claims.json` was built from the registry and blocks, and rebuilt after the changes. The verdict, severity, confidence and tier of all 40 rows in the synthesis table agree with it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-04 | negative Δ puts EF in Te p states, where the inversion lives (§III.G, Fig. 12c) | partly | answered with evidence (I-1) | — |
| F-06 | the abstract means a "framework", and the conclusions say "facilitates" band inversion | yes: no counter-case, and the claim says "required" | none | — |
| C-05 | Fig. 7b gives ±0.5 eV; the Raman-region feature is the one to use | partly | answered with evidence (I-2) | — |
| D-01 | d7 is a formal basis and reproduces the XAS | partly | answered with evidence (I-4) | — |
| D-02 | main lines and satellite weight agree ("very similar") | yes, block and I-3 | none | — |
| D-03 | the spectra computed with an independently found Udd are a consistency check | yes: no Udd scan for CoTe2 | none | — |
| D-04 | the Δ scan favours −2 eV, and any Δ ≤ 0.25 eV is effectively negative | partly | answered with evidence (I-3); kept Major by the headline rule | — |
| E-01 | §III.F says "a combination" of Δ and Udd | partly | answered with evidence (I-5); kept Major by the headline rule | — |
| F-01 | only Teg is ruled out, and it is smaller | partly | answered with evidence (I-6) | — |
| F-03 | 3.0 ± 0.5 eV exceeds 2.0–2.25 eV; the Auger value is higher still | partly | answered with evidence (I-7); kept Major by the headline rule | — |
| F-05 | a schematic hypothetical ("would", "would likely"); the Mott-Hubbard metal follows further reduction of Udd, and Δ was not said to be fixed | no | verdict lowered (Contradicted to Unsupported) and severity lowered (Major to Minor) | §III.G and Fig. 12 caption: the statement is a schematic hypothetical, and Fig. 9 tests it only at fixed Δ, so the data do not contradict it. §IV does not use it, so every conclusion stands; the causal "only because" wording is judged separately under F-04 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 judged Contradicted, Major | Unsupported, Minor, Medium; moved to minor points | group_F.md, 06_synthesis.md, claims.json | F-05 | yes |
| 2 | Authors of arXiv:1303.4772 named "Cao et al." in a block | Oh et al. | group_A.md | A-02 | no |
| 3 | Te–Te distances and the Co2+ statement located in §I | §II.A | group_A.md, ref_30.md | A-02 | no |
| 4 | Claim locations (D-04, F-01, F-03, G-01) | corrected | registry, blocks, claims.json | D-04, F-01, F-03, G-01 | no |
| 5 | Quotation for C-007 not verbatim | replaced with the source's words | citations.json, ref_50.md | D-05 | no |
| 6 | Screening statement attributed to ref 12, which was not read | description removed | group_F.md | F-01 | no |
| 7 | Ref 21's mention of calculations with and without U was not reported | added | group_F.md, ref_21.md, 06_synthesis.md | F-04 | no |
| 8 | "et al. et al." in the sources table; C-005 reference without year | fixed | 06_synthesis.md, citations.json | — | no |
| 9 | Replies to the main findings not stated | added to I-1 to I-7 | 06_synthesis.md | those in section 5 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (ref 30): the paper's Co2+ and Te-dimer assignment, which the review reports as not readable (A-02). C-014 (ref 26): named as the Cini-Sawatzky method paper (checklist item P-19, C-05); no verdict rests on it alone.
