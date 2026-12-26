# Verification log

Done in a fresh context: yes
Web access: yes

`verification_context`: separate (a fresh context with the phase files and the materials, without the reasoning behind the review).

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Garg and Krishnamurthy 1992 (ref. 44) | metadata | could not open | — | stays unverified; no verdict or severity rests on it |

Valid: C-001 to C-012 (12 sources). Record lookup: 12 matched; C-002 was "not found" because the lookup truncates its DOI, and a direct Crossref query confirmed authors, title, venue and year. Quotations of C-001, C-003, C-004, C-005, C-007, C-008 and C-011 were matched in the downloaded texts; C-002, C-006, C-009 and C-012 against Europe PMC abstracts; C-010 against the PMC open text (opening sentence of the quotation). No Critical or Major finding rests on an outside source. Contradicted F-02 rests on C-002 (abstract) and C-003 (full text).

## 2. Numbers

The image comparisons were redone with separate code, not the review's scripts. ARPES: interiors of the plot frames, placed on a common (k, E) grid from the frames and axis ticks, small shift and scale fitted identically for every pair, linear grey fit, rms. RHEED: frame interiors, scale and shift fitted, guide lines, arrows and labels excluded.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, ARPES S15b/2a, S15c/2b, S15d/S15a | rms 0.6 | 0.61, 0.65, 0.21 | own registration | yes |
| I-1, baseline Fig. 3d/3e | 7.2 | 8.4 | own registration | yes (method-dependent) |
| Other separate-data pairs, ARPES | — | 2c/3e 5.6; 2a/2b 26; 3c/3d 15 | same | baseline well above the repeats |
| Same data redrawn, ARPES | — | 2b/3a 1.8 | both 400 C | repeats in Fig. S15 are closer still |
| I-1, RHEED S15b/1d, S15c/1e | rms about 8 | 0.79, 0.77 | own registration | no: the match is much closer than stated |
| I-1, RHEED S15d/S15a | 1.3 | 0.47 | own registration | no: closer |
| Not in the review: S15a/1f, S15a/2c | — | 0.75, 0.43 | own registration | added |
| Fig. 4a-d against 1d, 1e, 1f, 1f | — | 5.7, 2.3, 3.1, 3.8 (4a against 1e: 15.7) | smaller rendering; overlay tint on 4a | consistent |
| RHEED baseline S15a/S3a, 1f/S3a | 19 (S15b against 1e) | 12.4, 12.2 (S15b against 1e: 13.8) | own registration | replaced |
| A-02 shifts | 0.37, 0.13 eV | 0.37, 0.13 | 22.54-22.17; 39.87-39.74 | yes |
| A-03 | 0.07 eV | 0.07 | 22.24-22.17 | yes |
| A-05 | 0.5%, about 3% | 0.54%, 2.8% | 0.02/3.70; 1/36 | yes |
| A-07 | 0.31, 0.63; 0.33, 0.67 | 0.306, 0.625; 0.333, 0.667 | 11/36, 22.5/36, 12/36, 24/36 | yes |
| D-03 | about 2% | 2.0, 1.8, 1.9% | 0.311/0.305, 0.621/0.61, 1.243/1.22 | yes |

Smoothing as an explanation: all the ARPES maps are smooth, yet separately acquired ones differ by rms 5.6 or more, against 0.2-0.65 for the pairs in I-1. I-1 holds for both ARPES and RHEED.

Figures: the captions of `arpes_duplicates.png` describe it correctly. `rheed_duplicates.png` showed residuals from imperfect alignment (rms about 8) and was remade; its caption was rewritten.

## 3. Quotations

All 35 claim texts were compared mechanically with the paper and SI text; all matched after normalising spacing, hyphens and the symbols δ, Γ and ˚. `build_claims.py`, which reads the paper text only, does not find B-05 (an SI sentence) or E-06 (matched by the normalised comparison), and matches A-07, C-04, D-01, D-06 and F-03 as words only; the normalised comparison matched their numbers.

## 4. Consistency

No disagreement between blocks and synthesis table before the changes below; `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The Fig. 4 RHEED images are a schematic summary, or recovery is so exact that images look alike | in part | answered with evidence: the Fig. 4 caption says the images were acquired during re-annealing; match at the redrawing level | — |
| E-02 (Critical) | Recovered spectra are identical because recovery is complete; heavy smoothing hides differences | in part | answered with evidence (separate-data baselines) | — |
| E-03 (Critical) | S15d shows "no change", so it looks like S15a | yes | answered: caption and SI Note 8 present it as a measured result | — |
| E-05 (Critical) | Text of pp. 15-16 and Note 8 reports the recovery independently of the panels | yes (no other data shown) | none | — |
| F-01 (Critical) | Prior work makes reversible Te redox credible | yes, F-01 block | none | — |
| E-06 (Major) | The temperature dependence follows the known phase sequence | yes | none | — |
| D-04 (Major) | p. 13 states that stoichiometry cannot be determined; Te loss is the natural reading | yes | none: the stated caveat does not stop the conclusions asserting Te redox | — |
| D-06 (Major) | Unchanged first-order streaks and sharp bands show an ordered film, not decomposition | yes | none: the order is credited; "not irreversible" needs the recovery | — |

Severities re-rated on the rubric's tests: E-01, E-02, E-03, E-05 and F-01 stay Critical (no narrower form of "reversible" is supported by the data shown); E-06, D-04 and D-06 stay Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | RHEED match of S15b,c to Fig. 1d,e understated (rms 8, "not conclusive") | rms 0.8; text, confidence and figure updated | group_E, 05, 06, figures/rheed_duplicates.png | E-01 | no; confidence Medium to High |
| 2 | Not reported that the starting-state panels S15a are Fig. 1f and Fig. 2c | added | group_E, 05, 06 | E-03 | no |
| 3 | Sentences proposing how the repetition came about | removed; wording limited to what the images show | group_E, 06 | E-01, E-02, E-03 | no |
| 4 | E-04 Contradicted by a 30-minute duration, though "prolonged" is not defined and nothing shown is inconsistent | Unsupported | group_E, 06 | E-04 | yes: Contradicted to Unsupported |
| 5 | F-02 confidence High although the "stable phase" statement rests on an abstract | Medium | group_F, 06 | F-02 | no |
| 6 | C-002 URL was a search page | record page | citations.json, ref_45 | F-02, F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (ref. 44), the source the paper cites for the Ta-Te phase statement in F-02; the F-02 verdict rests on C-002 and C-003 instead.
