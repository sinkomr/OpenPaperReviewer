# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result "error". The sources below could not be opened far enough to support a statement. The review uses none of them as the basis of a verdict.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Sarkar 2022 | metadata | could not open | — | kept, marked unverified; only its title is used |
| C-005 | Liu 2021 | metadata | could not open | — | kept, marked unverified |
| C-007 | Kim 2020 | metadata | could not open | — | B-07 stays Cannot Evaluate |
| C-016 | Sonier 2000 | abstract | could not open | — | checklist benchmark stays an unverified judgement |
| C-017 | Hsieh 2018 | metadata | could not open | — | named only as not read |
| C-018 | Ding 2022 | abstract | could not open | — | named only as not read |
| C-019 | Jangid 2025 | abstract | could not open | — | named only as not read |
| C-020 | Motla 2022 | abstract | could not open | — | named only as not read |
| C-021 | Fesenko 1991 | metadata | could not open | — | named only as not read |

Valid: C-001, C-002, C-003, C-006, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (12 sources). C-002, C-013 and C-014 were read as abstracts. C-013 to C-021 are sources that phases 1 to 6 named but that had no entry; they were added here. Record lookup (`verify_citations.py`): 21 of 21 match. C-008 was fetched again. C-002 was checked against the saved OpenAlex record; the publisher page was not requested.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09, I-1 | resistivity slope -5.9 T, orbital 4.1 T | -6.1 T, 4.2 T | line fit to the vector coordinates of the Fig. 2(d) points with H > 0.1 T; × 0.693 | no, small; updated |
| C-09, I-1 | magnetization slope about -4 T, 2.8 T | -3.92 T, 2.7 T (subsets -3.6 to -4.5) | same, all 10 points | yes; updated |
| C-02, C-03 | 3.79, 5.57 T | 3.785, 5.567 T | GL form fitted to the extracted points (checks the extraction) | yes |
| C-09 | 2.15 T | 2.148 T | 0.693 × 3.10 | yes |
| C-10 | α_M 0.9 and 1.1 | 0.89 and 1.09 | √2 × 2.7/4.33; √2 × 4.2/5.47 | yes |
| C-11, I-1 | Pauli fields 4.33, 5.47 T; 65-90% | 4.33, 5.47 T; 63-88% | 1.86 × 2.33; 1.86 × 2.94; 2.7/4.33 and 3.79/4.33 | yes; rounded to 60-90% |
| D-03 | C/T excess 2.7; BCS C/T ≈ 18 | 2.6; 18.2 | 10.4 − 7.8; 2.43 × 7.51 | yes; 2.6 used |
| D-02 | R_H 9.7 × 10⁻¹¹, n 6.4 × 10²⁸ | 9.7-9.8 × 10⁻¹¹, 6.4 × 10²⁸ | fit line (±10 T, ±0.097-0.098 µΩ cm), figure re-read; 1/(R_H e) | yes |
| F-01 | m* 11.8, v_F 1.21 × 10⁵, l 15 Å, ξ0 720 Å, T_F 5700 K | 11.81, 1.21 × 10⁵, 15.5, 714, 5714 | Eqs. 19-23 with n = 6.37 × 10²⁸ | yes |
| C-07 | 49.5 mT, 44 mT | 49.5, 43.8 | sqrt(2 µ0 × 0.236 γ_v T_c²), V_m = 9.885 cm³; Φ0/(2√2 π λ ξ) | yes |
| C-08 | Gi ≈ 1.3 × 10⁻⁶; 36% | 1.33 × 10⁻⁶; 36% | Eq. 7; 4 × 7/78 | yes |
| C-05 | dirty-limit λ ≈ 500 nm | 498 nm; 490 nm without n | Eqs. 19-22; sqrt(ħρ0/(π µ0 Δ0)) | yes |
| G-02, I-2 | 2.3 × 10⁻⁴ emu/mol; 2× Pauli; ~10 emu/g; 0.13 µ_B | 2.32 × 10⁻⁴; 2.26; 11.6; 0.126 | 0.09 × 84.93/33000; 3.23 × 10⁻⁵ × 3.18; 0.21 spin-1/2 moments of 1 µ_B; Curie law at 1.8 K | yes |
| B-06 | 8 times below | 8.3 | 10⁵/12001 | yes |
| E-04 | 574 nm; 540-630 nm | 575; 537-629 | Brandt relation with σ_FLL = 0.325 µs⁻¹ and σ_N = 0.21, 0.33 | yes |
| E-09 | about 7 µT | 6.7 µT | 0.0057 µs⁻¹ / γ_µ | yes |

## 3. Quotations

All 49 claim texts were matched against the paper's text: 37 exact, 8 as words only (A-03, B-06, B-08, C-08, D-01, D-05, D-06, E-07) and 4 not found (C-06, D-02, D-04, E-08). The 12 that were not exact were read against the paper; they differ only by line breaks, subscripts and fraction layout. D-02 marks its omitted words with an ellipsis. Supporting quotations from the arXiv copies (C-001, 003, 006, 009, 010, 012, 015) were matched mechanically.

## 4. Consistency

After the repairs, verdict, severity, confidence and tier agree for all 49 claims between the blocks, Appendix A and `claims.json`. C-03 listed B-03, a Supported claim, under Blocked by; removed. C-10 listed C-09 under Blocked by although it also fails on its own; removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | 3.79 T is stated as an estimate from the standard GL form | yes | none: the same points give 2.7 T with WHH, so the number must be weakened | — |
| C-03 | the resistive value is reported as such, and the paper says the resistive T_c may be filamentary | yes (C-03, I-1) | none: §IV uses the value without that caveat | — |
| C-09 | -3.10 T may come from the magnetization points nearest T_c | partly | answered with evidence: fits to all points and to the higher- and lower-field subsets give slopes of 3.6 to 4.5 T | — |
| C-10 | spin-orbit scattering from Ta (§IV) suppresses paramagnetic limiting, so it may indeed be negligible | partly | verdict Contradicted → Unsupported, confidence High → Medium; severity stays Major | §IV names spin-orbit interaction; no rate is fitted, so the claim may be true but is not shown |
| C-11 | each extrapolated value is near the Pauli field for its own T_c | partly | answered in C-11; confidence High → Medium; verdict and severity stay, as the bulk value is model-dependent (2.7-3.8 T) | — |
| D-03 | the upturn is the start of the jump; bulk superconductivity does not rest on it | partly | verdict Contradicted → Partially Supported (the anomaly is there and data stop at 1.95 K, so they do not contradict a jump); severity Major → Minor | Fig. 2(a) shielding and TF-µSR, Fig. 4(b), (c), §III.c: the bulk conclusion (§IV) stands, and the weak-coupling statement uses θ_D and T_c, not the jump |
| G-02 | the sentence only says "consistent with previous studies" | yes | none: the analog is unnamed and one of the three citations is Cr-free by title; headline claim in a narrower form | — |
| G-04 | "promising platform" is prospective, Cr is present by composition, and the ZF electronic rate Λ may be a sign of moments | no, for Λ | answered with evidence in G-02, G-04 and I-2; verdict and severity stay | — |

No finding is Critical. The Contradicted verdicts that remain (B-06, C-07, C-09, D-02, F-03) each rest on a location in the paper.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 judged Contradicted and Major | Partially Supported, Minor; issue I-2 moved to the minor points, old I-3 renumbered I-2 | group_D, 06 | D-03 | yes |
| 2 | C-10 judged Contradicted although the review itself allows that the claim could be true | Unsupported, Medium; spin-orbit reply added | group_C, 06 | C-10 | yes |
| 3 | Fig. 2(d) slopes were read by eye | replaced by fits to the vector coordinates | group_C, 06 | C-02, C-09, C-11 | no |
| 4 | C-11 confidence High for a judgement on extrapolation | Medium; reply on matched T_c added | group_C, 06 | C-11 | no |
| 5 | "No sizeable moment" stated without its limits, and Λ not weighed | limits and Λ added; "indicates" → "suggests" | group_G, 06 | G-02, G-04 | no |
| 6 | E-05 and E-04 did not use the cited literature | Brandt abstract added (supports E-05) | group_E, 06 | E-04, E-05 | no |
| 7 | Sources named without a citation entry; "not opened" statements now out of date | entries C-013 to C-021; wording updated | group_C, group_E, group_G, 01, 06 | C-10, E-01, E-04, E-05, G-01 | no |
| 8 | Dirty-limit λ check used the disputed carrier density | n-independent estimate added | group_C | C-05 | no |
| 9 | "Prior Cr-HEA work ... is not cited", although the paper cites [28] and [34] | narrowed to the 2026 study of the same family | 06 | G-03 | no |
| 10 | Blocked-by entries on C-03 and C-10 | removed | group_C | C-03, C-10 | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-004 (Sarkar): that one of the works cited for Cr suppression is Cr-free by its title (G-02, I-2). Title and record confirmed only.
- C-005 (Liu), C-007 (Kim): only that they could not be read (G-02, B-07).
- C-016 (Sonier): the benchmark of checklist item P-15.
- C-017 to C-021: no statement rests on them.
