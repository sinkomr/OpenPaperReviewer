# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error. The sources below could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Kim and Joe (1989) | metadata | could not open | — | stays unverified; E-02 stays Cannot Evaluate |
| C-011 | Shahani et al. (2017) | metadata | could not open | — | stays unverified; E-03 stays Cannot Evaluate |
| C-012 | Torabizadeh et al. (2019) | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-001 to C-009 (9 sources). C-001 to C-005: recorded quotations matched mechanically against the downloaded texts; C-001 Table 1 values re-read. C-006 to C-009: abstracts read in this phase (C-006 quotation replaced, since the earlier one was only the title words; C-007 to C-009 had no quotation). The record lookup matched all 12 records (C-009: the reference text omits the record's subtitle).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | H = 4.0 mm (PDMS) | 4.0 mm | 1.40/0.35; pristine end 2.0/0.50; figure re-read | yes |
| B-03 | pristine area 0.21 ± 0.01 kJ/m² | 0.20 to 0.21 | pixel digitisation of the blue curve to 1.40 mm: 0.198 (curve partly hidden, biased low) | yes |
| B-03 | Eq. (18): 0.256 and 0.205 | 0.256, 0.205 | H·2·284.5 kPa·(ln 1.35)² | yes |
| B-03 basis (B-02) | Ecoflex 0.73, Mold Star 3.24 | 0.72, 3.34 | same digitisation; Mold Star range widened to 3.24 to 3.34 in the synthesis | yes |
| B-03 (added in this phase) | Eq. (19), PDMS: 0.18 kJ/m², 14 % below 0.21 | 0.18, -13.6 % | 4 mm·224 kPa·1.35/2·ln 1.35 = 181.5 J/m² | yes |
| C-10 | α used = 2.33, 2.71 | 2.28 to 2.30, 2.67 to 2.72 | λc^α = (r+1)/(r-1), r = plotted method (4)/(3) | yes |
| C-10 | shift -13 to -15 % | -12.6, -15.0 % | 2.71/3.10 - 1; 2.71/3.19 - 1 | yes |
| D-02 | 4.39 kJ/m², +31 to +35 % | 4.47, +34 to +38 % | Eq. (11): 4 mm·2·143.3 kPa/3.19²·(3.22^3.19 + 3.22^-3.19 - 2) | no, corrected |
| C-04 | same-notch gap about 21 % | 19.6 % | 85.1/105.9 - 1 | no, corrected |
| C-08 | truncation 4 to 9 % | 3 to 6 % | α²ε²/12 = 3.0 to 6.8 % of the leading term, as a fraction of the total 2.9 to 6.3 % | no, corrected |
| A-05 | 4.7 % and 9.4 % | 4.7, 9.4 % | α²ε²/12, α²ε²/6 at α = 2.5, ε = 0.300 | yes |
| A-07 | 0.25; below 0.01 | 0.25; 0.002 to 0.005 | λ^(-2α) | yes |

## 3. Quotations

All 30 claim texts were matched against the paper's text by script: 29 exact, 1 (D-02) as words only, because a page break and page number fall inside it; checked by hand, verbatim. A search of quoted strings in the phase files found one non-verbatim phrase in the synthesis that was a paraphrase in quotation marks (A-05); it was reworded.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` (rebuilt from the blocks) agree after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | All results are reported relative to the reference; H cancels | partly | severity lowered Major to Minor | Fig. 3 and caption (p. 8), Abstract, Conclusion (p. 9): the conclusions are percentage deviations. With H = 4 mm throughout, Fig. S1 reproduces the plotted PDMS deviations, so only the stated dimension or axis needs correcting |
| B-03 | The absolute PDMS value supports no conclusion | partly | severity lowered Major to Minor; verdict kept | Same passages; 0.265 appears only in the Fig. 3 caption. Every conclusion stands after the value or Fig. S1 is corrected |
| C-10 | α is disclosed as needed and may come from other tests or a slope; the fitted α comes from the notched specimen, so no pristine specimen is used; the sentence is only about μ | partly | severity lowered Major to Minor; verdict kept | p. 4 after Eq. (13) and Table S1 text (p. 11). The Conclusion sentence holds algebraically and the single-specimen bounds (C-04, C-05) stand; what is missing is a statement of which α was used |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01, B-03 rated above what the rubric's severity tests give | Major to Minor | group_B, synthesis, claims.json | B-01, B-03 | no |
| 2 | C-10 rated Major; the block and synthesis also did not say the fitted α comes from the notched specimen ("not shown as a practical single-specimen route" was wrong) | Major to Minor; text corrected | group_C, synthesis, claims.json | C-10 | no |
| 3 | D-02 recomputation arithmetic | 4.47 kJ/m², +34 to +38 % | group_D | D-02 | no |
| 4 | C-04 same-notch gap | 14 to 20 % | group_C | C-04 | no |
| 5 | C-08 truncation size | 3 to 6 % | group_C | C-08 | no |
| 6 | C-006 quotation was title words; C-007 to C-009 not opened | abstracts read and quoted; C-007 to C-009 now confirmed | citations.json, ref_3, synthesis | E-01 | no |
| 7 | Paraphrase in quotation marks | reworded | synthesis | A-05 | no |
| 8 | With no Major finding, the two issue headings no longer belonged under section 3 | moved to section 4 | synthesis | B-01, B-03, C-10 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (E-02: Kim and Joe's method), C-011 (E-03: Shahani et al.'s geometric factor), C-012 (cited only as background on crack length). No Critical or Major finding and no Contradicted verdict rests on them.
