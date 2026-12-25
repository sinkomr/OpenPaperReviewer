# Verification log

Done in a fresh context: yes
Web access: yes (several hosts refused by network policy). Sources were checked against the copies downloaded during this run; records were looked up with scripts/verify_citations.py.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mandal et al. 2018 | none | could not open | — | stays unverified; F-03 Cannot Evaluate |
| C-009 | Li et al. 2021 | none | could not open | — | stays unverified; F-02 rests on C-007 |
| C-012 | NIST WebBook, DMAc | none | could not open | — | stays unverified; B-03 does not rest on it alone |
| C-013 | Cai et al. 2017 | none | could not open | — | stays unverified; record matches |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-010, C-011 (8 sources). C-004 is an unused number. C-012 has no DOI for a record lookup. The full author list and title of C-011 (Chan, Li, Wang, Lai) were read from the PMC page.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-04, I-1 | exponents 0.206, 0.194, 0.195; SE 0.004, 0.010, 0.023 | 0.206 (0.003) plotted heights, 0.197 (0.012) labels; 0.194 (0.010); 0.195 (0.023) | least squares of log10 MAE on log10 D, 4 points | yes, once the forward input is named |
| C-04 | 95% half-widths 0.015, 0.045, 0.10 | 0.014, 0.045, 0.099 | 4.30 x SE | yes |
| C-02, C-04 | DM slopes -0.26, -0.21, -0.11 | -0.258, -0.208, -0.114 | log10 ratios of 0.38, 0.21, 0.13, 0.10 | yes |
| C-08, I-2 | predicts 0.076 at D = 10,000 | 0.075 | fit of first three DM points (slope -0.233), extrapolated | corrected to 0.075 |
| D-03 | falls a quarter to a third per decade | 23 to 45% | 1 - ratio of adjacent bar labels | no, corrected |
| I-1 | floor of order 0.03 | 0.028 | 0.25 / 9 | yes |
| C-05 | factor of four; 8 to 25% | 3.8 to 3.9; 8 to 25% | 0.19/0.05, 0.31/0.08, 0.38/0.10; (DM - Inverse)/Inverse | yes |
| D-02 | SE of difference 0.011; total 0.318 against 0.300 | 0.0114; 0.301 | sqrt(0.02^2/10 + 0.03^2/10); 0.081 + 0.219 | yes; Fig. 5e re-read |
| D-04, I-3 | about twice the best existing spot | 1.9 to 2.0 | 0.28/0.15, 0.30/0.15 | yes |
| D-07 | 33 um | 32.7 um | 0.0253 x 75 mm3 / (pi x 4.3^2 mm2) | yes |
| D-08, I-4 | about 200 W/m2 | 200 | 0.2 x 1000 W/m2 | yes, as an assumption-laden estimate |
| A-01 | 953 per day | 953 | 384 x 1440 / 580 | yes |

Fig. 4c (bar labelled 0.18 with height 0.13), Fig. 5c,e and Fig. 6 were looked at again; the values read agree.

## 3. Quotations

All 36 claim texts were matched mechanically. 30 matched exactly; B-04 matched as words only and A-02, C-02, C-06, D-01, D-03 did not match because of line-end hyphens and a page number. All six match the layout text once hyphens, spaces and page numbers are removed. Quotations from sources recorded in citations.json were read in the downloaded copies; the C-010 quotation was only the paper's title and was replaced by a sentence from its introduction.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. After the D-04 change, block, synthesis table and claims.json agree; no other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Sec. 2.3 and 4.6 state that scattered light is not collected and correct for it | now yes | answered with evidence | — |
| C-02 | Errors fall almost linearly on log-log axes for all models (Fig. 4d) | yes | none; test set and repeats remain unreported | — |
| C-04 | The claim is about fitted values, which agree | now yes | answered with evidence | — |
| C-05 | Sec. 2.4 says "suggest" and "appears" | now yes | answered; the Introduction says "indicating" | — |
| C-06 | Sec. 2.2 and Fig. 2a show non-ideal data and Fig. 4 shows scaling on them | partly | none; noise level and test set are still missing | — |
| C-08 | A fitted law is by itself a forecasting tool | yes | none; no forecast is tested | — |
| D-02 | Sec. 2.5 says the trend is "less smooth" because of variability and holds "generally" | now yes | answered; abstract drops the qualifier | — |
| D-03 | Same passage of Sec. 2.5 | now yes | answered; variability is not measured | — |
| D-04 | The same sentence says designs did not surpass the best sample and the next names the VIS mismatch | now yes | severity lowered, Major to Minor | Sec. 2.5, paragraph "Although the inverse-designed coatings did not surpass"; abstract and Sec. 3 claim only improvement with data size, not "high fidelity", so those conclusions stand with a rewording of this sentence |
| D-08 | Sec. 2.5 calls the broadband target a demonstration of the workflow | yes | none; the title still claims radiative-cooling coatings | — |
| E-02 | Sec. 2.6 says sets "can be selected" and that many are similar | now yes | answered; the abstract states the capability without that limit | — |
| E-03 | Sec. 2.6 says the tendencies are not causal | now yes | answered; Sec. 3 still reports insight into parameter importance | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major | Minor; moved from I-3 to the minor points; I-3 retitled | group_D, 06 | D-04 | no (severity only) |
| 2 | Forward exponent described as fitted to printed values | named as fitted to plotted heights; label fit 0.197 added | group_C, 06 | C-02, C-04 | no |
| 3 | "one training run each", "not measured" stated as fact | "no repeats reported" | group_C, 06 | C-02, C-04 | no |
| 4 | "one coating per size" for Fig. 5c is not stated in the paper | "one recipe per size; number of coatings not stated" | group_D | D-02 | no |
| 5 | Per-decade fall and extrapolated MAE | 23 to 45%; 0.075 | group_C, group_D, 06 | C-08, D-03 | no |
| 6 | 11.4 um listed among marked wavelengths | removed; added that the 9.8 um mark is near the 1011 cm-1 DMAc peak of C-011 | group_B | B-03 | no |
| 7 | One paper (C-007) presented as the field's practice | reworded as an example | group_B | B-02, B-05 | no |
| 8 | Stated qualifiers in the paper not addressed | replies added to the blocks | group_B to group_E, 06 | B-05, C-04, C-05, D-02, D-03, D-04, E-02, E-03 | no |
| 9 | C-010 quotation was only a title | replaced | citations.json, ref_50 | E-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (porosity of 50% and part of the thickness range; F-03, F-02), C-009 (part of the thickness range; F-02), C-012 and C-013 (DMAc and PVDF band positions in B-03, stated there as recollection). No Critical or Contradicted finding rests on any of them.
