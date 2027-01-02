# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open among those opened. C-012 and C-013 were confirmed as records only and stay unverified (not opened in Phase 4; no finding of Critical or Major severity and no Contradicted verdict rests on them).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-011 (11 sources). All 13 records matched in `verify_citations.py`. The quotations of C-001 to C-008 and C-011 were matched verbatim against the local copies; those of C-009 and C-010 against the abstracts returned by OpenAlex. The specific statements attached to C-001 (gamma about 2 to 5, no mobility value, graphite 12.1, YBCO about 8), C-002 (x up to 0.03; RRR 19.5 against 6), C-004 (n, p, k_c/k_a), C-006 (167,000 cm2/Vs; 1.75 million %) and C-008 (no scaling relation) were searched for in the text.

## 2. Numbers

Curve values were traced again from the embedded images with an independent script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-05 inequality | eps >= cos(theta) | same | eps^2 = cos^2 + sin^2/gamma^2 >= cos^2; MR rises with field | yes |
| I-1: 30 deg / 0 deg at 5 K, 5 T | 0.46, 0.58, 0.33; bound 0.76 to 0.77 | 0.465, 0.583, 0.332; bound 0.758, 0.755, 0.754 | traced Figs. 5a, 7a, 9a | yes |
| Fig. 6a, 8a 5 K insets | 0.82, 0.74 | 16/19.4 = 0.82; 48.5/66 = 0.74 | read from the images | yes |
| D-05 separation at printed gamma | about 2 | 0.61, 0.56, 0.64 of the 0 deg curve, i.e. 1.6 to 1.8 | measured / predicted at 5 T | corrected |
| D-11, I-6: contrast not in raw data | absent | 30 K: 30 deg / 0 deg = 0.81, 0.84, 0.68; 50 K: 0.84, 0.71, 0.65; bound 0.77 | traced Figs. 5b,c, 7b,c, 9b,c | no: corrected |
| New in Phase 7: gamma fitted to 30 and 60 deg | - | 30 K: 2.50 (x = 0), 2.70 (x = 0.05), rms 2 to 4 %; 50 K: 2.75, 3.65, rms 5 to 7 %; no gamma at 5 K or for x = 0.1 | least rms of MR(theta,B)/MR(0,eps B) - 1 at B = 2, 3, 4, 5 T | - |
| B-02 residual resistivities | 3.6, 12.7, 11.8 uOhm cm | same | 520/145, 2240/176, 4270/362 | yes |
| D-02 Table II against figures | 4 % for 34 %; 3.8 % for 1.6 % | 3.6 %; 3.7 % | traced Figs. 7b, 9c | yes |
| D-02 order at 50 K | not monotonic | 19.7, 3.5, 3.7 %: doped values indistinguishable | traced | corrected |
| C-04 imbalance | 0.007, 0.013, 0.009 | 0.0067, 0.013, 0.0093 | d x = (2/n - 1)^0.5; x = (MR(1 + d^2 x^2))^0.5 | yes |
| C-05 mobilities | 3.0, 2.5, 4.8 x 10^4 | same | MR^0.5 / 5 T with MR as a ratio | yes |
| C-08 | 2.6; (65/31)^2 = 4.4 | same | 58211/22379 | yes |
| D-09 | 69 %, 49 %, about 72 % | same | 1 - 2.056/6.687; 1 - 4.081/7.982; 1 - 2.25/7.982 | yes |
| A-03/A-04 peak position | 38.40 deg | 38.398 | Bragg, c/6 = 2.342 A, Cu K-alpha | yes |
| D-04 | 22, 71, 119 | same | Table II ratios | yes |
| D-12 | 306; gamma 9.9 | same | 58211/190; (306/3.15)^0.5 | yes |

## 3. Quotations

All 46 claim texts were compared with `raw.txt` by `build_claims.py`: 38 exact. Not matched: A-02, B-05, C-01, D-07, D-09, E-03, E-05, F-02. Each was found by hand in the layout text (symbols, superscripts, column and page breaks).

## 4. Consistency

After the changes below, `claims.json` was rebuilt from the registry and blocks and the synthesis table was updated to match. No difference remains. Every Critical or Major claim appears in one issue heading.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | The claim covers 30 and 50 K, where the raw curves can collapse | no | verdict and severity lowered (Partially Supported, Major) | Figs. 5b, 5c: 30 and 60 deg collapse for gamma 2.5 to 2.8; 90 deg is poorer; 5 K still fails |
| D-08 | At 30 K both compositions collapse up to 60 deg | no | verdict and severity lowered (Partially Supported, Major) | Figs. 5b, 7b; 90 deg and 5 K still fail |
| D-06 | The fall of anisotropy from 5 K is visible in the raw data | in part | severity lowered (Major); not a headline claim | Figs. 5a to 5c: the angular ratios are much larger at 5 K, so the conclusion survives as a statement about MR anisotropy |
| D-07 | x = 0.1 is more anisotropic than pristine at every temperature | no | none (Critical): the ratio is not a mass anisotropy, x = 0.1 has no gamma, and x = 0.05 is not resolvably different | - |
| D-09 | The x = 0.05 MR ratios vary less with temperature | no | none (Critical): no gamma can be fitted at 5 K, so no thermal drop of gamma is shown | - |
| D-11, D-12 | The x = 0.1 breakdown is real at 30 and 50 K | no | text corrected; verdicts kept | Figs. 9b, 9c |
| D-13 | "pointing to" is hedged; pockets are known | no | verdict and severity lowered (Partially Supported, Major), Medium | Figs. 9b, 9c against 5b, 5c; Sec. III.D; known pockets [C-004] |
| C-04 | The fall of n is a growing departure from the compensated form | in part | verdict and severity lowered (Partially Supported, Major), Medium | Sec. III.C, Eq. (3): the review's own estimate puts both doped crystals further from compensation than pristine; only "progressive" fails |
| C-07 | With n near 2, a larger MR needs a larger mobility | no | verdict and severity lowered (Partially Supported, Major) | Sec. III.C, Eq. (3), Table I: mobility product up by about 1.6; not measured |
| B-03 | RRR is independent of contact geometry | no | none (Critical): reply added; carrier density unmeasured and Table I conflicts with Fig. 2 | - |
| A-05 | c contraction and larger x = 0.1 anisotropy coincide | yes | none (Critical) | - |
| F-03 | Three quantities respond differently to Ta | yes | none (Critical): one knob, three crystals, none independently measured | - |
| B-02, B-04 | A plotting or unit error in Fig. 2 or Table I | yes | none | - |
| C-05, C-08, C-09 | mu_eff has another definition | yes | none | - |
| D-02, D-03, D-10 | Typing errors in Table II | yes | wording at 50 K corrected | - |
| A-01, A-04, E-04, F-04 | Nominal values are customary; pristine Hall data suffice | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The x = 0.1 contrast was said to be absent from the raw data; it is present at 30 K | Restated per temperature; heading of I-6 changed | group_D, 06 | D-11, D-13 | no (see 3) |
| 2 | Headline scaling claims rated Critical although narrower forms stand at 30 K | D-05, D-08 to Partially Supported, Major | group_D, 06 | D-05, D-08 | yes |
| 3 | Multi-pocket reading rated Critical | Partially Supported, Major | group_D, 06 | D-13 | yes |
| 4 | Non-headline D-06 rated Critical | Major | group_D, 06 | D-06 | severity only |
| 5 | C-04, C-07 rated Critical although the review's own estimate supports narrower forms | Partially Supported, Major; I-3 moved to 3.2 | group_C, 06 | C-04, C-07 | yes |
| 6 | D-05 separation "factor of about 2" | 1.6 to 1.8 | group_D | D-05 | no |
| 7 | 50 K in-plane order called not monotonic | Unresolved between doped crystals | group_D, 06 | D-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Rietveld reporting practice, A-04 and Methods topic 2; checklist item P-10) and C-013 (scaling benchmark, checklist item P-14). A-04 rests on the paper's own text and Fig. 1b, not on C-012.
