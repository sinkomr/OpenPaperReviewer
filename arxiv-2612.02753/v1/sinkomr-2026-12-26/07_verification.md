# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

17 records checked with `verify_citations.py`: 17 match (C-015 carries an erratum, already noted).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-004 and C-006 to C-017 (16 sources). Quotations of full-text sources were matched against the copies read; abstract quotations of C-004, C-005, C-007, C-011, C-013, C-014 and C-015 were matched against abstracts fetched again from Europe PMC or OpenAlex. C-005 stays unverified (abstract only; fitting targets not seen). One descriptive statement about C-005 in `04_references/ref_39.md` went beyond its abstract and was removed. For C-009 the published abstract was also checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1 | scaled ranges 1.3e-4, 1.3e-4, 0.96e-4 | 1.32e-4, 1.32e-4, 0.96e-4 | 2.7e-3×31.8/650; 1.08e-3×79.5/650; 3.92e-4×159/650 | yes |
| I-1 | colour ranges 18, 7.2, 2.6 times | 18.0, 7.2, 2.61 | each range / 1.5e-4 | yes |
| C-07 | 0.025, 0.032, 0.024 %; 0.015 % | 0.0250, 0.0318, 0.0245; 0.0154 | 0.51×31.8/650; 0.26×79.5/650; 0.1×159/650; 0.05×200/650 | yes |
| C-08 | 0.063, 0.069, 0.063; 0.031 % | 0.0625, 0.0694, 0.0625; 0.0306 | value×size/360 | yes |
| B-05 | 52, 65, 52; 79 | 52.1, 65.2, 52.1; 79.0 | size/voxel | yes |
| B-04 | 6.9, 5.1, 5.0 | 6.89, 5.10, 5.00 | 2.7e-3/3.92e-4; 0.51/0.1; 159/31.8 | yes |
| A-03 | 4189 and 2078 Å^3 | 4189, 2078 | (4π/3)10^3; 12.76^3 | yes |
| C-05 (added) | model range 2.2e-4 after rescaling | 2.18e-4 | 2.18e-3×32/320 | n/a |

Figures looked at again (rendered at 200 to 300 dpi):
- Fig. 5: facet outlines and labels match the review's assignments. Red and blue pixel fractions per facet outline agree with the centre-patch signs for (001), (11̄3), (1̄1̄3) and (1̄1̄1). (1̄13) is about half red and half blue in the data, and the model facets have tensile lower parts; the text now says so. The bottom facet of Fig. 5d is more blue than red, mean near zero.
- Fig. 8: there are two colour bars, the simulated one (±2.18e-3) below the panels. The review had said there was only one.
- Fig. 9: caption gives 0.22 % for panel f, as stated.
- Fig. 10: c and d are two shapes at nearly equal size and voxel size; (100) of NC300 is compressive in b.

## 3. Quotations

`build_claims.py --paper`: 49 claim texts, 47 exact, 2 matching as words only (A-01, E-05), 0 not found. A-01 (equation symbols) and E-05 (page break) were compared by hand and are correct. Quotations of the paper in the Major findings were found in the paper text.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for the changes below; the validator found no remaining difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | "Quantitatively" refers to amplitudes after size rescaling; a per-facet table may be in the supplement | partly | answered with evidence (gradient and area description added); Major kept under the headline rule | — |
| C-02 | "Trends", not every facet; p.7 concedes the small model misses (1̄1̄1) | partly | answered with evidence; Major kept under the headline rule | — |
| C-04 | "Tend to", said of Fig. 10, where (113̄) agrees | partly | none (Major kept: (001), (11̄3) of Fig. 5 and (100) of Fig. 10b still disagree) | — |
| C-05 | Fig. 8 gives the model scale, and rescaled amplitude and pattern agree | no (scale was missed) | severity lowered, Major to Minor | p.11, Fig. 8 lower colour bar and panels a, b: the hedged "reasonably well" holds by eye; only a residual is missing |
| C-06 | p.7 says the NC300 strain analysis is in Supplementary Fig. 2b | no | verdict changed Unsupported to Cannot Evaluate; severity lowered to Minor | p.7: the evidence for the optimum is in unread supplementary material |
| C-07 | Value is given as "of the order of" | partly | severity lowered, Major to Minor | p.7: the wording already claims an order of magnitude; only an uncertainty is missing |
| C-10 | Compared at one common strain on the two facets p.9 names | partly | severity lowered, Major to Minor | p.9 and Fig. 7b,c: Foiles is visibly closer there, so the choice of potential stands; a per-potential optimum is a caveat |
| C-13 | Free-standing and tensile cases are visibly unlike the data | yes, in I-2 | answered with evidence (Fig. 7e on (1̄1̄1)); Major kept | — |
| C-15 | Fig. 10c,d vary faceting at equal size | no (the review said no model did) | verdict Unsupported to Partially Supported; severity lowered to Minor | p.13, Fig. 10c,d: faceting does change the field; only the share of the measured difference is open |
| C-16 | c and d can be cross-compared with a and b | no | severity lowered, Major to Minor | p.13: the paper itself says the distribution "remains relatively equivalent"; no other conclusion rests on the better fit |
| C-17 | Thermal origin is the standard reading for dewetted particles (p.13-14) | yes, in I-3 | none | — |
| E-01 | The Au twin is a defect and the sentence describes the technique | yes, in I-4 | none; Major under the headline rule | — |
| E-06 | p.14 calls it a model-based estimate that depends on model accuracy | partly | none: the Conclusion restates it as a prediction of the full tensor, so it stays Major under the headline rule. This is a judgement call, as the p.14 caveat could justify Minor | — |

C-03 was also re-checked although rated Minor, because its verdict was Contradicted: Fig. 5d is weakly compressive over about half the facet, so the narrower statement (the larger model is closer) holds. Verdict now Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 8 was said to have only an experimental colour bar and an unknown model scale | Simulated scale ±2.18e-3 recorded and used | 00, 03 C, 05, 06 | C-05 | severity only |
| 2 | "No model changes faceting alone"; "no comparison model" | Fig. 10c,d recognised as equal-size shape pair | 03 C, 05, 06 | C-15, C-16 | C-15 yes |
| 3 | C-06 judged from the main text although p.7 places the analysis in the supplement | Cannot Evaluate; registry evidence updated | 02, 03 C, 06 | C-06 | yes |
| 4 | "Captured" bottom facet called not compressive at all | Whole-facet colours reported | 03 C, 06 | C-03 | yes |
| 5 | {001}/{113} disagreement stated from centre patches only, and Fig. 10 said to agree throughout | Area description; (100) of NC300 added | 03 C, 05, 06 | C-01, C-02, C-04 | no |
| 6 | Severities of C-07, C-10 above the rubric test | Lowered to Minor; main problems regrouped | 03 C, 06 | C-07, C-10 | no |
| 7 | Section 2 of the synthesis called the paper's NC650 by the source's name, NP650 | Renamed there; NP650 kept where the source is described | 06 | E-10 | no |
| 8 | C-005 described beyond its abstract; C-009 published abstract not used | Fixed | 04, citations.json | C-11, E-08 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining statement that Fig. 8 lacks a model scale.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Zhou 2004): only the recollection in C-11, flagged there as not checked; no verdict rests on it.
