# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 (1 source). Its record matched by DOI lookup. It was read as arXiv:2607.02848v1 (λ-peak, Curie-Weiss and structure passages; SI Figs. 11-14); the published version was not opened. The paper's 15 references were also looked up by DOI: all 15 records match (first author and year; where the lookup could not match a title automatically, the returned title agreed by eye). No verdict rests on the content of refs. 1-9 or 11-15.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: C(20 K), x = 0 | 34 J/mol/K; source 37 | 34; 37 | read from Fig. 5C and source SI Fig. 12 | yes; "same values" in ref_10.md was too strong |
| D-02, I-1: integral of x = 0 Cmag/T | 11.5 J/mol/K | 10.3 | points of Fig. 5D to 20 K, trapezoid, step 0.755 K; sum less half ends 13.64 × 0.755 | no, corrected to about 10 |
| D-02: R ln 5 | 13.4 | 13.38 | 8.314 × 1.609 | yes |
| D-02: green lines | 11.5, 23.8, 20.8, 17.9, 14.9 | 11.53, 23.8, 20.8, 17.9, 14.9 | R ln 4; R(x ln 6 + (2 − 2x) ln 5) | yes |
| D-02: ΔS over halved lines | 92-107% | 92-107% (LiFe 87%) | 11/11.9, 10.5/10.4, 9.5/8.9, 6.5/7.45 | yes; the synthesis said "about 90-100%", corrected to about 85-105% |
| D-02: ΔS over full lines | not stated | 43-69% | 6.4/14.9 to 8/11.5 | added |
| D-02: LiCr | 8 of 5.8 | 8.0 of 5.76 | R ln 4 / 2 | yes |
| D-08: Cmag/T features | 8.8, 8.1 K; 0.54 at 2 K; no 3.6 K feature at x = 0.25 | same | Fig. 5D embedded image, enlarged | yes |
| D-09: peak heights and Fe2+ count | 1.26, 0.97, 0.95; 1.5, 1.0, 0.5 | 1.26, 0.98, 0.95 | Fig. 5D; 2 − 2x | yes |
| C-09, section 2, Topic 1 | 9 T moments within 2% of ionic mix | 1.4, 1.5, −0.7, 2.6% | 4.2/4.14, 4.4/4.33, 4.57/4.6, 5.13/5.0 | no, corrected to 3% |
| C-10 (Contradicted) | 4.7 µB against 4 | +17.5% | 4.70/4 | yes |
| B-01: LiCr Re-O, Cr-O | 1.72, 2.01 Å | 1.72, 2.01 Å | Table 1 coordinates, a = 5.667, c = 6.154 Å | yes |
| C-06: LiCr remanence | 0.011 µB | 0.0111 | 62/5585 | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text by `build_claims.py --paper`: 34 exact, 1 as words only (D-05), 1 not found (B-07). Both were checked by hand: the extraction puts a page number (and, for B-07, reference superscripts) inside the sentence. The wording is verbatim. The other short quotations in the synthesis were checked by eye.

## 4. Consistency

No difference between the scrutiny blocks, the synthesis table and `claims.json` was found before the changes below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Figs. 6 and 7 are labelled with 4-Re formulas and their lines match; only the x = 0 legend is wrong, so the deficit stands | partly: "either way ... not established" was wrong for this reading | answered with evidence; wording corrected; Major kept | — (the paper gives no molar mass or mole basis, and its x = 0 curve under the same "per formula" axis is per 2 Re) |
| D-08 | A second scale shows in χ(T): ZFC peaks near 3.5 K (Figs. 4, 5A; Table 2) below the heat-capacity maximum | no | answered in D-08 and I-2; confidence High to Medium; verdict and Major kept | — |
| D-09 | The end members set the two scales, χ(T) agrees, and composition spread was avoided by air annealing (p. 2-3) | no; the review quoted p. 2-3 without its condition | composition statement corrected; χ(T) answered; Major kept | — (a ZFC peak does not identify the ion; no homogeneity data supplied) |
| E-01 | Parents, including polycrystalline Mn, Co and Ni, show sharp λ peaks [C-001]; the results text hedges ("suggesting", p. 8) | yes, in E-01 and D-01 | none; the abstract and Conclusions state it without hedge; Major kept | — |
| E-02 | Sign change of θ, broad humps and hysteresis are complex behaviour; "unconventional" is prospective | yes, the shown part is granted | none; headline claim, must be narrowed; Major kept | — |
| E-03 | A passing sentence; the conclusions do not claim pseudospin physics | no | severity lowered, Major to Minor | Conclusions p. 10 and the abstract make no pseudospin claim and no other claim rests on it, so every conclusion stands once the sentence is removed; the "unconventional" wording there is rated under E-02 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | x = 0 integral given as 11.5 J/mol/K | about 10, with the method and the source value | group_D, synthesis | D-02 | no |
| 2 | "Either way the deficit is not established" | under the 4-Re reading it would hold; the finding is that the basis is not established | group_D, synthesis | D-02 | no |
| 3 | Fe-series recovery on the 2-Re reading "about 90-100%" | about 85-105% | synthesis | D-02 | no |
| 4 | "Lattice subtraction is not specified" | the paper names the reference; its scaling is not in the supplied material | group_D | D-02 | no |
| 5 | Composition spread said to "arise in this series", omitting that the paper ties it to sealed-tube reannealing and avoided it | condition stated | group_D, synthesis | D-09 | no |
| 6 | χ(T) support for two scales not addressed | added and answered | group_D, synthesis | D-08, D-09 | no; D-08 confidence to Medium |
| 7 | 9 T moments "within 2%" | within 3% | group_C, synthesis, 05_methods | C-09, C-07 | no |
| 8 | Source said to note that the Fe moment exceeds spin-only, next to a 9 T comparison | it says so of the fitted effective moment | group_C | C-10 | no |
| 9 | x = 0 curve "at essentially the same values" as the source | close, not the same: 34 against 37 J/mol/K, lower peak | ref_10 | D-02 | no |
| 10 | E-03 rated Major | Minor; moved to section 4 and out of I-3 | group_E, synthesis | E-03 | severity only |
| 11 | B-04 missing from C-001's uses | added, with a note of what Phase 7 reread | citations.json | B-04 | no |
| 12 | Figure crop carried axis labels of panels A and B | cropped | figures/fig5cd.png | D-02 | no |

Changes to 06_synthesis were made wherever each item appears. The claims registry needed no change.

Final sweep: no source was marked as an error, so none remains in use. A search of the phase files found no remaining "2%", "11.5 J/mol/K" for the x = 0 integral, or Major rating for E-03.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Statements on crystal-field theory and standard practice are marked as the reviewer's judgement, and the novelty check remains a limited web search (A-02, confidence Low).
