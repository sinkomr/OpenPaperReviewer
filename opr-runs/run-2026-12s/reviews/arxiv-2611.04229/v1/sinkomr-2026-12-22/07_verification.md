# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Ilyas et al. 2024 (preprint text) | full_text | error | other (quotation said "more than 2.5 milliseconds"; the text opened says "over") | patched; status corrected; F-01 stands |
| C-006 | McCreary et al. 2020 | abstract | error | other (quotation had dropped "antiferromagnetic") | patched; status corrected |
| C-007 | Lee et al. 2016 | full_text | could not open for the statement: no numerical comparison of room-temperature positions | — | stays unverified; A-03 stays Cannot Evaluate |
| C-011 to C-015 | Refs. 14, 25, 26, 27, 34 of the paper | metadata | could not open (not opened; record check only) | — | added to the table as unverified; no verdict rests on them |

Valid: C-002, C-003, C-004, C-005, C-008, C-009, C-010 (7 sources). The record lookup matched all 15 entries (first author and year; where the reference text gives no comparable title, the title was compared by eye).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | 5.7 cm-1 = 0.707 meV | 0.707 | 5.7 / 8.0655 | yes |
| C-04, I-2 | about 30 % below base at 90 K | 30 % | 1 - 1.98/2.82 | yes |
| C-06 | eta 41.5 % at 2 K | 41.5 % | 2 × 2.82 / 13.6 | yes |
| C-06 | hybrid splitting 13.73; bare ratio 43 % | 13.73; 43 % | sqrt(12.6² + 5.448²); 5.448/12.6 | yes |
| D-03 | Eq. 3 eigenvalues 118.2, 107.4 | 118.17, 107.43 | 112.8 ± sqrt(4.6² + 2.777²) | yes |
| D-05, E-01 | mixing 4.1 % (2 K), 7.2 % (70 K) | 4.1 %, 7.2 % | sin²(½ atan(5.448/12.6)); sin²(½ atan(5.554/9.2)) | yes |
| D-04 | E_M falls 8.4, E_P about 1 cm-1 | 8.4; 0.95 | 121.4 - 113.0; 108.8 - 107.85 | yes |
| F-02 | field about a thousand times lower | 1700 (830 off resonance) | 500 MV/cm / 300 kV/cm (600 kV/cm) | yes, in order of magnitude |

Values read from figures that Major findings rest on (Fig. 3b g at 80 and 90 K; Fig. 4d) and those behind C-02 (Fig. 3a at 14 T: 6.7 at 60 K, 7.5 at 70 K) were checked on rendered pages. `pdfimages -list` confirms that Figs. S10 and S11 use one image object (146). The review's refits were not rerun.

## 3. Quotations

All 31 claim texts were matched against the paper's text mechanically: 29 exact. B-03 and E-05 were not matched because of a page-extraction symbol and a line-break hyphen; both were read in the text and are correct. The quotations from the paper in the Critical and Major blocks were found. All source quotations in `citations.json` were matched against the opened text or abstract (two errors, section 1).

## 4. Consistency

No differences between the scrutiny blocks, the synthesis table and `claims.json` before the changes below. After them `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical) | The paper only claims a spectroscopic counterpart and says the two experiments probe different regimes; the source says the driven spin and lattice modes are hybridized | partly: the Sec. V caveat yes, the source's remark no | source remark added; verdict and severity kept (the abstract's "crucial key" goes beyond the caveat) | — |
| E-04 (Major) | Sec. V offers only a favorable condition; the source drives hybridized modes | partly | block reworded; kept, since the source's magnetization mechanism does not use the mixing fraction and no other is given | — |
| C-04 (Major) | The body limits robustness to about 70 K (Secs. III C, V) | yes, in the block | none: the abstract, a headline, does not carry the limit | — |
| E-01 (Major) | Sec. III C says broadening prevents tracking to TN | yes | none: the abstract ignores that limit | — |
| C-02 (Major) | A supplement assembly slip; the 70 K data are plotted and fitted | partly | severity lowered to Minor | Figs. 3a and 4a plot 70 K values distinct from those at 60 K, so replacing Fig. S11 leaves every conclusion as written. Verdict stays Contradicted |
| E-02 (Major) | The paper itself explains the trend by shifting bare energies; "counterintuitive" is framing | no | severity lowered to Minor | Sec. IV ("primarily because their bare energies shift") and Sec. V; removing the word changes no measured conclusion. Verdict stays Unsupported |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Misquoted lifetime sentence of C-001 | "over 2.5 milliseconds" | citations.json, ref_10.md, group_F.md | F-01 | no |
| 2 | Misquoted C-006 abstract | word restored | citations.json | A-02, B-01, C-05, E-02 | no |
| 3 | Source mechanism described without its statement that the driven modes are hybridized | nuance added | group_E.md, ref_10.md, 06_synthesis.md | E-03, E-04 | no |
| 4 | C-02 rated Major | Minor; moved to Sec. 4 of the synthesis | group_C.md, 06_synthesis.md, claims.json | C-02 | no (severity only) |
| 5 | E-02 rated Major | Minor; moved to Sec. 4 of the synthesis | group_E.md, 06_synthesis.md, claims.json | E-02 | no (severity only) |
| 6 | Paper's Refs. 14, 25-27, 34 had record checks reported but no table entry | entries C-011 to C-015 added as unverified | citations.json, 06_synthesis.md | none | no |
| 7 | F-04 summary called the two cited papers "related", which was not checked | "the two citations given" | group_F.md | F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (A-03, Cannot Evaluate); C-011 to C-015 (record entries in the reference triage only; no verdict rests on them).
