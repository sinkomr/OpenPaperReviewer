# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Mazur et al. (2019) | full text | error | unsupported | patch: the clause that precipitates escape diffraction and microscopy removed from P-14 and A-05; the finding of steps at 0.04 % by weight stands |
| C-010 | Hickman et al. (2025) | full text | error | unsupported | patch: it had been offered as accounting for the field dependence; its Sn-Pb solder Tc hardly shifts to 0.1 T. C-02 and I-1 now say so |
| C-012 | Strong and Cava (2024), journal version of [11] | metadata | could not open | - | kept as unverified (it had no table entry) |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (9 sources). C-001 and C-003 quotations were matched in the full text. C-004 to C-009 and C-011 rest on the quotation and URL recorded in Phase 4; their records were matched by identifier. The two "mismatch" results of the record lookup (C-002, C-003) are year differences between the arXiv record and the journal or unstated year; the journal reference of C-002 agrees with the arXiv listing and Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | 114 wt% | 114 | 80+20+4+8+2 | yes |
| A-02 | 74.8/18.2/2.0/4.4/0.6 at.%, 0.78R | same, 6.43 J/(mol K) | mass/molar mass; -Σx ln x | yes |
| C-02 | full shielding -0.90 emu/g; 0.06-0.11 % | -0.904; 0.059-0.107 % | 100 Oe/(4π 8.8); step/full | yes |
| C-02 | steps 5.3e-4, 9.7e-4 | 5.28e-4, 9.69e-4 | marker coordinates, max minus 5 K | yes |
| C-02, I-1 | Pb onsets 6.7, 5.7 K; 4.4 K at 50 mT; Bc(5 K) 41 mT | 6.72, 5.68, 4.40; 41.2 | Tc sqrt(1-B/79.85); 79.85(1-(5/7.19)²) | yes |
| A-04 | a = 2.616-2.621 Å; λ = 0.700; (111) at 13.34° | same | Bragg's law on the eight plotted peaks | yes |
| B-03, B-04 | Fig. 4 values; gaps about 1.5e-4 at 10 K | same | marker coordinates | yes |
| B-05, I-5 | loop "closes near 40 mT" | branches about 7e-4 apart at 68 mT | inset marker coordinates and image | no, corrected |
| B-06 | 9 % short of linear at 17.6 mT; 2 % at 13.4 mT | 9 %, 2 % | slope -3.75e-2 emu/g/T | yes |
| B-10 | steepest slope 6.57 K | 6.57 K | finite differences of markers | yes |
| B-09 | lowest point 3.9 K | 3.89 K | 247 markers | yes |

## 3. Quotations

All 28 claim texts were matched by build_claims.py against the text extraction: 27 exact. A-03 was checked by hand (the only difference is the line-break hyphen in "X-ray"); it is verbatim in the Abstract.

## 4. Consistency

Before corrections no difference between blocks, synthesis table and claims.json was found. claims.json was rebuilt from the blocks after the changes. 00_extraction listed the high-entropy label among headline claims while the registry does not treat it as one; the extraction row is now annotated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | A small fraction is what non-percolative superconductivity predicts; transition seen in M(T) and M(H); loop persists above Pb's critical field | partly: the loop was not addressed | answered: M(T) at 0.05 T has no transition, the open loop needs another source; small size and missing impurity check stand | - |
| C-04 (Critical) | Alloying Cu is the only change made | yes: no control, C-02 open | none | - |
| D-06 (Critical) | Hedged "to the best of our knowledge" | yes: the result itself is not shown | none | - |
| D-07 (Critical) | Hedged "may"; further work planned (Sec. 4) | yes: the hedge supplies no evidence that the signal belongs to the alloy | none | - |
| A-05 (Major) | The marked feature may be instrumental; refinement fits | yes | none | - |
| B-03 (Major) | The raw signal at 5 K does fall with field and Tc falls | no | verdict lowered from Contradicted to Partially Supported; severity kept (Type-II must be withdrawn) | Fig. 4 and inset, p. 6: raw values fall and turn positive, Tc falls; the decrease holds in raw data, the Type-II inference does not |
| B-04 (Major) | The curves do differ at every field | yes | none: gap without a Tc cannot be pinning | - |
| B-05 (Major) | Open loop well above 40 mT shows Type-II | no | answered with evidence (no transition in M(T) at 0.05 T) | - |
| B-06 (Major) | "Approximately", defined as the deviation field | yes | none | - |
| C-03 (Major) | Says "likely"; XAS and TEM planned (Sec. 4) | yes: the text says the features were observed | none | - |
| A-01 (was Major) | Nominal proportions by mass | yes | severity lowered to Minor | Abstract and Sec. 2, p. 3: the conclusions use only that the alloy is Cu-rich and multielement, true under any normalisation |
| A-02 (was Major) | Label only in the title | yes | severity lowered to Minor | Abstract: "multielement alloy"; no result or conclusion (Sec. 4) uses the high-entropy label |
| B-02 (Major) | Fig. 3 does show an onset near 6.8 K, and nothing depends on the third digit | yes | none: a headline claim judged Partially Supported is Major under the rubric's rule | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | M(H) loop said to close near 40 mT | loop stays open; wording, alternatives and I-4 rewritten; limit of the Pb hypothesis stated | 00, 03 B and C, 05, 06 | B-05, B-07, C-02 | no |
| 2 | Pb-Sn solder offered as matching the field dependence | restricted to elemental Pb; C-010 corrected | 03 C, 06, citations | C-02 | no |
| 3 | C-002 over-described | clause removed | 01, 03 A, citations | A-05 | no |
| 4 | B-03 Contradicted too strong | Partially Supported, confidence Medium | 03 B, 06 | B-03 | yes |
| 5 | Severity of A-01, A-02 above the rubric's test | Minor; I-2 moved to section 4 | 03 A, 06 | A-01, A-02 | severity only |
| 6 | D-05 High confidence on recollection | Medium | 03 D, 06 | D-05 | confidence only |
| 7 | Journal version of [11] cited without a table entry | C-012 added, unverified | 01, 06, citations | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the removed statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012, the remark that a journal version of reference [11] exists. No verdict or severity rests on it.
