# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py). Source texts for C-001, C-003, C-004 and C-005 were re-checked from the copies downloaded earlier in this run.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Panda et al., FeRuMnSi | metadata | could not open (record matches) | - | stays unverified; no verdict rests on it |
| C-006 | Shtrikman and Wohlfarth 1981 | metadata | could not open (record matches) | - | stays unverified; no verdict rests on it |
| C-007 | Tholence 1984 | metadata | could not open (record matches) | - | stays unverified; no verdict rests on it |
| C-008 | Banerjee 1964 | metadata | could not open (record matches) | - | stays unverified; no verdict rests on it |

Valid: C-001, C-003, C-004, C-005 (4 sources). C-005 first gave a year mismatch (arXiv record 2020 against the journal year 2021); its identifier is now the journal DOI, which matches. The citation itself was right.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | abscissa = log10(nu0/nu), nu0 about 5.8e7 Hz | 5.7e7 to 5.8e7 | nu x 10^x at six points | yes |
| D-05 | slope 0.49, intercept 75 K | 0.49, 75.3 K | line read from Fig. 5(d) | yes |
| D-05 | Ea/kB 41 K, T0 70.0 K (1e9 Hz); 93 K, 68.5 K (1e12 Hz) | 41.1, 70.0; 92.7, 68.5 | least squares of Tf against 1/ln(nu0/nu) | yes |
| D-06 | T0 kB/Ea about 1.7; Ea/(kB T0) 0.59 and 1.35 | 1.70; 0.59, 1.35 | from the refit | yes |
| D-04 | z-nu 2.17 at Tg 72.4; 5.7 and 1e-14 s at 71.7 | 2.17, 2.8e-9 s; 5.74, 1.1e-14 s | fit of log tau, tau = 1/(2 pi nu) | yes |
| D-07 | (Tf-T0)/T0 = -0.033, -0.021 | -0.033, -0.021 | Tf 72.5 and 73.42 K, T0 75 K | yes |
| E-02 | 32.2 emu/g; 0.031 muB; 1.79 muB at 1 T | same | M = 284.48 g/mol | yes |
| E-04 | 28% | 28.4% | 1.64/5.77 | yes |
| C-11 | 93.1 J/mol-K at 300 K | 93.1 | Debye integral, n = 4, 355 K | yes |
| D-03 | 0.0065 | 0.0065 | 0.87/(72.55 x 1.844) | yes |
| A-04 | I111/I200 about 0.5 (Fe-Ru only) | 0.54 | approximate form factors | yes |
| C-04, C-06 | dM/dT minima 165 and 170 K | about 162 and 167 K | re-read from Fig. 4(b) inset at 300 dpi | no, corrected |

## 3. Quotations

All 53 claim texts were matched by build_claims.py: 50 exact, 2 as words only (B-05, D-08) and 1 not found (E-04). B-05 and D-08 were checked by hand (figure reference; symbols across a page break). E-04 is verbatim; the sentence is split by Figure 7 and Table I between pages 9 and 10.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 | The series comparison plus the DFT for Ge is the evidence | yes | none | - |
| D-05 | Only the axis label is wrong | yes: the fitted numbers themselves are slope and intercept | severity lowered (Critical to Major; not headline) | Abstract and Secs. III D, IV: the glassy state also rests on the frequency shift (Fig. 5(b)) and Arrhenius failure, so it survives in narrower form; the abstract states neither value |
| D-04 | Fig. 5(c) reproduces z-nu and tau0 | partly | verdict lowered (Contradicted to Partially Supported), severity Major | Fig. 5(c): the plotted abscissae (Tg = 72.4 K) give the reported values; only the choice of Tg is undetermined |
| D-06 | A refitted T0 near Tf still indicates interactions | no | verdict lowered to Partially Supported, severity Major, confidence Medium | Sec. III D (Arrhenius failure, Fig. 5(d)): interactions remain; the T0 >> Ea/kB regime does not |
| E-04 | Agreement is qualitative (ferromagnetic-like, disorder matters) | yes for the numbers | severity lowered to Major (not headline); verdict kept | Abstract and Sec. IV do not state the moment agreement; the role of disorder survives from the computed results (Sec. III B) in narrower form |
| C-04 | The sentence says the response is enhanced below about 161 K, not that T_C is exactly 161 K | no | verdict raised to Supported; Arrott discrepancy moved to C-05 | Fig. 4(b) inset and SI Sec. 3 (inflection near 162 K) |
| B-06 | Refers to Mn-Mn and the strong Fe-Fe pair | partly | severity lowered to Minor | Abstract and Sec. IV rest only on competing couplings, not on overall enhancement |
| C-12 | The main text explains the missing anomaly | yes | severity lowered to Minor | Sec. III C (weak magnetic term masked by lattice); deleting the SI sentence leaves conclusions unchanged |
| E-05 | Worded "may be attributed" | no | severity lowered to Minor | Sec. III F hedge; abstract and Sec. IV do not use it |
| E-06 | Disorder is identified independently by XRD | no | severity lowered to Minor | Sec. III A (PXRD); abstract and Sec. IV do not use this sentence |
| A-04 | XRD cannot fix the fraction, as stated | yes: the conclusions assert Mn-Ge mixing anyway | none | - |
| B-05 | Points may be orbital contributions | yes | none | - |
| B-07 | Text already says the ordered cell competes | yes | none | - |
| C-05 | Arrott intercepts show spontaneous magnetization | yes | none | - |
| C-10, D-02, D-09 | Several probes together indicate a glass | yes | none | - |
| D-07 | Typographical value | yes | none | - |
| D-10, D-11 | Caption and text name a protocol | yes: M(t) direction and size still conflict | none | - |
| E-02 | M(H) axis is a units slip; chi(T) agrees | yes | none | - |
| F-01, F-02, F-06 | Literature comparison and radii argument | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04, D-05, D-06, E-04 marked headline, though title and abstract do not state them | headline removed, with a note in each block | registry, group_D, group_E, synthesis | D-04, D-05, D-06, E-04 | see 2 |
| 2 | Critical severity on those four did not follow from the rubric | Major | group_D, group_E, synthesis | same | D-04, D-06 to Partially Supported |
| 3 | dM/dT minima misread | about 162 and 167 K | group_C, synthesis | C-04, C-05, C-06 | C-04 to Supported |
| 4 | Severity higher than the test allows | Minor | group_B, group_C, group_E, synthesis, methods close-out | B-06, C-12, E-05, E-06 | no |
| 5 | C-005 identifier | journal DOI | citations.json | - | no |

Final sweep: no source is marked as an error, so no use of one remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (FeRuMnSi values in Table I as used in F-01, F-03, F-04; no verdict rests on the unread content), C-006 to C-008 (record checks only; the criteria attributed to them by the paper are not relied on for any Contradicted verdict or Critical severity).
