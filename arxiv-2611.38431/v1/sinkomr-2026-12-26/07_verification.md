# Verification log

Done in a fresh context: yes
Web access: yes (several publisher and repository hosts refused by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Love et al., PRB 107, 064414 ([38]) | metadata | could not open | | kept unverified; D-09 rests on the paper's Fig. 6 |
| C-013 | Miedema and de Groot 2013 ([39]) | metadata | could not open | | kept unverified; marked in synthesis I-3 |
| C-014 | van Aken and Liebscher 2002 ([40]) | metadata | could not open | | as C-013 |
| C-015 | Stavitski and de Groot 2010 ([29]) | metadata | could not open | | kept unverified; no verdict rests on it |

Valid: C-001 to C-011 (11 sources). `verify_citations.py`: 15 of 15 records match. Quotations: C-001 to C-004 compared with the downloaded preprint texts (C-001 matches apart from symbols lost in extraction, C-002 and C-003 apart from column layout and subscripts); C-005 to C-011 compared with the OpenAlex abstracts. The C-010 quotation was replaced by the abstract sentence that supports A-04 (Fe environment); the record was not wrong.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06 areas, 300 K subtracted | 2, 115, 165, 127 | 3, 74, 106, 79 (other pixel unit) | independent colour extraction from the 300 dpi page, 706.2–708.3 eV; 10 K/100 K = 1.07 (review 1.10), 10 K/50 K = 0.75 (0.77) | yes |
| D-06 Brillouin scaled to 127 | 3, 10, 26, 127 | 2.8, 10.5, 26, 127 | (B(T) − 0.022)/0.546 × 127, B = 0.034, 0.067, 0.134, 0.568 | yes |
| D-06 zero-field-splitting ratio | 3.4 (block), about 3 (synthesis) | 2.96; 3.37 | 05_methods code, 5 T, 10 K/50 K raw and above 300 K | yes; synthesis now gives both |
| E-02 powder ratios | F2-4 0.74, F2-6 0.47, F2-7/8 0.83–0.85 | same | 05_methods code re-run; also F2-1 0.34, F2-3 0.52, F2-5 0.79, F2-9 0.79 | yes; the wider set changes the reading (row 1 of section 6) |
| E-05 perpendicular moment | about 1 ħ | 1.0 | 6ζs/Δ = 3 × 0.05/0.15 | yes |
| F-01 Fig. 8 depths | 38, 57, 70; 28, 55, 53 px | ratios 1 : 1.5 : 1.9; 1 : 1.4–1.8 : 1.8 | re-read from an enlarged crop; the 200 °C value at 709.5 eV depends on a one-point spike | yes, within reading error |
| B-01 | μL/μS 0.037, g 2.07 | 0.037, 2.074 | 2q/(9p − 6q) | yes |
| C-02 | peak height up about 40 % | 1.39 | 0.064/0.046 | yes |
| D-02 | doubles from 300 to 200 K | 2.01 | 185/92 | yes |
| D-03 | up to 1.6 times | 1.64 | 139/85 | yes |
| B-08 | six orders | 10^6 | 10^10/10^4 | yes |

## 3. Quotations

All 39 claim texts were matched by `build_claims.py`: 37 exact. B-08 and D-06 were not found mechanically (a line-end hyphen and an interposed figure caption); both were checked by hand against the text and are verbatim. Quotations from the paper in this log's added passages (p.7, "remaining similarly small") were checked in the text.

## 4. Consistency

No differences between scrutiny blocks, synthesis appendix and `claims.json` after the edits (`claims.json` rebuilt from the blocks; checked by `validate_review.py`).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | The text claims only strong, non-linear growth; the 706.2–708.3 eV window also holds Fe3+ intensity that varies with temperature | partly | answered with evidence: at 706.8 and 707.2 eV alone the 10 K depth is still below the 50 K one and within 1.4 times the 100 K one; severity kept | — |
| D-07 (Critical) | Ice and intensity changes are normalised out (p.5–6); a minority Fe2+ population survives anyway | yes | none: the minority and valence are judged in C-01 and D-10, and the magnetic state itself has no narrower form that Fig. 5(b) supports | — |
| E-02 (Critical) | Undistorted sites fail for any field direction, and strongly elongated sites still give the highest averaged ratio | no | verdict raised from Unsupported to Partially Supported; severity Critical to Major | p.8, Sec. IV (the Oh ground state is an orbital triplet) and table S1, F2-1, F2-7, F2-8: the undistorted exclusion stands and a strongly elongated site remains a candidate, so the claim survives narrowed |
| E-05 (Critical) | For strong elongation the residual moment is small and the average is near unity | partly | severity lowered to Major | p.7 ("A stronger elongation ... gives a quenched spectrum similar to figure 7") and table S1, F2-7, F2-8: these average to 0.83–0.85, so E-01 and E-02 survive in narrower form |
| D-10 (Major) | The crystalline film had the same Pt cap (p.3) and shows no such feature (Fig. 5a) | no | answered with evidence in D-10 and I-3; verdict and severity kept, since an amorphous network may reduce more easily and no uncapped a-YIG was measured | — |
| D-12 (Major) | Whatever the magnetic law, a compensated Fe3+ network lets a minority dominate | yes | none: the stated reason (strong polarisation at low temperature) still fails at 100 K | — |
| E-01 (Major) | Comparison is for lineshape only and one site (p.7); p.8 says a random ensemble is close to unity | yes | none | — |
| E-06 (Major) | It is a proposed picture; the dz2 requirement comes from the multiplets | partly | none: "under-coordinated", in the abstract and Sec. V, rests on this picture | — |
| F-01 (Major) | p.7 says "essentially unchanged" relative to recrystallisation, "remaining similarly small" | partly | answered in F-01; kept, since the abstract and Sec. V say "stable" without that qualifier | — |
| F-03 (Major) | A side inference; no conclusion uses it | no | severity lowered to Minor | abstract and Sec. V do not use re-oxidation resistance; p.8 rests the Fe2+ assignment on energy, absent Fe3+ weight and temperature dependence, so every conclusion stands without it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 said averaging reverses the ranking against compressed sites on two runs, and omitted that undistorted sites stay excluded | narrowed finding; more runs computed | group_E, 05_methods, 06_synthesis (I-2 moved to Major), claims.json | E-02 | yes: Unsupported/Critical to Partially Supported/Major |
| 2 | E-05 severity too high | Major | group_E, 06_synthesis, claims.json | E-05 | severity only |
| 3 | F-03 severity too high | Minor | group_F, 06_synthesis, claims.json | F-03 | severity only |
| 4 | Capped crystalline film not considered as a control | added | group_D, 06_synthesis | D-10 | no |
| 5 | "Blocked by" listed where the claim does not fail only because of the other (D-10 by a Supported claim) | removed | group_B, group_D, group_G, claims.json | B-07, D-10, G-02 | no |
| 6 | Unverified [39, 40] used without a mark in the synthesis | marked | 06_synthesis | D-10 | no |
| 7 | Notes and C-010 quotation incomplete | updated | citations.json | A-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 ([38], magnetite reference in D-09), C-013 and C-014 ([39, 40], the Fe2+–Fe3+ shift used in D-10), C-015 ([29], the CTM4XAS program in E-01). No Critical severity or Contradicted verdict rests on them.
