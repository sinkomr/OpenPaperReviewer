# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources). All 12 records matched by identifier lookup (`verify_citations.py`); the C-004 title, cut short in the record by markup, was compared by hand. Each recorded quotation was matched against the preprint text (C-007 by hand, across a two-column break). Every source was read as a preprint. Two truncated quotations (C-010, C-012) were completed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-3 | Ec·d 23, 36, 42, 40, 35, 34 meV (N = 4-9) | 23.1, 36.2, 41.5, 40.2, 35.2, 33.5 | Dc(N-1)(0.335 nm)/4 | yes |
| C-01, C-06 | unscreened ΔU 10.1 (4L), 16.8 (6L) meV; S 0.88, 0.95 | same | 0.04(N-1)(0.335)/4; 1-1.2/10.05, 1-0.9/16.75 | yes |
| D-06, I-1 | unscreened fraction about 11 vs 5.5 percent at 0.21 V/nm | 11.3, 5.2 | 1-S from Fig. S7 (0.887, 0.948) | yes |
| E-06, I-2 | Rxx 12.9, 5.7 kΩ; 0.25 h/e² for (2,2) | 12.91, 5.74 kΩ; 0.25 | six-terminal Landauer-Büttiker matrix solved numerically | yes |
| B-05 | 6L/5L about 7, 5L/4L about 11 | 7.1, 11 | 1.70e12/2.4e11; 2.4e11/2.15e10 | yes |
| B-04 | 4.1 kΩ, about 160 Ω | 4.13 kΩ, 159 Ω | 1/(e(nμn+pμp)) | yes |
| C-07 | calculated 25-30 percent below measured | 26-27 percent | 0.085/0.116, 0.16/0.217, 0.23/0.312, 0.29/0.39 | yes |
| B-08 | factor 2.7 | 2.69 | 0.312/0.116 | yes |
| F-02 | about tenfold | about ninefold (8.9) | (0.312-0.099)/(0.116-0.092) | no, corrected |

## 3. Quotations

All 45 claim texts were matched against the paper's text: 43 exactly, D-05 when numbers and symbols are ignored, and D-01 not at all; both of the latter were read by hand and are verbatim across line breaks. Quoted phrases in the Major blocks were checked. One quotation in B-07 read "nearly constant" where the paper has "almost constant" (corrected). D-08 (Contradicted) was checked against the definition of D on p. 3 and the positions in Fig. 3; E-07 (Contradicted) against Fig. 4a.

## 4. Consistency

Verdict, severity and confidence agreed between blocks and synthesis table before the changes below. The synthesis said "Six are Major, in five issues" while listing four issues (corrected). `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | 5L at 1 and 3 T (Fig. S10) is close in field to 6L at 4 T; D-01 also separates 6L at zero field | yes, in I-1 | kept; added that the 5L 8 T map is uninformative | — |
| D-06 | surface density of states rises nearly threefold from 5L to 6L (Fig. S8); S differs near 0.2 V/nm | partly | kept; answered with evidence in D-06 and I-1 | — |
| E-06 | the abstract says "possibly" | yes, in I-2 | kept: p. 10 and the Discussion drop the hedge; the model was re-solved | — |
| C-01 | screening is weaker inside the gapped state; the usage parallels bias and tunnelling spectroscopy | yes, in C-01 and I-3 | none | — |
| C-02 | the maximum near six layers agrees with STM and DFT | yes, in C-02 and I-3 | none: the conclusion survives only in narrowed form, so Major | — |
| F-01 | the abstract specifies 4L-6L and both boundaries; ref. 25 covers 9 layers and up and is used for the thick limit | no | verdict raised to Supported, severity Major removed; comparison with ref. 25 kept as a minor note | Abstract, sentence 3; p. 5 and Fig. 2c (ref. 25). The 4L-6L pattern is not in ref. 25, so the claim stands as written. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 narrowed on earlier data that do not cover 4L-6L | Supported, no severity, Medium confidence; issue I-4 removed, minor note added | group_F, ref_25, synthesis, claims.json | F-01 | yes: Partially Supported / Major to Supported |
| 2 | Issue count wrong | five Major findings in three issues | synthesis | — | no |
| 3 | 5L 8 T map treated as a usable control | colour floor and absence of fringes stated | group_D, synthesis | D-05 | no |
| 4 | Authors' Fig. S8 argument not answered | added and answered | group_D, synthesis | D-06 | no |
| 5 | Hedge on backscattering not followed through | stated that p. 10 and Discussion drop it | synthesis | E-06 | no |
| 6 | "nearly constant" misquoted | "almost constant" | group_B | B-07 | no |
| 7 | "about tenfold" | about ninefold | group_F | F-02 | no |
| 8 | Truncated quotations; pending record notes; one page number | completed | citations.json, ref_4, ref_14, ref_new files, extraction | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as preprints, not in their published versions.
