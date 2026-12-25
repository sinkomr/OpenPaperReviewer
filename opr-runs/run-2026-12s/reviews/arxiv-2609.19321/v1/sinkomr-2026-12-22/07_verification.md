# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-014 (14 sources). C-014 was added in this phase. Record lookup (`verify_citations.py`): records agree; the C-002 and C-014 identifiers were changed from the arXiv preprint to the published DOI, and the C-002 title differs only by the record's math markup.

Phase 7 checks on the sources behind Major or Contradicted findings: quotations of C-001 to C-006, C-009 and C-010 matched in the downloaded text (C-002 by eye, two-column layout). C-011 was opened in full (arXiv:2007.06603v2). C-006 also shows growth under CVD graphene (its Supplementary Fig. S3), which the review had missed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 | D ratio 763 | 763 | 5.8e-5 / 7.6e-8 | yes |
| A-07, A-08 | D values, tau values | 7.6e-8, 5.8e-5 cm2/s; 5.2 ms, 6.8 µs | kT = 0.1054 eV at 1223 K | yes |
| A-08 | diffusion length 0.20 µm on both | 0.20, 0.20 µm | sqrt(D tau) | yes |
| A-08 (added) | hybrid pairing 5.5 µm | 5.5 µm, 28 times | sqrt(5.8e-5 x 5.2e-3) cm | yes |
| C-04 | s = +9, d = +8 (300 K); +8, +4 (25 K) | 9.1, 7.9; 8.3, 3.7 | G = s + d; 2D = 2.2 s + 0.75 d | yes |
| C-04 | shifts +17, +26; +12, +21 | same within ±2 | Fig. 2f re-read | yes |
| C-02 | IA 0.28, 0.12, 0.00 at 130, 150, 170 K | same | Fig. 2e re-read | yes |
| C-06 | RRR about 1.3 | 1.27 | 190 / 150 (Fig. 3d) | yes |
| E-01 | 0.13-0.32 nH/sq | 0.130-0.318 | 1.38 pH/Ω x 94 to 230 Ω | yes |
| B-04 | 2.39 Å about 3% low | 2.8% | 1 - 2.39/2.46 | yes |
| B-05 | plot about 53.9, 54.7 eV | same | ED Fig. 5f re-read | yes |
| D-04 | 1.0e8 to 2.5e8 A/m2 for 5 to 2 µm | 0.98e8, 2.46e8 | 0.31 µA / (w x 0.63 nm) | yes |

## 3. Quotations

All 45 claim texts were matched mechanically: 39 exact, 4 as words only (A-01, A-03, B-04, E-03; symbols checked by hand, correct), 2 not found (C-07, F-02; checked by hand, verbatim apart from a hyphen at a line break).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for B-06, C-04 (severity) and A-12 (confidence). No other difference was found by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 | Pairing graphene's D with SiO2's tau gives a long diffusion length | no | answered with evidence: that pairing was not computed for a confined adatom | — |
| B-06 | The text says about 1 µm was measured and larger grains assume seamless stitching | partly | severity lowered, Major to Minor | p. 13 and p. 18 state the limitation; "much better crystallinity" than nm-grain films still holds at 1 µm |
| B-08 | Methods disclose the N2 transfer and MoS2 layer | yes | none; the abstract does not carry the caveat | — |
| C-02 | The value carries "≈" and the curve is called a guide; hBN gives 185 K | partly | none: a headline claim judged Partially Supported is Major by the rubric | — |
| C-04 | A side remark on which no conclusion rests | no | severity lowered, Major to Minor; verdict unchanged | p. 9 sentence only; the abstract and the p. 13 conclusion use no strain, and CDW, epitaxy and superconductivity rest on Figs. 2b-e and 3 |
| C-06 | Tc matches earlier CVD film; transfer, not growth, may lower RRR | partly | answered in the block and I-4 | — |
| D-08 | Raman and preserved superconductivity; Supplementary Figs. 5-7 | yes | none; those figures were not supplied | — |
| E-01 | Model of ref. 34 and an identical-geometry reference | yes | none; inputs are not printed | — |
| F-01 | Concurrent work: received 1 January 2026, two weeks after the preprint | partly | answered: dates added; the statement still needs narrowing | — |
| F-03 | An inch-scale piece is wafer scale; stability is shown | yes | none; 14 days against 60 days reported elsewhere | — |
| F-04 | "Holding the promise" is only a prospect | partly | none: headline claim, Partially Supported, so Major by the rubric | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Confinement study described as using exfoliated caps only | Added its CVD-graphene caps; "what remains distinct" is scale and integration | group_F, ref_uncited, synthesis | F-01 | no |
| 2 | Concurrency of that study not stated | Added preprint and receipt dates and the journal abstract's "distinct" wording | group_F, ref_uncited, synthesis | F-01 | no |
| 3 | B-04 rested on an uncited value for graphene | Added C-014 | group_B, citations | B-04 | no |
| 4 | A-12 rested on an abstract | Read full text; confidence High | group_A, ref_28, citations, synthesis | A-12 | no (confidence only) |
| 5 | Evidence from the paper's ref. 28 on blue shifts not used | Added to C-04 | group_C, ref_28, citations, synthesis | C-04 | no |
| 6 | Severity of B-06 and C-04 too high on the rubric's tests | Major to Minor | group_B, group_C, synthesis | B-06, C-04 | no |
| 7 | Replies not stated in A-08, C-02, C-06, F-04 | Added | group_A, group_C, group_F, synthesis | as listed | no |
| 8 | C-013 quotation too short to support its statement | Extended | citations | C-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. The paper's refs. 26, 29 and 32 were not opened; the review only reports that the paper relies on them. The notes on refs. 20 and 23 rest on bibliographic records. Supplementary Figs. 1-10 were not obtained. The general remark in B-06 that 1H twins are hard to see in diffraction is the reviewer's judgement, not a checked source.
