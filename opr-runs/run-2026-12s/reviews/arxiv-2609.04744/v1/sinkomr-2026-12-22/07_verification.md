# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (verify_citations.py): 8 of 8 entries match. C-001 and C-003 were re-read in the arXiv full text and C-002 and C-004 in the OpenAlex abstract; for C-005 to C-007 the recorded quotation was checked against the statement it supports, without reopening the source. C-008 was opened at record level only.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Vurgaftman et al. 2001 | none (record confirmed) | could not open | none | stays unverified; only the A-02 strain cross-check uses it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 | 0.53 T (1/d), 63 mT (1/d^2) | 0.528 T, 63.4 mT | 4.4 x 2.4/20; 4.4 x (2.4/20)^2 | yes |
| C-08 | Pauli limit about 2.6 T | 2.60 T | 1.764 kB (1.4 K)/(sqrt(2) muB) | yes |
| C-08 (as first written) | 0.05-0.1 T only, "about 1 % or less" | arithmetic right (0.6-1.2 %); input wrong | 0.05-0.1 T came from the 1/d^2 scaling rejected in C-07; 0.53 T gives 10 % | no, corrected |
| B-10 | ln Tc spread 0.184 observed, about 0.04 predicted | 0.184; about 0.04 | ln(1.43/1.19); curve 0.095, 0.065, 0.055 re-read at 600 dpi; a^-0.82 gives the same | yes |
| B-10 | spread with halved sizes 0.05-0.07 | about 0.07 | 0.04 x 2^0.82 | narrowed to "about 0.07" |
| B-06 | drops 4, 41, 2 mT and 0.3, 0.65, 0.5 mT | same | Fig. 2(b,c) re-viewed | yes |
| B-03 | 0.3 K residuals and perpendicular-fit Tc | same | fit script rerun | yes |
| C-05 | 0.13 uT | 0.134 uT | mu0 I sqrt(a^2+b^2)/(pi a b) | yes |
| A-05 | Al(111) 38.47, Al(220) 65.1 degrees | same | Bragg, 1.5406 A | yes |
| A-02 | a0 about 6.058 A | 6.058-6.059 A | (a_perp + 1.088 a_par)/2.088 | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 31 exactly, 1 as words only, 3 not found by the script. B-04, A-06, A-08 and B-03 were checked by hand against a second extraction: they differ only by hyphenation, a page break or the equation layout, and are verbatim.

## 4. Consistency

claims.json was built from the registry and the blocks after the corrections; the synthesis table was edited to match. 0 problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-09 (was Critical) | The reading is only "may"; we call it semi-quantitative and ask for more work; with 1/d the field can be larger, not smaller | no | verdict Unsupported to Partially Supported; severity Critical to Major; confidence High to Medium; blocked-by removed | p. 8, last paragraph before the Conclusion ("Although this interpretation remains semi-quantitative ... Further theoretical and experimental investigations are needed"); Conclusion ("may be related ... could induce"). It survives as an untested candidate, not as a link shown by the data |
| C-07 (was Major) | Correcting to 1/d leaves a field large enough; no conclusion uses the number | no | severity lowered to Minor | abstract and Conclusion carry no field estimate; p. 8 says "if the other parameters are comparable". Every conclusion stands after the formula is corrected |
| C-08 (was Major) | It is offered only as "could be consistent" in a semi-quantitative discussion | partly | severity lowered to Minor; magnitude reasoning corrected | p. 8 ("remains semi-quantitative"); no conclusion rests on the magnitude |
| C-05 | The calculation is three orders of magnitude below the drop | yes: the margin applies only to a uniform slab; the supplement states that assumption but the main text does not carry it | verdict Unsupported to Partially Supported (the uniform-slab statement holds); severity stays Major | — |
| A-03 | p. 4 says "single-crystalline domains" | yes: the abstract drops "domains" and no in-plane diffraction is shown | none | — |
| B-06 | All six series fall, and the paper says "slight" | yes, but the judgement could be weighed differently | confidence High to Medium | — |
| B-10 | #15 and #19 lie near the curve; only #10 is far | yes: #10 is at about twice the curve and the predicted spread is about a fifth of the observed | none | — |
| B-11 | p. 7 says the mechanism is unclear and "may account" | yes: the Conclusion says "can be explained" without that hedge | none | — |
| D-02 | Tables 1 and 2 are a usable recipe | yes, in the block | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The magnitude argument used the 0.05-0.1 T of the 1/d^2 scaling the review rejects | Recomputed including 0.53 T; size neither fits nor is excluded | group_C, synthesis | C-08, C-09 | no |
| 2 | Severity of the hedged proximity reading overstated | See defence pass | group_C, synthesis | C-09 | yes |
| 3 | Severity of C-07, C-08 overstated | Minor | group_C, synthesis | C-07, C-08 | no |
| 4 | C-05 had a narrower form that holds | Partially Supported; "average" stray field corrected to field at the slab centre | group_C, synthesis | C-05 | yes |
| 5 | "(In,Fe)As response saturates above the turn-down" overstated | Only the coercive field is unchanged 0.68-0.4 K; nothing measured at 0.3 K | group_C, synthesis | C-09 | no |
| 6 | B-10 halved-size range | "about 0.07" | group_B | B-10 | no |
| 7 | B-06 confidence | Medium | group_B, synthesis | B-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (recalled InAs elastic constants), used only for the strain cross-check in A-02.
