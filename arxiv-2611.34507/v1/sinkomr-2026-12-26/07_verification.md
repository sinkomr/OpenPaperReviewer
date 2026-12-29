# Verification log

Done in a fresh context: yes (same model as the author)
Web access: yes (some hosts blocked by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Herfst et al. (2015) | metadata | could not open | | A-10 stays Cannot Evaluate; Phase 4 logged the search for an open copy |
| C-004 | WO2023121463 | none | could not open | | A-06 stays Cannot Evaluate |
| C-005 | SPIE version of the paper | metadata | could not open | | nothing rests on it |

Valid: C-001, C-002 (2 sources). Record lookup: C-001, C-002, C-003 and C-005 match; C-004 has no identifier. C-001 was re-opened: the quoted sentence and the passages on the tip model, the reconstruction containing the true surface and untouched regions are there. C-002 was checked against the arXiv text (abstract quotation; 50 kHz z stage).

## 2. Numbers

Plot values were re-read from the embedded images by locating pixels by colour.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fig. 2 tip correction (B-02, I-1) | 5.5-7 nm | 5.0-7.7 per trench; means 5.5, 6.4, 6.8, 6.3 at z = -50, -100, -150, -200 nm | corrected width minus raw width; 1.17 px/nm | yes, as means |
| Fig. 2 raw floor width (A-07, B-03) | 2-3 nm | 0-2.5 nm; lines merge in most trenches | same | no, now 0-3 nm |
| Fig. 1 tip widths (B-02, I-1) | 10, 14, 20, 23 nm (+-3) | 9, 13, 18, 22 nm | arrow 338 px = 300 nm; half-maximum width | yes, within reading error |
| Flank half-angle | 1.5 deg | 1.47 deg | atan((21.8-8.9)/2/252) | yes |
| Sidewall angle | 1.6-2.0 deg | 1.6-1.9 deg | atan(16/2/240) = 1.9; atan(12.3/2/200) = 1.8; atan(6.9/2/120) = 1.6 | yes |
| Probe against trench | "nearly as wide ... at most heights" | 9, 13, 18 nm against about 8.5, 13, 17 nm at 30, 100, 190 nm above the apex; 22 against 25 or more at 280 nm | apex at floor (-304 nm), trench widths from Fig. 2 | yes, with the apex at the floor; wording made precise |
| C-04 largest difference | 1.24 nm | 1.24 nm in Fig. 6c; gate-only against dummy about 2.3 nm at -20 nm (Fig. 6b) | 31.09 - 28.83 | yes for the Fig. 6c pairs |
| C-02, C-03 gate-only excess | about 2 nm | 1.5-2.3 nm | -20 nm: 31.09 - 29.62 = 1.47; 31.09 - 28.83 = 2.26 | no, corrected |
| Device minus dummy CDU, off-NS (C-05) | 0.9-1.6, mean 1.3 nm | 0.8-1.6, mean about 1.25 nm | -20 nm: 3.46 - 2.66 = 0.80; -60: 3.98 - 2.4 = 1.6 | no, corrected |
| Device minus dummy CDU, on-NS | 0.9-2.2, mean 1.6 | 0.9-2.1, mean 1.6 | -200 nm: 4.16 - 2.03 = 2.13 | yes, after rounding |
| Deep off-NS CDU gap | up to 3.5 nm | 3.49 nm at -280 nm | 6.41 - 2.92 | yes |
| Pooling hypothesis | 2.8 nm | 2.8 nm | sqrt(3.8^2 - 2.4^2) = 2.9; sqrt(3.7^2 - 2.4^2) = 2.8 | yes |
| Fig. 5 labels (B-04 to B-06) | 302.4/1.2, 302.3/2.7, 302.1/1.6, 205.7/3.8, 206.0/3.4 | same | read on the page render | yes |

## 3. Quotations

All 25 claim texts were matched by script: 23 exact; B-05 matches as words only ("gateonly" in the extraction, numbers checked by hand); A-05 is not found because the extraction drops the hyphen of "non-destructive" at a line break, and was checked by hand. Other quotations used by Major findings ("Accurate lateral dimensions are obtained", "roughly 2 nm larger") are verbatim.

## 4. Consistency

No mismatch between scrutiny blocks, synthesis table and claims.json was found before the corrections. The synthesis header said citation verification "all" while three sources were unverified.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | A probe and its 3D profile are shown, raw data are shown, and the correction equals the probe's apex width | partly | answered with evidence; kept. Representative probe acknowledged, the apex-width agreement stated in the authors' favour | - |
| A-07 | Floors at the design depth show the profiling works | yes (B-03) | none | - |
| D-03 | The conclusion says lateral CD is captured, not that it is accurate, and the outlook leaves sidewall profiling to future work | partly | kept: a CD metrology result implies the values are dimensions of the structure, and the Fig. 2 caption says accurate; outlook noted in the block | - |
| D-02 | Depth-resolved means and sigmas over five region classes are comprehensive for a proceedings demonstration | yes | verdict and severity kept (headline rule); confidence High to Medium, a judgement experts might weigh differently | - |
| C-05 | Device CDU is above dummy CDU at every depth; "roughly" covers 1.5 against 2; nothing is built on the number | no | severity Major to Minor | Sec. 3, p. 6, and Fig. 6d: the ordering holds from -5 to -300 nm. Sec. 4 and the abstract do not use the difference, so every conclusion stands with the corrected number |
| A-03 | The sentence is general background on AFM, ahead of "In this work" | partly | severity Major to Minor | Abstract, sentence 4, and Sec. 4, p. 6-7: the stated contributions are profiles, CD statistics and depth and lateral CD; none claims speed or reliability |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Tip argument did not say the fit holds only with the apex at the floor, omitted that the correction matches the apex width, and said "shape depends strongly on the tip model" without saying how | Rewritten: flank-limited deep walls as a labelled hypothesis with a falsification test; upper-bound property (C-001) added; agreement between regions may be tip-set | group_B, group_C, 06 | B-02, C-01, C-03 | no |
| 2 | "No tip shape is given", although Fig. 1 shows a representative probe and 3D profile | "The tip shape used for correction is not identified" | group_B, 05, 06 | B-02 | no |
| 3 | CDU gap and gate-only excess misread slightly; "dummy value from one line" stated as fact for Fig. 6 | Values corrected; one dummy line is stated for Fig. 5 only | 00, group_C, 06 | C-02, C-03, C-05 | no |
| 4 | Raw floor width | 0-3 nm | 00, group_A, group_B | A-07, B-03 | no |
| 5 | C-05 severity | Major to Minor; moved to section 4 of the synthesis | group_C, 06, claims.json | C-05 | severity only |
| 6 | A-03 severity | Major to Minor; finding I-3 moved to section 4 | group_A, 06, claims.json | A-03 | severity only |
| 7 | Confidence of D-02 and C-03 | High to Medium | group_C, group_D, 06, claims.json | C-03, D-02 | no |
| 8 | C-04 did not say its scope | Noted as the maximum over the Fig. 6c pairs | group_C | C-04 | no |
| 9 | Citation verification "all" with three sources unreached | "partial" | 06, run.json | A-06, A-10 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (A-10, Cannot Evaluate), C-004 (A-06, Cannot Evaluate), C-005 (no finding; publisher notices not checked).
