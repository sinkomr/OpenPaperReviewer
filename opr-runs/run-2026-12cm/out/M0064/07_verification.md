# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. `citations.json` holds all seven.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

How checked: all seven records matched in `verify_citations.py` (for C-007 the script compared author and year; the title was compared by hand). Quotations of C-001, C-005, C-006 and C-007 matched the copies read; C-002's was checked by eye across the two-column layout; the OpenAlex abstracts of C-003 and C-004 were fetched again. C-001 was reread for its substrate, growth conditions, fractions and stacking-fault reading. The paper's references [35] and [38] were not opened; the review relies on them for no statement of its own, so they have no citations entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-3: stacking column | 31 layers, 18 γ, 11 ε, 2 uncoloured | same | recount of Fig. 2 labels; the 11 green layers are exactly the interior layers with equal neighbours; runs 1, 1, 5, 2, 2 | yes |
| B-03, I-1 | 62 %, 38 % | 62 %, 38 % | 18/29; 11/29 | yes |
| B-04 (before correction) | sense reverses 8 times in 30 steps | 11 | A/B/C steps from the labels | no, corrected |
| I-3 | about 26 nm | 25.8 nm | 31 × 0.832 nm | yes |
| C-04, I-4 | 68 meV | 68 meV | 1.338 − 1.270 eV | yes |
| C-11 | 44 %; about a third | 44 %; 32 % | 6.4/14.5; 6.4/20 | yes |
| A-11 | 0.67 nm/min | 0.67 | 200 nm / 300 min | yes |
| A-10 | 3.3 | 3.33 | 200/60 | yes |
| C-09 | slope about 1.07-1.1 | 1.07-1.12 | pixel positions of the 1.27 eV points and line, Fig. 4b | yes |
| B-11 | within 0.2° | 10.63°, 67.5° | Bragg law, c = 24.95 Å, Cu Kα, (003) and (0018) | yes |

## 3. Quotations

All 42 claim texts were compared mechanically. `build_claims.py` reported 36 exact, 3 matching as words only and 3 not found; the six (A-01, A-08, A-10, B-09, D-03, D-05) matched once page numbers, line-break hyphens and superscript symbols were removed. No claim text was found to be non-verbatim. D-04's text was shortened (correction 3).

## 4. Consistency

No disagreement was found between the scrutiny blocks and the synthesis table before the changes below. `claims.json` was rebuilt from the registry and the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 (Critical) | [27] used the same substrate orientation, and AFM shows two orientations only on the on-axis film | [27] yes; AFM no | answered with evidence; stays Critical: surface orientation domains are not stacking polytypes, and no narrower miscut-caused reduction is shown | — |
| D-01 (Critical) | the text says "may account" (p. 9) and "is accompanied by" (conclusion) | yes | none: title and abstract state causation; no narrower polytype-to-emission link is shown | — |
| B-03 (Major) | layers run across the imaged field, and [27] also found γ dominant | yes, in B-03 | none: one column covers about 26 nm of depth | — |
| B-06 (Major) | no rotated layer is seen | yes | none | — |
| C-04 (Major) | the assignment is tentative and may involve shallow states (pp. 6, 8), which are near-edge | partly | answered with evidence in C-04 and I-4; stays Major since abstract and conclusion drop the caveat | — |
| C-11 (Major) | 6.4 meV and 14.5 meV are of the same order, and the paper does not require a free exciton | partly | verdict Contradicted → Partially Supported; severity Major → Minor | p. 6 rests the assignment on emission energy and calls it tentative; p. 8 allows "shallow defect states rather than exclusively from free-exciton recombination". Dropping "comparable" leaves that reading standing; the narrowing of the line's assignment is carried by C-04 |
| D-02 (Major) | p. 8 itself says XRD and Raman are similar | yes | none: p. 8 and the conclusion still claim improved structural order | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 gave 8 reversals (11 by the labels) and called the green layers mostly faults, passing over a run of five | Count fixed; verdict Partially Supported (Minor, High) → Supported (Medium) | group_B, 05_methods, synthesis, claims.json | B-04 | yes |
| 2 | C-11 judged a same-order comparison Contradicted and Major | See defence pass | group_C, synthesis, claims.json | C-11, C-04 (text only) | yes |
| 3 | D-04 was Supported although its text included step-flow growth, which A-05 holds only partly established | Step-flow clause left to A-05; D-04 text shortened | registry, group_D, claims.json | D-04, A-05 | no |
| 4 | The ε share comparison with [27] set two different counting methods side by side without saying so | Caveat added; conclusion limited to β | synthesis, ref_27, group_B | B-07 | no |
| 5 | Appendix C said unopened [35], [38] "support" assignments | Reworded | synthesis | none | no |
| 6 | Replies on AFM orientation domains and shallow states were not addressed | Added | group_B, group_C, synthesis | B-07, C-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003, C-004 and C-005 were read as abstracts; C-001, C-002 and C-006 as arXiv preprints.
