# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open among those opened. Not checked for content (recorded as unverified, none carries a Critical or Major finding or a Contradicted verdict):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Lee et al. 2013 | abstract | could not open (full text) | — | keep as unverified; A-03 rests on C-004, C-005 |
| C-008 | Goodman, Fourier Optics | none | could not open | — | unverified; no finding rests on it |
| C-010 | Komrska 1967 | metadata | could not open | — | unverified; Eq. (1) checked by derivation |
| C-011 | Šmíd and Horváth 2012 | metadata | could not open | — | as above |
| C-012 | Amiri and Tavassoly 2007 | metadata | could not open | — | as above |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-009 (7 sources). Records of all eleven entries with an identifier matched (`verify_citations.py`); the three "title not in reference text" notes (C-004, C-005, C-007) are formula markup in the record's titles. Supporting quotations for C-001 to C-005 and C-007 were found in the copies read earlier in the run; those for C-006 and C-009 in the abstract records. Open-copy searches for C-006 and C-010 to C-012 are as logged in Phase 4 and the citation notes.

## 2. Numbers

The blue curves were digitised again from `pdftocairo -svg` output and refitted with an independent implementation of Eq. (1); axes were calibrated on the grid lines and ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, Fig. 2 plotted widths | 60, 34, 16, 12 px; k = 0.04633 | 60.00, 34.00, 16.00, 12.00; 0.04633 | free fit of k, width, offset, amplitude | yes |
| C-05, Fig. 4 plotted widths | 52.6, 22.9, 10.0, 7.2 px | 52.64, 22.94, 9.97, 7.20; k = 0.04468 | same | yes |
| C-05, Table II / width | 21.8, 17.3, 13.7, 15.1; 24.9, 25.7, 22.0, 25.1 nm/px | same | 1310/60, …, 181/7.2 | yes |
| C-03 | Δν = 0.002; curve needs 2.78 | 0.0020; 2.780 | sqrt(2π/(λD)) × 1.005 µm / 48 | yes |
| A-06 scale bar | 81.8 image pixels | 80.0 (Fig. 2), 97.0 (Fig. 4) | bar length / tick spacing in the vector file | no, corrected; "about 1 µm per pixel" stands |
| A-06, A-08 pixel estimate | M = 1.2×10³, 1.5×10³ | 1200, 1455 | 30 µm / 25 nm; 30 µm / 20.6 nm | yes |
| A-06 (added here) | — | z_eff = 0.30 mm, M = 1.1×10³ | z_eff = 2 (25 nm / 0.04633)² / λ; M = 340 mm / z_eff | new |
| A-07 | 22 µm; 20 µm | 22.2; 20.5 µm | sqrt(3λD/4); 1.128 sqrt(λD/2) | yes |
| A-08 | M = 1.6-2.0×10³ | 1.67-1.97×10³ | (900/22)², (900/20.3)² | yes |
| D-01 | 535 nm; 4 µm; 0.57-0.72 µm | 535 nm; 4.0 µm; 0.57-0.77 µm over M = 1.1-2.0×10³ | sqrt(λD)/48; sqrt(λD/M) | range widened |
| B-04 | 50 nm central medians 0.97-1.27 | 0.97-1.41 | medians within 3 px | no, corrected |
| B-06 | data at model peak about 1-2 | 1.5-2.1 | medians within 3 px of +35 | corrected |
| C-06 | model minima 0.55; data 0.95-1.32 | 0.58 at ±12 px (minimum slightly lower); 0.95-1.32 | same | yes |
| C-08 | rms 0.6-0.97 | 0.60-0.97 | within ±100 px | yes |
| C-10 | ratios 1.16-1.46; 48/41 = 1.17 | same | Table II / Table I | yes |

Cone-beam argument, assumptions checked. D is the sample-detector distance (340 mm), z_eff = D/M with M counted from the focus; the detector pattern is the parallel-beam pattern at z_eff enlarged by M, so the spacing is M × 1.128 sqrt(λD/(2M)) ∝ sqrt(M). The "900 µm" is taken, as the paper states, as a distance on the detector; it matches about 30 pixels of 30 µm, close to the 21-24 image pixels between calculated first maxima. The estimate from the drawn curves needs neither the 900 µm nor a pixel size, only that line-cut pixels are the image pixels of the scale bar. The paper's "m" could be read as the factor in the Fresnel variable, which would be sqrt(M); the paper calls it the magnification and equates it with a distance ratio, so A-06 and A-08 stand. No passage of the paper answers this.

## 3. Quotations

All 33 claim texts were matched against a plain `pdftotext` extraction: 31 exact; A-07 and C-03 contain formulas and were compared by eye with pages 2 and 4, and agree. The Sass quotation (E-01) was checked against the manuscript text.

## 4. Consistency

Scrutiny blocks, Appendix A and `claims.json` (built by `build_claims.py --write`) agree after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | 8.4 mm is effectively the source distance | yes: 900 µm would then exceed the 5 µm field | answered with evidence (curve-based M added) | — |
| A-08 | "m" is the factor in the Fresnel variable, and 41-48 is right for that | partly | answered: then it is sqrt(M), not the magnification the text equates with 340/8.4 | — |
| B-06 | p4 says the (0,0,3) images have less clarity and noisier structure | yes: the conclusion still claims the same essential features; not shown for 100 and 50 nm | none; Major follows the headline rule | — |
| C-03 | a typographical slip; the curves are correct Eq. (1) | yes | severity lowered to Minor | Figs. 2(e)-(h), 4(e)-(h): the curves follow Eq. (1), so the error is in the printed relation only and no curve or conclusion rests on it |
| C-04 | D was held fixed and widths were fitted | yes: the text names m and D, and reports neither a D nor the width procedure | none | — |
| C-05 | the Fig. 2 panels use a different pixel calibration | yes: all four share one k, and the ratios differ among themselves | none | — |
| C-06 | p4 concedes the fit is not excellent | yes: the next sentence claims high accuracy, so the caveat is ignored | none | — |
| C-08 | main features are reproduced | yes: that is the narrower form | none; Major follows the headline rule | — |
| D-01 | "approximately 500 nm" is an order-of-magnitude criterion, and saturation is observed there (p3) | yes: corrected length 0.6-0.8 µm | none; kept Major only because the rubric requires it for a headline claim judged Partially Supported | — |
| D-03 | qualitative Fresnel character explains the images | yes: that is the narrower form | none | — |
| D-04 | near-field intensity depends on phase in principle | yes: potential, not demonstration | none; Major follows the headline rule | — |
| E-01 | MFM did observe about 500 nm; it is quoted only to pick a stripe for comparison | the source calls it resolution limited | severity lowered to Minor (verdict kept) | p5 end of Sec. III: no quantitative result is drawn from the equal widths and wall imaging is left to further study; E-02, E-03 are unchanged |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | scale bar given as 81.8 pixels | 80 pixels (25 nm each) | group_A | A-06 | no |
| 2 | estimates of M lacked a pixel-independent check | curve-based M ≈ 1.1×10³ added | group_A, synthesis, D-01 | A-06, A-08, D-01 | no |
| 3 | C-03 rated Major | Minor | group_C, synthesis (moved to Sec. 4), claims.json | C-03 | severity only |
| 4 | E-01 rated Major | Minor | group_E, synthesis (I-6 moved to Sec. 4), claims.json | E-01 | severity only |
| 5 | wrong ranges in B-04 and B-06 | 0.97-1.41; 1.5-2.1 | group_B | B-04, B-06 | no |
| 6 | Fig. 2 curve widths in physical units not stated | 1.50, 0.85, 0.40, 0.30 µm (1.5-2.4 times SEM) added | group_C, synthesis | C-05, C-08 | no |
| 7 | blocked-by on C-08, D-03, D-04, which also fail on their own evidence | removed (depends-on kept) | group_C, group_D, claims.json | C-08, D-03, D-04 | no |
| 8 | rms of refit quoted as 0.0003 for all | 0.0004 or better | group_C, synthesis | C-05 | no |
| 9 | duplicate (b) labels in the synthesis traced to no block | recorded in E-02 | group_E | E-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (one of two citations for T_N; A-03 rests on C-004 and C-005), C-008 (Fresnel-number reference in D-01), C-010 to C-012 (the paper's references for Eq. (1); C-01 was checked by derivation, C-02 notes they were not opened). The 30 µm pixel size is an assumption carried over from C-003. The published journal version was not opened.
