# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by scripts/verify_citations.py; sources read from copies downloaded from arXiv)

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). All seven records match the arXiv registry; each supporting quotation was found in the downloaded preprint. The journal DOI given for Ref. [17] (10.1103/dt26-56xc) matches its record. Published versions were not opened. Paper references mentioned only as unread ([13], [19], [20], [28], [29]) and the erratum noted in the record check of Ref. [34] carry no statement of this review and have no entry.

The citation-verification line was changed from partial to all: every outside source the review relies on is confirmed.

## 2. Numbers

Vector data were re-extracted from pages 4 and 10 of the PDF.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-1: ν/T, nine temperatures | 0.79 … 0.009 | same | low-field slope of Fig. S3 points (\|B\| ≤ 0.02 T) / T: 4.71, 7.49, 17.2, 25.7, 38.9, 31.9, 17.3, 9.6, 2.7 | yes |
| E-05: measured / (283 µe/6960 K) | 0.22-3.8 | 0.22-3.79 | e.g. 0.75/(283×4.87/6960) = 3.8; 0.009/(283×1.0/6960) = 0.22 | yes |
| E-06: five stars of Fig. 3e | ν/T 0.39-0.58; not identified | ν/T 0.39-0.58; x×6960 K = 10.4, 8.1, 6.9, 6.9, 4.6 T^-1 (µe at 6-51.9 K); 1.1-3.0 × the line | marker centres against the log axes | values yes; identification added |
| E-06: "the other data fall well off" | off the line | no: 102.6-302.6 K are 2.6, 1.0, 0.58, 0.22 × the line | as above | **no** |
| E-07: open/filled displacement | 3e4 to 1.7e5 | 3.1e4 to 1.7e5 | pairs at equal height | yes |
| E-07: "consistent with µe in cm²/Vs" | one unit factor | ratios differ 5.5-fold; no single factor | as above | **no** |
| E-07: corrected distance from line | factor 7-30 | about 6-25 | 283×µe/EF,e (290 K) over star ν/T | adjusted |
| D-05: electron term at 9 T | ≈0.36 µV/K | 0.34-0.36 | Se µe B/(1+(µe B)²) | yes |
| D-05: measured at 9 T | 0.74, 2.3, 4.2, 6.9 | 0.74, 2.33, 4.16, 6.92 | Fig. 3b markers | yes |
| D-05: 202.6 K, 1 T (added) | — | 2.5 of 5.3 µV/K | 6.2×2/5 | — |
| D-06: maxima | 1.0, 2.0 T | 0.99, 2.0 T | Fig. 3b markers | yes |
| B-05: degenerate hole thermopower | 2.5, 4.9 µV/K | 2.1, 4.2 µV/K | 283.5 µV/K × T/6960 K | **no** |
| C-02: B/(eρyx) | 5.1e20, 7.7e20 cm^-3 | same | 3.5 T/(e × 4.25 µΩcm); 9 T/(e × 7.3 µΩcm) | yes |
| C-02: fitted ρxx | 73, 181 µΩcm | 73, 175-181 (depends on the nh read off Fig. 2e) | 1/(e Σnµ) | yes |
| C-02: ρyx/ρxx² | 2500, 580 S/cm | about 2630, 580 | with ρxx = 40, 112 µΩcm | yes |
| E-03: EF at 1e16 cm^-3 | 0.17 meV × me/m* | 0.169 | ħ²(3π²n)^(2/3)/2m | yes |
| E-04: TF, EF | 6500 K, 0.56 eV | 6550 K, 0.56 eV | π² n kB/2γ with 81.2 Å³ per formula unit | yes |
| B-02: σe/σh | 0.008-0.042 | 0.008-0.042 | Fig. 2e,f | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's reading-order text by scripts/build_claims.py: 22 exactly, 5 as words only (A-01, B-03, B-04, C-02, E-05), 5 not found (A-02, D-04, D-06, D-08, E-03). The ten were compared by eye with the text: the differences are symbols, superscripts, a line-break hyphen (A-02) and passages split by a page or column break; no wording error was found. Source quotations were matched against the preprints (C-002 differs only by a space the extraction puts inside "Au2Bi").

## 4. Consistency

claims.json is built from the registry and the verdict blocks. Verdict, severity, confidence and the group counts were brought into line in the synthesis table after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | The summary claims only that the field dependence follows the small pocket's mobility, and fixed-mobility fits reproduce the low-field data | partly | verdict Contradicted to Partially Supported; severity Critical to Major | Summary, p. 5, and Fig. S3: below about 100 K the low-field peak follows µe with one free amplitude, so a narrower form of the headline claim stands. The high-field and high-T findings remain |
| E-05 | Eq. (5) is approximate; all nine values are within a factor of about 5 of the line | no | answered with evidence; confidence High to Medium; Critical kept | Not answering: closeness in size at a chosen EF,tot shows no dependence on µe, which is what the claim states |
| E-02 | "Within a factor of order unity" (S14) | yes | none | — |
| E-09 | Note 2 says the cancellation "is not a generic identity" | yes | none | — |
| E-06 | The five plotted points lie near the line | no | verdict Contradicted to Partially Supported; confidence Medium; Major kept | Fig. 3e: the plotted points are 1.1-3 × the line |
| E-07 | A correct replot still deviates | partly | severity Major to Minor | Text p. 5 and the EF,e of Note 2: replotted points stay about a decade off, so the stated conclusion stands and only the figure needs correcting |
| E-03 | Fig. 1b shows the band dipping tens of meV below EF | no | verdict Unsupported to Partially Supported; Major kept | Fig. 1b inset supports the order of magnitude for the calculated band, not for the fitted pocket |
| D-08 | The assignment does not rest on Fig. 3d alone | no | severity Major to Minor | Fig. S3 and Note 3: fits with Hall µe fixed test the width independently, so the assignment below 100 K stands without Fig. 3d |
| D-06 | "µeB ∼ 1" is an order-of-magnitude condition | yes (holds to 102.6 K) | none | — |
| D-09 | A sharp odd-in-field peak following µ is ordinary Nernst response | yes | none | — |
| C-02 | The abstract gives only orders of magnitude | partly | none: a factor of 2 in nh keeps the order, but the unexplained σxy conversion (factor 4-7) leaves ne and nh unsecured | — |
| B-05 | Two-band weighting and a sign change | yes | numbers corrected | — |
| E-04 | Order of magnitude of EF,h is plausible | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the temperatures omitted from Fig. 3e fall well off the line; they are within a factor of about 5 of it | Rewritten; stars identified as 6-51.9 K from their positions | group_E, synthesis | E-05, E-06 | E-06: Contradicted to Partially Supported |
| 2 | Inferred a unit error (cm²/Vs) for the open stars that the displacement ratios do not fit | Inference dropped | group_E, synthesis | E-07 | no; severity Major to Minor |
| 3 | Missed that Fig. 1b bears on EF,e; called it an assumption with no support | Rewritten | group_E, synthesis | E-03, E-02 | E-03: Unsupported to Partially Supported |
| 4 | D-05 rated Critical although the review itself states a narrower form that stands | Re-rated | group_D, synthesis | D-05 | Contradicted to Partially Supported, Critical to Major |
| 5 | Degenerate thermopower 2.5 and 4.9 µV/K, "about twice" | 2.1 and 4.2 µV/K, nearly three times | group_B, synthesis | B-05 | no |
| 6 | D-08 rated Major | Minor | group_D, synthesis | D-08 | no; severity only |
| 7 | Citation verification recorded as partial | all | synthesis, run.json | — | no |
| 8 | Ref. [22] value located in Fig. 4b | Fig. 3b of the preprint | ref_22 | D-04 | no |
| 9 | "About four decades" for the misplaced stars | Three to four | synthesis, 05_methods | E-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Findings that use a source rest on its preprint.
