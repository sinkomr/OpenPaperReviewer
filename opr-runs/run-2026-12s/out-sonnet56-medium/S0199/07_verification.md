# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open among those a verdict rests on.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Shannon 1976, ionic radii | none | could not open | none | kept as unverified; used only for an aside in C-01, on which no verdict rests |

Valid: C-001, C-002, C-003, C-005, C-006 (5 sources). Records looked up with `verify_citations.py` (6 matches, including C-008's bibliographic record). Quotations were checked against the copies opened in this run (C-001 preprint, C-002, C-003, C-005) and against the Crossref record fetched again (C-006). C-006's quotation was replaced with a sentence from the same abstract that supports the spin-glass attribution directly.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 charge sum | 37 vs 38; 36.4 to 35.6 with vacancies | 37; 36.43 to 35.57 | 1 + 3 x (refined Sb + metal per f.u.) from Table S2 | yes |
| C-01 bond valences | Sb2 5.7/5.1; Sb1 5.5/4.9; Mn1, Mn2 1.8-2.0; Mn3 2.7 | 5.69-5.72/5.06-5.09; 5.46-5.54/4.86-4.93; 1.81-1.97; 2.66-2.75 (Mn3+ parameter) | symmetry orbits from Table S2 coordinates, s = exp((R0-d)/0.37) | yes |
| C-01 neutrality with Sb5+ | mean Mn 2.4 at x = 0 | 2.44 | (38 - 1 - 15)/9 | yes |
| B-01, B-02 EDS | Kagome 2.2, 2.0; Mn2 1.6, 1.5 at.% | 2.22, 1.97; 1.62, 1.54 | re-run of the digitisation on a render of Fig. 2 | yes |
| B-01 Cr at Sb columns | 1.2-1.3 at.% | 1.64, 1.56 (mean of six Sb1 positions per area) | trace read at the Sb peak positions | **no**, corrected; 1.2 is the trace minimum |
| E-07 peak alignment, Fig. S4c | within 1 pixel (0.13 K) | about 2 pixels (0.3 K) | colour-matched apex and flank fits; 6.86 px/K | **no**, corrected |
| E-07 step and arrow, Fig. 4e | 0.5 K step; 0.3 K bend | about 0.4 K step; 0.3-0.4 K bend | 13 px/K, dot spacing 5.2 px | **no**, corrected; a one-step shift cannot be excluded |
| E-01 Fig. 4a, x = 0 near 40 K | 0.8 direct, 4-5 from inverse, against 0.2-0.4 doped | 0.81; about 5; 0.22-0.41 | 0.27/0.333; 1/0.2; offsets of 0.1 per curve removed | yes |
| D-05 | R2 0.977, 0.904, 0.335 | 0.977, 0.904, 0.335 | Table 2 | yes |
| B-03 | 0.2-1.5% | 0.2-1.5% | 9x/6/25 | yes |
| E-03 | longer Mn3-Mn3 3.030 to 3.023; shorter 3.027 to 3.008 | same | Table S2 | yes |
| E-04 | r = -0.59 | -0.59 | Fig. 2b and Fig. 4b values | yes |

## 3. Quotations

All 36 claim texts were matched with `build_claims.py`. Before correction: 33 exact, 2 as words only (C-02, E-02), 1 not matched (F-02). Greek letters lost by text extraction were then restored in D-02, D-05 and E-06, which therefore now match as words only: 30 exact, 5 as words only, 1 not matched. The five were checked by hand against the layout text, where the symbols are blank or separated by a page break; F-02 differs only in that the extraction joins "well-defined". None is a Critical quotation.

## 4. Consistency

After the B-02 change, the scrutiny block, synthesis table and `claims.json` were made to agree; `validate_review.py` checks this.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-07 | The Results only say "suggesting"; the Fig. 4e arrow bends; a shift of a few tenths of a kelvin is normal for some spin glasses. | partly | wording narrowed (a one-step shift is not excluded); verdict and severity kept, since the abstract and conclusion state the state as fact and no peak temperature or second test is given | — |
| B-01 | Cr peaks sit on Kagome positions in two areas; Mn2 reads like Cr-free Sb columns; Mn3-O1 contracts across the series; p. 7 already hedges. | partly | evidence for the authors added; severity kept Major, because abstract, title and conclusion assert "pronounced" without the hedge and nothing fixes its size | — |
| B-02 | Mn2 lines read no higher than the Sb1 columns, which hold no Cr; the claim says only "no/minor". | no | verdict Unsupported to Partially Supported; severity Major to Minor | Fig. 2a (Cr trace at the Sb peaks against the PH lines) and p. 7: the narrower reading holds, B-05 rests on the refined deficit (p. 7, Table S4), and only a detection limit is missing |
| A-03 | Lattice parameter and Mn3-O1 follow loading; SEM-EDS was run. | yes, in A-02 and A-03 | none | — |
| B-06 | The vacancies and mixing are observed whatever the charges. | yes: the narrower form is stated | none | — |
| C-01 | XPS shows one component; bond-valence parameters are empirical. | yes: both Sb parameter sets give about 5; XPS has no references | none | — |
| D-01 | "suggests" is hedged and the crystal-field argument is sound. | yes (D-02 Supported) | none; Conclusion names the factors "most crucial" | — |
| D-03 | Sb2-O1 is rigid across doping, unlike Mn3-O. | yes: the paper puts the larger Mn3+ on Sb2 | none | — |
| D-06 | The sentence says "suggests"; R2 = 0.98. | yes (D-05) | none | — |
| E-01 | "Similar behaviors" means the same features and Curie-Weiss form; the scale factor is printed. | yes | none; the size of the change and the panel disagreement are not disclosed | — |
| E-08 | The Debye curve follows the high-temperature data; the wording is "potentially". | partly | none; the ranking and the spin-glass support still depend on an untested background | — |
| F-01, F-02 | The conclusion says only "further guidance". | yes | none; the abstract says "establish" and "providing" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Cr at Sb columns misread (1.2-1.3 for 1.5-1.7 at.%), and the background argument built on it ("ratio near 3") | value and argument replaced | group_B, synthesis I-3 | B-01, B-02 | B-02: Unsupported/Major to Partially Supported/Minor; B-01 unchanged |
| 2 | AC peak alignment and step stated too tightly | 0.3 K alignment, 0.4 K step; a one-step shift not excluded | group_E, synthesis summary, I-1 and limits, methods | E-07 | no |
| 3 | C-006 quotation did not itself support "spin glass" | quotation replaced | citations.json, ref_51 | F-03 | no |
| 4 | Greek symbols missing from three claim texts | restored | registry, group_D, group_E, claims.json | D-02, D-05, E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Sb3+ and Sb5+ radii in the alternatives of C-01; no verdict rests on it).
