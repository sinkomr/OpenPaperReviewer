# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened among those marked confirmed. Sources never opened beyond the record stay unverified: C-012, C-013, C-014.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Hori et al. 2008 | metadata | could not open | — | stays unverified; D-09 is Cannot Evaluate |
| C-013 | Kawamichi et al. 2007 | metadata | could not open | — | stays unverified; no verdict rests on it alone |
| C-014 | Peshev et al. 1970 | metadata | could not open | — | stays unverified; A-01 rests on Table 1 and C-001 |

Valid: C-001 to C-011, C-015, C-016 (13 sources). `verify_citations.py`: 15 matches; 1 reported mismatch (C-003, first author), which is only the diacritic in "Domagała". Re-opened in this phase: C-001 (OSTI abstract), C-002 (arXiv PDF, text identical to the copy used; no work-function or photoemission passage), C-006 and C-016 (abstracts). C-004: the Williamson-Hall equation was re-read in the text fetched during the review. Other sources: recorded quotation compared with the statement attached to it. Source ids in the phase files all have a table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | SBB a +0.0020, c -0.0107 Å; SBS a -0.0059, c -0.0064 Å | same | 3.1502-3.14820; 3.5041-3.51483; 3.1423-3.14820; 3.5084-3.51483 | yes |
| D-06 | width ratio 1.93; sin ratio 2.00 | same | 255/132; 0.5647/0.2824 | yes |
| D-06 | tilt about 10 arcsec | 9 arcsec | K = 123"/(3.541-1.771) = 69.5"; 255-69.5x3.541 = 9" | yes (includes the 24" instrument width) |
| D-06 | L = 0.23 um | 0.21 um with the 0.9 factor of C-004 | 0.9x1.5406/(2x0.2824x1.19e-3) = 2060 Å | corrected |
| D-05 | (10-10) +omega 17 % wider at 2 % of peak | 16 % | 600 dpi: 420 against 363 px | yes |
| D-05 | (20-20) symmetric within 3 % to 1.5 % | 6-7 % (axis baseline) | 148.5/139.5; 174.5/163.5 | corrected |
| A-02 | Al0.5Ga0.5N a = 3.1503 Å; SBB 0.00 %; literature -0.07 % | same | (3.112+3.1885)/2 | yes |
| Synthesis Sec. 2 | match "about 0.1 %" | 0.00 to 0.25 % | (3.1423-3.1503)/3.1503 = -0.25 % | corrected |
| D-02 | EBSD map 0.4 mm, about 1 % of cross-section | same | 0.41^2 / (pi x 2.25^2) = 1.1 % (scale bar in Fig. 7b) | yes |

## 3. Quotations

All 38 claim texts were matched against `paper.txt`: 36 exact. A-05 (a line-break hyphen) and D-01 (split by a page footnote) were checked by hand and are verbatim. Quotations of the paper in the blocks re-read here (B-03, D-05) are verbatim.

## 4. Consistency

`build_claims.py` reported no difference between blocks, registry and `claims.json` before the changes. `claims.json` was rebuilt after them, and the synthesis table and group summaries (E, F) updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | A value from the beamline run; incidental to the growth result | yes: no data or method in text, figures, supplement or companion | none. Critical follows from the registry marking this abstract value as a headline claim | — |
| B-03 | p.7 says "This part of the crystal boule is a single grain and free from any visible inclusions" | yes: the Summary drops the restriction | none | — |
| B-04 | Ambient pulling from a lower-melting zone is itself the answer to (i) | partly | (i) answered in the block; Major kept on (iii) | — |
| D-02 | EBSD, Laue and rocking curves agree | yes: all local | none | — |
| D-03 | Several techniques show one orientation | yes | none | — |
| D-05 | Worded "suggestive"; HRXRD "cannot uniquely identify defect species" | no | severity lowered Major to Minor | Abstract ("suggestive") and p.11: the point-defect reading is a hedged side inference; without it the growth, structure and quality conclusions are unchanged |
| D-06 | Widths are under 0.1 degree and the text allows local defects | yes: order dependence | none | — |
| D-08 | Polished (0002) 47.7 arcsec, comparable with ZrB2 | yes: local, c-plane only | none | — |
| E-01 | p.13 explains why SBS was scratched | yes: the Abstract still compares "much superior" | none | — |
| E-03 | Sharp core lines show good chemistry | yes: not order or potential | none | — |
| F-01 | "candidate" that "can be explored"; companion gives expansion match | yes: "ideal" and "establish" go further than the data | none | — |
| F-02 | Claims only an "opportunity" for scalable manufacture | no: the block faulted a stronger claim than written | verdict lowered in weight: Partially Supported to Supported; severity Major to none | Abstract wording "providing the opportunity", with Fig. 2c,d for ambient-pressure boules; the limit (p.7 composition drift) stays noted |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity of D-05 too high | Minor; removed from issue I-3, added to minor points | group_D, synthesis | D-05 | no (severity) |
| 2 | (20-20) symmetry overstated | 3 % to 7 %; "marginal" excess | group_D, synthesis | D-05 | no |
| 3 | F-02 judged against a stronger claim | Supported, none; removed from I-5 | group_F, synthesis, 05_methods | F-02 | yes |
| 4 | E-06 Contradicted, though the companion holds the measurement and p.19 says so | Partially Supported, Minor | group_E, synthesis | E-06 | yes |
| 5 | B-04 said (i) was not addressed | block and summary revised | group_B | B-04 | no |
| 6 | D-06 coherence length omitted the 0.9 factor | 0.21 um | group_D | D-06 | no |
| 7 | Lattice match "about 0.1 %" | "within about 0.25 %" | synthesis | A-02 | no |
| 8 | "Single-spot" rocking curves not stated by the paper | "unstated positions" | synthesis | D-03, D-08 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (the paper's ZrB2 comparison, D-09, Cannot Evaluate), C-013 (the paper's cited support in A-04, Unsupported on what could be read), C-014 (the paper's cited source in A-01; the verdict does not rest on it).
