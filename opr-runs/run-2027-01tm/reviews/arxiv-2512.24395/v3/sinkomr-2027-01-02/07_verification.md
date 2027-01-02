# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; sources read from the copies downloaded in this run)

## 1. Sources

No source has the result error or could not open. Records of all ten were looked up with `verify_citations.py` (10 match). Each supporting quotation was matched against the downloaded text. Statements behind Critical, Major and Contradicted findings were read in C-001, C-002, C-003, C-006, C-007 and C-008.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). All were read as arXiv versions.

Paper references that the review names but did not open ([32]-[35], [45], [50]) carry no finding and have no table entry; [51] is cited by the paper but absent from its list.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, rho_xx, rho_xy of A (Fig. 1d,e) | 0.44, 0.57; 0.555, 1.68 mOhm cm | same | image reread | yes |
| C-04, Z* e^2/h | 320 (Ohm cm)^-1 | 320.2 | 2/24.2e-8 cm x 3.874e-5 S | yes |
| C-04, 1/rho_xy step | 1150; s = 3.6 | 1159; 3.62 | 1754 - 595; /320 | yes |
| C-04, inverted tensor | 1099, 537; s = 1.8 | 1099, 537; 1.76 | rho_xy/(rho_xx^2+rho_xy^2) | yes |
| C-04, single plateaus (added) | 3.4, 2.3 (A); 2.2, 1.4 (C) | 3.35, 2.29; 2.18, 1.39 | sigma_xy/(nu x 320), nu = 1/2, 3/2 | new |
| B-12, sample C (S. Fig. 1) | 2.8; 1.0 | 2.78; 0.99 | same two routes, 0.72, 0.75; 2.01, 1.31 | yes |
| C-01 | rho_xy/rho_xx 1.3, 3.0 | 1.30, 3.03 | ratios | yes |
| C-02 | ratios 2.95, 2.05 | 2.95, 2.05 | 1.68/0.57; 1099/537 | yes |
| C-05 | 0.92, 1.04e19; 33-50 percent | same | 4 e B_F/h / (c/2); against 0.69 | yes |
| C-05 | 2.4e19 | 2.44e19 | 2 x 61 T | yes |
| D-09, S. Fig. 9b,c | intercepts 0.27, -9.6; sigma2 ratio about 7 | 3.0 to 23.8 S/V, ratio 7.8 from the fit; 7.0 for sigma^2 | image reread | yes |
| D-03 | 74 degrees | 73.9 | arctan(0.66/0.19) | yes |
| D-10 | l^2/w near 1 nm | 0.9 nm | 3e-10 x (0.73e-3)^2 / 0.18e-6 | yes |
| C-11 | effective B about 5 T; m* 0.047 | 4.9 T; 0.047 | X/sinh X = 0.43 at 30 K; 0.027 x 8.75/5 | yes |
| B-05 | 113, 141 | same | S. Fig. 2b | yes |

## 3. Quotations

All 53 claim texts were matched mechanically: 50 exact, 1 as words only (C-02), 2 not found (D-04, D-10). The three were checked by hand: C-02 and D-04 are verbatim in the paper across line breaks, D-10 is verbatim in the supplement. Quotations in the source deep-dives that back citations were matched against the source texts (the C-004 quotation against a plain-layout extraction).

## 4. Consistency

No verdict, severity or confidence differed between blocks and synthesis table before this phase's changes. `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The 23 T plateau, with rho_xx/rho_xy = 0.33, alone gives s = 3.4 after inversion, near 4 | no | answered with evidence: other plateau and sample C disagree | — |
| E-03 | Ref. [21]'s calculation already predicts different states | partly | answered; confidence High to Medium | — |
| B-11 | Splitting is explained via the 33 T feature and the cited structure | yes | none | — |
| B-12 | The note claims plateaus and independence at 10 T, which C shows | yes | none | — |
| C-01 | Finite rho_xx minima are normal in real quantum Hall systems | partly | answered with evidence | — |
| C-02 | The rho_xx minima phase supports half-integers | yes | none | — |
| C-05 | Order-of-magnitude agreement is reasonable | yes | none | — |
| C-08 | Dead layers were already invoked only for rounding | yes | none | — |
| C-10 | The calculation predicts four alpha pockets | yes | none | — |
| C-13 | Only "could be related" is claimed | partly | severity lowered, Major to Minor | Sec. III A, p. 13, hedged wording; Sec. IV draws no conclusion from it, so a caveat leaves all conclusions standing |
| C-14 | The argument only supports a suggestion about a weak feature | no | severity lowered, Major to Minor; verdict kept | Sec. III A, p. 13 ("we suggest"); Abstract and Sec. IV do not rest on the Zeeman argument |
| D-07 | The nonzero intercept of S. Fig. 9b is the intrinsic term | no | answered with evidence [C-007] | — |
| D-09 | "Approximately" allows the deviation | yes | none | — |
| E-01 | Tilt independence is evidence of spin locking, as in Ref. [21] | no | answered with evidence (C-14) | — |
| E-02 | Only "supporting evidence for the anticipated" curvature is claimed | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Synthesis and C-04 said BaMnSb2 studies, Ref. [20] included, have rho_xx far below rho_xy; Ref. [20] did not measure rho_xx precisely | State what each source shows | 06, group_C | C-04, E-03 | no |
| 2 | Single-plateau estimates, the authors' best reply, were missing | Added; summary reworded | 06, group_C, group_E | C-04, E-03 | no (E-03 confidence) |
| 3 | C-13, C-14 rated Major | Minor; I-4 rebuilt around B-11 | group_C, 06 | C-13, C-14 | severity |
| 4 | Ref. [21]'s 61 T frequency stated without its caveat | "tentatively" | 06, group_C, ref_21 | C-05, C-10 | no |
| 5 | Section 6 said Ref. [20] is cited as "Kondo et al." for the q-quadratic term | Only for the double minimum | 06 | C-15 | no |
| 6 | Ref. [31]'s thickness error generalized to "such crystals" | Limited to its crystals | 05 | — | no |
| 7 | Ref. [31] deep-dive said excess values were ascribed to dead layers; they were values below 8 | Corrected | ref_31 | — | no |
| 8 | Ref. [20] deep-dive spoke of "splitting behaviour"; it saw none | Corrected | ref_20 | — | no |
| 9 | C-12 relied on unopened comparison values without saying so in the limits | Stated | group_C, 06 | C-12 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
