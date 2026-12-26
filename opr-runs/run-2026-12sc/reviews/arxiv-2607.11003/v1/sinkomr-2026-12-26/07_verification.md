# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by network policy)

## 1. Sources

Record lookup (verify_citations.py): 20 of 21 entries match; C-015 has no DOI or arXiv identifier. Titles of C-002, C-008, C-011 and C-014 differ only in markup.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-020 | Benzi et al. (2004) | metadata | could not open | | stays unverified; no finding rests on it |
| C-021 | Kujur and Behera (2012) | metadata | could not open | | stays unverified; no finding rests on it |

Valid: C-001 to C-019 (19 sources). Abstracts of C-002, C-003, C-004, C-006, C-011 and C-013 were re-read through OpenAlex in this phase. Quotations of C-001, C-005, C-007 to C-010, C-012, C-014 and C-016 were matched against the preprint texts Phase 4 saved (C-014 by eye, because of the two-column layout). C-015: scattering lengths of O, Ti, Cu, Sr and Ba checked in the package file; Y not re-read. C-017 to C-019 rest on the Phase 4 quotations. The recorded quotation of C-006 did not show the enhanced critical field the review attributes to it; the abstract does, and the quotation was replaced.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | SrTiO3 3.54, BaTiO3 2.97, YBa2Cu3O7 4.71 (10⁻⁶ Å⁻²) | 3.537, 2.971, 4.712 | Σb / V; V = 3.905³, 3.99² × 4.04, 3.82 × 3.885 × 11.68 Å³ | yes |
| C-02 | substrate 19% low | 19.4% | (3.537 − 2.85)/3.537 | yes |
| C-02 | BTO about 50 nm | 49 to 51 nm | Fig. 3b, about 1420 to 1925 Å | yes |
| C-04, C-05 | 4.63 → δ 0.24; 4.52 → 0.57; 1% density → 0.14 | 0.24; 0.57; 0.14 | (4.712 − SLD)/0.335; 0.0455/0.335 | yes |
| C-05 (defence) | δ 0.43 relative to bottom layer | 0.43 | 0.1 + 0.11/0.335 | yes |
| E-01, E-11 | p 0.17 at 11.691 Å, 0.14 at 11.713 Å | 0.174; 0.138 | p = 11.491y + 5.17 × 10⁹ y⁶, y = 1 − c/11.8447 | yes |
| E-01 | c 11.763 Å at 6.45, 11.783 Å at 6.35 | same | C-008 preprint text, 1.17631 and 1.17833 nm | yes |
| D-06 | moment ratio about 60 | 60.3 | 3.5 × 10⁻³ / 5.8 × 10⁻⁵ | yes |
| E-10 | ε_c 0.28% | 0.28% | (11.713 − 11.68)/11.68 | yes |
| B-04 | loop widths 1.4 and 3.6 V | 1.4; 3.6 | 1.0 − (−0.4); 1.9 − (−1.7) | yes |
| A-08 | field about 0.79 µm | 0.79 | 200 nm × 495/126 | yes |

## 3. Quotations

All 57 claim texts were matched against the paper text: 55 exact. F-04 and F-06 are not matched only because of line-break hyphenation ("FE-superconducting", "zero-resistance"); checked by hand. One quotation in the synthesis (I-3, "precise control of oxygen stoichiometry") joined words that are apart in the paper and was corrected. The registry listed references 38 and 40 as cited at F-01 and F-02; neither sentence carries a citation, and the lines were removed.

## 4. Consistency

claims.json did not exist before this phase. It was built from the registry and the blocks with build_claims.py after the corrections: 0 problems. The synthesis table was updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-13 (Critical) | pp. 8-9 give an electrostatic mechanism (Eq. 2) | no; the review said the causes do not involve polarisation | answered in the block and I-1; verdict and severity kept | — |
| E-03 (Critical) | p. 8 says both curves are of "the same film"; the reference film agrees; a filamentary path explains R = 0 without screening | no; the review said the paper did not address either | two statements corrected and answered; kept, since no grain or weak-link quantity is measured | — |
| B-01 | the bilayer is a "heterostructured film"; BTO is a known ferroelectric | partly | answered in I-6; kept | — |
| C-07 | 2 to 4 nm is small against 140 nm layers | yes: the body calls it moderate and the abstract's point is coupling | none | — |
| D-06 | both films were presumably measured alike | yes | unit statement corrected (A cm² is a unit of moment); kept | — |
| F-09, F-10 | "promising" and gating is left to future work | yes: narrower forms are stated | none | — |
| C-02 | text values are approximate | yes: figure, growth section and substrate value disagree beyond rounding | none | — |
| C-05 | relative SLD difference gives δ ≈ 0.43 | no | answered in the block and I-3; kept (equal density not shown) | — |
| E-01 | one c value averages two layers | no | answered in the block; kept, confidence Medium | — |
| E-11 | as C-05 and E-01 | yes, through those | none | — |
| D-09, E-05, E-07, E-14, F-07, F-08 | the paper offers these as interpretation | yes: the missing measurement is named | none | — |
| A-01 | growth conditions are given and the paper itself reports oxygen loss | partly | severity lowered Major → Minor | p. 9, item (2) states the oxygen loss; correcting the abstract phrase changes no result, and the causal step is judged under E-13 and E-11 |
| E-12 | underdoping is called dominant; roughness is a secondary item | no | severity lowered Major → Minor; confidence High → Medium | p. 9, items (2) and (3); Conclusion p. 10 does not use roughness, so no conclusion changes |
| E-08 (Contradicted) | "apparent width" means TcR − TcM | no | verdict Contradicted → Partially Supported | p. 9, the sentence setting TcR regions against TcM regions; Figs. 4, 5b give 75 and 55 K |
| F-04 (Contradicted) | a wrong citation does not make the statement false | no | verdict Contradicted → Unsupported | p. 2; neither source reports the opposite of what is stated (C-005, C-006) |
| F-02 (Contradicted) | the paragraph is about YBCO | no | answered; kept, confidence High → Medium | — |
| A-06, E-04, F-01, F-03, F-05 (Contradicted) | checked against p. 2, p. 8 and the sources | yes | none (E-04 wording on where reference 33 is cited) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "A cm²" called not a unit of moment | it is a unit of moment, under a magnetisation label | group_D, 00, 05, 06 | D-06 | no |
| 2 | "paper does not say both probes used the same specimen" | p. 8 says "the same film" | group_D, group_E, 05, 06 | E-03, D-08 | no |
| 3 | "paper does not account" for missing screening | the paper's filamentary-path account is stated | group_E, 06 | E-03 | no |
| 4 | suppression causes described without the paper's electrostatic proposal | proposal stated and answered | group_E, 06 | E-13 | no |
| 5 | E-08 judged Contradicted | narrower reading established | group_E, 06, claims.json | E-08 | yes |
| 6 | F-04 judged Contradicted; reference 7 marked "Contradicts" | Unsupported; "Does not support" | group_F, ref_6, ref_7, 06 | F-04 | yes |
| 7 | A-01 rated Major | Minor | group_A, 06 | A-01 | severity |
| 8 | E-12 rated Major (finding I-7) | Minor; moved to section 4 | group_E, 06 | E-12 | severity |
| 9 | C-05 and E-01 did not answer the two-layer reply | answered | group_C, group_E, 06 | C-05, E-01 | no |
| 10 | F-02 confidence High | Medium, with the reply | group_F, 06 | F-02 | confidence |
| 11 | non-verbatim quotation; wrong "references cited" lines; weak quotation for C-006 | fixed | 02, 06, citations.json, ref_7 | F-01, F-02, F-04 | no |

Final sweep: no source was marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-020 (paper reference 29) and C-021 (reference 32); no verdict or statement of the review rests on either. Preprints stand in for the published versions of C-001, C-005, C-007 to C-010, C-012, C-014 and C-016.
