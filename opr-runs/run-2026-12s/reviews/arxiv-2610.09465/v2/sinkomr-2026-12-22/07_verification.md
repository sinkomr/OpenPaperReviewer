# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review files and the sources fetched earlier, not the reasoning that produced them)
Web access: yes, partial (several publisher and repository hosts blocked)

## 1. Sources

Record lookup (verify_citations.py, final run): 15 records match; C-019 is not held by the registry queried (a Zenodo dataset). Quotations of opened sources were compared with the fetched full texts (C-005, C-009, C-010) or with the abstract returned by OpenAlex in this phase (C-003, C-004, C-006, C-013, C-015). For C-007, C-008 and C-014 the record was rechecked and the quotation recorded in Phase 4 or in the table was accepted.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Karapetyan et al. | full_text | error | unsupported (recorded quotation covered only the optimization, not roughness or simulation); reference year did not match the record | quotation replaced, year fixed; the text supports the statements; status left confirmed because the source was never misdescribed in the findings |
| C-005 | Cao et al., as cited in Methods Topic 1 | full_text | error | unsupported (for "sensitivity to fixed settings") | statement narrowed to repeated trials from random starts; the A-02 use stands |
| C-012 | Potapov | metadata | could not open | none | stays unverified; no finding rests on it |
| C-016 | Mayer et al. | metadata | could not open | none | stays unverified |
| C-017 | Uzuhashi and Ohkubo | metadata | could not open | none | stays unverified |
| C-018 | Mkhoyan et al. (paper's [55]) | metadata | could not open | none | entry was missing; added |
| C-019 | Karapetyan dataset (paper's [30]) | metadata | could not open | none | entry was missing; added |

Valid: C-003, C-004, C-006, C-007, C-008, C-009, C-013, C-014, C-015 (subject only) (9 sources).

C-010 and C-005 are marked confirmed in `citations.json`: the errors were in the recorded quotation, the year string and one clause of the methods file, all repaired here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 offsets | 17, 15, 10% | 16.8, 14.6, 9.9% | 1 - 23.2/27.9, 24.5/28.7, 26.5/29.4 | yes |
| C-02 rises | 3.3 vs 1.5 nm, factor 2.2 | same | 26.5-23.2; 29.4-27.9; 3.3/1.5 | yes |
| C-02 ratios | 0.83, 0.85, 0.90 | 0.832, 0.854, 0.901 | t*/EELS | yes |
| C-04 | 2% | 2.0% | 0.4/20 | yes |
| D-04, I-2 | 5.3 nm | 5.3 | 3.2 + (28.7-24.5)/2 | yes |
| D-04 | sigma 30 A, FWHM 70 A | 29.7, 69.8 | 76/2.563; x 2.355 | yes (conditional on the width being all depth response) |
| D-04 literature | 5.6 nm | 5.6 | 2 x 2.51 pm / 0.030^2 | yes |
| D-08 | 0.28 nm | 0.28 | Table S4: 26.58-26.30; 8 kV 0.22 | yes |
| A-03 | about 1% or less | 0.6% | 0.98^-0.3 | yes |
| B-04 | 0.7% | 0.69% | 1.7/245 | yes |
| D-07 | 1.96%, 15.7% | same | 2/102, 16/102 | yes |
| D-09 | "variation about half a slice or less" | 0.10 nm variation; values 0.47-0.49 slice | 0.68-0.58; 0.58/1.23, 0.63/1.28, 0.68/1.46 | no; corrected |

Figure values behind Major findings were re-read at 300 dpi: Fig. 3d (27.9, 28.7, 29.4 consistent with the curve), Fig. 6, Fig. S6b (76 A at N=20), Fig. S10a (lattice visible in outer 2 kV slices, not at 5 or 8 kV), Table S4.

## 3. Quotations

All 33 claim texts matched by script: 30 exact, D-03 as words only, D-08 and D-10 not found. D-08 and D-10 were checked by hand and are verbatim (line-break hyphens "amorphous-layer", "cross-sectional"). D-03 is verbatim apart from symbols. The paper quotations used in I-1 to I-2 and D-10 are verbatim.

## 4. Consistency

The D-10 summary said the 2 kV value was about three times "two" plotted values while the synthesis said "three of four" (three of four is correct). After corrections `claims.json` was rebuilt from the registry and blocks; the synthesis table was updated to match (only D-10 changed).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | "Similar variation" means the same spatial trend; EELS absolute scale is uncertain | yes: a scale or constant offset cannot change 3.3 nm into 1.5 nm | none | — |
| C-03 | Sec. 4 and 5 qualify t* by model and EELS systematics | partly | reply added to the block; stays Major: neither the slope mismatch nor the missing known-truth test is covered | — |
| C-04 | Same growth conditions with RHEED monitoring; 49-50 unit cells measured | yes: different film, no uncertainty, one measurement | none | — |
| D-02 | Interfaces come from column profiles, not from how the outer slices look | yes: the claim is about the slices and the capability they show | none | — |
| D-04 | Four criteria agree; Sec. 3.2 and Sec. 4 state definitional and blurring caveats | partly | reply added; stays Major: abstract and conclusions quote 0.1 nm values without them | — |
| D-09 | The roughness is defined operationally as an RMS of fitted positions | yes: Sec. 5 presents it as interface roughness with no noise floor | none | — |
| D-10 | The claim is qualitative; literature values themselves differ by factors of 3 or more; the paper states the definition difference and the 30 kV deviation | no | verdict Partially Supported to Supported, severity Major to none | Sec. 3.2, comparison paragraphs (p. 13); Fig. 6 (p. 29): 3.2 nm at 2 kV lies between the plotted amorphous (1-3 nm) and total-damage (7 nm) values, 5 and 8 kV fall within or on them, and 30 kV is stated as the largest deviation. "Agreeing reasonably" therefore stands; the 2 kV offset is kept as a note and the validity of the values is judged in D-04 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-10 rated Major although the claim as worded holds | re-rated; issue I-3 removed, caveat moved to section 4 | group_D, synthesis, claims.json | D-10 | yes |
| 2 | Single-column transition width presented as the reconstruction's depth response | reworded as transition width, with what it contains; noted as 2 kV only | group_D, methods, synthesis | D-04, I-2 | no |
| 3 | D-09 said the variation in roughness was about half a slice | corrected to the values being about half a slice | group_D | D-09 | no |
| 4 | Defence replies for C-03 and D-04 not stated | added | group_C, group_D, synthesis | C-03, D-04 | no |
| 5 | C-010 quotation and year; C-005 clause in methods | replaced and narrowed | citations.json, methods | methods, D-09 | no |
| 6 | [55] and [30] mentioned without table entries | C-018, C-019 added | citations.json, synthesis | E-01 | no |
| 7 | "et al. et al." in the sources table | fixed | synthesis, citations.json | none | no |
| 8 | "2.3 nm area" | "2.3 x 2.3 nm2 area" | synthesis | I-2 | no |

Final sweep: no source is marked as removed, and no phase file still carries the narrowed C-005 clause or an outside-source statement found in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (paper's mean-free-path support, triage only), C-016 and C-017 (plotted literature values in D-10, which keeps Medium confidence), C-018 (paper's [55], named in E-01), C-019 (record check only). None carries a Critical or Major finding.

Not checked: the Zenodo deposit, the published Ultramicroscopy version, and the full texts of [17], [22], [24] and [55].
