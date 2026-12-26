# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records of C-001 to C-004 matched by `verify_citations.py`. C-001 and C-003 quotations checked against the downloaded full texts; C-005 values re-read from periodictable 2.1.0. C-002 and C-004 had no quotation and were "unverified"; their abstracts were opened in this phase and both are now confirmed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 line fit | slope −0.074; residuals −0.04, +0.12, −0.11, +0.03 | same | least squares, nSLD against Co = 10, 20, 30, 45 | yes |
| D-02, I-2 densities | 0.087, 0.087, 0.082, 0.080 Å⁻³ | 0.0868, 0.0871, 0.0819, 0.0799 | nSLD / composition-weighted b (8.23, 7.53, 6.84, 5.79 fm) | yes |
| D-03 | b −30%, nSLD −35% | −29.6%, −35.1% | 5.792/8.228; 4.630/7.139 | yes |
| A-02 | Scherrer 2.4 nm (2.1–2.9) | 2.45 (2.15–2.86) | 0.9×0.154/(B cos 22.3°), B = 3.5° (3–4°) | yes |
| C-07 | d(1−f) 2.2, 3.4, 3.6, 4.0 Å | 2.17, 3.37, 3.64, 3.99 | Table S2 medians | yes |
| C-07 | 1 nm "only" as a two-interface sum | overstated | upper 68% widths 8.50, 8.37, 8.47, 9.92 Å approach 10 Å | no, corrected |
| C-04, B-03 forward model | Q2 2.8e-4; full moment 5.9e-5; factor about five | same; 4.7 | `fwd.py` rerun | yes |
| B-03 nuclear-only scan | recovers "up to 1.5–2e-4" | closest five curves 1.3–1.9e-4 | `alt.py` rerun | wording corrected |
| C-09 forward model | Fe45 Q2 3.7e-4 to 5e-5 | 3.7e-4 to 5.4e-5 | `fwd.py` rerun | yes |
| C-09, I-1 figure reading | Fe60, Fe45 Q2 about 3e-4, 5e-4; Fe80 3e-4 | 2.9e-4, 5.4e-4, 3.3e-4 | 300 dpi page render | yes; "at least as high" reworded |
| A-05, A-06, A-07 | ratios 0.95, 0.99, 0.89, 1.25; periods 93.1, 81.1, 89.6 Å | same | Table S2 sums | yes |

The forward-model check reruns the review's own scripts; it is not an independent implementation. Their inputs were compared with Table S2 for the parameters shown, and the Fe80 peak heights agree with Fig. 2.

## 3. Quotations

The claim check matched 28 of 32 claim texts exactly. A-01, A-02, C-01 and E-02 were not matched and were compared by hand with the extracted text (column layout and subscripts); all four are verbatim and correctly located. The XRD hump (Fig. S5) and the XRR even-order peaks (Fig. 2) were looked at again and agree with the review.

## 4. Consistency

Verdict, severity and confidence agree between scrutiny blocks, the synthesis table and `claims.json` (rebuilt from registry and blocks). Group counts add to the totals.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Al and Zr content was chosen to keep the alloy amorphous, AlZr spacers promote it, and XRD shows no sharp reflection | yes, in A-02 | none | — |
| C-04 | the spacer match removes other contrast, and interface slabs were needed to fit | partly: no comparison fit is shown | none | — |
| C-07 | "as a whole" includes roughness, giving about 1 nm transitions | no | answered in C-07 and I-1; wording on the two-interface sum corrected | — |
| C-09 | only the matched sample lets the Q2 peak be read directly, with no Q1 | yes, forward calculation on Fe45 | none | — |
| D-02 | rates were adjusted to set composition; linearity is offered as a first-order approximation (§2.1, §3.2) | yes, in D-02 | none | — |
| D-04 | §3.2, §4 and Fig. 3 state the Fe70 exception | partly | severity kept at Major: the rubric's headline rule requires it for a partially supported headline claim; synthesis now says the change needed is to the abstract | — |
| D-05 | the thinner Fe70 layer and the cited finite-size study make the attribution reasonable; conclusions quote the value openly | yes: intervals overlap, different alloy; the constant-mSLD approximation still has an unexplained exception | none | — |
| D-08 | §4 claims only compositional control of nSLD, with independent control "possible in principle" | no | answered in D-08 and I-4; severity kept, as Highlights and §3.2 claim more | — |
| E-01 | §3.3 says the mapping "provides a basis" for design | yes: the Highlights claim targeted nSLD and mSLD, and no target was grown | none | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "About 1 nm follows only by summing two interfaces" ignored the upper intervals and the roughness reading | reworded; outer slab noted; comparison with Co70Zr30 reworded | group_C, synthesis | C-07 | no |
| 2 | scan result worded as a maximum | stated as the closest curves' values | group_B | B-03 | no |
| 3 | Fe60 peak (2.9e-4) is not "at least" the Fe80 one (3.3e-4) | "about as high or higher" | synthesis | C-09 | no |
| 4 | the narrower wording in §4 was not acknowledged | added | group_D, synthesis | D-08, D-04 | no |
| 5 | Huang 1993 rested on a search summary; Higson 2018 on its record only | abstracts opened; entries, card and verification line updated | citations.json, ref_huang1993, group_C, synthesis, run.json | C-08, B-02 | no |
| 6 | Korelis comparison omitted its 6.5 Å critical thickness | added | ref_korelis2012, group_C, synthesis | C-08 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all (C-002 and C-004 at abstract level).
Sources still unverified and the statements that rest on them: none. The bcc Fe (110) position and expected soft saturation remain recollections, marked as such in the review.
