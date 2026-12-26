# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

The record lookup (`verify_citations.py`) matched all 13 entries with no mismatch. For C-004 and C-007 the script did not compare the titles because of markup in the registry record; the titles it printed agree by eye.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Mobasser and Hart, Proc. SPIE 524, 137 (1985) | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001 (abstract only), C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources). Quotations were matched mechanically in the downloaded texts, except C-001 (compared with the Crossref abstract) and C-006 and C-011 (two-column text, compared by eye). C-001 carries a Contradicted verdict (A-05) on its abstract: OpenAlex lists no open copy and an arXiv title search found none, so A-05 confidence was lowered.

## 2. Numbers

Values read from figures were re-derived from vector paths of a fresh export of the PDF pages; axis calibrations of Fig. 3 were checked against its tick marks. Both review figures regenerate byte for byte.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-2 | 377 weight 135, 40, 20 (15, 200, 330 K); no 330 K peak | 135, 40, 20 (Fig. S6, by eye); Fig. 3 integrals 150, 40, negative | linear baseline 345-410 cm⁻¹; 330 K peak height 0.39 | yes |
| D-01, I-3 | sum-rule residual 2 (510-540), 3 (372-382) | 1.96, 2.95 | Iaa + Iab* − Irr − Irl | yes |
| D-01 | three forms 2.6, 1.6, 0.6 at 510-540 | 2.59, 1.61, 0.64 | three combinations | yes |
| D-01 | band 0.4-0.9 at 15-100 K, none at 200, 330 K | 0.40-0.93; below 0.4 in magnitude | linear baseline, windows 500-550 and 510-540 | yes |
| D-02 | 150 K: 0.03-0.3 | about zero to 0.48 | several windows and baseline edges | no, corrected |
| E-05, E-07 | 4.6 times too broad | 4.6 | 13.8 / 3 | yes |
| E-05 | zero-point 0.05 Å | 0.047 Å | √(ħ²/(2M·17 meV)), M = 54.9 u | yes |
| E-05 | "coupling" 0.004 meV | 0.0041 meV is the change of D; matrix element about 0.023 meV | 5 × 0.048 × 0.05 / 2.9; × 2S√(S/2) = 5.6 | no, corrected |
| E-05 | weight 135 against 290 | 135, 290 | Fig. S6 | yes |
| E-05 | phonons up to about 17 meV | 17.25 meV at Γ, about 17.5 in Fig. S7 | Table III, Fig. S7 | yes |
| C-04 | background 20.39 − 0.01365ν, scatter 0.17 | same | Fig. 2 minus Fig. 4(a) | yes |
| C-04 | Table V lower by 4.4 at 400, 4.2 at 525 | 3.85, 4.23 | implied background minus 15.6667 − 0.0119ν | no at 400, corrected |
| E-03 | 561/488 height above 10; 230 varies 1.7 | 11.8; 1.7 | Fig. S3 | yes |
| E-04 | weights 149, 128, 42, 29; factor five | 149-150, 128-129, 42-44, 29-30 | Fig. 3, two baselines | yes |
| B-01 | ratio near 250 | 250 | 1500 / 6 | yes |
| E-06 | 1 : 0.86 : 0.19 : 0.28 | same | 129, 29, 42 divided by 150 | yes |
| A-02 | 28 cm⁻¹ = 0.84 THz | 0.84 | 28 × 0.02998 | yes |

## 3. Quotations

All 33 claim texts were matched against the plain-text extraction: 30 exact, B-01 as words only, D-02 and E-05 not found. All three were compared by hand with the text and are verbatim (hyphenation and a column break). The quotations added in this phase ("activates an additional excitation", "is compatible with weak ferromagnetism and chirality") are in the abstract and conclusion. Source quotations are covered in section 1.

## 4. Consistency

No verdict or severity differed between blocks, synthesis appendix and `claims.json`. `claims.json` was rebuilt with `build_claims.py` after the edits.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Both features are absent at 330 K and fade on warming; the broad band's magnetic origin is fixed independently by spin-wave theory | partly; the second point was not addressed | answered with evidence (B-02 block, I-2); verdict and severity kept: the onset is still not located and the 377 cm⁻¹ peak has no independent support | — |
| D-01 | Eq. (1) is standard; the band survives all equivalent forms, three wavelengths and exceeds the stated noise; the conclusion says only "compatible with" chirality | no; the stated noise level and the conclusion's wording were missed | reply added; "no uncertainty" corrected. Severity kept Major: the abstract says "indicates", the unclosed sum rule is not mentioned in the paper, and robustness to it was shown by this review only | — |
| E-05 | The assignment is worded as an attribution, the width mismatch is stated, and polarization weights agree | partly | reply added; severity kept Major: the abstract states the activation as fact and alternatives are untested | — |
| E-07 | Energy and weights agree, and spin-phonon coupling in MnTe is known independently | partly | reply added; severity kept Major: the stated limitation is not carried into "demonstrate" | — |

Contradicted verdicts were each checked for a reading under which the claim holds. A-01: the anomalous Hall effect needs spin-orbit coupling (C-002 text). A-02: a THz magnon in MnTe (C-007). A-05: the abstract of the paper's reference [19] reports both items, in films. C-04: the printed XX coefficients do not regenerate the plot. D-03: the URu2Si2 source uses crystal-field states. E-03: holds for 230 and 278 cm⁻¹, not for 377 cm⁻¹ as printed. E-04: depends on which "three main peaks" are meant; kept, confidence lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | High confidence on a verdict resting on an abstract | Medium; search extended | group_A, 06, ref_19, citations.json | A-05 | no (confidence) |
| 2 | Verdict depends on an ambiguous phrase, rated High | Medium, ambiguity stated | group_E, 06 | E-04 | no (confidence) |
| 3 | Change of D called the coupling | both values given | group_E, 06 | E-05 | no |
| 4 | "No uncertainty is given" overlooked the stated noise level and Fig. S4 caveat | corrected to no error bars; residual not discussed | group_D, 05, 06 | D-01, D-02 | no |
| 5 | 150 K range and noise bumps | range and wording corrected | group_D | D-02 | no |
| 6 | 4.4 counts at 400 cm⁻¹ | 3.9 | group_C | C-04 | no |
| 7 | E1u overtone offered without saying C-007 puts E1u near 155 cm⁻¹ | added | group_B, citations.json | B-04 | no |
| 8 | C-007 position on 122, 141 cm⁻¹ stated too simply | two-phonon possibility added | group_B | B-03 | no |
| 9 | Fig. S6 zero weight read as a measurement | said to be set to zero | group_B | B-02 | no |
| 10 | "Any" phonon-magnon combination gives a similar energy | "many" combinations reach the range | group_E | E-05 | no |
| 11 | C-012 listed as a paper reference | shown as [45] | 06 | none | no |
| 12 | Probable slip in the SM sentence not mentioned | added | group_E | E-03 | no |

Final sweep: no source was found in error, so none had to be removed from any phase file.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (record and title only): the remark that reference [22] is titled as a study of Raman scattering from phonons and magnons. No verdict rests on it. C-001 is confirmed from its abstract only.
