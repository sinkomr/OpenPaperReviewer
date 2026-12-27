# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wang et al. 2007 | abstract | error | unsupported | D-06 and D-08 attributed to it more than the abstract says; reworded, entry marked corrected |
| C-006 | Williamson and Hall 1953 | metadata | could not open | — | benchmark only; stays unverified |
| C-007 to C-010, C-015 to C-021 | records behind reference-list mismatches | metadata or abstract | not opened beyond what the record shows | — | used for record comparison only; stay unverified |

Valid: C-001 (full text and figures), C-002, C-003, C-004, C-011, C-013, C-014 (7 sources). DOI records of all 20 entries matched by script. C-015 to C-021 were added in this phase: the record comparisons in Phases 1 and 6 had no citation entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07 | b ≈ 0.86 | 0.861 | ln(0.032/0.008)/ln 5; Fig. 6c re-read | yes |
| D-07 | Fig. 7 NiHCF 0.006, 0.010, 0.009 | same | 10^(−2.23, −2.01, −2.04) | yes |
| D-06 | cathodic b ≈ 0.56 | 0.558 | log10(0.17/0.047) | yes |
| E-03 | about 15-fold | 15.5 (\|Z\|), 14.9 (Z′) | \|4010−9380i\|/\|270−600i\|; 4010/270 | yes |
| E-06 | NiHCF 1.65−1.49i; at most 2.5−2.4i kΩ | same | Table 6 at 0.1 Hz, W as σ or admittance, series or in the R branch | yes |
| E-06 | no reading of W reproduces the data | partly | FeHCF with W as admittance in the R branch gives 0.33−0.59i against 0.27−0.60i | no; corrected |
| E-07 | at most 2.3 kΩ of −Z″ | 2.27 kΩ | R·tan(nπ/4)/2 | yes |
| E-07 | angles 66°, 58°, 67° | 65.8, 58.1, 66.9 | atan(−Z″/Z′); Fig. 8a re-read | yes |
| E-09 | 68-fold | 68.5 | 8900/130 | yes |
| C-10 | C/(Fe+M) ratios | same | Table 4 | yes; M/Fe ratios point the other way for Co and Ni |
| A-03 | (220) absent | present | 2θ = 2 asin(λ√(h²+k²+l²)/2a), a = 10.0 Å: (200) 20.6°, (220) 29.2°, (311) 34.4° | no; corrected |
| A-06 | NiHCF does not shift | shifts in Fig. 1 | peak centroids 17.91→17.82°, 36.09→35.95°; (*) unmoved | no; corrected |

## 3. Quotations

All 59 claim texts were matched by script: 52 exact, 4 as words only (B-05, C-07, C-10, D-04: subscripts and symbols; checked by eye), 3 not found (F-01, F-02, F-06) because of the two-column abstract layout; checked by hand against p. 1 and verbatim. The C-001 quotation was found in the full text.

## 4. Consistency

The script found no difference between blocks and claims.json. After the changes below, blocks, synthesis table and claims.json were updated together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | 50 mC is stated; cross-section thicknesses differ from [41] | in part | kept Major; confidence High: micrographs and apparently patterns are also shared, which bears on the KCl reference | — |
| A-03 | (220) is in the patterns, labelled (311) | no | verdict Contradicted → Partially Supported | Fig. 1a,c,d: peak near 29.2° is (220) for the cell of Table 1; the list holds except (311) and not in every film |
| A-04 | split peaks are still PBA | yes | kept | — |
| A-06 | Fig. 1 shows NiHCF NaCl peaks at lower angle than KCl | no | Contradicted → Partially Supported; Major → Minor | Fig. 1a,b: (111) and (222) shift for NiHCF, (*) unmoved; the direction of the claim holds |
| A-09 | heterogeneity and NaCl changes are visible | yes | kept | — |
| C-10 | "framework stoichiometry" means the metal ratio | no | Contradicted → Unsupported; Major → Minor | Table 4: NH4Cl M/Fe 1.07, 1.09; coherence conclusions (§4) rest on XRD and Raman, not on this sentence |
| D-07 | a fit was made to the Fig. 7 points | yes | kept Critical | — |
| D-08 | three films do differ | yes | kept | — |
| E-02 | the more than tenfold rise still holds | yes (E-03) | severity Major → Minor | Abstract and Fig. 8a: \|Z\| and Z′ differ about 15-fold and the Fe < Co < Ni order remains, so only the number needs correcting |
| E-04 | thin films were intended to be about 200 nm (§2.3) | yes | kept | — |
| E-06 | parameters are called effective descriptors (§3.5) | yes | kept Major; text narrowed for FeHCF | — |
| E-07 | the paper calls n an empirical descriptor (§3.5) | yes: the values themselves are not established | kept Critical | — |
| E-09 | impedance does rise strongly | yes | kept | — |
| F-01, F-05, F-06 | NaCl films clearly differ | yes | kept | — |
| F-02 | Fig. 5 compares electrolytes | no | answered with evidence | — |
| F-03 | one band width is monotonic | yes | kept | — |
| F-04 | the Raman half holds | yes (B-02) | kept; block now says the verdict is on the electrochemical link | — |
| F-07 | lattice effects do exist | yes (F-06) | kept; block says so | — |
| F-08, F-09 | KCl FeHCF has the largest cell of the three and lowest impedance | yes | kept | — |
| F-10 | Fig. 5 shows larger KCl currents | no | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | (220) said to be absent | it is present, labelled (311); ticks displaced | group_A, 05, 06 | A-03 | yes |
| 2 | NiHCF said not to shift | shift visible in Fig. 1; Table 1 disagrees with the figure | group_A, group_C, 06 | A-06, A-09, C-02 | yes |
| 3 | Stoichiometry judged on one ratio | both ratios given | group_C, 06 | C-10 | yes |
| 4 | E-02 rated Major | Minor | group_E, 06 | E-02 | severity |
| 5 | "No reading of W reproduces the data" | true for CoHCF and NiHCF, not FeHCF | group_E, 05, 06 | E-06, E-07 | no |
| 6 | Figures of [41] said to be unavailable; reuse described only for the EDS table | figures compared: Fig. 3a–c micrographs are those of [41] Fig. 2; Fig. 1a patterns appear to be those of its Fig. 8 (positions within 0.03°, similar intensity ratios; noise not matchable at that resolution). Its CVs differ from Fig. 5; Raman reuse not established | group_A, ref_41, 05, 06 | A-01, A-05 | no (A-01 confidence raised) |
| 7 | Fig. 5 not addressed against F-02, F-10 | addressed | group_F, 06 | F-02, F-10 | no |
| 8 | C-005 over-attributed | reworded | group_D, citations | D-05, D-06, D-08 | no |
| 9 | [47] said to have a differing record | no record found as listed | 01 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the XRD benchmark, A-08); C-007 to C-010 and C-015 to C-021 (only that the listed references do not match the records found). No Critical severity or Contradicted verdict rests on an unverified source.
