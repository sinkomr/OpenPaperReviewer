# Verification log

Done in a fresh context: yes (a separate agent with the phase files and outputs, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Erratum to ref. 3 | metadata | could not open (notice not fetched) | — | kept, marked unverified; no verdict rests on it |
| C-011 | Publisher correction to ref. 40 | metadata | could not open (notice not fetched) | — | kept, marked unverified; no verdict rests on it |

Valid: C-001 to C-009 (9 sources). C-001 to C-008 match by identifier lookup, and their quotations were found mechanically in the copies read. C-009 had no identifier and was marked unverified; a Crossref title search found doi:10.1002/adfm.78177, and its abstract was read. The sources behind Major findings (C-006, C-008, C-001) were reopened for the statements attached to them. C-006 was described slightly too broadly and the wording was narrowed. C-009 was added to the table's identifiers after the lookup above, not through a script match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1 upper u_z (CCW, CW, antivortex) | +0.07, -0.31, -0.28 Å | +0.08, -0.33, -0.30 | independent colour-bar digitization of the embedded Fig. 4, disk medians of 5-9 px radius | yes, within 0.02; the small positive CCW core falls to -0.02 in a 13 px disk |
| E-03, I-1 lower u_z | +0.38, -0.19, +0.19 | +0.38, -0.21, +0.18 | same | yes |
| E-04 Q | +1, -1; basins 1 and 0 | +1.00, -1.00; 1.00, 0.00 | (1/2) Σ w·s by hand; lattice calculation rerun | yes |
| E-04 zero shift | -0.10 Å gives Q = 0; mean removed gives -1 | 0.00; -1.00 | lattice calculation rerun | yes |
| E-04 cell content | one vortex of each sense per moiré cell | arrow lattice 21.1 px; same-sense spacing 80-85 px = 3.8-4.0 a | L/a = 1/(2 sin 7.6°) = 3.78 | yes |
| C-01 depth of field | 4.4 nm | 4.38 nm | 2 × 1.97 pm / (0.030)² | yes |
| A-04 gradient | peak 3.0e8, mean 1.9e8 m^-1 | 2.95e8, 1.88e8 | 2π × 0.07 / 1.49 nm; × 2/π | yes |
| A-05 ratio | about 5 (to 7) | 5; 7.4 | 2e8/4e7; 2.95e8/4e7 | yes |
| D-02, D-03 correlations | -0.68; 0.65, 0.66 | -0.68; 0.65, 0.66 | script rerun | yes |

## 3. Quotations

All 39 claim texts were matched by script: 33 exact, 4 as words only (B-04, C-09, E-03, F-05), 2 not found (E-05, F-02). E-03, C-09, E-05 and F-02 were compared by hand: the differences are page breaks, line-end hyphenation and reference numbers. B-04 and F-05 (Minor) were not checked by hand.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No mismatch with the synthesis table after corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 | The two cores of one moiré cell could be two of the same sense, or each plane's own lattice is what is counted | partly ("a larger cell") | answered with evidence: vortex spacing against arrow spacing gives one core of each sense per moiré cell; Contradicted and Major kept | — |
| E-03 | As written it holds: the dominant core of each plane reverses against its surroundings (Fig. 4G-H) | no | block and summary now say so; Partially Supported and Major kept, resting on the untested u_z zero | — |
| E-05 | Abstract and p. 5 say the out-of-plane part is modelled | yes | none; p. 6 and the conclusion still call the experimental patterns signatures of skyrmion lattices | — |
| C-01 | Positions are nominal; fig. S5 and text S1 give the extent | partly | block corrected (bottom thickness) and answered; Major kept | — |
| C-03 | The relaxed model rotates through the thickness (p. 4) and movie S1 confirms | no | answered: model support, not a measurement; Major kept | — |
| C-09 | Model strain comes from single atomic planes, where a rigid superposition has none | no | verdict lowered Unsupported to Partially Supported; severity lowered Major to Minor | p. 4 and Fig. 3J-K caption (maps at the planes above and below the interface), with the sign reversal of Fig. 3C-D (C-02); the attribution stands with a caveat that projection in the experimental maps is not bounded |
| F-07 | Fig. 1 varies the twist angle and strain follows it | yes | none; polar textures at one angle only, so the headline sentence must be weakened | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 judged Contradicted, though "about one order of magnitude" is not refuted by a factor of 5 to 7 against a maximum | Partially Supported; confidence Medium | group_A, ref_22, synthesis, claims.json | A-05 | yes: Contradicted to Partially Supported (Minor) |
| 2 | C-09 did not allow for the single-plane model maps | rewritten; issue I-3 removed, former I-4 renumbered I-3 | group_C, synthesis, claims.json | C-09 | yes: Unsupported/Major to Partially Supported/Minor |
| 3 | 4-5 nm, the strain extent in the bottom membrane, was used as its thickness | 5-6 nm from Fig. 2E; distances outside the specimen restated | group_C, synthesis | C-01 | no |
| 4 | Figure caption said "H is the reverse", which misreads panel H | caption rewritten | synthesis | E-03 | no |
| 5 | E-05 described C-001 as SrTiO3 (it is BaTiO3) | corrected | group_E | E-05 | no |
| 6 | C-006 described as finding through-focal HAADF inadequate for "such interfaces" in general | narrowed to depth resolution and gap detection | group_C | C-01 | no |
| 7 | B-01 said the rigid simulation shows no weak spots | "almost none of the weak satellites" | group_B | B-01 | no |
| 8 | C-009 marked unverified with no record | identifier found, abstract read | group_F, synthesis, citations.json | F-03 | no |
| 9 | Erratum notices cited without table entries | C-010, C-011 added | citations.json, synthesis, 01 | none | no |
| 10 | F-04 (NaNbO3) listed under SrTiO3 literature | sentence reworded | synthesis | F-04 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011 (correction notices on refs. 3 and 40); only the assumption in synthesis section 6 that they do not bear on the claims.
