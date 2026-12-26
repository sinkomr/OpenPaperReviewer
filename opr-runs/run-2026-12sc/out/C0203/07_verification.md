# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All nine records matched on an identifier lookup (`verify_citations.py`). Supporting quotations were compared with the copies of C-001, C-002, C-003, C-007, C-008 and C-009 (arXiv preprints); C-002 Table S2 was also read as a page image. C-004 (abstract) rests on the quotation recorded in Phase 4 and was not reopened. No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Dergez et al. 2015 | metadata | could not open | - | stays unverified; D-04 remains Cannot Evaluate |
| C-006 | Verlaan et al. 2009 | metadata | could not open | - | stays unverified; A-03 rests on C-001 |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009 (7 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03 | about ten times below best SiNx | 8 to 9.5 | 1.04e-4 / 1.3e-5, 1.04e-4 / 1.1e-5 | yes |
| E-03 | five times below a-Si:H here | 4.6 to 6 | 6.04e-5 / 1.3e-5, / 1.0e-5 | yes, roughly |
| E-04 | nine resonators, 4.0e-5 to 1.49e-4, six at 1.29e-4 to 1.49e-4 | same | C-002 Table S2; mean 1.13e-4 | yes |
| D-01 | 2.5 and 4.5 times | 2.48, 4.50 | 9.14/3.68; 4.68/1.04 | yes |
| C-01 | factor 7.1 | 7.05 | 33.0/4.68 | yes |
| C-02 | slope 1.17; residuals +0.7, -2.0, +1.3% | same | unweighted fit of log10 tan δ | yes |
| C-05 | 7.0e-5, factor about 2 | 7.03e-5, 1.95 | same fit; t = 12.7, 1 d.o.f. | yes |
| B-01 | -0.31e-4 at 0.12 K; 2.57e-4 at 1.7 K | -0.306e-4; 2.573e-4 | Eq. 1, digamma | yes |
| B-03 | 1.7e-5, 2.9e-5, at most 10% | 1.66e-5, 2.76e-5, 11% | Eq. 1 from 0.5 to 1.25 K; 0.55e-4 exp(-16/1.25 + 16/1.7) = 1.86e-6 | corrected |
| Methods, Topic 3 | 2.5 to 35 times | 2.5 to 32 | 3.30e-3 / 1.04e-4 = 31.7 | corrected |

## 3. Quotations

All 23 claim texts were matched against the paper's text: 21 exactly. B-02 and E-03 did not match because they run across page breaks; both were checked by hand and are verbatim. The short paper quotations in the synthesis were checked by hand. The C-008 quotation did not contain the value it was cited for and was replaced by the Table 1 row that does.

## 4. Consistency

No difference was found between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (was Partially Supported, Major) | "These values" follows the RF-bias result, not all films; 1.04e-4 and 3.7e-4 are below nearly all SiNx at or below 150 °C in Fig. 4, and 1e-4 at 75 °C in [12] is comparable, not contrary. | no: the block counted the unbiased films | verdict lowered to Supported (severity none); omission of [12] kept as a note | Sec. V, "allowing us to reach tan δ = 1.04 × 10−4", and Fig. 4. The ranking survives for the bias results. |
| E-03 (was Major, High) | "Some of the lowest" is not "the lowest": at or below 150 °C the films rank next after a-Si:H and a-Ge; the Conclusion restricts the ranking to SiNx and the abstract makes none. | partly | severity lowered to Minor; confidence to Medium; verdict kept | Sec. V, "These values are among the lowest reported for SiNx deposited at or below 150 ◦ C". The paper's conclusion is already the narrowed form, so correcting Sec. IV leaves every conclusion standing. |
| C-03 (Contradicted, Minor) | A slip of one word; Fig. 3, its caption and Table I give the right direction. | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 read "these values" as all SiNx films | rewritten; Supported | group_E, synthesis, claims.json, ref_12, methods checklist P-5 | E-04 | yes: Partially Supported, Major to Supported |
| 2 | E-03 severity above the rubric test | Minor, Medium; finding I-1 removed from section 3.2 | group_E, synthesis, claims.json | E-03 | no (severity and confidence only) |
| 3 | E-03 treated the high-power a-Si:H value as a bound usable in the comparison | comparison rests on single-photon a-Ge | group_E, synthesis, ref_17 | E-03 | no |
| 4 | Two computed figures slightly off | 2.8e-5 and 11%; 2.5 to 32 times | group_B, methods | B-03, B-05 | no |
| 5 | C-008 quotation lacked the value | Table 1 row quoted | citations.json | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. [5]): D-04, and the bias step of D-03 and D-05. C-006 (ref. [11]): co-citation in A-03, which rests on C-001. Neither supports a Contradicted verdict or a Critical or Major finding.
