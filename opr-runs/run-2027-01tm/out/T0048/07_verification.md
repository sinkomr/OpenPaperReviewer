# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts downloaded earlier in the run were re-read)

## 1. Sources

No source had the result error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Meena et al. 2025 | metadata | could not open | — | stays unverified; D-03 stays Cannot Evaluate |
| C-010 | Corasaniti et al. 2021 | metadata | could not open | — | stays unverified; used only as cited by the paper |

Valid: C-001 to C-008 (8 sources). Records of all ten match on first author and year; the C-008 record lists a correction, not read. The eight quotations were found mechanically in the arXiv texts read. C-001 was reopened for eq. (1), eq. (2), N and Table I; C-004, C-005 and C-006 for the passages behind D-11, E-04 and C-06.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, synthesis | onset 0.26–0.35 eV | 0.263–0.348 | 2×131.5, 2×174 meV | yes |
| C-07 | v_F 0.98×10⁵ (N=40), 0.39×10⁵ (N=16) | 0.98, 0.39 | N×2452 m/s for slope 20×10³ per eV | yes |
| C-08 | 0.79×10⁵; 12% | 0.78; 11.8% | 40×4.904×10⁹/2.5×10⁶; 0.11/0.93 | yes |
| D-07, Topic 2 | m* 0.083, 0.093 at 75 meV | 0.084, 0.098 | m/(1−(ε∞−1)mω²/ωp²) with damping, ħωp(m0)=0.3713 eV | no, corrected |
| Synthesis | rise 20–35% | 20–40% | 0.084/0.07, 0.098/0.07 | no, corrected |
| D-07 | factor 1.9 | 1.87 | 140/75 | yes |
| E-02 | 2.14 µB | 2.14 | (6/7)(5/2) | yes |
| C-12 | ratio 2.5 | 2.47 | 42/17 | yes |
| A-02 (Fig. S1, reread at 900 dpi) | 1−R 0.025/0.037/0.046 and 0.052/0.053/0.055 | 0.025/0.036/0.044 and 0.052/0.050/0.053 | reading ±0.005 | yes |
| D-10 (Fig. 4b, redigitized by colour) | rms from line 0.05, 0.07 meV | 0.05, 0.08 | linear fit, 13–49 meV | yes, second value updated |
| D-09 | rms 0.02 quadratic, 0.14 line | 0.03, 0.10 | as above | conclusion holds, values updated |
| D-08 (Fig. 4b,d) | calculated rise 0.8–1 meV, 1.3 at 70 meV | 0.3–0.6; 0.5–1.1 | reread of Fig. 4(d) | no, corrected (finding stronger) |
| C-01, C-02, C-03 (Fig. 3a) | 5 K − 40 K ≈0.4 at 0.6 eV, 0.3 at 1.1 eV; 7% at most | 0.5; 0.2; about 10% | reread | no, corrected |
| C-06 (Fig. 3a inset) | slopes 20, 25 ×10³; intercepts 0.07, 0.16 eV | 20, 24; 0.07, 0.16 | guide-line endpoints | yes |
| B-05 (Fig. 2a) | factor about 2 at 0.2 eV; 5.9 vs 5.1 at 0.8 eV | same | reread | yes |

New reading: the 10 K spectrum of Fig. 2(a) is ≈5.55 at 0.6 eV and ≈5.9 at 0.8 eV (10³ Ω⁻¹cm⁻¹, ±0.1), between the 40 K and 5 K values and nearer 5 K.

## 3. Quotations

All 41 claim texts were compared mechanically: 38 matched exactly. C-14, D-04 and D-09 were checked by hand and are verbatim (figure captions and line-end hyphenation break the match). The supplement quotation in C-10 was checked by hand.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` were rebuilt or edited together; the validator compares them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-11 | wording is hedged; FM critical fluctuations can persist at 10 K | yes | none (headline with no narrower form: Critical) | — |
| A-02 | SM S2 states the small facet gives poor signal-to-noise | yes | none; the 1/τ conclusions drop the caveat | — |
| B-05 | unfitted calculation, features within 0.05 eV; E_F offset on p.4 | yes | confidence High to Medium (a judgement experts may weigh differently) | — |
| C-02 | 5 K above 40 K over the whole range | yes | 10 K evidence added | — |
| C-03 | a "slight" increase of the same sign is in the calculation | no | verdict Contradicted to Partially Supported; confidence Medium; severity stays Major (summary sentence must be narrowed) | p.5 sentence says "slight spectral change"; Fig. 3(a) shows same sign near 0.47 eV and faintly to 1.05 eV |
| C-06 | E_F lies near the nodes (p.4) | partly | answered with C-001 and C-006 | — |
| C-07 | SM S3 gives 40 Weyl points, so N is inferable | partly | severity Major to Minor | abstract and summary (p.5) do not use v_F; the p.3 conclusion uses only PM/FM constancy, so it stands apart from C-06 |
| C-09 | σ1 and node positions barely change | yes | none | — |
| C-11 | E_F varies between samples | partly | answered with C-006, C-001 | — |
| D-02 | only the smallness of m* is used | no | severity Major to Minor | p.4: the localization inference rests on the very low mass, which holds at every temperature and for a much larger n |
| D-06 | both light, with a downturn | no | severity Major to Minor | abstract sentence 4 and summary p.5 claim only the small mass and the hump (judged in D-05, D-07) |
| D-07 | the p.4 E_F offset could account for 75 against 140 meV | no | answered; stays Major (summary repeats the claim) | — |
| D-08 | calculation omits impurity and phonon scattering; both turn up | no | verdict stays Contradicted; severity Major to Minor | abstract and summary (p.5) claim no 1/τ agreement, so correcting the p.4 sentence leaves them standing |
| D-10 | linearity is plain in Fig. 4(b) | yes | none | — |
| E-03 | shifts of ≤14 meV are weak; wording is "suggest" | partly | none; Weyl specificity depends on C-06 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Calculated 1/τ overstated | reread values | 00, group_D, 06 | D-08 | no |
| 2 | Fig. 3(a) differences understated at 0.6 eV | reread values | group_C, 06 | C-01, C-02, C-03 | C-03 (see §5) |
| 3 | 10 K control not used | added | group_C, 06 | C-02 | no |
| 4 | Apparent-mass figures slightly wrong | recomputed | 05, group_D, 06 | D-07 | no |
| 5 | Earlier v_F set beside the paper's without saying it uses a higher energy range; N called unstated without noting SM S3 | stated | group_C, 06 | C-06, C-07 | no |
| 6 | Source relied on in C-05 (paper ref. [17]) had no citation entry | statement reduced to what the paper says | group_C | C-05 | no |
| 7 | Fit residuals and 10 K readings slightly off | updated | 00, group_D, 06 | D-09, D-10 | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (paper ref. [14]): the comparison with the Shubnikov-de Haas mass (D-03) and the 1.7 µB value as the paper quotes it (E-02, whose finding rests on C-006). C-010 (paper ref. [41]): the germanide part of C-14, which rests on the description in C-001. No Critical or Major finding rests on either.
