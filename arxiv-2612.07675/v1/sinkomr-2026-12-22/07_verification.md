# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; source texts fetched earlier in the run were read from the scratch copies)

## 1. Sources

No source ended as error or could not open.

Valid: C-001, C-002, C-003, C-004 (4 sources). `verify_citations.py`: 4 matches. C-001 (GdPtBi values, p. 2) and C-002 (HLN prefactor) were re-read at the passages used. C-003 supports part of the G-01 basis, so its text was opened in this phase (access raised from abstract to full text). C-004 rests on the recorded quotation and record.

## 2. Numbers

Figure values were re-read from crops rendered at 300 or 700 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Fig. S4(c) | C2 -0.085 to -0.144 mOhm cm, never zero; C4 zero at 4 T | same | right-hand axis read; rho(90) > rho(0) at all six fields in Fig. S4(a) | yes |
| D-04, Fig. S4(d) | C4 0.06 to 0.31 | same | axis read | yes |
| D-04, D-05, Fig. S5 | four-fold reverses between 1 and 3 T at 2 and 4 K | 2-3 T at 2 K, 1-3 T at 4 K | sign of the 0/90 against 45 degree difference | sharpened |
| B-02, Fig. 2a | 100 K +13 %, 50 K -3 %, 300 K +9 % | +13 %, -3 %, +8 %; 150 K +20 % | (7.43-6.6)/6.6; (7.90-8.15)/8.15; (4.93-4.55)/4.55; (6.55-5.48)/5.48 | 300 K corrected |
| B-02, Fig. 2b at 8 T | 100 K +1 %, 50 K -12 % | same | curve read; a ninth curve absent from the legend was found | yes |
| B-05, D-05, minima | TMR 4.3 T (2 K), about 7 T (8 K); LMR 2.8 (2 K), 3.4 (2.5 K), about 4 T (3 K) | same | Fig. 2(b,c) | yes |
| C-02 rho(0), 2 K | 0.65 mOhm cm | 0.651 | 1/(e sum n mu), sum n mu = 9.59e23 per (m V s) | yes |
| C-02 at 9 T | rho_xx 4.0, sigma_xy 1.0e4 S/m | 4.03, 1.01e4; rho_xy 2.08 | Drude tensor with the three quoted pockets | yes; rho_xy caveat added |
| C-02 MR | about +500 % | +519 % | 4.03/0.651 - 1 | yes |
| C-02, sigma_xy from Fig. 2, 30 K at 9 T | 7 kS/m against 2 | 7.1 | 3.75e-5/((6.2e-5)^2+(3.75e-5)^2) | yes |
| Same, 50 K at 8 T | about 5 kS/m against 450 S/m | 4.7 | 3.1e-5/((7.2e-5)^2+(3.1e-5)^2) | yes |
| C-02, two-band rho(0) (added) | 1.7-2.5 times below Fig. 2a | 3.5/2.7/4.8/3.4 against about 6.5/6.9/8.3/8.2 at 4/8/30/50 K | parameters read from Fig. S3(f), so approximate | new |
| C-03 | n_h - n_e 1.4e18 cm^-3 | 1.3e18 | n = B/(e rho_xy) = 9/(1.6e-19 x 4.25e-5) | corrected |
| B-07 | mu B = 4.1 and 0.9 | 4.11, 0.90 | 0.457 x 9; 0.1 x 9 | yes |
| A-03 | 9.7 muB; free ion 10.65 | 9.7; 10.65 | sqrt(8 x 300/(26.6-1.15)); 4/3 sqrt(7.5 x 8.5) | yes |
| E-01, E-02 | 232, 277 cm^-1; 133 S/cm | same | meV x 8.066; 1452^2/(60 x 265) | yes |
| B-08 | alpha about 3.5e7 per metre | 3.4e7 | 600/(1.42 x 1.23e-5) | yes |

## 3. Quotations

All 41 claim texts were matched against the non-layout paper text: 37 exactly. A-03, B-03, B-06 and E-06 were not matched by the script. B-03 and E-06 match once hyphenation is removed; A-03 and B-06 are split by a page break (with the Fig. 1 caption, or a page number) and read verbatim in the text. Other quotations inside the blocks were not all checked one by one.

## 4. Consistency

Before this phase the blocks, synthesis table and `claims.json` agreed on the claims examined. After the changes `claims.json` was rebuilt from the blocks; `build_claims.py` reports no problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (was Critical) | Only the four-fold reversal is used in the argument | partly | severity lowered to Major; verdict Contradicted to Partially Supported | Sec. IV, "the sign reversal of the four-fold contribution around 4 T", with Fig. S4(c): the field-scale argument survives on C4; only the two-fold half must be withdrawn |
| B-02 (was Major) | Fig. 2(a) shows the shift of the maximum, and the conclusions use 2 K and 300 K, where the panels agree | no | severity lowered to Minor | Fig. 2(a) and Sec. III B: every stated conclusion stands after one panel is corrected |
| B-07 | "Suggests" is hedged | yes: orbital MR is not considered at low temperature | none | — |
| C-02 | Only sigma_xy was fitted, and it is fitted well | partly | answered with evidence: further carriers only lower rho(0) | — |
| C-04 | "Possible" reconstruction | yes: rests on C-02 | two-band misfit of rho(0) added | — |
| D-05 | "Near 4 T" allows 3-4.5 T | yes: features range from below 3 to about 7 T | none | — |
| F-01 | The body states the functional dependence and calls the system close to inversion (Secs. IV, V); MBJ is the better gap functional | partly | none: the abstract, a headline, states the gap without it, so it must be narrowed | — |
| F-05 | "Can account" is hedged and a full treatment is declared out of scope | yes: Sec. IV still calls the framework consistent | none | — |
| G-01 | "Suggesting" is hedged; Sec. V admits no field-dependent calculation | yes: Sec. V goes on to call reconstruction likely | none | — |
| G-02 | The first half is established | yes | none | — |

Judgement call recorded: D-02 could instead be split into a two-fold claim and a four-fold claim. The two-fold claim alone would not stand in any form and, if flagged as a headline claim, would be rated Critical. It is kept as one claim because the paper states it as one sentence and its conclusions use only the half that stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 rated Critical although a narrower form stands | Partially Supported, Major; no Critical findings remain | group_D, synthesis | D-02 | yes |
| 2 | B-02 rated Major with no conclusion affected | Minor; moved to minor points | group_B, synthesis | B-02 | no (severity) |
| 3 | E-05 Contradicted, but the sentence holds for screened values near 300 K (C-001, Fig. 2b) | Partially Supported | group_E, ref_46, synthesis | E-05 | yes |
| 4 | HLN prefactors compared across different dimensions (sheet against volume) | comparison removed | group_B, ref_6, synthesis | B-08 | no |
| 5 | Net density 1.4e18 | 1.3e18 | group_C | C-03 | no |
| 6 | 300 K MR +9 % | +8 %; 150 K value and unlisted curve added | group_B, synthesis | B-02 | no |
| 7 | Garbled sentence in B-08 | rewritten | group_B | B-08 | no |
| 8 | Fig. S5 reversal range | 2-3 T at 2 K, 1-3 T at 4 K | group_D, synthesis | D-05 | no |
| 9 | C-02 omitted the fit's rho_xy mismatch and the two-band misfit | added | group_C, synthesis | C-02, C-04 | no |
| 10 | C-003 recorded at abstract level | full text | citations, synthesis, group_G | G-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among C-001 to C-004. The bibliographic notes on refs. [51]-[64] in the triage file are record checks only, and some records were not looked up, as that file states.
