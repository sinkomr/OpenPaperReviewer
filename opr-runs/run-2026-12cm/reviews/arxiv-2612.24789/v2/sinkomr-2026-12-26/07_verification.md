# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files, the paper and the copies of sources saved during the review. Outside records were looked up with `verify_citations.py`; source quotations were matched against the saved arXiv copies, which were not downloaded again.

## 1. Sources

No source had an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

- Records: all 10 DOIs matched first author and year. Three titles (C-006, C-009, C-010) were reported as not found in the reference text because the registry record carries markup or a different form; authors and year agree.
- Quotations: all 10 recorded quotations were found in the saved copies.
- C-001, on which the Major finding partly rests, was opened at the passage: it reports total atom loss of about 30 % for its coldest 2D sideband spectra. C-004 was opened at the passage for F-02 (Doppler cooling along the vertical axis, 15.7 kHz against a 184 kHz linewidth).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, central fraction before / after, all layers, offset fitted | 0.35 / 0.81 | 0.35 / 0.81 | own digitization of the 94 markers per panel and own fit of Eq. S.4 | yes |
| B-03, B-04, zero offset | 0.75 | 0.75 to 0.76 | same, offset fixed at 0 | yes |
| B-03, total signal after/before, refits | 0.42 to 0.92 | 0.41 to 0.92 | sum of amplitudes times width | yes |
| B-03, central signal after/before, refits | 1.75 to 1.85 (about 1.0) | 1.74 to 1.85 (0.99 to 1.01) | central amplitude times width | yes |
| B-04, signed amplitudes | 0.84 to 0.90 | 0.84 to 0.99 | the cubic-position fit has a lower minimum (cost 2.84) than the one reported, with negative outer amplitudes | no, corrected |
| B-04, fraction with the cut | 1.00 | 0.91 (own fit); 0.90 (paper's drawn fit) | neighbor 0.55 ± 0.17 passes the 3-standard-error cut; the earlier fit had 0.49 ± 0.17 | no, corrected |
| New: paper's drawn fit, Fig. 2(a) | n/a | offset 0.17, amplitudes 0.89, 2.21, 2.90, 2.08, 0.89, width 1.81 pt; central 0.323 | Gaussians fitted to the vector curve; matches the shaded layers and the paper's 32 % | n/a |
| New: paper's drawn fit, Fig. 2(c) | n/a | offset 0.08, amplitudes 0.58, 5.38, width 1.35 pt; central 0.902 | same | n/a |
| New: drawn fit, after/before | n/a | central 1.38; total 0.50 | (5.38×1.35)/(2.90×1.81); (5.97×1.35)/(8.97×1.81) | n/a |
| B-03, growth needed for full retention | 2.7 to 2.9 | 2.8 | 0.902/0.323 | yes |
| B-01 | 0.61 µm; 0.14 µm | 0.612 µm; 0.140 µm | Eq. (1); g/ω² | yes |
| B-02 | 7.6 % | 7.6 % | erfc(1.1/(0.62√2)) | yes |
| E-02 | 2.37 %; 0.36 %; hop near 0.6 % | 2.37; 0.36; 0.59 | 0.83+2×0.77; 2.37−2.01; 0.77−0.18 | yes |
| E-03 | 0.893 | 0.893 | 0.984^7 | yes |
| Methods, Topic 5 | 66 and 74.5 kHz; 188 µs | 66.4 and 74.5 kHz; 188.0 µs | 2√(270 or 340)×2.02; 1/(4×1330 Hz) | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 25 exact and 4 as words only (A-01, B-04, B-07, C-01). Four were not found mechanically (A-03, B-02, C-02, D-01). All eight were checked by hand and are verbatim; line-break hyphens, page breaks, floats and stacked uncertainties had stopped the match. The quotations in the Major finding are verbatim and in Sec. I.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks. The synthesis table was updated for the one change of severity (B-04). The run record and synthesis said citation verification was partial while all ten listed sources are confirmed; both now say all. References of the paper that the review did not rely on were not opened, as Appendix C of the synthesis says.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The sentence describes the mechanism: atoms from outer layers are moved, not pushed out. The central signal grows. Loss comes from the cooling, which the paper says it minimizes (Sec. II; SI, RSC preserves more atoms than molasses). Absorption signal is not atom number. | partly | answered with evidence (paper's own drawn fit); severity kept at Major | none: no passage gives an atom number, and the advantage over slicing in Sec. I depends on how many atoms survive the whole preparation |
| B-04 | The cut is stated; the removed layers are consistent with zero; the drawn fit gives 90 %, close to the calculated 92 %; Fig. S3(b) shows the expected optimum. | no | severity lowered, Major to Minor; verdict unchanged | SI S.III B states the cut, and the fit curve of Fig. 2(c) gives 0.90. The collapse to one dominant plane (Fig. 2(c), Fig. S3) and the agreement with 92 % within a range of about 0.8 to 1 survive; what is needed is a wider uncertainty. No headline claim or other result uses the 95 % |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Applying the cut to the same fit gives 1.00: every outer layer is removed." The paper's drawn fit keeps one neighbor, and the neighbor is at the threshold in refits | State 0.90 for the drawn fit; 1.00 only if the neighbor is dropped | group_B.md, 05_methods.md, 06_synthesis.md | B-04 | no |
| 2 | Signed-amplitude range 0.84 to 0.90 came partly from a local minimum | 0.84 to 0.99; table row 0.99, 0.60, 1.74 | group_B.md, 05_methods.md, 06_synthesis.md | B-04 | no |
| 3 | The review did not use the paper's own fit curves | Added: central signal 1.4 times, total 0.50 | group_B.md, 05_methods.md, 06_synthesis.md | B-03, B-04 | no |
| 4 | "Two rounds of CSC lie between the two images": the paper does not say whether Fig. 2(a) follows the first round | "At least one cooling round, and possibly two" | group_B.md, 06_synthesis.md | B-03 | no |
| 5 | B-04 rated Major | Minor (section 5) | group_B.md, 06_synthesis.md, claims.json | B-04 | no (severity only) |
| 6 | Citation verification recorded as partial | all | 06_synthesis.md, run.json | none | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the corrected statements (1.00 appears only as the case where the neighbor is dropped).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All sources were read as arXiv versions; published versions were not opened. The check of F-01 also rests on a web search whose absence of a counter-example proves nothing. Not determined: why the drawn fit in Fig. 2(a) lies about 0.1 OD below the plotted points on average, and whether Fig. 2(a) was taken after the first cooling round.
