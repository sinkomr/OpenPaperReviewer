# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py`: 16 matched, 2 have no identifier there (C-014; C-019 before its repair) and 1 lookup failed (C-016, HTTP 429; matched on a second try). C-014 was opened again at its OSTI address. Quotations were matched against the copies saved in this run, and the sources behind Major findings (C-007, C-010, C-011) were read for the statement attached to them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Liu 2013 | metadata | could not open | n/a | stays unverified (B-04 factor 4.24) |
| C-015 | Cheaito 2015 | metadata | could not open (publisher 403; no full text or abstract served by OSTI) | n/a | stays unverified (D-06) |
| C-016 | Agne 2018 | metadata | could not open | n/a | stays unverified |
| C-017 | Cahill 1992 | metadata | could not open | n/a | stays unverified |
| C-018 | Huang 2003 | abstract (no velocity values) | could not open the values | n/a | stays unverified |

Valid: C-002 to C-014 and C-019 (14 sources).

C-019 (Peng and Wilson) had been recorded as not reached, although the earlier search had returned its arXiv record. It was opened as arXiv:2112.09289v2 and confirms the statement the paper takes from it. A Publisher's Note on the journal article (APL Mater. 10, 069901) was found and not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-1: a-SrTiO3 κ | 0.26, range 0.23–0.30 | 0.260; 0.231–0.296 | 2/(21.9−14.2); ΔR = 7.7 ± √(0.54² + 0.78²) = 0.95 | yes |
| C-02, I-1: intercept | 154; 128–192 | 154; 128–192 | R0 = 2·14.2 − 21.9 = 6.5 ± √(1.08² + 0.78²) = 1.33; 1000/R0 | yes |
| C-07, I-1: 8 nm offset | 9.6 | 9.7 | 37.3 − 27.6 | corrected |
| C-07, I-1: κ with 8 nm | 0.46 | 0.47 | three-point least squares | corrected |
| C-12: inputs needed to reverse | step 3.4, mismatch 4.3 | 3.39, 4.31 | 2/0.59; 7.7 − 3.39 | yes |
| C-12: velocity factor 0.3 | κmin 0.46, κdiff 0.29 | 0.457, 0.286 | numerical integration, n = 6.3e28 | yes |
| C-10, C-11 | 0.97, 0.60 | 0.966, 0.601 | same, factor 0.7 | yes |
| C-13: d·Geff (c films) | 0.13, 0.24, 0.44 | 0.135, 0.241, 0.445 | d × Geff | first corrected to 0.14 |
| C-14 | slope ratio about 8 | 7.97 | 3.85 / 0.483 | yes |
| D-05: Pearson r | about +0.5, −0.3 | +0.57, −0.28 | six and five samples | first corrected to +0.6 |
| D-01: variation of the other five | at most about 13 | about 16 (4 nm a) | 129.5 − 114 read from Fig. 4b | corrected |
| B-04 | 49, 18; 33, 12 nm | 49.3, 17.8; 33.1, 11.9 | √(κ/πfC)/4.24 | yes |

The Fig. 3 and Fig. 4 readings behind the Major findings were checked against the page images and agree.

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 38 of 39 claim texts match exactly, 1 (C-17) matches as words only (a reference number or symbol interrupts it) and agrees by eye; none is missing. The quoted paper passages in the synthesis and the Major blocks were found in the text. One attribution to the paper was wrong: the synthesis said the introduction notes d·Geff = 0.14 and 0.18 W m⁻¹ K⁻¹. The paper gives no such numbers; they are this review's computation.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for C-04, C-09, C-13 and C-14. The C-09 change also updated the Group C verdict counts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The claim says "approximately twice"; the error bars give about 1.8 to 2.8 | yes: the doubt is the untested equality of interfaces | none | — |
| C-04 | It is offered as a suggestion, with a citation, and the conclusions carry no mechanism | partly | severity lowered to Minor | Sec. 2.3 ("may promote inelastic phonon transmission"); Sec. 3 reports only the higher conductance, so it stands without the mechanism |
| C-07 | The excluded film is partly crystalline and the arithmetic is right | yes | none | — |
| C-09 | Ref. 23 shows linear resistance down to 3–4 nm in a-Si and a-Ge | no: ref. 23 had not been opened | verdict lowered to Partially Supported, severity to Minor | Sec. 2.4 ("similar linear behavior reported for amorphous Si and Ge films"), confirmed in C-019; no conclusion depends on the empty first half |
| C-12 | The inequality holds under the error bars, the velocity assumption and even a three-point fit (0.47) | partly: three-point case added | answered with evidence; rating kept, since the 0.26 in the claim rests on two films (C-07) | — |
| C-13 | The sentence may mean the slope value from the 2 and 4 nm films; the Results never use d·Geff | no | severity lowered to Minor, confidence to Medium | Sec. 2.4 and Sec. 3 compare only the slope-derived 0.26 with the limits |
| C-14 | Confinement is a passing word in the introduction; the conclusions do not use it | partly | severity lowered to Minor | Abstract and Sec. 3 claim no confinement effect; Sec. 2.4 offers network and density changes |
| D-03 | The 8 nm a film differs clearly, and the 2 nm c film is low at every frequency | yes (second point added to the block) | none | — |
| D-04 | The wording is "suggest", and the 8 nm a film shows a sample dependence | yes | none | — |
| D-05 | Literature points with a wide Geff range show no monotonic relation | yes: their source could not be checked (D-06) | none | — |
| D-07 | It says "may" and defers the analysis to future work (Sec. 2.5) | yes: the variation it explains is resolved for one sample only | none | — |
| D-08 | "Suggests" is hedged | yes: the conclusion drops the future-work caveat and rests on D-03 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 23 recorded as not reached | opened; C-019 confirmed; Publisher's Note recorded | citations.json, 01, group_C, 06 | C-09 | yes: Unsupported to Partially Supported; Major to Minor |
| 2 | Severity above what the rubric's test gives | C-04 Major to Minor | group_C, 06, claims.json | C-04 | no |
| 3 | Severity above what the test gives; second reading of "effective values" missed | C-13 Major to Minor, High to Medium | group_C, 06, claims.json | C-13 | no |
| 4 | Severity above what the test gives | C-14 Major to Minor | group_C, 06, claims.json | C-14 | no |
| 5 | d·Geff values attributed to the paper's introduction | stated as this review's computation; old issue I-2 moved to Section 4 and the others renumbered | group_C, 06 | C-13 | no |
| 6 | Numbers in section 2 above | corrected | group_C, group_D, 06 | C-07, C-13, D-01, D-05 | no |

Final sweep: no source is marked as an error. A search of the phase files found no remaining statement that ref. 23 was not opened. The method files were not changed.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-001: the 1/4.24 thickness criterion (B-04).
- C-015: the origin of the literature points in Fig. 4c (D-06).
- C-016, C-017: that the two limit formulas, used as the paper prints them, match their sources (C-10, C-11, C-12).
- C-018: the crystalline sound velocity; the recomputations use this review's assumed values (C-10, C-11, C-12).

No Contradicted verdict or Critical severity exists, so none rests on these.
