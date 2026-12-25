# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the sources, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). `verify_citations.py`: 6 records match (three titles contain markup and were not string-matched; first author and year agree). Supporting quotations were checked against the downloaded arXiv texts.

One statement relied on an unread source (the paper's [14], in D-05); it now only reports that the paper cites it. The paper's other references appear only in the Phase 1 triage, which checks records and relies on none of them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 | about 90 % retained at 200 K; 86 % at 210 K | 90.5 %; 86.1 % | 0.084712/0.093574; 0.07283/0.084598 | yes |
| C-05 | 'Beta' = g2(1) minus plateau | 0.008862, 0.011768, 0.002628, 0.005380 | printed values, 200-220 K | yes |
| C-08 | decaying share 10, 14, 40, 72 % | 9.5, 13.9, 40 (plotted), 71.6 % | Beta/(g2(1)-1) | added here |
| C-08 | tau 0.42-0.45 of plotted range | 0.42-0.46 | 217.5/490, 361.3/800, 399.7/950, 658.5/1450 (ranges read, about 10 %) | yes, within reading error |
| C-06 | 10-90 % fall spans about 4 in lag | about 3.5-4.5; exponential 22 | SM Fig. 9 read; ln10/(-ln0.9) = 21.9 | added here |
| B-03 | 200 K: 10.57 deg, 158.9 deg, 1.974 A | same | atan(4x-1); 180-2 theta; a sqrt(x^2+(1/2-x)^2), x=0.296639 | yes |
| B-03 | 300 K: 9.38 deg, 161.2 deg | 9.38, 161.23 | x=0.291316 | yes |
| B-07 | 0.006 A at 200 K, 0.0035 A at 250 K | 0.0059, 0.0035 | Fig. 3(c) inset at 600 dpi crop | yes |
| B-06 | n = 1.49+/-0.40, 1.03+/-0.26, 1.11+/-0.13 | 1.49+/-0.40, 1.03+/-0.26, 1.11+/-0.13 | 2x0.186/beta_m, relative errors in quadrature | yes |
| B-08 | 1.1 standard errors | 1.0 | 0.064/sqrt(0.06^2+0.022^2) | no, corrected |
| C-01 | speckle 3.3 um, about 500 per pixel, contrast 0.002 | 3.32 um, 510, 0.0020 | 1.105e-10x1.5/50e-6; (75/3.32)^2 | yes (coherent 50 um is an assumption) |
| A-03 | 1.3 standard errors from 0.33 | 1.33 | (0.33-0.25)/0.06 | yes |
| A-04 | about 13 points | 11 | counted, Fig. 2(a) inset | no, corrected |
| D-04 | 1e10 to 1e12 times shorter | about 1e12 | 10 s / few ps; 1000 s / few hundred ps | no, corrected |

## 3. Quotations

All 34 claim texts were matched with `build_claims.py`: 29 exact, 1 as words only, 4 not found. Checked by hand: A-01 and A-03 differ only by line-break hyphenation; C-10 by "quasi-2D"; C-11 (SM Fig. 6 caption) and D-06 (SM Sec. II) are verbatim in the supplement. All are verbatim. One quoted phrase in the synthesis ("distinct anomaly") was not verbatim and now reads "distinct anomalous response".

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table was updated to match. Blocked-by lines were removed from C-09, D-02 and D-05, which fail on their own grounds, and none was kept on C-08.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Critical) | The curves level off, so the plateau is the baseline | no | answered for the verdict; severity lowered to Major | SM Fig. 9(d-g) levelling; no headline falls, since the partial decays behind C-07 and C-08 survive in narrowed form |
| C-06 | Plateau baseline; steep shape is visible | no | verdict raised from Unsupported to Partially Supported | SM Fig. 9(d-g), Sec. IV.C: the decaying part has a defensible baseline and a steep fall; exponents stand only for that part |
| C-07 (Critical) | Steep falls are in the raw g2, without fits | no | verdict Partially Supported, severity Major | SM Fig. 9(g), SM Fig. 8 central region: the shape does not come from the forced zero; magnetic origin and exponents stay open |
| C-08 (Critical, Contradicted) | Unity applies only without a plateau; times rise 218 to 658 s | no; the earlier argument assumed a baseline of 1 | verdict Partially Supported, severity Major | Sec. IV.C baseline rule and SM Fig. 9(d-g): the trend is not contradicted; "critical slowing down" is not shown |
| D-02 (Critical) | Only a suggestion of a possible mechanism | partly | answered in the block; severity kept, confidence High to Medium | — |
| A-01 | Fig. 2(a) 3D term vanishes at T3D; two maxima are visible | partly | severity lowered to Minor | Fig. 1(g), SM Fig. 4(a), Fig. 2(a): two components stand; the width conflict is a correction here and is weighed in A-07 |
| A-03 | Exponent is close to 2D XY | yes | none | — |
| A-04 | 0.334 is close to 3D XY 0.345 | no | answered in the block | — |
| A-05 | 210 K dip in bond-length derivative; 3D peak exists | no | answered in the block | — |
| A-07, A-08 | The width rise is plain in Fig. 2(b); nu lies between 3D values | yes | none | — |
| B-03 | Table also shows a falling angle | no | answered in the block; kept | — |
| B-05, B-06, B-08 | 2D exponents agree within 1 standard error | partly | answered in B-06; kept, since compatibility is not a test and the other exponents differ | — |
| B-07 | Delta c_mag is loose wording for the derivative | no | answered in the block; kept | — |
| C-01 | Two steps are plainly visible | yes | none (that is the narrower form) | — |
| D-01 | Exponents above 1 are a recognised signature | yes | wording adjusted to C-07 | — |
| D-03 | Cited theory supplies the elastic mechanism | yes: Eq. 4 is what the paper derives and it yields no lineshape | none | — |
| D-05 | Static locking is established | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The plateau at the end of the 200-220 K curves was not addressed | Stated and weighed; contradiction of C-08 withdrawn | group_C, 05, 06, 00 | C-05 to C-08 | yes: C-06, C-07, C-08; severity C-05, C-07, C-08 |
| 2 | "Record length" and "last recorded point", although each series was 30 min | Now "plotted lag range", unexplained | group_C, 05, 06 | C-05, C-08 | with 1 |
| 3 | Pk2 conflict rated Major twice | A-01 Minor | group_A, 06 | A-01 | severity only |
| 4 | Point count, standard-error count, time ratio, 300 K figure reading | Corrected (section 2) | group_A, group_B, group_D | A-04, B-03, B-08, D-04 | no |
| 5 | n = 1.49+/-0.40 presented without saying it allows 2 | Said | group_B, 06 | B-06 | no |
| 6 | C-004 attached to a statement about baselines; [14] relied on unread | Reworded | 05, group_D | D-05 | no |
| 7 | [24] summary omitted its suggested anisotropy near TN; "et al. et al." | Corrected | 06 | A-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
