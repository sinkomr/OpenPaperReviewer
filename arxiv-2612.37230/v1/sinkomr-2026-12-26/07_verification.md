# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-009 (9 sources). All 9 records matched the identifier lookup. C-001 was re-read through a fetch tool (PubMed Central). C-002, C-004 and C-005, which Major findings rest on, were reopened from the local copies of the arXiv versions. C-006 and C-008 rest on abstracts. Refs. [41] to [46] are named as not opened and no verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, Fig. 3a (figure reopened) | NSF 0.18 to 0.22, about 7 to 9% | same | 0.18/(0.18+2.45) = 0.07; 0.2/(0.2+2.1) = 0.09 | yes |
| C-02 | about 32% at 11 K | same | 1.04/(1.04+2.19) = 0.32 | yes |
| C-03 | about 8% at 16 K | same | 0.14/(0.14+1.58) = 0.08 | yes |
| D-08, I-3: A-phase window (Fig. 1a) | 0.39 to 0.58 of saturation | same | 1.1/2.85 = 0.39; 1.65/2.85 = 0.58 | yes |
| D-08, I-3: model window (Fig. 4) | 0.79 to 0.87 | same | 0.910/1.155 = 0.79; 0.998/1.155 = 0.86 to 0.87 | yes |
| I-2, E-06: Fig. 3b | SF triples, 4 to 6 K | 2.7 times | 1.59/0.59 | yes; now "nearly triples" |
| E-06: Fig. 2b | step in Q2 near 1.2 T, merge at upper boundary | same | Q2 about 0.445 to 0.42; Q1 and Q2 meet near 1.7 T | yes |
| D-02 | saturation field 3.8 T | 3.78 T | 3.5 x 1.45 K = 5.08 K; / 1.343 K/T | yes |
| B-02 period | 2.2 nm | 2.22 nm | 2 pi / 0.283 | yes |
| B-02 note: Fig. 1d peak radii | 0.29 to 0.30, about 4% high | 0.29 to 0.30 (maxima) | axis ticks and peak maxima at 600 dpi | yes |

Figure checks behind Major and Contradicted findings: the simulated chiral-stripe pattern of Fig. 3c has non-spin-flip spots at (±Q, 0) only, as E-02 says; the boundaries of Fig. 1a agree with the values used.

## 3. Quotations

All 41 claim texts were matched mechanically against the paper's text. A-01, C-06, D-01 and F-02 are not exact matches because a page break, column or figure splits them; each was checked by hand and is verbatim. Superscript and line-break artefacts of the text extraction were removed from the quotes of B-02, B-03 and E-07, so the matcher no longer finds these three exactly; they were checked against the rendered page 3. Quotations used in the Major findings are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the corrections, and none after.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03, E-04 (I-1) | p. 3 states that equal intensities cannot distinguish the cases; the introduction says "we argue" and "should be" | partly | answered: the abstract, the summary and "unambiguously identified" drop the caveat, so it stays Major | — |
| E-05 (I-1) | the summary says "is described by", a model description, and the introduction says "should be" | partly | kept Major: the state is listed as identified in the abstract and no measurement shows coherence | — |
| E-06 (I-2) | "attributed" is a proposal; Fig. 2d, the merging of Q1 and Q2 and the Fig. 3b rise mark the A phase | no (Fig. 3b was not related to the boundary) | answered with evidence; finding reworded; kept Major, as these locate a boundary and do not select a structure | — |
| F-01 (I-3) | Sec. II D is plainly theory, and the summary says "calculated" and "Under appropriate conditions" (p. 7) | no | answered: the abstract carries neither qualification; kept Major | — |
| D-08 (I-3) | the sentence claims only the sequences of transitions, not their fields, in a minimal model | partly | severity lowered to Minor | Sec. II D, p. 6 ("sequences of phase transitions") and p. 5 ("minimal model"): the order of phases matches, so the sentence stands with a caveat on fields, parameters and independence |

C-01 (Contradicted, Minor): the authors could call 8% residual leakage, but the text says the signal vanishes within uncertainty and the same plot shows zero above 19 K with much smaller scatter; kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No measured signature" of the A phase overlooked that the Fig. 3b rise falls at the A-phase upper boundary | Heading, summary, finding and block reworded | 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md, claims.json | E-06 | no |
| 2 | D-08 rated Major for a statement about sequences that holds | Severity Minor; moved to the minor points; I-3 now concerns F-01 | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-08 | severity only, Major to Minor |
| 3 | Hedges present in the paper not reported in I-1 and I-3 | Added | 06_synthesis.md | E-03, E-04, F-01 | no |
| 4 | Text-extraction artefacts in three claim quotes | Fixed | 02_claims_registry.md, scrutiny blocks, claims.json | B-02, B-03, E-07 | no |
| 5 | Citation verification marked partial although every cited source was opened and confirmed | Set to all | 06_synthesis.md, run.json | none | no |
| 6 | Limits did not say Ref. [47] was read only in part; "history" gap was worded for all runs, though the field scans' history is stated (Supp. Note 2) | Fixed | 06_synthesis.md | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006 and C-008 were read as abstracts only (C-008 with a keyword search); C-001, C-002, C-004, C-005, C-007 and C-009 were not all read in their published form or with supplements, as `citations.json` notes.
