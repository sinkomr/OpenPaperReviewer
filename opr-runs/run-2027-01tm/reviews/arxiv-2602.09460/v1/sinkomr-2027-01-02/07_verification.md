# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's output, without the reasoning behind it)
Web access: yes (record lookup; sources read from the copies downloaded in this run)

## 1. Sources

No source's result was error or could not open. Each record was looked up with `verify_citations.py` (7 of 7 match; for C-004 the title comparison fails only on MathML markup in the registry record), and each recorded quotation was found in the downloaded copy by a text match. C-001 was also searched for film orientation, hard axis, space group, Berry-curvature peak and any mention of the Nernst effect (none).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

## 2. Numbers

Plot values were re-read from crops of Figs. 1d, 1f, 2a-c, 2e, 5 and S1-S2.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-12, C-11 | 0.55 at 175 K, 0.24 at 300 K | 0.55, 0.24 | 1.32/2.39; 1.36/5.63 | yes |
| B-05 | 1.36 (Fig. 1f) against 1.5 (S1f, S2) | 1.36; 1.5 | 1.0/0.67 uV/mm per K/mm; S2 saturation | yes |
| D-06 | 75 K: 0.29 vs 0.5, 1.3; 150 K: 1.52 vs 1.02, 1.57; 300 K: 0.87 vs 0.70 | 0.29 vs 0.52, 1.3; 1.52 vs 1.03, 1.57; 0.86 vs 0.70 | read from Figs. 2c, 2e; 1.3/0.29 = 4.5; 1.03/1.52 = 0.68 | yes |
| D-08, D-09 | peak 9.4 at -0.95 eV | same | Fig. 2a | yes |
| E-01 | 0.39 at 300 K, 0.43 at 325 K; 0.38 and 0.22 branch peaks | same | Fig. 5 | yes |
| C-01, C-10 | alpha 0.93 at 300 K; 0.21 k_B/e | 0.94; 0.21 | 1.36e-6/1.12e-6 - 49000 x 5.63e-6; 0.87/49000/86e-6 | yes |
| C-06 | S_II = 0.30 | 0.30 | 5.63 x 6.0/112 | yes |
| C-13 | Hall angle 0.04-0.055 | 0.054 at 300 K | 6.0/112 | yes |
| C-15 | 1.8 uV/K/T | 1.84 | 1.5/(4 pi e-7 x 6.5e5) | yes |
| F-04 | 1.7e-6 W/m/K^2 | 1.75e-6 | (1.4e-6)^2/1.12e-6 | yes |

## 3. Quotations

All 44 claim texts were compared mechanically: 35 exact, 1 as words only (D-09), 8 not found (A-03, C-02, C-03, C-05, C-07, C-15, E-02, E-05). The failures come from symbols, subscripts and line breaks. The wording and location of these and D-09 were checked against the layout text; none is Critical or Major.

## 4. Consistency

Before the changes in section 6, `claims.json` was not compared separately; it has been rebuilt from the blocks. The synthesis appendix was updated for the four changed claims, and the bookkeeping check reports 0 problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 (Critical) | Gapped crossings on kz = pi (Fig. S3c), a sharp Berry-curvature peak near L in ref. [16], flat bands near a stationary point (p.13), and the total alpha is of the measured order | partly: the L peak was mentioned but not weighed | answered with evidence; kept: none of these assigns any part of alpha to the nodal surface or flat bands, and the title and conclusion assert that they do | — |
| D-04 (Major) | The sentence says only "likely"; the L peak lies on kz = pi | partly | answered in the block and I-2; kept: no contribution of that plane to alpha is shown | — |
| D-06 (Major) | +0.015 eV gives about 1.5 A/mK, as measured | yes | none | — |
| D-07 (Major) | Fig. 2e and ref. [16] support an intrinsic origin | yes | none | — |
| B-05 (Major) | Figs. S1f and S2 give 1.5 uV/K at 300 K and the abstract writes "~" | yes | none: the rubric's headline rule sets Major for a headline claim that stands only in narrower form (1.36-1.5) | — |
| C-11 (Major) | p.3 and p.8 give 175 K for 0.56 | yes | none: abstract and conclusion give no 175 K, and the abstract places it at room temperature | — |
| E-01 (Major) | p.13 states the split; Fig. S2 shows M(H) and the residual | no | text corrected; kept: scaling factor, ordinary slope, M(H,T) and uncertainty are still missing | — |
| E-04 (Major) | The abstract says "possible" | yes | none: the conclusion says "indicates the presence" | — |
| E-05 (Major) | The split and what each term scales with are on p.13, with the 300 K curves in Fig. S2; SI section 3 is probably the intended pointer | no | severity lowered to Minor; what is missing for the 0.43 value is carried by E-01 | p.13, Topological Nernst effect; SI Fig. S2. The wrong pointer changes no conclusion |
| C-04 (Major) | The calculated intrinsic alpha(T) (Fig. 2e) rises and falls without any change of magnetization | no | verdict raised from Unsupported to Partially Supported; severity kept, since "distinct" and "dominating" must go | Theoretical Framework, Fig. 2e |
| C-08 (Major) | An interpretive aside; the attribution rests on the calculation | no | severity lowered to Minor | Conclusion p.14 attributes the response to a "sharply energy-dependent Berry curvature" from the calculated bands, not to the ln T law; dropping the sentence leaves it unchanged (it is judged at D-08) |
| C-10 (Major) | Scaling plot and ref. [16] AHE support an intrinsic origin | yes | none | — |
| C-13 (Major) | Berry curvature is argued separately from the calculation | no | severity lowered to Minor | Conclusion p.14 uses the angle for conversion efficiency (judged at F-04) and takes the Berry-curvature attribution from the DFT comparison; removing the inference changes neither |
| F-04 (Major) | The Nernst coefficient and angle are comparable with benchmark materials | yes | none: no thermal conductivity, power factor or zero-field value anywhere in the paper or SI | — |

Contradicted verdicts (A-01, A-03, B-04, C-16, D-09, E-05) were re-checked against the page or source and kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 ignored the calculated alpha(T) and explained the fall partly by magnetization, which changes only about 10 % | Reasoning and summary rewritten | group_C.md, 06_synthesis.md, claims.json | C-04 | yes: Unsupported to Partially Supported (Major) |
| 2 | C-08 rated Major although nothing rests on it | Severity lowered | group_C.md, 06_synthesis.md, claims.json | C-08 | severity: Major to Minor |
| 3 | C-13 rated Major although no conclusion rests on the inference | Severity lowered | group_C.md, 06_synthesis.md, claims.json | C-13 | severity: Major to Minor |
| 4 | E-05 duplicated E-01's Major and did not mention the split stated on p.13 | Block amended, severity lowered | group_E.md, 06_synthesis.md, claims.json | E-05 | severity: Major to Minor |
| 5 | "Extraction undocumented" overstated | Changed to partly documented, naming what is missing | group_E.md, 05_methods.md, 06_synthesis.md, claims.json | E-01 | no |
| 6 | The authors' best evidence for D-04 and D-08 (Berry-curvature peak on kz = pi in ref. [16]) was not weighed | Added | group_D.md, 06_synthesis.md | D-04, D-08 | no |
| 7 | Main problems renumbered after 2-4 | I-1 to I-7 | 06_synthesis.md | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of C-001 and C-003 to C-007 were not compared with the preprints.
