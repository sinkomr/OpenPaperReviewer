# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Dhas et al. (ref. [13]) | metadata | could not open (as logged in Phase 4; not retried) | — | F-08 stays Cannot Evaluate |
| C-010 | Greczynski and Hultman (ref. [18]) | metadata | not opened beyond the record | — | A-03 stays Cannot Evaluate; no Major finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-011, C-012 (10 sources).

How they were checked: `verify_citations.py` matched all 12 records (C-009's title compared by hand). C-001 and C-009, on which the Contradicted verdict F-03 and Major findings rest, were re-fetched with a web-fetch tool that returns quoted extracts, not the whole text; for C-009 the extracts covered the first 100000 of 132150 characters. The others were checked against the text copies saved in Phase 4 (arXiv versions) by searching for the recorded quotation or statement.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Summary, C-04 | CMP about threefold lower | 3.04 | 0.0575/0.0189 | yes |
| Summary, E-01 | nitridized about fifteenfold lower | 15.1 | 0.0575/0.00382 | yes |
| E-01 | about 16 from Fig. 4 | 16 | (0.32/6)/(0.020/6) | yes |
| C-02, I-2 | native peak 0.058 at 4.2 nm | 0.0577 | 0.173/3; position re-read on Fig. 2 | yes |
| C-02, D-01, I-2 | TEM oxide 3.2 nm; offset about 1 nm | 3.2; 1.0 | dashed lines re-read on Fig. 3a against the 2 nm bar; 4.2 − 3.2 | yes |
| D-02 | 2.9 nm | 2.8–2.9 | re-read on Fig. 3b | yes |
| E-02 | TaN⁻ rises about 4.7 times | 4.7 | 0.375/0.08 | yes |
| E-07 | Fig. 4 and Fig. 5 within 15% | 13%, 7% | 0.0033 vs 0.00382; 0.053 vs 0.0575 | yes |
| B-02 | TaOx/Ta₂O₅ 0.14→0.21; TaOx/Ta 1.0→0.31 | 0.146→0.21; 1.04→0.31 | bars of Fig. 1b | yes |
| 05, Topic 2 | 1.3–1.8 nm (rough, no verdict rests on it) | 1.33, 1.79 | 2.2·sin θ·ln(1 + y/2), y = 1.21/0.67 at 70°, 1.14/0.14 at 30° | yes |

## 3. Quotations

All 37 claim texts were matched by `build_claims.py`: 36 exact, D-03 as words only (the hyphen or minus in "TaOH-" and the dash in "metal–oxide"); D-03 was read by hand against p. 7 and is correct. Quoted passages in the phase files were also searched in the paper's text; those not found are source quotations, figure labels, abbreviated openings in the coverage table or the request in `prompt.md`. The F-06 claim text stopped before the end of its sentence, dropping the hedge "by addressing a potential TLS source"; corrected.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt afterwards. The C-06 block, I-3 and methods Topic 3 said the CMP air time appears only in Fig. 5; p. 7 states it too (corrected).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Without any depth calibration, the peak sits between Ta₂O₅⁻ falling and Ta⁻ rising, so it is in the transition layer | yes: the block allows "consistent with"; the yield alternative is what remains | none (Major) | — |
| C-03 | "This window" is the Ta₂O₅/Ta interface region, not a range in nm; the order of signals in Fig. 2 matches the XPS order | no | verdict lowered to Partially Supported (Medium); severity stays Major | Sec. III p. 5 and Fig. 2: the order of signals supports a narrower form; no nm coincidence |
| C-06 | Same film, near-identical Ta₂O₅⁻ curves, same air time (p. 7), threefold difference far above scatter | yes, except the air time on p. 7 | wording corrected; Major kept: one profile per surface, yield in the suboxide unchecked | — |
| E-02 | Both Fig. 4 samples are capped alike and the signal falls about fifteenfold | yes, I-1 | none (Major) | — |
| E-03 | The statement is a side inference; the nitridization result and the Conclusions do not use it | no | severity lowered to Minor | Sec. IV p. 7 reports suppression without an origin claim; Fig. 4 compares like with like whenever the hydrogen arrived |
| E-07 | Fig. 5 and p. 7 say that the quantity is the maximum TaOH⁻/Total signal | yes: block gives that as the strongest reading | none (Major): the sentence still ranks "hydroxyl content" | — |
| F-04 | The paper says only that SIMS "support the hypothesis", and defers device tests | yes | none (Major): abstract headline | — |
| F-05 | The body says "plausible" and "consistent with proposed models" | yes: that is the narrower form | none (Major): abstract says "probable" | — |
| F-06 | "can enable" with a "potential TLS source" is an outlook, and device tests are named as future work | partly: claim text omitted the hedge | text completed; Major kept: a headline claim that stands only in a narrower form is Major by the rubric | — |
| F-03 (Contradicted) | "Rotational freedom" loosely covers H moving in an O–H…O bond, and "studies" may include Holder et al., cited by ref. [21] | yes; ref. [21] argues against the rotor model (re-checked) | none (Minor) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 judged as showing nothing, though signal order agrees with XPS | Unsupported → Partially Supported, confidence High → Medium | group_C, synthesis, claims.json | C-03 | yes |
| 2 | E-03 rated Major | Minor; I-4 moved to Section 4, old I-5 renumbered I-4 | group_E, synthesis, claims.json | E-03 | severity |
| 3 | F-06 claim text truncated; source given only as ref. [11] | full sentence; source cited as C-012 | registry, group_F, claims.json, synthesis | F-06 | no |
| 4 | CMP air time said to appear only in Fig. 5 | p. 7 added | group_C, 05_methods, synthesis | C-06 | no |
| 5 | Ref. [19] constraints described vaguely | four Ta 4f components, also noted in B-03 | ref_19, group_B, citations.json | B-03 | no |
| 6 | Limits did not say how [21] and Ekar were read | added; [11] added to arXiv versions | synthesis, citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. [13]): F-08 and the niobium analogy, Cannot Evaluate. C-010 (ref. [18]): A-03, Cannot Evaluate, and the title-based remark that it is an XPS guide; checklist item P-24's source.
