# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-010 (10 sources).

Records: all ten DOI or arXiv records matched by script. C-008 to C-010 were flagged only because their reference strings' titles differ from the registry's marked-up titles; authors and year agree.

Content: the C-001 statements behind D-07, E-04, E-03, E-02 and E-05 were re-read in arXiv:2111.06228v2, including Fig. 4c,d as a page image. The published version was not opened; the Phase 4 record shows it was tried. The quotations of C-001, C-002, C-003 and C-005 were found in the saved source texts. The C-004 and C-006 abstracts were read again through OpenAlex.

Not in the citations table: references of the paper that the triage lists only as records checked or not read (for example Ref. [17]). No statement of the review rests on them.

## 2. Numbers

Fig. 3 and Fig. 9b points were refitted from coordinates extracted from the PDF's vector figures.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | masses 3.0/3.2, 6.0/6.2, 13.0/15.0 | 2.95/3.18, 6.04/6.18, 13.02/15.03 | LK fit, free amplitude, B = 2/(1/13+1/15) = 13.93 T | yes |
| D-01, I-2 | T < 0.24 K: 2.85 to 3.02, 5.84 to 6.24, 12.6 to 15.0; T > 0.2 K beta 6.39 to 6.16 | 2.85/3.02, 5.84/6.24, 12.60/15.03; 6.40/6.17 | same fit, restricted | yes |
| D-01 gamma rise | 10-20% | 15% all points; 17-27% matched windows | matched upper limits 0.24 to 0.175 K, lower limits 0.12 to 0.16 K | no: now "15-25%" |
| D-02 | 3.07, 6.40, 15.3 above 0.22 K | 3.07, 6.41, 15.4 | same fit, four points | yes |
| D-04, D-05 | band rises 2.2, 1.7, 4.8%; ratios 3.95 to 4.35; 10±8% | same | Table III interpolated to 0.46%; (15/13)/1.048 = 1.101; sqrt(5² + 5²)% × 1.10 = 7.8% | yes |
| D-04, I-1 matched windows | about 12% | 13.7% (cut at 0.24 K); 12-21% over cuts | (15.03/12.60)/1.048 | no: corrected |
| C-02 | 128 against 84 T/GPa, 1.3 sigma | same | 3.2×40, 2.1×40; 1.1/sqrt(0.5² + 0.7²) = 1.28 | yes |
| E-04 | quadratic -3.6 (-3.4 to -3.9); linear -4.65; offset -4.4 | -3.57 (-3.41 to -3.77); -4.65; -4.46 | least squares on the 18 plotted gamma points, solved for 2.7% | yes |
| E-04 DFT low-stress slope | about 0.43%/GPa | about 0.4%/GPa | DFT gamma slopes and Fig. 9a | wording now "about 0.4" |
| E-01 | ratios 1.6-1.8 and about 4 | 1.55-1.75; 3.9 | 62/40, 70/40, 86/22 | yes |
| D-07 | Hc2 flat to +3%; Hc2/Tc² +10% against 23% | same | Ref. [16] Fig. 4c,d at -1 GPa; 1.11² = 1.23 | yes |
| C-01 | missing factor about 37 | 37.4 | (18.35/3.00)² | yes |
| D-06 (sample) | 32.5 and 36.0 | 32.4 and 36.0 | 1.475 × 22.0 and 24.4 | yes |
| E-03 (sample) | 314 and 414 T | same | Fig. 2 coordinates | yes |
| B-04 (sample) | 18.676 and 18.648 kT; width 17 T | same | 2a1 + b2; 1/(1/8 - 1/15) | yes |
| B-06 (sample) | pair means give the quoted counts | true for beta; no single zone gives both alpha1 1.783 and beta2 0.909 | 2×2.992/0.217 = 27.58 kT; 2×12.692/0.909 = 27.93 kT | narrowed to the beta value |
| C-03 (sample) | ratio 2.2 | 2.2 | 0.35/0.158 | yes |

## 3. Quotations

All 29 claim texts were matched by script against the plain-text extraction: 22 exact, 3 as words only (B-06, C-01, E-07), 4 not found (A-02, D-05, E-02, E-03). The four were checked by hand and are verbatim; line-break hyphens or a page break defeated the match. B-06 and E-07 were checked by hand; C-01 is an equation and agrees with Eq. 5. Eleven shorter quoted phrases from the paper used in the blocks and synthesis were matched.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (I-3) | "All Fermi surfaces" means three sheets; alpha, beta2 and gamma1 are the leading peaks | no | answered with evidence; Major kept: gamma above -1.3 GPa still has rivals and no stated selection rule | — |
| C-02 (I-4) | The normalization is disclosed, and all five independent ratios agree within errors | partly | answered; wording on gamma softened; confidence High to Medium; Major kept: abstract and Sec. IV state agreement of stress dependences without "relative" | — |
| D-01 (I-2) | Enhancement is called slight, "within the error bars"; Sec. IV names only gamma | no | answered with evidence; Major kept: abstract and Sec. II A assert all three sheets | — |
| D-04 (I-1) | The ratio is stated only as constant "within experimental uncertainty" | yes | answered; Major kept: "does not increase" goes further than a bound | — |
| D-05 (I-1) | Band masses rise too; at the -1% column they would cover most of the gamma change | yes (different strain) | none | — |
| E-01 (old I-5) | The paper says the DFT agreement is qualitative | partly | severity lowered Major to Minor; headline yes to no | Introduction p. 2; p. 5 "While the absolute slopes differ"; Sec. IV p. 7 "good qualitative agreement". The paper's conclusion is the qualitative one and survives; only the abstract's wording needs the word |
| E-04 (I-5, was I-6) | Marked approximate; 40% DFT overestimate in-plane would give about -3.9 GPa | no | answered with evidence; Major kept | — |

On E-01, the headline flag changed with the severity because the rubric gives a headline claim judged Partially Supported the severity Major. The claim the paper concludes with is qualitative agreement, so the abstract's unqualified adjective is not counted as a headline claim.

Contradicted verdicts were also re-read. F-01: the same sentence's first half says "piezoelectrically applied stress", which scopes the statement for a generous reader; verdict kept on the words judged, confidence High to Medium. C-01, D-02, D-07 and E-06 stand.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 rated Major although the body states the limitation | Minor, not headline; moved from main problems to minor points; I-6 renumbered I-5 | 02, 00, group_E, 06, claims.json | E-01 | no |
| 2 | Matched-window ratio rise given as 12% | 14%, range 12-21% | group_D, 06 | D-04 | no |
| 3 | Gamma mass rise 10-20% understated the matched windows | 15-25%; note that no window above 0.2 K can be matched | group_D, 06 | D-01 | no |
| 4 | C-02 wording suggested gamma disagrees | Agreement within errors stated; confidence Medium | group_C, 06, claims.json | C-02 | no |
| 5 | B-01 did not credit gamma1 as the leading gamma peak | Reply added; beta1 weakness at -0.76 GPa noted | group_B, 06 | B-01 | no |
| 6 | B-06 said all three counts follow from pair means | Limited to the beta value | group_B, 06, claims.json | B-06 | no |
| 7 | F-01 and E-04 blocks did not give the authors' reply | Added; F-01 confidence Medium | group_E, group_F, 06, claims.json | E-04, F-01 | no |
| 8 | DFT low-stress slope 0.43%/GPa | about 0.4%/GPa | group_E | E-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 and C-006 to C-010 were read as abstracts only; C-001, C-002, C-003 and C-005 as arXiv versions.
