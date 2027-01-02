# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result "error". Sources that could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Khonik et al. 2000, [24] | metadata | could not open | none | A-08 stays Cannot Evaluate |
| C-005 | S.V. Khonik et al. 2008, [21] | metadata | could not open | none | A-05 rests on Fig. 2 |
| C-006 | Khonik and Kosilov 1994, [16] | metadata | could not open | none | A-03 rests on Eq. 3 |
| C-007 | Taub and Spaepen 1980, [18] | metadata | could not open | none | A-04, B-02 rest on Fig. 1 |
| C-008 to C-010 | [15], [19], [20] | metadata | could not open | none | entries added; no verdict rests on them |
| C-011 | [23] | metadata | could not open | none | entry added; no statement rests on it |
| C-012, C-013 | corrigendum to [5], erratum to [10] | metadata | could not open | none | entries added; record links confirmed at Crossref |
| C-014 | JCGM 100:2008 | none | could not open | none | entry added; methods Topic 4 marks it as not opened |

Valid: C-001 (full text, preprint; range, frequency, G(T) shift and the 18 to 32 passage re-read), C-002 (abstract, re-read), C-003 (full text, preprint; quotation re-found) (3 sources).

Records: the lookup matched C-001 to C-007 and C-009 to C-011. C-012 and C-013 were flagged on first author, which their reference text then lacked; the authors shown by the registry were added. C-008's identifier cannot be parsed by the script and was confirmed by a bibliographic search. C-014 has no DOI.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, A-10 | 36.79, 27.63, 6.45, 2.71 | 36.79, 27.63, 6.45, 2.71 | A/kB; ln 10¹²; ln 630 | yes |
| A-10 | −ln(B/G0) from −0.54 to 2.43 | −0.54 to 2.43 | 20 states of Table 1 | yes |
| I-1, C-05 | 1.3–4.2; −0.1 to 2.8; −2.4 to 0.5 | 1.25–4.22; −0.13–2.83; −2.44–0.53 | Eq. 15, f0 = 2.5×10¹², 10¹³, 10¹⁴ Hz | yes |
| I-1 | A −5%: about 0.3 to 3.3 | 0.33–3.30 | 0.95 A/kB | yes |
| I-2, D-02 | 9.5×10³ s; 60–1100 s; factors 1–17, 0.1–1.7 | 9.46×10³ s; 56–1082 s; 0.9–17, 0.09–1.7 | e^36.79/10¹²; (B/G0)·630; e^(∆S/kB) | yes |
| C-07 | 4 of 20 values reach 4 | 4 of 20 | count in Table 1 | yes |
| C-09 | factors 3.5–15 and 2–10 | 3.5–15.2; 2.0–9.5 | 18/5.1, 32/2.1; 10/5.1, 20/2.1 | yes |
| C-10, I-4 | 39–74%; 1.1–1.7 | 39, 74, 71, 50, 67%; 1.1–1.7 | Table 1, and ln of B/G0 ratios | yes |
| C-03 | f0* needs ∆S/kB ≈ 14.9 | 14.9 | ln(3×10¹⁸/10¹²) | yes |
| C-12 | 4.52–7.47 | 4.52–7.47 from table B/G0; 7.49 with unrounded B/G0 | Eq. 15, t0 = 60 s | yes |
| D-01 | 8.2–164; 90–1640 | 8.2–164; 90–1636 | exponentials | yes |
| B-07 (figure reading) | about 12 ± 1 GPa | 11.7 GPa; other three panel-d slopes agree with the table | dashed line, 1.26×10¹⁴ at 10⁴ s to 3.97×10¹⁴ at 3.31×10⁴ s, 600 dpi | yes |

## 3. Quotations

All 38 claim texts were matched by script: 29 exact, 8 ignoring numbers and symbols (A-05, A-07, A-08, B-06, C-03, C-07, C-09, D-01), 1 not found (A-06, which joins a phrase and a typeset equation with an ellipsis; its phrase and Eq. 10 are on p. 2). B-02's claim text contained editorial words in brackets that are not in the paper; it was replaced by the verbatim sentence of §4. Source quotations for C-001 to C-003 were found in the sources.

## 4. Consistency

`claims.json` was built from the registry and blocks by script; the synthesis table was edited to the same values. The script reported no problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-10 | Eq. 15 is stated as conditional on f0 and t0 | yes: A and Eq. 14 are not covered by the condition | none | — |
| C-06 | The values are called "rather crude" and depend on f0 | yes: §6 still draws the conclusion | none | — |
| D-02 | At fixed ∆H the factor e^(∆S/kB) is exact | yes (the split of τ is not measured) | none | — |
| D-03 | Eq. 8 gives τ = η/G from the two measurements | no | answered with evidence | — |
| D-06 | ∆S belongs in the transition-state expression | yes | none | — |
| A-07 | Eqs. 10–11 are explicit expressions | yes | none | — |
| A-08 | [24] supplies A, with weak dependence | yes | none | — |
| A-09 | A T describes the end of the heating ramp (§5 transient) | no | answered with evidence; severity raised Major → Critical, because A-10 is blocked by it and by the rubric's test a headline claim does not stand if it is right | — |
| C-05 | The dependence on f0 is stated | yes: the conclusions go on to treat ∆S as major | none | — |
| C-07 | The large uncertainties of [35] allow overlap | no | answered with evidence; confidence High → Medium | — |
| C-09 | The paper says the quantities differ, so ranges need not overlap | no | verdict lowered Contradicted → Unsupported | §5: "not the same as the entropy per defect ∆Sd"; non-overlap then does not contradict, but no relation is given, so consistency is still not shown |
| C-10 | The trend holds for all five glasses, whatever f0 and t0 | yes | none | — |
| C-11 | Entropy is itself a measure of disorder | yes (the number is model-dependent) | none | — |
| C-13 | B is constant (Eq. 5), so ∆S falls with t in Eq. 15 | no | answered with evidence (Eq. 10) | — |
| D-04 | ∆H follows from Eq. 13; §4 says g(t) does not enter | partly | severity lowered Major → Minor | §2 Eqs. 13–14 give ∆H = A T at each temperature and §4 states that the g(t) kinetics do not enter Eq. 15; the correction changes no number or headline result |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 was Contradicted from the abstract of [36] alone, although [35] cites [36] itself for 18 to 32; the block did not notice that the two are the same paper | Cannot Evaluate; reference card, synthesis and citation notes updated | group_C, ref_36, ref_35, 06, citations.json | C-08, C-09 | yes: C-08 |
| 2 | C-09 verdict rested on non-overlap of different quantities | Unsupported; I-5 rewritten | group_C, 06 | C-09 | yes: C-09 |
| 3 | A-09 severity below the rubric's test | Critical | group_A, 06 | A-09 | severity only |
| 4 | D-04 severity above the rubric's test | Minor; removed from I-3's heading | group_D, 06 | D-04 | severity only |
| 5 | The ∆H(T) shift of [35] was quoted without its direction or that it belongs to a different analysis | Reworded | 06 | A-10, C-06 | no |
| 6 | B-02 claim text not verbatim | Replaced | 02 | B-02 | no |
| 7 | Sources named in the review had no citation entry; synthesis said [23] was both unread and consulted | Entries C-008 to C-014 added; limits reworded | citations.json, 06 | — | no |
| 8 | Unanswered replies in A-09, C-07, C-13, D-03, D-04 | Added to the blocks | group_A, group_C, group_D, 06 | as listed | C-07 confidence |

Final sweep: no source was marked as an error, so none remains in use in that state. A search for the replaced C-08 wording found no remaining use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [24] (the value of A, A-08); [21], [16], [15], [18], [19], [20] (background to A-03, A-04, A-05 and D-03, whose verdicts rest on the paper itself); [23], the corrigendum, the erratum and JCGM 100:2008 (no verdict rests on them). [36] was read as an abstract and [33], [35] as preprints.
