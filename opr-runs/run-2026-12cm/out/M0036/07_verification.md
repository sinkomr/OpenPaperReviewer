# Verification log

Done in a fresh context: yes
Web access: yes (Crossref-type record lookups and Europe PMC; some publisher hosts blocked by network policy)

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records: `verify_citations.py` returned 5 matches. C-001 and C-005 abstracts were fetched again from Europe PMC; the C-001 abstract also states the proposed cause (agar against PDMS) used in D-08. C-002, C-003 and C-004 quotations were re-matched in the downloaded full text or preprint. No Critical finding exists, and no Major finding or Contradicted verdict rests on an outside source.

The paper's other references were only record-checked in Phase 1 and support no statement of the review, so they have no citation entry.

## 2. Numbers

Counts were re-extracted from a new SVG of page 6 with a separate script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, A-05 | N = 458, 1166, 1374, 706 | same | smallest N making every Fig. 2b bin an integer and every Fig. 2c fraction an integer ratio | yes |
| I-1, B-01 to B-03 | right-going 246, 676, 719, 309; P_R 0.537, 0.580, 0.523, 0.438 | same | sum of bin count × blue fraction | yes |
| I-1 | 95% intervals 0.49-0.58, 0.55-0.61, 0.50-0.55, 0.40-0.48 | same | Wilson | yes |
| B-01, B-02, B-03 | p = 0.12, 0.09, 0.001 | 0.123, 0.089, 0.0010 | exact two-sided binomial | yes |
| I-1 table | P_R for abs(θin) ≤ 60°: 0.66, 0.81, 0.77, 0.57 | same | 215/326, 553/683, 553/718, 177/311 | yes |
| B-03 | 395 of 706 beyond 60°; 0.50 at 70° | same; 236/475 = 0.497 | bin sums | yes |
| B-03 | design effect 2.9 removes 95% significance | 2.90 | (z/1.96)², z = 3.34 | yes |
| D-01 | difference 0.14, z = 6 | 0.14, 5.97 | pooled two-proportion | yes |
| B-05, I-3 | positive maxima 0.0105, 0.0094, 0.0076, 0.0084 | same, at 30-40°, 30-40°, 50-60°, 60-70° | count/(N × 10°) | yes; position "35-45°" corrected to 35° |
| B-06 | positive shares 0.53, 0.55, 0.46, 0.39 | same | bin sums | yes |
| I-1 table | simulation 0.81, 0.69, 0.43, 0.39; ≤ 60°: 0.77, 0.66, 0.41, 0.37 | 0.813, 0.691, 0.433, 0.388; 0.769, 0.660, 0.410, 0.373 | independent re-implementation of Eq. 9, N = 10^5, L = 206, 106, 56, 25 µm, starts outside the 5 µm zone | yes |
| I-1, D-02 | simulated peak near −50° at C = 3.6 | −45° (bin −50° to −40°) | same run | corrected |
| I-1, D-02 | measured peaks near −70° and +70° | bin centres −65° and +65° | Fig. 2b | corrected |
| B-09 | weighted fits θc = −8, −19, −21, −15°; intervals at C = 0.4 and 1.6 do not overlap; eight caption values recovered | −8.1, −18.7, −21.3, −15.0; −12.8 to −3.5 against −24.7 to −17.9; all eight recovered | grid fits | yes |
| B-09 | C = 0.4 mapping on C = 3.6 angles gives 0.41 | 0.410 | | yes |
| B-10, B-11 | 5.1°; 34% and 7%; arctan(5/45) = 6.3° | same | | yes |
| A-02 | lognormal fit peaks near 30 µm | about 25-30 µm | read from Fig. 1d | yes |

## 3. Quotations

All 37 claim texts were matched mechanically: 34 exact. C-01 (split across pages 7 and 8 by Fig. 4) and D-05 (line-end hyphen in "incoming-angle") are verbatim on hand check. D-08 omitted the word "experimental" and was corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table was updated for B-05, B-08 and the D-08 text. `validate_review.py` is run after this log.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | The rightward preference is clear at 106 µm and has the same sign at 206 µm; the text already says the bias is weaker than predicted (p.8) | yes, in I-2; the paper states no uncertainty | none; headline claim narrowed, so Major | — |
| B-03 (Major) | Grazing arrivals are physical: cells leaving a wall curve back (p.11), and P_R still falls with width within the cut | yes, in I-1 (the cut is a sensitivity test; trend survives) | none: no replicates, one width, and the event rule that admits these returns is not tested | — |
| B-05 (Major) | The peak at +30-40° does nearly vanish and positive angles become rarer; the feature at 60-80° is a different one | partly | severity lowered to Minor; verdict kept, since a positive peak of 0.0084 remains | p.5, Fig. 2b: the paragraph's conclusion, that the positive share falls and the distribution depends strongly on confinement, stands once the sentence is corrected (B-06) |
| D-01 (Major) | The paper states the quantitative differences and claims only the same overall behaviour (p.8) | yes | none: the sign change in experiment inherits B-03 | — |
| D-02 (Major) | Fig. 5b shows measured outcomes by starting point following the geometrical pattern | added to the block | answered with evidence: no net P_R is predicted from the measured populations, and the model lacks the grazing peaks | — |
| D-03 (Major) | Non-uniformity is visible in Fig. 5b; edge accumulation is established in cited work [11] | yes (first half) | none: residence is not measured, and a narrowed headline claim is Major | — |
| D-04 (Major) | The explanation is hedged ("can be understood in light of") and Fig. 5 gives its ingredients | yes | none: two opposing effects with no net computed | — |
| D-05 (Major) | The amplitude does decrease (0.0105 to 0.0084); the stated main difference is at negative angles | partly | answered with evidence: the last rise is noise, but the fall is far weaker than simulated and the peak moves outward, opposite to the flat tail of Fig. 6a | — |
| E-03 (Major) | The paper only "suggests a route" and words it as a possibility (pp.12-13) | yes | none: a lowering to Minor was considered, but the validator's rule requires Major for a headline claim judged Partially Supported | — |
| E-04 (Major) | Events require 1 s of edge swimming, so arrival fractions are fractions of edge transport | yes, in I-5 | none: no flux per wall or residence per direction | — |

No Critical findings.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated Major | Minor; moved from I-3 to the minor points | group_B, synthesis, claims.json | B-05 | severity only |
| 2 | B-08 Contradicted although the text says "approximately" and differs by under 2° | Partially Supported, Cosmetic | group_B, synthesis, claims.json | B-08 | yes |
| 3 | D-05 summary treated a within-noise rise as non-monotonic behaviour; peak position given as +70° | reworded on the 20% against about 50% fall and +65° | group_D, synthesis, claims.json | D-05 | no |
| 4 | Simulated and measured peak positions; C = 0.4 positive peak position | −45°, ±65°, 35° | group_D, synthesis | D-02, D-05 | no |
| 5 | D-08 claim text omitted "experimental" | restored | registry and files quoting it, claims.json | D-08 | no |
| 6 | Citation-verification line "partial" with all five sources confirmed | "all" | synthesis, run.json | — | no |
| 7 | Defence replies for D-02 and E-03 not recorded in the blocks | added | group_D, group_E | D-02, E-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001 and C-005 were read as abstracts only, and C-003 and C-004 as preprints.
