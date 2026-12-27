# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012 (11 sources).

How they were checked: the record lookup (`verify_citations.py`) matched ten records; the lookup for C-009 first returned HTTP 429 and matched on a retry. Recorded quotations were matched against the copies fetched in this run. C-001 is a transliteration of formulas in the page markup and was compared by eye; C-005 differs from the text extraction only by a line break and symbols, also compared by eye. C-006, C-007, C-008, C-011 and C-012 stand at abstract level. C-004's quotation was lengthened so that it says what the source measured (phonons by Raman).

## 2. Numbers

Figure values were read from the embedded images of Figs. 1, 3 and 7.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06 | lines imply Mx/Mz ≈ 0.61 | 0.61 | r/s = 0.1310/0.0902 = 1.452 = 2√(1+x²)/(1+x) | yes |
| D-06 | peaks give x = 0.29 | 0.29 | r/s = 0.134/0.083 = 1.614 | yes, at ΔCO/U = 6% and in the P sweep |
| D-06 | inversion misses by a factor of two | 0.65 at ΔCO = 0 | r/s = 0.120/0.083 = 1.446 | no: holds only where ΔCO ≠ 0 in the panels shown; corrected |
| D-07 | 40.4 meV gives 0.15 | 0.152 | r/s = 40.4/23 = 1.757 | yes |
| D-07 | 37.5 meV gives 0.27 | 0.271 | r/s = 37.5/23 = 1.630 | yes |
| D-07 | ratio ≥ 0.25 for equal-sign spin densities | 0.25 | Eqs. (4), (A3): (nx + nz/4)/(nz + nx/4) at nx = 0 | yes |
| C-02, D-01 | peaks rise 26-27% | 26.5%, 26.9% | 0.105/0.083; 0.170/0.134 | yes |
| D-02 | B2g/TSDW 2.35 to 2.45 | 2.34 to about 2.45 | Fig. 3(d); 0.083/0.0355 = 2.34 | yes |
| C-09 | factor 4 in intensity | 4 | (1,±1,0) difference gives 4∂xy = 4 × unit-vector form; (100)−(010) gives 2 × the unit-vector form; (4/2)² | yes |
| C-07 | scale rises 22% | 22% | 0.090/0.074 | yes |
| D-04 | measured ratio 0.57-0.61; 0.58 | 0.57, 0.61, 0.58 | 23/40.4; 23/37.5; 47/81 | yes |
| C-12 | difference grows 0.051 to 0.065 | same | 0.134−0.083; 0.170−0.105 | yes |
| C-01 (before correction) | B1g nearly unchanged | 6% curve 5-9% above 0% except about 0.10-0.13 | Fig. 3(e) crop and pixel values | no: corrected |
| B-03 (before correction) | charge difference falls, "contradicted" | falls, but with a kink at TSDW | slopes ≈0.036/0.048 (0 GPa), ≈0.03/0.07 (1.4 GPa) below/above | partly: corrected |

## 3. Quotations

All 39 claim texts were compared with `paper_raw.txt` by `build_claims.py`: 32 exact, 1 as words only (C-04), 6 not found by the plain match (A-02, B-05, B-07, C-05, C-11, C-12). The seven were read against the extracted text and are verbatim apart from symbols, hyphenation and line breaks.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis appendix was updated for B-03, B-04, C-01, C-13, D-07, D-09 and D-10. The C-06 block and its summary now state the same temperature range (up to 91%).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The legend could be reversed; or the other two trends in the sentence hold | partly | claim restricted to the pressure contrast (the other parts are in C-06, C-09); reversal excluded by Fig. 3(d,h); Critical kept | — |
| D-02 | "Softens" could refer to TSDW rising | yes: TSDW rises 21%, the peak 26% | claim restricted to the B2g half; Critical kept | — |
| D-06 | Sec. III calls the route "possible" and model-dependent; the inversion works at ΔCO = 0 | no | answered with evidence: the Abstract and Sec. IV drop the caveat; recovered ratio varies 0.65 to 0.29 at fixed input; text corrected; Critical kept | — |
| D-07 | The estimate is stated to be model-dependent | partly | answered: the paper goes on to use the predominance; confidence High to Medium | — |
| A-03 | The propagator is the full mean-field one | yes: fields are fixed before the source derivative, Eqs. (D22)-(D23) | none | — |
| B-07 | Multi-state mixing could give a quadrature law | yes | none | — |
| B-03 | "Further enhanced" is relative to the state without SDW; the curves have a kink at TSDW | no | verdict Contradicted to Partially Supported; Major to Minor | Fig. 1(b): slope changes at TSDW at every pressure; no conclusion of Sec. IV rests on the size of the enhancement |
| B-04 | The charge order is taken from X-ray evidence, not from this inference | no | Major to Minor (verdict kept) | Sec. II, p.2, "persisting to temperatures as high as 544 K [29, 36]"; all Raman results stand with the input justified that way |
| C-01 | Weight does move up and intensity rises in both channels | no | verdict Contradicted to Partially Supported; Major to Minor | Fig. 3(a,e); the overstated "substantially" is carried by D-09, so no conclusion changes through C-01 itself |
| C-02, C-03 | Legend reversed | yes, Fig. 3(d,h) | none | — |
| C-06 | "Principal B1g feature" means the upper one, which lies above B2g up to 91% | yes | Major kept: headline claim that holds in narrower form | — |
| C-07, C-08 | The relations are stated as approximate | yes: peak does not move with ΔCO; failure near TSDW | none | — |
| C-09 | The code may normalize the vertices | yes, stated as not decidable | none | — |
| C-12 | The absolute separation does grow | yes: the claim names the ratio, which is flat | none | — |
| C-13 | Ref. [28] was meant | partly | added: Ref. [28] gives about 7.5, further from 4; confidence Medium to High | — |
| D-03, D-04 | Only qualitative trends are claimed | yes | none | — |
| D-09 | Charge order is needed for the spin modulation and shifts the spectra | partly | verdict Contradicted to Partially Supported (the redistribution holds); Major kept | Fig. 3(a,e) supports the redistribution, not "substantially" |
| D-10 | The B2g peak does not follow either order parameter (Fig. 3(a)) | no | verdict Partially Supported to Supported; severity removed | Fig. 3(a) and Sec. II, p.5: a peak fixed while both order parameters grow 22% cannot be either gap, which is what "cannot generally" needs |
| D-11 | The two channels do differ | yes | evidence on insensitivity of the B2g peak added; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 called Fig. 3(e) B1g intensity unchanged or lower | the 6% curve is higher outside about 0.10-0.13 | group_C, synthesis, methods | C-01 | yes |
| 2 | D-09 rested on the same reading | enhancement described as modest | group_D, synthesis | D-09 | yes |
| 3 | B-03 ignored the kink at TSDW | narrower statement and severity | group_B, synthesis, methods | B-03 | yes |
| 4 | B-04 severity above what rests on it | Minor | group_B, synthesis | B-04 | no |
| 5 | D-10 judged narrower than the paper's evidence supports | Supported | group_D, synthesis | D-10 | yes |
| 6 | D-06 "factor of two" stated for all sweeps | range 0.65 to 0.29 given | group_D, synthesis | D-06, D-07 | no |
| 7 | D-01, D-02 mixed parts that hold with parts that fail | claim texts restricted | registry, group_D | D-01, D-02 | no |
| 8 | C-13 did not give the Ref. [28] value | added | group_C, ref_28, ref_29, synthesis | C-13 | no |
| 9 | C-06 summary gave 86%, the block 91% | 91% | group_C | C-06 | no |
| 10 | C-004 quotation too short to support its use | replaced | citations, ref_29 | C-13 | no |
| 11 | Citation verification recorded as partial although every source relied on is confirmed | all | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Ref. [35] was only searched and Refs. [46], [47] were not opened; no statement or verdict of the review rests on their content. Five sources were read at abstract level only.
