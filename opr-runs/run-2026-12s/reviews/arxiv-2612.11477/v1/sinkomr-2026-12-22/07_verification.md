# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning behind the review)
Web access: yes (record lookups; source texts were read from the copies downloaded during the run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Tajima and Uchino, arXiv:1812.05889 | full_text | error | unsupported | rewrite E-06 literature check and re-judge |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-012 (10 sources). All 11 recorded quotations were matched mechanically against the source texts. Record lookup: 9 match; C-005 and C-007 differ only in year (journal 2019, arXiv 2018). Passages reread for C-001 (light shifts), C-005, C-008, C-009 (hold times) and C-010 (final-state interaction).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | alpha_cor/alpha 2.3 and 3.6 | 2.3, 3.6; 1.3 at 0.37 | (1-(a/0.64)^1.74)^(-1/1.74) | yes |
| B-05 | peaks 0.55 to 0.65 | 0.55 to 0.62 | Fig. 4; 0.65 would exceed C0 = 0.64 | corrected |
| B-03 | parameters differ by 2 and 3.5 s.d. | 2.0 and 2.6 | 0.025/0.0128; 0.22/0.085 | corrected |
| D-03 | r.m.s. 0.080, 0.063, 0.045 | same | 13 points read from Fig. 10a | yes |
| D-01 | EF band +-0.04 EF at -1 | about +-0.02 | Fig. 5; 4/32 of 0.17 | corrected |
| D-01 | mean-field shift 0.006 EF | 0.003 EF | 2 pi hbar^2 a n/mu, a = -41 a0, n = 4.0e18 m^-3: h x 96 Hz | corrected |
| E-02 | heights 0.45-0.5 vs 0.27-0.3; up to 70% | 0.38-0.47 vs 0.26-0.31; up to 80% | Fig. 6 pixel readings | corrected |
| D-01 | binding difference 0.04 EF at +0.96 | 0.041 | 0.045 x 0.96^2 | yes |
| A-05 | mean-field shift -0.006 EF | -0.003 EF | (2/(3 pi)) x (-0.0134) x 1.045 | corrected |
| B-11 | pCs/pF = 2.05 | 2.05 | sqrt(22.2 x 0.19) | yes |
| C-06 | FWHM 0.14, 0.22 EF | 0.14, 0.22 | 1.64/tau over 32 kHz | yes |

## 3. Quotations

49 claim texts were matched mechanically against the plain-text extraction: 46 exact. B-03, C-08 and D-08 were not matched because a formula, figure text or a line-break hyphen interrupts them; B-03 (Major) was checked by hand and is verbatim. D-01's location said 'abstract', where the sentence does not occur: corrected. A quotation from [47] in E-06 was removed with the rewrite.

## 4. Consistency

No differences between blocks and synthesis table before the changes below. claims.json was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Dominant peak stable over 2 to 5 ms; holds optimised until no change | partly | answered with evidence; kept | — |
| B-03 | Collapse is offered as a heuristic | yes | none | — |
| B-05 | Applied to theory only, side remark | yes: unitarity peaks also exceed 0.3 | text corrected; kept | — |
| B-06, C-01 | Method is declared heuristic | yes | none | — |
| C-02 | The sentence refers to Fig. 4 left, where data bracket the curves | no | verdict Partially Supported to Supported; Major to none | Sec. IV, p.5 '(left panel of Fig. 4)' and Fig. 4 left; the excess at +1.24, +1.57 stays under C-10 |
| C-03, C-09 | Paper notes small deviations | yes: they concern positions, not the -1.02 height | none | — |
| C-07 | 'nearly', 'under the experimental conditions'; difference within EF uncertainty | no | verdict Partially Supported to Supported; Major to none | Abstract qualifiers; Sec. IV, p.5 'Residual deviations are smaller than ... EF'; Fig. 10a (difference below the band at each point), Fig. 12 caption |
| D-01, D-03 | Hedged; EF is a common factor | yes | EF defence added to text; kept | — |
| D-02 | 'close' is loose wording | yes | kept | — |
| D-04 | Same sign pattern and a step | partly | verdict Contradicted to Partially Supported; Major kept | Fig. 10a: sign agrees at 12 of 13 points and the step is present |
| D-07 | Mass-gap (dressed dimer) steps, Chevy (bare dimer) does not | no | answered; kept | — |
| E-02 | Paper states the position discrepancies and amplitude mismatch itself | no | verdict Contradicted to Partially Supported; Major to Minor | Sec. V, p.6 'Although the theory approximately captures ... show discrepancies' and 'The mismatch at the polaron peak ...'; Sec. VI keeps agreement to T/TF = 0.19 and reports deviations |
| F-01 | Spectra and parameters are shown | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [47] said to reproduce a sharp transition matching the jump | It shows no jump at unitarity near 0.75; only at 1/(kF a) about 0.1 | group_E, ref_47, ref_25, synthesis, citations | E-06 | Contradicted (Minor) to Supported |
| 2 | Figure readings, ratios and estimates in section 2 | Corrected | 00, group_A, group_B, group_D, group_E | A-05, B-03, B-05, D-01, E-02 | no (see defence pass) |
| 3 | Unitarity peaks said to be below 0.3 | They reach 0.35 to 0.4 | group_B | B-05 | no |
| 4 | Blocked-by listed where the claim also fails on its own evidence | Removed (C-09 keeps C-03) | group_B, C, D | B-07, C-02, C-03, C-10, D-02, D-03, D-07 | no |
| 5 | Defence pass results | Verdicts, issues I-3 to I-6, headline table, appendix updated | group_C, D, E, synthesis, 05 | C-02, C-07, D-04, E-02 | yes |
| 6 | Citation verification recorded as partial | All relied-on sources are confirmed or corrected | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its earlier sense.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's own references that the review does not rely on were checked for records only or not at all (01_checklist_and_references.md).
