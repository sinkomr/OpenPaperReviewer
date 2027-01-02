# Verification log

Done in a fresh context: yes
Web access: yes (some publisher hosts refused by the network proxy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-018 | Tuuli and Gloos, J. Low Temp. Phys. 178, 367 (2015) | metadata | could not open | — | stays unverified; E-08 stays Cannot Evaluate |

Valid: C-001 to C-014, C-016, C-017 (16 sources; there is no C-015).

Notes. Record lookup: 16 entries matched; C-006 differed only because the reference text gave no year, now added. C-002: the abstract was reread and the quotation confirmed; the full text was not reached (publisher login redirect refused by the proxy), so it does not settle which tip gave which spectra. C-007: an open preprint (arXiv:2511.15538) not searched for in Phase 4 was read; it confirms the values used. C-002, C-003, C-007, C-008, C-012 and C-013 quotations were compared with index-record abstracts or the preprint; the others with the preprint text saved in Phase 4. All outside sources relied on in phases 1 to 6 have an entry; the remark on the volume number of paper Ref. [23] is marked as not verified.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-02: class means from Fig. 2a | normal 4.49 K (28); ferromagnetic 3.90 (62), 4.16 with Tc2 (69) | 4.50; 3.92; 4.18 | marker centres from the vector page, axis ticks at 17.53 pt/K | yes, within 0.02 K |
| D-02 (added): means without Cu | about 3.9 K both | 3.94; 3.92 | (14×3.65 + 5×4.76)/19; 62 ferromagnetic markers | yes |
| D-06: none of five above 5 K | about 0.55 | 0.545 | (124/140)^5 | yes |
| D-09: homo minus hetero | 0.57 ± 0.22 K | 0.57 ± 0.22 | (104×3.7 + 36×4.6)/140 = 3.93; SE 0.9/√19 with hetero SE 0.09 | yes |
| C-08: legend totals | 91 (98 with Tc2) | 91 (98) | 14+11+22+31+5+8, plus 7 | yes |
| C-15: soft-contact Bc | about 0.3 ± 0.1 T | dip at 0.2 T, none at 0.4 T | Fig. 6 inset at 600 dpi | yes |
| C-09 | 3.7 standard errors | 3.66 | 0.9/√(0.81²/104 + 1.4²/36) | yes |
| A-04 | 46-147 nm | 46-147 | √(16ρl/3πR), ρl = 3.8e-10 Ω cm² | yes |
| E-02 | six to seven times | 5.8; 7.0 | 3.5/0.6; 3.5/0.5 | yes |
| C-05 | more than double | 2.3 | 8/3.5 | yes |
| B-10 | 0.19, about 0.4, 0.23 | 0.19, 0.375, 0.23 | 1.5/8; 1.5/4; 0.7/3.0 | yes |

## 3. Quotations

All 54 claim texts were matched mechanically: 52 exact. A-01 and B-03 were not matched because of line-break hyphens; both were checked by hand and are verbatim. Quoted phrases in the synthesis were checked against the paper's text.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before correction. `claims.json` was rebuilt from the registry and blocks after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | "The latter" is the double-minimum structure in PtBi2, which [15] may have seen only with Ag tips | no: the abstract of [15] cannot exclude it | verdict lowered (Contradicted to Cannot Evaluate); severity Major to Minor | p. 8, the sentence itself ("This structure was observed..."). The paper's conclusions on ferromagnetic tips rest on its own Figs. 2, 3 and S2, and C-05 uses the maxima of [15], which the abstract confirms |
| D-02 | The wording is hedged; no suppression is seen; the abstract claims only compatibility | partly | not treated as headline; severity Major to Minor; verdict kept | Abstract, sentence 7, and Conclusion 3 state the narrower results (D-03, D-01, both Supported); p. 9 leaves interface competition open |
| D-05 | Only "may" is claimed, and p. 7 asks for a more sophisticated origin | yes, now with evidence in the block and I-1 | none: the abstract still offers one common reason, which load-free values near most contacts' Tc leave unshown | — |
| D-06 | Conclusion 1 adds that non-uniform pressure "may play a role"; hydrostatic values are exceeded; edge differs from plane | yes, in I-1 | none | — |
| D-08 | Any contact pressure is non-hydrostatic; the edge-plane difference shows direction matters | partly | severity Major to Minor | p. 7, hydrostatic comparison; the edge-plane finding of Conclusion 2 (Fig. 3) stands without the sentence, and the pressure attribution is counted in D-06 |
| D-11 | "Align with" means consistent; the small number and the surface alternative are stated | partly | verdict lowered (Unsupported to Partially Supported); severity Major to Minor | p. 6 (about ten, half with weak features) and p. 7 (surface superconductivity); the conclusion it serves is judged in D-06 |
| E-09 | "Suggest" and "candidate" are hedged; candidacy is cited (p. 2); the data add higher temperatures | yes, now with that reply in I-2 | none: nothing links the enhanced state to the topological surface states | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradiction with [15] rested on one reading of an ambiguous sentence, from an abstract | Cannot Evaluate, Minor; moved to minor points; summary and references reworded | group_B, synthesis, ref_15 | B-04 | yes |
| 2 | D-02 counted as headline though the abstract claims only compatibility | headline no, Minor; Cu dependence added | registry, extraction, group_D, synthesis | D-02 | no |
| 3 | D-08 and D-11 rated Major for a point counted under D-06 | Minor; D-11 Partially Supported | group_D, synthesis | D-08, D-11 | D-11 only |
| 4 | The hedge in D-05 was not addressed | reply added | group_D, synthesis | D-05 | no |
| 5 | C-007 read as abstract although an open preprint exists | read; access updated | citations.json, ref_11, synthesis | B-08, B-09, D-05, D-06, E-02 | no |
| 6 | C-006 reference lacked a year | added | citations.json, synthesis | — | no |

Final sweep: no source is marked as an error; no phase file keeps the earlier B-04 verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-018 (paper Ref. [38]); only E-08, Cannot Evaluate, Low confidence.
