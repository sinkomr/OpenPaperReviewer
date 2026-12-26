# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes, with several hosts refused by the network policy (in this phase: NCBI E-utilities and Caltech; a Europe PMC request timed out)

## 1. Sources

No source was found in error, and none cited by the review was left unopened beyond its record.

Valid: C-001 to C-008 (8 sources). Records: C-001 to C-007 matched by DOI lookup (scripts/verify_citations.py); C-008 added in this phase and looked up the same way. Quotations of C-002 and C-004 to C-007 were compared with the OpenAlex abstracts; those of C-001 and C-003 with the preprint text (C-001's 2.5 figure with the published abstract). C-008 was added because D-07 now says what that work was read for. The paper's references that the review names as not opened support no finding and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 (Contradicted) | 0.236, 0.146; correct forms 0.486, 0.300 | 0.2361, 0.1459; 0.4859, 0.3003 | direct evaluation of Eq. (9), with and without the square root | yes |
| D-04 (Contradicted) | upper limit 24-56 kPa for εr 3-7 | 24-56 | 8 kPa × εr; Fig. 7b shading viewed: from the axis floor to the line | yes |
| B-06 (Contradicted) | SD/mean 0.57, 0.28, 0.17 | 0.57, 0.28, 0.17 | Fig. 5 raster re-extracted and re-read: 0.96/1.67, 0.68/2.40, 0.65/3.89; innermost bins also viewed | yes |
| A-04, A-07 | Δ 0.236, 0.281, 0.299; 7% at λo 2.5; 0.24% | same | review's shooting solutions re-run; the hole routine of one script fails at λo ≥ 2.5 and was not the source of these values (the other script was) | yes |
| D-02, synthesis | exact μ/εr about 5.8 kPa; 25-28% below bound | 6.02, 5.81, 5.76, 5.75; ratios 0.72-0.75 | same re-run | yes |
| D-03 | 13.2, 10.2, 7.98, 7.78, 7.83, 7.99 kPa | same | Eq. (14), λo 1.77 | yes |
| B-05 | slopes 0.124 and 0.135; bound 7% lower at 0.135 | 0.124, 0.135; 6.3% lower | refit of annular means; Eq. (14) at 1.135 | slopes yes; percentage corrected |
| C-03 | rounding moves the bound by up to 11% | +14% / -11% | Eq. (14) at 1.0035 and 1.0045 | corrected |
| B-04 | slope 0.14 near centre to 0.11 | u_r/r0 0.16 to 0.12 over 24-200 px | ratios and differences of annular means | corrected |
| B-08 | factor 4.3 | 4.26 | 0.115/0.027 | yes |

## 3. Quotations

All 25 claim texts were compared with a text extraction of the PDF. 22 matched exactly and D-07 matched apart from symbols. A-03 (mathematical symbols) and D-05 (ellipsis, page break) did not match mechanically; both were checked by hand against the page and are faithful.

## 4. Consistency

No claim differed in verdict, severity or confidence between blocks, synthesis table and claims.json before the corrections. claims.json was rebuilt from the blocks afterwards.

## 5. Defence pass

The review has no Critical or Major finding, so there is no entry.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| none | — | — | — | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 was Supported although the opened evidence covered stretch dependence of permittivity, not a field dependence of the shear modulus | Re-judged; Cohen and deBotton 2016 abstract opened and added as C-008 | group_D.md, citations.json, 06_synthesis.md, claims.json | D-07 | Supported → Partially Supported, Minor |
| 2 | B-04 understated the variation of u_r/r0 | Values and strongest reading restated; "nearly homogeneous" still holds | group_B.md | B-04 | no |
| 3 | B-05 gave 7% for the change in the bound | About 6% | group_B.md | B-05 | no |
| 4 | C-03 gave 11% as the largest rounding effect | 14% | group_C.md | C-03 | no |
| 5 | Verification line said partial although every source in the table is confirmed | Set to all | 06_synthesis.md, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-002, C-004 to C-008 were read at abstract level (C-002 also through a summarizing fetch of its open page). The paper's other references were not opened, and the checklist's statements on DIC and actuator testing practice remain the review's judgement.
