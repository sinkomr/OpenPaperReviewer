# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-018 | Yang et al., J. Alloys Compd. 2024 (ref. [21]) | metadata | could not open | — | stays unverified; E-11 does not rest on it |
| C-021 | Schroeder et al., Nat. Rev. Mater. 2022 (ref. [10]) | metadata | could not open | — | added: cited in Phase 1 and the synthesis without an entry; record and correction notice only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013, C-017, C-020 (14 sources).

`verify_citations.py`: 16 of 16 records match. Quotations of C-001, C-002, C-004, C-006, C-007, C-009, C-010, C-011 were matched to the saved OpenAlex abstracts, C-003 and C-005 to the saved preprint text, and C-008, C-013, C-017, C-020 to abstracts fetched again from OpenAlex (markup differs in C-008).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-1 | SS 11.0, NL1 10.0, NL2 10.2 nm | same | 55×0.10 + 110×0.05; 50×0.10 + 100×0.05; 51×0.10 + 102×0.05 | yes, given equal growth per cycle |
| A-01 (added) | — | SS 11.4, NL1 11.5, NL2 11.8 nm, ±1 | Fig. 3e interface midpoints in pixels / (276 px per 10 nm) | new; no SS excess visible |
| D-01, I-3, Topic 3 | +3 V reaches about 60%; P ≈ +2 to +4 | SS 66%, NL1 59%, NL2 74%; P ≈ +4.6, +3.1, +5.9 | (P(+3 V) − P start)/(P end − P start) on Fig. 3a pixels, e.g. SS (4.6+14.5)/29 | no: corrected |
| D-01 (added) | — | about 80–86% at −3 V | e.g. SS (14.7+9.8)/29.4 | new |
| D-05 | 1.66; 1.25 | 1.662; 1.250 | 2.31/1.39; 0.60/0.48 | yes |
| D-05 (added) | — | about 1.6–2 away from the minimum | Fig. 5b, e.g. 3.73/2.12, 2.25/1.1 | new |
| C-01, C-02 | +25%, −15%, −12.5% | 24.5%, −15.5%, −12.5% | 36.1/29.0; 24.5/29.0; 1.68/1.92 | yes |
| E-01 | 9.3% | 9.3% | (1.50−1.36)/1.50 | yes |
| E-04 | 0.062 / 0.039 = 1.57 | 0.0616 / 0.0392 = 1.57 | Gaussian tail plus monoclinic, 27.5–29.5° | yes |
| E-05 | factor 1.01 | 1.010 | 97/96 | yes |
| D-03 | 0.53 V and 0.27 V | same | 3.0 − 1.90×1.3; 3.0 − 2.10×1.3 | yes |

Figures viewed for Major and Contradicted findings: Fig. 2a, b, e, f (B-01, B-04 confirmed by the mean traces), Fig. 3a and 3e, Fig. 4, Fig. 5.

## 3. Quotations

All 38 claim texts were matched mechanically: 34 exact, 3 as words only (C-01, C-02, F-03: symbols), 1 not found (A-04). A-04 was checked by hand against p.2 and is verbatim apart from the line break in "higher-temperature".

## 4. Consistency

Before the changes below, verdict, severity and confidence agreed between blocks, synthesis and `claims.json`. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | Thickness is nominal (Introduction p.2, Conclusion p.11), and Fig. 3e shows three films of similar thickness | no: Fig. 3e was not used | answered with evidence; verdict and severity kept: the images cannot resolve 1 nm and no thickness is reported, so the headline premise still lacks evidence | — |
| D-05 (Major) | The caption says one capacitor each; the gain is as large or larger at most other biases | partly | Major kept: the Abstract and Conclusion drop the caption's limit; bias dependence added | — |
| F-01 (was Partially Supported, Major) | NL1 and NL2 alone show that period matters: same start layer, cycle counts within 2%, five capacitors each | noted, but not weighed | verdict raised to Supported | Table 1 (p.3); Results p.5 and Fig. 3c: distributions separated, so the sentence as worded stands; SS confounds do not enter this contrast (two periods, one film each: caveat kept, confidence Medium) |
| F-02 (was Major) | The protocol is stated and common to all; NL2 switches the largest fraction and still changes least | partly (D-03) | severity lowered to Minor; verdict kept | Experimental Section p.3 (identical cycling conditions), Fig. 4a, Conclusion p.11 ("more resilient measured window"): the difference between films stands, with caveats on switched fraction, device number and replication |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Switched fraction at +3 V given as about 60% for all films | about 60–75% by film | 00, D-01, F-02, 05, 06 | D-01, F-02 | no |
| 2 | Fig. 3e thickness evidence ignored | added with its limits; wording on SS thickness softened | 00, A-01, 05, 06 | A-01 | no |
| 3 | F-01 marked down for confounds that do not touch the NL1–NL2 contrast | see section 5 | F block, 06, 05, ref_14 | F-01 | Partially Supported → Supported; Major → none |
| 4 | F-02 rated Major, at odds with D-03 Supported | see section 5 | F block, 06 | F-02 | severity Major → Minor |
| 5 | B-01 joined a part that holds with a part that fails | split: B-01 (pinched) and new B-06 (little remanence) | 02, B block, 06 | B-01, B-06 | B-06 Supported |
| 6 | B-04 High confidence despite large NL2 spread | Medium; readings refined | B block, 06 | B-04 | confidence only |
| 7 | D-02 said SS means leave the band middle | SS is also at or near it at most points | D block | D-02 | no |
| 8 | Ref. [10] used without a citations entry | C-021 added | citations.json, 06 | — | no |

Final sweep: no source is marked as an error, so none remains in use. A search of the phase files found no remaining use of the old 60%-only or "+2 to +4" statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-018 (ref. [21]): named in E-11 and the synthesis as not read; no verdict rests on it. C-021 (ref. [10]): the statement that its record carries a publisher correction; no verdict rests on it.
