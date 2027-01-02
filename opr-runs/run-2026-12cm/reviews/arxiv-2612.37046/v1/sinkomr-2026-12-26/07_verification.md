# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Record lookup: 5 match; C-003 differs only in year (arXiv deposit 2016, journal citation 2015). Quotations were checked against the downloaded texts (C-001, C-002 and C-004 by words and by eye, because of two-column layout; C-003 and C-005 exactly); C-006's was checked against the OpenAlex abstract. C-001, C-003, C-005 are preprints and C-002 an author manuscript; published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06, I-1 angles from counts | 27°, 73° | 27.2°, 72.7° | arctan√(165/625), arctan√(775/75) | yes |
| A-06 background bound (added) | 76° | 76.2° | arctan√((775−30)/(75−30)) | yes |
| A-08 domain mixture | about 20% | 21% | tan² 27° = 0.26; 0.26/1.26 | yes |
| B-05 predicted excess | 1.13 | 1.126 | cos² 19° / cos² 27° | yes |
| B-05 one-sided rotation | 6° against 9° | 6.3°, 8.8° | sin² φ = sin² 27° × 1.46; mirror inversion gives 35.8° | yes |
| B-06 Eq. S4 test | 22° printed, 32° derived | same | re-derived from S1–S3 | yes |
| C-03 equilibrium angles | 47.5°, 79° | 47.5°, 79.2° | tan 2φ = sin 54° / (cos 54° − B/0.1515 T) | yes |
| C-03 amplitude ratio | 5–10 times | about 2 and 8 times | model residual about the moving minimum, extrapolated to t = 0: 2.6° and 0.16°, against Ω0 6.0 and 1.3 | **no, corrected** |
| C-06 B² form | 61.8°, 84° | 61.8°, 84.1° | anchored at the 0.05 T angle | yes |
| C-01 frequency ratio | 1.6 | 1.60 (data 1.64) | √2.55; 12.1/7.4 | yes |
| A-05 intensity sum | 790–890 | 790–890 | six pairs of Fig. 1C counts | yes |
| A-10 scale error | about 3° | 2.9° | 0.1 × sin 45° cos 45° rad | yes |
| B-10 period at 0 T | about 125 ps | about 140 ps | minima of Fig. 3A | no, corrected |

The K chosen for the model integration is the reviewer's (7.4 GHz at zero field).

## 3. Quotations

All 34 claim texts were matched mechanically against the paper's text: 34 exact.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The abstract says only "metamagnetic transition"; Fig. 1C shows one, and ref. 24 moves [110] moments at this scale | partly | kept (the paper means a spin-flop, p. 5); reply added | — |
| A-04 | 0.1 T is the reorientation scale for field along the easy axis | partly | severity lowered; confidence lowered | Fig. 1C (p. 4) and p. 5 give the field scale from the paper's own data, so correcting the cited number leaves the conclusions as they stand; the transition type is carried by A-02 and A-06 |
| A-06 | "Approach" is hedged; background or a minority domain keeps the angle below 90° | partly | answered with the pumped residual signal; confidence Medium | — |
| A-07 | A two-fold term is a local approximation, as in ref. 14 | yes, A-07 block | none | — |
| A-08 | p. 3 says "nearly parallel"; unequal spots or mixed domains could produce the 27° | partly | confidence lowered to Medium; reply added | — |
| B-05 | The assumptions are stated in Supplementary Discussion 3 | yes | none: stated, but their uncertainty is not carried into the angles | — |
| C-01, C-03 | The model is called minimal and aims at trends | partly | amplitude ratio corrected; reply added; severity kept | — |
| C-06 | The term is "effective" and B0 absorbs the constants | yes: no constant turns a B² dependence into a linear one | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Model amplitude compared as half-amplitude against the fitted envelope Ω0 ("five to ten times") | about 2.6° and 0.16° against 6.0 and 1.3 | group_C.md, 06_synthesis.md, claims.json | C-03 | no |
| 2 | "27° from [100] is 18° from [110]": the extraction sets Ψ = 0, so φ is measured from the scattering plane and this does not follow | sentence removed | group_A.md, 06_synthesis.md | A-08 | no |
| 3 | A-04 rated Major | Minor, confidence Medium; moved to Minor points | group_A.md, 06_synthesis.md, claims.json | A-04 | severity |
| 4 | A-06, A-08 rated High confidence although unequal spots or domain mixture could matter | Medium | group_A.md, 06_synthesis.md, claims.json | A-06, A-08 | confidence |
| 5 | Ref. 24's [110] domain flip, which favours the authors, was not set against I-1 | added | group_A.md, 06_synthesis.md | A-02 | no |
| 6 | C-01 listed as blocked by C-06 although it also fails on other grounds | block line removed (dependency kept) | group_C.md, claims.json | C-01 | no |
| 7 | Zero-field period read as 125 ps | 140 ps | group_B.md | B-10 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
