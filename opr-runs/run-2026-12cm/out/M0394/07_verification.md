# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open.

Valid: C-001 to C-010 (10 sources). The DOI records of all ten were looked up again with verify_citations.py and match. The quotations of C-001, C-002, C-003, C-004 and C-007 were matched in the text of the copy read. C-005, C-006, C-008, C-009 and C-010 are abstract-only; their quotations were not fetched again, and no Major finding or Contradicted verdict rests on them. C-001 (B-02) and C-002 (E-07) were checked against the passage in the source.

## 2. Numbers

Figure values were read again from the images embedded in the PDF.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 disk half-bars | 0.46, 0.8, 1.4, 1.2 | 0.47, 0.82, 1.4, 1.22 | Fig. 1e | yes |
| A-03 clogs implied | K of 4, 1.5, 0.5, 0.7; crosses 3 to 16 | disks the same; crosses about 1 to 23 | K = (1-p)/h^2 | disks yes; cross range corrected |
| A-03 other reading (trials = clogs) | not given | 0.7, 1.0, 1.5, 1.8 (disks); 2.7 (largest cross) | sqrt(<s>/30) | added |
| B-02 transient alone | alpha 0.6 to 0.7 | 0.60 to 0.68 | log-log fit of ln(C(w/d)^2+1), C = 0.6 to 1 | yes |
| B-03 cross exponent | 1.55 ± 0.36; 1.2 ± 0.13 | 1.53 ± 0.35; 1.20 ± 0.08 | jackknife on re-read points | yes |
| B-03 chi-square | 3.4, 5.4 | 3.5, 5.8 | free constant, plotted bars | yes within reading; text updated |
| A-05 residuals | 0.10 to 0.11 against 0.23 to 0.25 | 0.10 to 0.12 against 0.23 to 0.25 | line in w/d and in (w/d)^2 | yes |
| D-05 clog power | 1.75 (n 3-8), 1.57 (n 4-8), 1.1 (n 7-13) | 1.75, 1.57, 1.05 | log-log fit, Figs. 4b, S4b | yes |
| D-05 flow power and ratio | 1.9; flow/clog 1.9 at n = 7, 8 | 1.92; 1.96 and 1.86 | same | yes |
| D-05 full ranges | not given | clog n 3-13: 1.45; flow n 6-17: 1.63 | same | added |
| C-02 mu_r = 1 slope | 4.7 at n = 8, 9.2 at n = 18, slope 0.9 | about 4.4 at n = 8, 9.2 at n = 17, slope 1.0 | Fig. 3c | no; corrected |
| D-01, D-02 | N0 = n-2+Ns; 0 | same | constraint count | yes |

## 3. Quotations

All 31 claim texts were matched against the paper's text by build_claims.py: 28 exact. D-07 (symbols), B-04 and C-05 (split by a figure or page break) did not match and were checked by hand; all three are verbatim. Page numbers were checked page by page with pdftotext: A-03, A-04, A-05, A-06, D-07 and two Methods references in the E-02 and E-03 bases were off by one and are corrected.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and claims.json after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The bars may use the number of clogs as binomial trials, or another formula; disks and crosses differ by more than the bars | partly | verdict lowered (Contradicted to Cannot Evaluate), severity lowered (Major to Minor) | Fig. 1 caption gives no number of trials, so the count is not contradicted; Fig. 1e: disks near 4.5 and the cross near 0.85 at (w/d)^2 of 4.5, so the disk/cross conclusion survives |
| B-02 | p. 3 and Supplement S1 already flag the bias | now yes | none: the conclusion goes on to use the plateau | — |
| B-03 | The exponent is that of eq. (1) as written; the shape effect rests also on simulations | now yes | severity lowered (Major to Minor) | eq. (1), p. 1, fixes the convention; Fig. 1e (sim crosses and six-lobed gears, sublinear with a free constant, A-05) carries the statement on p. 3 that alpha < 2 for various non-circular particles |
| C-02 | Both trends are visible above the cutoff; p is only a constant | now yes | severity lowered (Major to Minor) | p. 3 (cutoff explanation) and Fig. 3c: above n of about 7 the points follow both guides; pn = p f(n) (p. 3) makes p a constant offset |
| D-05 | Bends are the selection bias predicted in S4; Fig. S5 repeats the result | now yes | confidence lowered (High to Medium); severity kept: the square law is not measured by either set over its plotted range | — |
| E-01 | Predicted exponents match two independent measurements | now yes | none | — |
| E-02 | The pebble game treats either blocked motion identically (Methods, p. 9); Fig. 5 collapses | now yes | confidence lowered (High to Medium); severity kept because the sentence repeats the D-05 law | — |
| E-03 | Discs with resistance are a common proxy for shape (p. 2) | now yes | none: a proxy is not a test on these shapes | — |
| E-04 | A consistent picture from theory and simulation | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Plotted errors taken to contradict the clog count although the caption leaves the trials undefined | Cannot Evaluate, Minor; other reading added; main problem I-4 moved to minor points | group_A, 05_methods, 06_synthesis | A-03 | yes |
| 2 | Severity of exponent and arch-distribution findings above what the rubric's test supports | Minor; I-2 narrowed to B-02 | group_B, group_C, 06_synthesis | B-03, C-02 | no (severity) |
| 3 | mu_r = 1 end point and slope misread; effect of p on the linear tail overstated | corrected | group_C | C-02 | no |
| 4 | Full-range powers and authors' reply missing | added; confidence Medium | group_D, group_E, 06_synthesis | D-05, E-02 | no |
| 5 | "Assumes a prefactor of one" was ambiguous | stated as no additive constant in ln(<s>+1) | group_B, 05_methods, 06_synthesis | B-03 | no |
| 6 | Cosmetic point that the Coulomb-threshold sentence sits under the NSCD heading: false, a text-extraction artifact (PDF p. 9 has it in the MD section) | removed | 06_synthesis | none | no |
| 7 | Page numbers off by one; figure caption loose on where the clog averages leave the guide | corrected | 02_claims_registry, group_A, group_D, group_E, 06_synthesis | A-03 to A-06, D-07, E-02, E-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five sources were read as abstracts only (see section 1).
