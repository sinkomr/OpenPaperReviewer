# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex abstracts and Crossref/arXiv records; some publisher and repository hosts refused, as listed in `04_references/`)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | McWhan et al. 1973 | abstract | error | unsupported | Patched: the abstract gives suppression of the insulating phase by Ti3+, not a lowering by oxygen excess. Statements in D-03 and H-01 narrowed; status corrected |
| C-011 | Surikov et al. 2021 | metadata | could not open | — | Stays unverified; used only as a marked hypothesis (F-04, I-7) |
| C-012 | Li et al. 2009 | metadata | could not open | — | Stays unverified; E-04 remains Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-010 (7 sources). `verify_citations.py`: 10 of 10 records match. C-008's quotation was replaced by one from the same abstract that supports the statement it carries in A-02. C-001 to C-004 quotations or values were searched for in the texts read in Phase 4; abstracts of C-005, C-007, C-008 and C-010 were re-read. No Critical finding rests on an outside source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02: orange curve at 127 K; crossing of limit | ≈90 Ω; ≈143 K | 80–90 Ω; ≈140–143 K | embedded image of Fig. 11 | yes |
| D-06: #40 heating and cooling coincide | 110–245 K | split at ≈100–155 K and above ≈245 K; coincide ≈160–240 K | pixel columns and enlargements of Fig. 12, e.g. 3.3e6/2.7e6 Ω at 120 K, 7.3e3/6.0e3 Ω at 280 K | **no** |
| D-06: #29 differs on one cooling sweep only | one sweep | heating above cooling also at 60–150 K and slightly elsewhere | 4.6e4/2.7e4 Ω at 120 K; 1.4e3/1.0e3 Ω at 180 K | **no** |
| C-02 | 3 and 7.5 Ω m; 30–75 × target | 3, 7.5; 30, 75 | 30×0.1; 30×(1e-4/4e-4 m); ÷0.1 | yes |
| C-10, I-5 (old) | five composites 3e6–2e7 between ~95 K and RT | same ratios, but from each curve's lowest temperature (78–94 K); yellow at 95 K is ~5e5 | 1.2e6/0.23; 9e5/0.3; 4e7/2.3; 3e8/33; 7e8/230 | range yes, temperature no |
| F-02 | latent heat 11 J/g, ~2.6 × sensible heat over 10 K | 11.0; 2.6 | 1650/149.88; 11.0/(10×0.42) | yes |
| F-02: excess over baseline | 7–13% | ≈5–9% | 463 mJ/g K against ≈425–440 continued from below 140 K | **no** |
| F-04 sanity | 112 J/mol K vs 125 | 112.4; 124.7 | 0.75×149.88; 15×8.314 | yes |
| F-03 | exponents 2.2, 2.3, 2.0; 840 mJ/g K | 2.19, 2.31, 1.99; 842 | log ratios; 8×(93/19.7)^3 | yes |
| G-01 | 40 J; 0.65 J; 60× | 40; 0.65; 61.5 | ½LI²; 80/1.3 | yes |
| G-02 | 8.7 decades | 8.67 | log10(6.5e-4/1.4e-12) | yes |
| E-01 summary | 10²–10³ above the line | 230 and 6700 × | 7e3/30; 2e5/30 | **no** |

## 3. Quotations

All 49 claim texts were matched against the paper text: 47 exact. A-05 and C-05 are not matched because each spans a page break; both checked by hand and verbatim (pp. 4–5 and 9–10). The quoted phrases in the Critical and Major findings of the synthesis were checked against the paper text.

## 4. Consistency

`build_claims.py` found no difference between blocks and registry. The synthesis table was updated for the changes below; Appendix B gave C-004 the year 2024 (record: 2025). `claims.json` is rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | 127 K is where the batch crosses the acceptance line; its curve is just not plotted | yes, I-1 hypothesis | none | — |
| D-03 (Critical) | Even without 127 K, further samples show the trend | yes: no data for them (D-04), #37 steps where V2O3 does | none | — |
| D-04 | Stated as a summary of batches | yes: no batch, composition or temperature given | none | — |
| A-07 | §4.3 refines the window ("lower part"), it does not contradict it; 146–201 K is near the 200 K of §1.2 | partly | answered: wording of A-07 and I-2 corrected ("fails to protect" was too strong); headline rule keeps Major | — |
| H-01 | Targets are research directions; V8O15 is called the upper edge; current-sharing temperature depends on operating point | partly | wording corrected; confidence High to Medium; headline rule keeps Major | — |
| A-08, H-02 | The modelling exists and will be reported | yes: not shown, and H-02 rests on it | none | — |
| B-04 | Refinements were done on recent batches | yes: §2.3 says minor fraction; no data (Fig. 6 checked) | none | — |
| C-01 | "Robust" means the transition temperature, which five curves share | yes, narrower form stated | none | — |
| C-02 | A screening line, not the design target | yes, in Alternatives | none | — |
| C-03, C-04, C-05 | Observed and stated in text | yes: no data, and repeated in §5 | none | — |
| D-06 | All three do read higher on warming somewhere | no; the review's reading of #40 and #29 was wrong | evidence corrected; confidence High to Medium; headline rule keeps Major | — |
| D-07 | Hedged ("more likely"); no sensor offset at ENEA | yes: no rate or dwell test | none | — |
| D-05 (was Major) | The step in #37 is one of the minority MIT-active phases the sentence names | no | severity lowered to Minor | §3.2 "consistent with minority MIT-active phases", with §2.3 listing V2O3 among them: every conclusion stands with the step noted |
| C-10 (was Contradicted, Major) | About 300 is the specimen of the best recipe, 1.5:1 | no | verdict to Partially Supported, severity Minor, confidence Medium | §2.5 "a V2O3:epoxy weight ratio of 1.5:1 performed best" and the Fig. 11 legend; §4.3's targets (contrast, TMIT) come from parametric runs, so naming the specimen leaves them standing |
| F-02 (was Major) | No result in the paper uses the measured cp yet, and §5 does not repeat the 5% | no | severity lowered to Minor | §4.1 "Propagating the measured data into the model is the next step"; §5 reports only the difference from the input |
| F-04 | The measured data stand; the input is the authors' own file | yes: factor and input not shown | none; headline rule | — |
| G-01 | §4.2 says the case shows the mechanism qualitatively, and SI current is non-zero | yes: the amount is not shown and there is no reference run | none; headline rule | — |
| G-04 | Labelled first results, reported separately | yes: listed in §5 without data | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | #40 said to coincide over 110–245 K and #29 to differ on one sweep only; both misread | Restated from Fig. 12; figure caption rewritten | group_D, 06, 00 | D-06 (also §1, §2 of synthesis) | no (confidence) |
| 2 | C-10 judged without the §2.5 best-recipe passage | Re-judged; old Major finding I-5 removed to minor points; later findings renumbered | group_C, 06 | C-10 | yes |
| 3 | D-05 severity | Lowered | group_D, 06 | D-05 | no |
| 4 | F-02 severity; excess 7–13% | Lowered; 5–9%; latent heat moved from I-7 to minor points | group_F, 06 | F-02 | no |
| 5 | "Already fails to protect" overstated §4.3 | Restated with the paper's numbers | group_A, group_H, 06 | A-07, H-01 | no (H-01 confidence) |
| 6 | C-005 credited with oxygen-excess and temperature-lowering statements | Narrowed | group_D, group_H, ref_32, citations.json, 06 | D-02, D-03, H-01 | no |
| 7 | G-01 called the model adiabatic, which the paper does not say | Removed | group_G | G-01 | no |
| 8 | "No transition" count in I-3 omitted the second curve without a step | Added | 06 | C-01 | no |
| 9 | E-01 summary range; A-06 did not say a preprint was read; C-004 year | Fixed | group_E, group_A, 06 | E-01, A-06 | no |

Final sweep: C-005 was marked corrected, not removed; its remaining uses are the narrowed ones. No source marked as an error is used for the statement in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the hypothesis that an electronic specific heat was used as the total, F-04 and I-7); C-012 (the V3O7 Néel-ordering attribution, E-04, Cannot Evaluate). Several of the paper's references were not identified or not read, as listed in the synthesis limits.
