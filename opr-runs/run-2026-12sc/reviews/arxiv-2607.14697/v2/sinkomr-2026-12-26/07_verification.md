# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Kirtley, Rep. Prog. Phys. 73, 126501 (2010) | full_text | error (one of the statements attached to it) | unsupported | the "only z + lambda is fixed" attribution removed from B-04, D-04, I-3, methods Topic 2 and checklist P-25; the point now rests on the paper's Eq. (1) and the London z sweep. The resolution statement (B-05) is supported and kept |

Valid: C-001 to C-010 (10 sources). Records of C-001 to C-008, C-010 and C-011 matched by DOI lookup (`verify_citations.py`); C-009 is the paper's own deposit and has no DOI in the table. Quotations of C-001, C-002, C-003, C-004, C-006, C-007, C-010 and C-011 were matched against the fetched texts; those of C-005 and C-008 against the OpenAlex abstracts; C-009 against the notebooks.

## 2. Numbers

The analysis scripts were rerun on the deposited data. Map orientation agrees with the printed Figs. 4 and 6.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1 | background 3600 / 3000 / 340-390 / 57 nT | 3637 / 3021 / 344-392 / 57 | clipped plane fit, sum of x and y changes | yes |
| B-01 | correlation 0.93 | 0.927 | smoothed Figs. 4(a), 4(b) | yes |
| B-01 | 20 against 9 maxima | 20 / 9 | threshold detection, two diagonal halves | yes |
| C-02, C-03, I-1 | net about +7 quanta | +4.5 (quadratic 3.3, cubic 3.7, median only 7.4) | plane-subtracted flux integral; Fig. 4(a) gives 22.9 (quadratic 21.3) against 22.5 | no: corrected. The +7 was a difference of by-eye counts at one quantum each |
| E-01 | 2^-8 | 2^-8; 2^-6 without the unnumbered corner feature | 3+2+1+2 non-flips | yes, caveat added |
| D-04 | 8.8 / 4.2 um; free 14.8 um, 1.9 quanta; 79 vs 82 nT | same | 2D London refit | yes |
| D-04 | z 5.3-7.6: 10.0-7.9 and 5.3-3.5 um | same | z sweep | yes |
| B-04 | z = 5.3 +- 0.6 um | 5.35 +- 0.61 | ten Fig. 4(a) vortices, one quantum | yes; conditional (z 5-9 um with flux free), now stated |
| D-05 | disk 220-450 vs London 80-105 nT | 221-452 vs 78-103 | residual rms | yes |
| D-01 | 0.2-1.0, 0.9, 0.3, 4-9 um | same | refits | yes |
| D-08 | about 10^4 | 1.0 x 10^4 | (9/0.089)^2 | yes |
| D-03 | 17 % | 16.9 % and 17.4 % | 10.4/8.9, 5.4/4.6 | yes |
| F-03 | 2 pi^2 EJ / N | same | N EJ (1 - cos 2 pi/N), large N | yes |
| methods Topic 3 | colour bars off by 2 to 12 | 1.4 to 15 | data span in mPhi0 over bar value | no: corrected |
| E-03 | residuals up to 1.4 times noise | up to about 1.9 | rms of features 4, 8, 9 over map noise | no: corrected |
| B-03 | mean 6.63, sd 0.22 um | 6.633, 0.216 | Fig. S5 values | yes |
| Section 4 | 95 % densification | 94.6 % | 3.15 / 3.33 g/cm3 | yes |

## 3. Quotations

All 37 claim texts were matched against the paper text with `build_claims.py`: 27 exact, 5 as words only, 5 not found. B-07, C-04, C-06 and F-03 were checked by hand and are verbatim (line breaks, symbols and figure interruptions). D-08 was a truncated fragment and was replaced by the full sentence from p.7. Words-only matches (B-03, B-05, D-04, D-06, F-06) differ only in symbols.

## 4. Consistency

`claims.json` was rebuilt from the blocks after the changes; the synthesis appendix was edited to match. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | A SQUID map has an arbitrary offset and slope; it is not the field | partly | answered with evidence: most of the slope cannot be a field during cooling; no calibration of the stated bound is shown either way | — |
| C-02 | Fig. 3(c) is empty; Figs. 4(b), 5(a) show both signs, which a uniform field cannot give; a smooth gradient does not give the Fig. 6 pattern | partly | answered with evidence (recurring signs; net flux 4.5 against 1.1); the gradient point conceded in C-02; verdict kept | — |
| C-03 | Mixed signs cannot come from the applied field | yes | number corrected; kept | — |
| E-01 | Position, occupation and width do change | yes | kept | — |
| E-02 | Pinning explains recurring places; the claim is only that | partly | severity lowered Major to Minor | Sec. III C, p.8: the inference is about where vortices form; that sites recur survives, and neither abstract nor conclusions rest on the pinning inference. The sign problem stays under C-02 and E-01 |
| B-04 | The claim concerns the +-0.5 um from roughness, which cannot change the broad-vortex result | partly | severity lowered Major to Minor | Sec. II, p.3 and Appendix A, p.10: the statement is about roughness; z from 5.3 to 7.6 um moves the broad lambdas by about 1-2 um, so "several um" survives |
| D-04 | z = 6.6 um is stated; one quantum is the natural value; more flux only raises lambda | partly | severity lowered Major to Minor | p.7 and Appendix B, p.11 state the assumption; the finding is a missing error budget, and the conclusion (several um) survives |
| D-05 | More flux or a different z cannot make lambda compact | no | answered in the block and I-3; kept, because the question is whether the length is a penetration depth | — |
| D-01 | The paper itself lists values down to about 1 um | yes | kept: the abstract states the contrast without that qualification | — |
| D-07 | The text says "suggesting" | yes | kept: Sec. IV repeats it as a frozen structural footprint | — |
| D-08 | Worded "It is probable" | yes | kept | — |
| D-09 | Worded "most likely" | yes | kept: no control variable at all | — |
| F-03 | Worded "possibly" | yes | kept: Conclusions use total coupling energy for topological protection | — |
| F-04 | Slow-cooling fluxoids are known | yes | kept | — |
| F-05 | The micrograph is of the same material | yes, wording softened | kept | — |
| G-02 | The images show where flux is trapped | yes | kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Net flux in Fig. 4(b) given as +7 from by-eye counts | +4.5 (3.3 to 7.4) by integration, checked on Fig. 4(a) | group_C, synthesis | C-02, C-03 | no |
| 2 | Background read as favouring a real field without the counter-evidence | stated that most of it cannot be a field during cooling | group_B, group_C, synthesis, methods | B-01, C-02 | no |
| 3 | C-011 cited for z + lambda | attribution removed, entry marked corrected | group_B, group_D, synthesis, methods, checklist, citations | B-04, D-04 | no |
| 4 | B-04, D-04, E-02 rated Major | Minor (defence pass); moved from section 3 to section 4 | group_B, group_D, group_E, synthesis | B-04, D-04, E-02 | severity only |
| 5 | Zero-field test attributed only to C-001 | polarity balance from C-003 added | group_B, methods, citations | B-01 | no |
| 6 | Colour-bar factor and residual factor wrong | 1.4 to 15; about 2 | synthesis, group_E | E-03 | no |
| 7 | Corner feature counted without saying the paper does not number it | 2^-6 alternative added | group_E, synthesis | E-01 | no |
| 8 | D-08 claim truncated | full sentence | registry, group_D | D-08 | no |
| 9 | "Unrelated micrograph" overstated; duplicated "et al." | reworded and fixed | group_F, synthesis | F-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-011 for the removed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 and C-008 were read as abstracts only; the E_J formula of [20] and the resolution figure of [47] remain unchecked and are not relied on. References [23] and [24] were judged by their titles only (C-06, Minor). Not verified: the inversion of Figs. 3(e) and 5(c,d) (no code), Movie S1, and the physical origin of the map background.
