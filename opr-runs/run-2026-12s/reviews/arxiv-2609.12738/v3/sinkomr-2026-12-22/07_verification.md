# Verification log

Done in a fresh context: yes
Web access: yes (sources checked against the copies downloaded in this run; identifier records looked up with verify_citations.py)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Zhang et al., Nature 611, 467 | full_text | error | other (source misdescribed) | patched: it does mention Se substitution (higher saturation magnetization, weaker CMR); nothing on weaker anisotropy. A-05, E-04, ref_29 and synthesis corrected |
| C-009 | Das and Mukhopadhyay, arXiv:2512.14298 | full_text | error | unsupported | the quotation attached to it (zero-field intercept) is from C-005 and is not in this paper; removed from B-05, B-05 now cites C-005, new quotation recorded for A-06 |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources). Records: seven match; C-007 and C-009 differed only because no year was written, now added. C-003's quotation had dropped "Mn3Si2Te6" from the sentence and is now verbatim. C-007 was opened beyond its abstract.

## 2. Numbers

Fig. 3 was digitized again independently: the embedded image was extracted and flipped, axes calibrated on the frame and major ticks, and each colour fitted separately by a robust Fourier series (harmonics 1-7, legend excluded). Figs. 1, 2, 4, 5, 7, 8 and 9 were looked at for the values resting on them.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: A3, MSTS30 5 K, 1-9 T (Ω cm) | 0.18, 0.22, 0.17, 0.13, 0.14 | 0.180, 0.209, 0.171, 0.127, 0.139 | fit | yes |
| D-01, I-1: A1, same | 0.44, 0.48, 0.35, 0.14, 0.02 | 0.434, 0.485, 0.352, 0.140, 0.025 | fit | yes |
| D-01: A3(9 T)/A3(1 T) | 0.8, 1.0, at most about 8 | 0.77, 1.09, at most 7 | ratios of fits | yes |
| D-01: B³ factor 1 to 9 T | 729 | 729 | 9³ | yes |
| D-02: A3/A1, MSTS30 / MSTS8 | 0.41, 0.45, 0.49, 0.91, 6 / 0.47, 0.41, 0.50, 0.41, 0.72 | 0.41, 0.43, 0.49, 0.91, 5.5 / 0.42, 0.40, 0.49, 0.41, 0.73 | fits | yes, within reading error |
| D-02: Fig. 9 ratios | spectrum 2.75, plotted about 9 | 2.77, 9 | 448/162; 0.135/0.015 | yes |
| D-04: 30 K ratios | 0.81, 0.42, 0.20, 0.14, 0.06 / 0.20, 0.38, 0.11, 0.84, 0.90 | 1.18, 0.34, 0.19, 0.14, 0.06 / 0.19, 0.39, 0.12, 0.84, 0.90 | fits | yes; MSTS8 at 1 T is noise-level and uncertain |
| B-04: ρxy at 90°, 5 K, 1 T, angle sweep | 0.69, 0.35 | 0.691, 0.347 | odd part | yes (field sweeps 0.41, 0.20 in Fig. 7) |
| B-04: B∥ab / B∥c at 4 T | 14-20 | 13.8, 20 | 0.62/0.045; 0.46/0.023 | yes |
| A-05: anisotropy fields (T) | 8, 10, 19 | 7.7, 10.2, 19.2 | 7·M_ab/M_c | yes |
| A-02: x | 0.085, 0.296 | 0.085, 0.296 | Se/(Se+Te) | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text: 21 exact and 6 as words only. Five (B-03, B-05, C-01, E-02, E-07) were not found because of hyphenation, page breaks and columns; these and the six were read against the text and are verbatim. D-04 was placed on p. 5; it is on p. 4 (corrected).

## 4. Consistency

claims.json was rebuilt from the registry and the blocks with build_claims.py. The synthesis table was updated to the same values (B-05 severity, E-04 confidence).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Faster in-plane saturation; lower K_eff and calculated energy | partly | answered with evidence (calculated fall is only about 15%; the cited fit's source also says high anisotropy persists) | — |
| B-04 | Antisymmetrized signal with B∥ab, symmetry allows it | yes | none | — |
| B-05 | The B = 0 values give the saturated signal and its temperature trend, which is all the text concludes | no | severity lowered Major to Minor | p. 6, App. B: finite at 5 K, negligible at 30 K, decreasing with T. The zero-field values are the high-field intercepts, so replotting leaves these as written |
| C-02 | A3 is larger in MSTS30 | yes | none | — |
| C-03 | Fig. 4(c) shows growth | yes (authors' own fits in Figs. 8, 9) | none | — |
| D-01 | A3/A1 ∝ B² with A1 ∝ B; cubic regime is perturbative | yes | none | — |
| D-02 | Figs. 8 and 9 also give a ratio rising with field | yes | none. Kept Critical: a rise from 1 to 9 T does not give the linear B² law, on which D-01 alone rests | — |
| D-03 | Ratio exceeds 1 in MSTS30 | yes | none | — |
| D-04 | Third harmonic is small at 30 K | yes | none. The absolute suppression stands; the ratio contrast does not (MSTS30 about 0.9 at 7-9 T) | — |
| E-01 | App. D: C3 permits a cubic term giving sin 3θ | partly | answered; wording "no constraint" narrowed to "no 3θ periodicity" | — |
| E-02 | The ordered state's magnetic symmetry permits R_xyx (p. 9) | no | answered in the block | — |
| E-05 | Both grow with x and fade on warming | yes | none | — |
| E-06 | Temperature, composition and harmonic trends together | yes | none | — |
| E-07 | Se substitution does change the harmonics | partly | answered: not a narrower form of the anisotropy-route claim | — |
| E-08 | Third harmonic is larger where in-plane M is larger | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [29] said to contain nothing on Se substitution | it reports higher magnetization, not weaker anisotropy | group_A, group_E, ref_29, synthesis, citations | A-05, E-04 (confidence High to Medium) | no |
| 2 | Quotation from [4] attributed to arXiv:2512.14298 | B-05 rests on [4] (C-005); source marked corrected | group_B, synthesis, citations | B-05 | no |
| 3 | B-05 rated Major | Minor; moved to minor points | group_B, synthesis | B-05 | severity only |
| 4 | "Nearly flat or falls" stated for all curves; some 10 K and 20 K panels rise | limited to 5 K | synthesis | D-01 | no |
| 5 | "Threefold axis does not constrain θ" too strong | reworded | group_E, synthesis | E-01 | no |
| 6 | M_ab saturation below 0.1 T stated without sample | MSTS30 only | group_E | E-02 | no |
| 7 | D-04 page | p. 4 | registry, group_D | D-04 | no |
| 8 | Missing replies and authors' own fit values | added | group_A, C, D, E | A-05, C-03, D-02, D-04, E-01, E-02, E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a misattributed or misdescribed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 was checked at abstract level only; C-001 to C-006 and C-009 were read as preprints.
