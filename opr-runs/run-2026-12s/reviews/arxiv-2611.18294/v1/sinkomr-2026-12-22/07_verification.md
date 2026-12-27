# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Wu et al., Matter 8, 102153 (2025), reference [26] | metadata (record and title) | could not open | none | kept as unverified. Crossref, OpenAlex, Semantic Scholar and Europe PMC gave no abstract; publisher and repository pages were refused by the network. A web-search summary of an institutional page was seen but the page was not opened, so it is not counted. Only E-07 (Cosmetic) rests on it |

Valid: C-001 to C-007 and C-009 to C-012 (11 sources). Each recorded quotation was found in the saved source text, and the texts behind Major findings were searched again for the statement attached to them. Records: all 12 matched on lookup (two only on a later try, after a rate limit).

## 2. Numbers

Values read from figures were checked on page renders or vector paths.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1 thermal estimate | 7-9 mK | 6.5-9 mK | 3.6 uV / 550 uV/K; 3.6 / 400 | no, corrected |
| B-05, I-2 at 200 K and 100 K (V_bbb) | -2.35 vs +0.92; -15 vs +28 uV | same | Figs. 3(c), 2(a) | yes |
| B-05 at 100 K (a-axis) | V_baa -5 vs V_aaa about -8 | -5.0 vs -1.7 uV | Fig. S1(c,d), 13.7 Hz warming; Fig. 2(d) gives -1.6 | no, corrected (caption factor 0.2 had been applied) |
| B-07 | V_baa at 300 K -3.3, -0.9, -0.2 uV, 15-fold | -3.4, -0.9, -0.4 uV, 8-fold | Fig. S1(d) markers; 3.41/0.41 | no, corrected |
| C-03 | 4.7 | 4.7 | 3.24/0.69, Fig. 3(c) | yes |
| C-03 rho ratio at 340 K | 3.4-fold | 3.7-fold | sqrt(12.27/0.91), Fig. S6 | no, corrected |
| C-05 | 5.1 (100 K), 6.9 (180 K) | same | 27/5.25; 4.7/0.68 | yes |
| C-07 | chi_abb 4.8-fold at 100 K, about 10-fold at 340 K | same | 0.163/0.034; (33/9.0)^3/4.7 = 10 | yes |
| D-02 | ratios 1.41-1.46 | same | 3.581e-4 x 30.3 = 0.0109 vs 0.0075; 6.108e-4 x 64.5 = 0.0394 vs 0.028 | yes |
| D-03, D-04, D-05 | xi, eta; eta 78% (warming), 60% (cooling) at 300 K; -0.82 to -1.01 without 400 K | same | least squares on the Fig. S6 vector markers | yes |
| B-14 | cooling and warming curves coincide | yes | one linear map, five curves, rms 0.04-0.16 pt | yes (residual wording updated) |
| E-04, I-5 | BaMnSb2, CdGeAs2 14-50 times EuTe4 | 14-47 | 85/6.1; 170/3.58 | yes |

## 3. Quotations

All 45 claim texts were matched against `paper_raw.txt`: 33 exact, 5 as words only, 7 not found. The 7 (B-05, B-06, B-09, C-04, D-03, D-09, E-03) and B-11, C-06, D-04, E-08 were compared by hand. They are verbatim apart from extraction of symbols and line breaks, except that C-04 began inside the paper's sentence and dropped the V_abb ratio that "4.7 and 4.9, respectively" refers to; the quote now gives the full subject.

## 4. Consistency

No differences were found before the changes below between blocks, synthesis table and `claims.json`. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | V_abb is nearly frequency independent and symmetry allows it | yes (B-02, B-08) | none | — |
| B-05 | The text says "in principle" | yes: the stated inequality fails | evidence corrected and strengthened | — |
| B-06 | The wording is hedged and SI Eqs. S8-S9 give a leakage mechanism | yes: no angle is estimated | none | — |
| B-08 | SI Note 4: longitudinal gradients do not reach V_abb | yes: not measured | none | — |
| B-14 | Fig. S4(d) shows the cooling V_aaa deviating, and no conclusion uses data below 100 K | no | verdict Unsupported to Partially Supported; severity Major to Minor | Fig. S4(d) and SI Note 6 (analysis confined to 100 K and above). The duplicated panel still needs correcting |
| C-01 | The loops in Fig. 3 show coupling to thermal history | yes: the history dependence is granted, the link to the CDW is narrowed | none | — |
| C-05 | "Convergence" means the 400 K end | yes (the low end differs five-fold; 400 K is where the sweep turns) | none | — |
| C-06 | Shared hysteresis points to a sample property | yes: thermal and contact voltages share it too | none | — |
| C-07 | The sentence asserts hysteresis above about 250 K, which the figures show | partly | verdict Contradicted to Partially Supported; severity stays Major | p. 3 and Figs. 4(a), S5: the hysteresis above 250 K holds; "similar to" rho does not |
| D-03 | The plotted points are roughly linear and the fit reproduces | yes (narrower statement given) | none | — |
| D-05 | Skew scattering dominates at the top of the range | yes: the claim covers the whole high-temperature region | none | — |
| E-02 | The claim is "giant and tunable"; p. 4-5 grants other room-temperature materials but not their tunability | no: the sources cited against it show size only | verdict Partially Supported to Supported; severity Major to none | Abstract sentence and p. 4-5 ("unlike other materials with obvious room-temperature NLHE"). Neither C-005 nor C-006 was found to report such tuning; no exhaustive search was made |
| E-04 | "Most materials" in Table S1 are far lower | yes: granted in the narrower form | none | — |
| E-05 | "Promising platform" is modest | yes: a headline claim standing only in narrower form is Major | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Temperature difference 7-9 mK | 6.5-9 mK | group_B, 05_methods, 06_synthesis | B-02 | no |
| 2 | a-axis comparison at 100 K used the caption factor that Figs. 2(d) and S1(c) do not support | V_baa exceeds V_aaa at 100 and 140 K (Fig. S1) | group_B, 06_synthesis | B-05 | no |
| 3 | V_baa frequency values and "15-fold" | -3.4, -0.9, -0.4 uV; 8-fold | group_B, 00_extraction, 06_synthesis | B-07 | no |
| 4 | rho ratio 3.4 | 3.7 | group_C | C-03 | no |
| 5 | Truncated quotation | full subject quoted | group_C, 02_claims_registry | C-04 | no |
| 6 | Duplicate-panel residuals | restated from the re-fit | group_B | B-14 | no |
| 7 | Defence pass | B-14 Partially Supported, Minor | group_B, 06_synthesis | B-14 | yes |
| 8 | Defence pass | C-07 Partially Supported | group_C, 06_synthesis | C-07 | yes |
| 9 | Defence pass | E-02 Supported, Medium confidence | group_E, ref_30, ref_23, 05_methods, 06_synthesis | E-02 | yes |

In the synthesis the former I-5 moved to the minor points, and I-6 and I-7 became I-5 and I-6.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (title only): E-07, that reference [26] concerns 6R-TaS2 and not 1T-TaS2.
