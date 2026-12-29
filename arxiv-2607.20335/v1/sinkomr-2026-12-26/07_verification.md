# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Soumyanarayanan et al. 2013 | full_text (arXiv v1) | error | unsupported | C-06 said it covers the strain model of ref. [34], a later paper. Sentence replaced by what the source reports; verdict unaffected; status corrected |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (13 sources).

How they were checked: `verify_citations.py` matched all 13 records then listed. The quotations and the statements behind Major findings and Contradicted verdicts were re-read in the copies Phase 4 used (C-001, C-003, C-004, C-005, C-007, C-009); C-006 was fetched again from PMC. The C-003 gap values (about 1.6 and 0.6 meV) were re-read from its Fig. 8. Abstract-only sources (C-002, C-008, C-010, C-011, C-013, C-014) were re-read through OpenAlex. C-012 (ref. [15]) was cited in the synthesis without a table entry; it was added after its record and abstract were read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | 0.1-0.3 % (4Ha), 0.8-1.6 % (2H) | 0.095-0.28 %, 0.81-1.56 % | \|G\| = 4π/(√3 × 0.344 nm) = 21.09 nm⁻¹; 0.02, 0.06, 0.33, 0.17 divided by it | yes |
| A-08 | 3.48 and 3.70 | 3.481, 3.695 | 2 × 1.08/(0.08617 × 7.2); 2 × 0.987/(0.08617 × 6.2) | yes |
| A-05 | 1.6 and 2.2 times | 1.62, 2.23 | 1.6/0.987; 0.6/0.269 | yes |
| D-03 | one slip per about 14 nm | 14.2 nm | (√3 × 0.344/2)/0.021 | yes |
| B-02 | FFT bin about 0.005 | 0.0054 | (1/55 nm⁻¹)/(21.09/2π) | yes |
| C-07, synthesis | one phase as printed; boundaries 0.945, B = -3.94; 0.785 (B = -6), 0.866 (B = -5) | same states; 0.945, -3.94, 0.786, 0.867 | Phase 4 script rerun and a separate minimization | yes |
| C-07 | E = -4.8 gives 0.88 and 0.71 | 0.881, 0.707 | separate minimization | yes |
| C-02 | penalty 2×10⁻⁴, lock-in 0.46 | about 2×10⁻⁴, 0.5; commensurate state lowest at x = 0.021 (-24.87 against -24.43) | x²φ² and 5.5 φ⁷ with φ near 0.70 | yes |

## 3. Quotations

All 34 claim texts were matched mechanically: 32 exact, B-03 and C-04 as words only (stacked fractions 2/7 and 4/7 in the extraction; numbers read on the page), none missing. Printed page numbers were checked against per-page text. Several locations were wrong and are corrected (A-07, B-06, C-01 to C-04, C-06, C-07, D-04 to D-07, and pages cited in the reasoning).

## 4. Consistency

`build_claims.py` built claims.json from the registry and the blocks. The synthesis table was updated for the changes below; no other difference remained.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | XRD confirms 4Ha; Fig. S1 shows the difference without a fit | partly | answered with evidence | — |
| A-04 | The spread of Δ2 and the weak shoulder are stated; two scales show without a fit | no | severity lowered Major to Minor | Note 2, p. 11 (0.130 meV; "weak shoulder"); Figs. 1c, S1. A-02 and the conclusion on p. 5 do not use the Δ2 value |
| A-05 | [27] agrees; no conclusion rests on the sentence | no | severity lowered Major to Minor; verdict kept | Conclusion, p. 5, rests on the STS comparison of Figs. 1c, S1, S2; a corrected sentence leaves it standing |
| A-07 | Tc is 6.2 against 7.2 K; Fig. S1 shows a lower 4Ha gap | no | answered with evidence; Major kept because stacking is not isolated | — |
| B-04 | The paper says "within the sensitivity of our method" (p. 2) | no | answered: sensitivity not stated, coexistence called intrinsic | — |
| C-01 (Partially Supported, Major) | Eq. (1) and the p. 7 trial-state definitions give the transition; Eqs. (3)-(4) are mislabelled | no | verdict raised to Supported, severity none, confidence Medium | Eq. (1), p. 3, and the definitions on p. 7: evaluated so, 1Q^C/3Q^I boundaries exist in both B and δ, which is all the claim says |
| C-02 (Contradicted) | 2H is observed 3Q, so deeper in the 3Q region is not inconsistent with data | no | verdict changed to Unsupported; Major kept | p. 3 (1Q in 2H only under strain). The placement is still not derived from measurements |
| C-06 | A first-order line exists, so coexistence near it is expected | partly | none | — |
| C-07 | The label error is evident from Eq. (1) and p. 7; same three phases result | no | severity lowered Major to Minor; verdict kept | Eq. (1), p. 3, and p. 7: phases and arrangement are recovered, C-01 stands; correcting equations and boundary positions leaves the conclusions as written |
| D-02 | All vortices lie near drawn lines; Bragg control; senses match | partly, and wrongly on #3 | text corrected; Major kept (one field, no winding numbers) | — |
| D-03 | Fig. 4 argues abrupt slips cost less than stretching | no | answered: schematic, width not measured | — |
| E-01 | XRD confirms bulk 4Ha (p. 7) | no | answered with evidence | — |
| E-02 | Same XRD; intrinsic by construction | yes, through E-01 and B-04 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 failed for errors that belong to C-07 | Supported | group_C, synthesis, claims | C-01 | yes |
| 2 | C-02 rated Contradicted without data inconsistent with it | Unsupported | group_C, synthesis, claims | C-02 | yes |
| 3 | A-04, A-05, C-07 rated Major | Minor; old main problem I-3 moved to the minor points; I-4 and I-5 renumbered I-3 and I-4 | group_A, group_C, synthesis, claims | A-04, A-05, C-07 | severity only |
| 4 | D-02 said vortex #3 has no drawn boundary near it | A short segment lies next to it (Fig. 3h read at 600 dpi) | group_D, synthesis | D-02, D-05 | no |
| 5 | C-06 attributed a model of ref. [34] to C-001 | Replaced | group_C, citations | C-06 | no |
| 6 | E-03 relied on unopened refs. [5], [8] | Clause removed | group_E | E-03 | no |
| 7 | Wrong page numbers | Corrected | 00, 01, 02, 03, 04, 05, 06, claims | several | no |
| 8 | Ref. [15] record used without a table entry | C-012 added | citations, synthesis | none | no |
| 9 | Replies from the paper (XRD, Tc) not acknowledged | Added | group_A, group_B, group_E, synthesis | A-01, A-07, B-04, E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed attribution.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read only as abstracts or as arXiv versions, as recorded in citations.json. The paper's other references were not read, and nothing in the review rests on them.
