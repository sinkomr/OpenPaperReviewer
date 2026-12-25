# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Panda et al., FeRuMnSi (2026) | metadata | could not open | none | kept as unverified; no verdict rests on its content; the synthesis says the Si values are unverified |

Valid: C-001, C-002, C-003, C-004 (4 sources). C-001 and C-002 were checked against the downloaded arXiv versions (Table I values, occupancies, Mydosh values, T0/(Ea/kB) wording, Tholence 0.06 and 0.076). C-004 is valid only for what the review says about its abstract, re-read from OpenAlex. The record lookup matched all five (the first pass had HTTP 429 failures and was repeated); C-002's title differs only by math markup, checked by hand. C-003's year was changed from 2018 to the record's 2017.

Refs. [33], [55], [56] are mentioned as the paper's citations that were not opened; no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 linear fit on the plotted abscissa | slope -0.49, intercept 75.3 | -0.489, 75.29 | least squares of six T_f against 5.775...3.93 | yes |
| D-05 refit, τ0 = 1e-9 s | 31 K, 70.4 K | 30.8 K, 70.35 K | T_f against 1/ln(τ/τ0), τ = 1/(2πν) | yes |
| D-05 range, τ0 3e-9 to 1e-10 s | 25-44 K, 70.6-69.9 K | 25.3-44.0 K, 70.6-69.9 K | same | yes |
| D-05 with the plot's own τ0 (added) | 26 K, 70.6 K | 25.7 K, 70.58 K | τ0 = 2.5e-9 s from abscissa minus log τ | yes |
| D-06 ratios | 150; 1.6-2.8 | 153; 1.6-2.8 | 75/0.49; T0/(Ea/kB) from the refits | yes |
| D-07 | -0.033; 0.03 | -0.033; 0.031 | (72.5-75)/75; (72.55-70.35)/70.35 | yes |
| D-04 | T_g 72.40; zν 2.17, 5.7, 4.3, 3.3 | 2.17, 5.74, 4.30, 3.30; τ0 3e-9, 1e-14, 1e-12, 4e-11 s | fit of log τ against log((T_f-T_g)/T_g) | yes |
| D-02, D-03 | S 0.0065 | 0.0065 | 0.87/(72.55 x 1.844) | yes |
| C-14 | factor 3.5 | 3.52 | 5.77/1.64 | yes |
| C-11 | 0.031 muB/f.u.; 32 emu/g; 53; 1.79 | 0.0311; 32.2; 52.8; 1.79 | M = 284.48 g/mol, 5585 emu/mol per muB | yes |
| D-09 | 0.26 emu/g; 40 times | 0.258; 39 | rho = 9.25 g/cm3, 3H/(4πρ), H = 10 Oe | yes; the added "16 times M(5 T)" was removed (correction 9) |
| A-03 | 13 % | 11.5-13 % | 6.5²/(18²+6.5²); 49/373 | yes |
| C-06 | 57, 86, 93; 3nR 99.8 | 57.1, 85.7, 93.1; 99.77 | numerical Debye integral, θ = 355 K | yes |

Figure values re-read for Critical and Major findings: Fig. 5(c), 5(d), 3(a-f), 4(a-d), 7(b,c,e). All agree within reading error.

## 3. Quotations

All 43 claim texts were matched mechanically against the paper's text: 41 exact. C-14 (Critical) and E-03 (Minor) were not matched because of a page break and symbols; both were checked by hand in the layout text and are verbatim. E-06 is verbatim in the abstract only; section IV rephrases it, and its location now says so.

## 4. Consistency

Synthesis Appendix A was rewritten from the scrutiny blocks and `claims.json` was built from the registry and blocks; `build_claims.py` reports no problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | Another τ0 or a labelling slip | yes, D-05 | none; plot's own τ0 added | — |
| D-04 | 71.7 K is a starting value and T_g was optimised | no | verdict lowered (Contradicted to Unsupported); Critical kept | Fig. 5(c) is consistent with T_g = 72.4 K; III.D calls 71.7 K an extrapolation. The values remain unfixed |
| D-06 | T0 still exceeds Ea/kB after a refit, so entities interact | partly | verdict and severity lowered (Partially Supported, Major) | III.D criterion and Fig. 5(d) data: finite interaction survives, not the factor 150 |
| D-03 | 0.0065 is between the classes | no | verdict and severity lowered (Partially Supported, Minor) | III.D quotes S = 0.004-0.08 for spin glasses and calls the value a boundary case; the cluster assignment is judged in D-08 |
| D-07 | The refitted value still fits cluster glasses | yes | severity lowered (Minor) | III.D, Fig. 5(d) data: the comparison survives after the number is corrected |
| B-08 | The claim concerns the disordered state, where Fe-Fe is largest | no | verdict and severity lowered (Unsupported, Minor) | III.B.2, Fig. 3(d,e); abstract and IV do not rest on Fe-Fe control |
| B-06 | Some couplings are enhanced | yes | severity lowered (Minor) | abstract and IV claim only that disorder "modifies" exchange; Fig. 3(f) |
| C-08 | It is one SI sentence; the main text states the opposite | partly | severity lowered (Minor) | III.C attributes the missing anomaly to lattice masking; conclusions stand without the SI sentence |
| E-01 | Similar radii favour Mn-Ge mixing; Ge disorder could exceed Ga | partly | verdict lowered (Unsupported); Major kept | III.G, III.A: not measured, so not contradicted either |
| E-04 | A side remark on cluster size | no | severity lowered (Minor) | IV makes no cluster-size statement; T0 discussion is judged in D-06 |
| A-03 | The paper says the fraction cannot be determined | yes | none: the limitation covers the fraction, not the Mn-Ge assignment | — |
| B-07 | III.B.2 says disorder enhances competition | yes | none | — |
| C-07 | The abstract rests on ac and relaxation data too | yes | none | — |
| C-09 | Arrott intercepts are the usual evidence of order | yes | none: coexistence and the glass type remain untested | — |
| C-11 | Only the axis label is wrong | yes | none: the headline value cannot be checked against its own figure | — |
| C-14 | Agreement is meant qualitatively; a shortfall is stated | yes | none | — |
| D-08 | Slow dynamics are shown | yes | none | — |
| D-09 | Slow relaxation is visible whatever the protocol label | yes | none | — |
| E-02 | III.G says "attempted to correlate" | yes | none: the abstract states it without hedge | — |
| E-06 | As E-02 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradiction overstated | Unsupported; residual comparison added | group_D, synthesis | D-04 | yes |
| 2 | Contradiction and Critical did not survive | Partially Supported, Major | group_D, synthesis | D-06 | yes |
| 3 | Cited sources place 0.0065 between classes | Partially Supported, Minor | group_D, synthesis | D-03, D-08 text | yes |
| 4 | Severity too high | Minor | group_D | D-07 | no |
| 5 | Judged on the ordered cell only | Unsupported, Minor | group_B, synthesis | B-08 | yes |
| 6 | Severity too high | Minor | group_B, group_C, group_E | B-06, C-08, E-04 | no |
| 7 | Ga data do not contradict an unmeasured ranking | Unsupported | group_E, ref_12, synthesis | E-01 | yes |
| 8 | Refit with the plot's own τ0 not given | added | group_D | D-05 | no |
| 9 | "16 times M(5 T)" used an axis the review doubts | removed | group_D, synthesis | D-09 | no |
| 10 | Fig. 4(b) comparison stated too strongly and unclearly | reworded | group_C, synthesis | C-11 | no |
| 11 | Ref. [33] cited from recall | reworded as the paper's citation | group_C | C-09 | no |
| 12 | E-06 location named IV for the verbatim text | location corrected | registry, group_E | E-06 | no |
| 13 | C-004 marked unverified although its abstract was read; C-003 year | status and year corrected | citations, synthesis | E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. [9]): the FeRuMnSi values used in Table I and discussed in E-02 and E-03. No verdict rests on them.
