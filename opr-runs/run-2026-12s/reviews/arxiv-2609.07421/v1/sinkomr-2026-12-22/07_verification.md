# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wittrock et al., arXiv:2504.20958 | full_text | error | other (authors missing from the reference) | reference corrected; statement kept |
| C-006 | Suhl (1957) | metadata | could not open | none | stays unverified; no Critical or Contradicted finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-007, C-008 (6 sources). C-008 was raised from a record check to an abstract-level check in this phase. Records: `verify_citations.py` matched all eight after the C-005 correction.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-04: model C(0) | 30 ψp A²/m² | 29.99 ψp | Msat γ kBT ψf / (2πf π R0² d) = 236 × 0.127; Msat ħγ n k-integral re-derived from Eqs. 8-11 (∫s_k d²k = 4π/R²) | yes |
| C-02: ψp | 1 | 1 | Σ<u_j>² = 1 for any complete orthonormal thickness basis with equal occupation; √2 sin: (8/π²)Σ 1/j² (odd) = 1; single pinned mode 0.81 | yes |
| I-1: measured/model | 0.87, 0.43, 0.50 | same | 13/15, 13/30, 0.43/0.87 | yes |
| I-1: standard deviations | 2.3-2.7 | 2.2-2.7 | ln(2.0)/0.31 = 2.2; ln(2.3)/0.31 = 2.7 | corrected |
| I-1: R0 restoring agreement | 1.7 µm | 1.70-1.83 µm | 1.2/sqrt(0.50 or 0.43) | range given |
| C-05: budget | 25.7 %, 31 % | 25.7 %, 30.6 % | quadrature, with 2 × 0.1/1.2 for R0 | yes |
| D-07: n axis | 6.0e17 × C | 5.9e17 × C | tick positions on Fig. 1e: C 102.1 px per decade, 1e22 tick at C = 1.70e4 | yes (3 %) |
| D-07: Eq. 4 | 8.6e17 × C | 8.64e17 × C | 1/(145e3 × 1.055e-34 × 1.76e11 × 0.5 × 0.86) | yes |
| D-07: thermal points low by about 8 | 1e19 against 8.8e19 m⁻³ | the two figures were for different fields (154 and 238 mT) | C = 14: Eq. 4 1.2e19; with 1/ψf 9.5e19; axis 8.4e18 | corrected |
| D-07: uniform mode | 4.5e17 × C, ε = 0.82 | 4.55e17, 0.817 | 1/(Msat ħγ ε) | yes |
| D-10: angle axis | not previously checked | 9.8e-4 rad at C = 1e4 | sqrt(2C)/Msat | yes |
| D-06: onset angle and Suhl estimate | 1.2e-3; 0.02-0.06 rad; 20-50×; Δν ≈ 3 kHz | 1.15e-3; 0.024-0.063; 21-54×; 3.4-3.7 kHz | as in D-06 | corrected to about 4 kHz |
| D-03: thermal error bars reach zero | about 3 mW | about 5 mW | Fig. 1e | corrected |
| A-05: heating | roughly 10 % | about 7 % against 0.5 mW | (22 − 20.5)/22 | corrected |
| C-01 (sample) | 7.69 GHz | 7.69 GHz | 28.1 × sqrt(0.238 × 0.3145) | yes |
| A-04, A-01 (sample) | 145.5; 0.53 GHz | same | 5.82/0.04; 1/1900 ps | yes |
| D-05 (sample) | exponent about 0.4 | 0.43 | log(6e4/1.4e4)/log(30) | yes |
| New, D-11: band bottom at 154 mT | — | 2.3 GHz (scaled from Fig. 2b); 2.6-2.7 GHz (lowest-mode Kalinikos-Slavin, A = 3.7 pJ/m assumed) | f² = γ²B(B − Bk), Bk = 110 mT | new |

## 3. Quotations

All claim texts were matched by `build_claims.py` against the plain text: 35 exact, 1 as words only (D-05: superscript exponent), 3 not found (C-09 and D-01 break across pages; D-06 is hyphenated across lines). All three were checked by hand and are verbatim. D-07 was shortened and D-10 and D-11 added; all are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between blocks and synthesis table before the corrections. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (I-1) | p8 defines the magnon number by the mid-film amplitude; higher thickness modes contribute little | no | answered with evidence: that convention conflicts with Eq. 8; with equal occupation the sum is 1, and the lowest modes alone give at least 0.81 | — |
| C-04 (I-1) | Ψ = 1 is within errors; p9 says ellipticity and imperfect overlap lower the measured signal | partly | answered: ellipticity gives only 0.87; overlap is unquantified; 2.2-2.7 standard deviations remain | — (p9 states the effect but the conclusion of agreement does not depend on a measured value of it) |
| C-08 (I-1) | waveform and z dependence are reproduced | yes | none; Major, since the amplitude part of a headline claim is narrowed | — |
| D-07 (I-2) | Ψ is optional (p4), another convention was used; angle is right | partly | claim split: angle part is D-10 (Supported); no choice of factors in Eq. 4 reproduces the axis | — |
| D-09, F-01 (I-2) | factors below two do not change an order of magnitude | yes | none; a claim of absolute, fully quantitative numbers still needs one stated conversion and an uncertainty | — |
| D-06 (I-3) | the paper says only "likely"; three-magnon splitting is excluded | no: the review had accepted the exclusion | the exclusion is not shown at 154 mT; added D-11; D-06 blocked by D-11 | — |
| D-08 (I-3) | "n ≈ 1e22" is an order of magnitude and sublinearity is non-linear | yes | none; Major, since "non-linear scattering" is not identified | — |
| D-11 (new) | the dispersion, computed for this sample, excludes it | yes, in D-11 | rated Unsupported, not Contradicted: the band at 154 mT is an estimate | — |

No severity was lowered or raised for an existing claim.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review stated that the dispersion supports excluding three-magnon splitting; it is shown only at 238 mT, and estimates at 154 mT point the other way | D-11 added (Unsupported, Major); D-06 and I-3 rewritten | 02, group_D, 05, 06, ref_27 | D-06, D-08, D-11 | new claim |
| 2 | D-07 joined a correct part (angle) and a wrong part (n axis) under Contradicted | split into D-07 and D-10 | 02, group_D, 06 | D-07, D-10 | new claim |
| 3 | Thermal n comparison mixed two fields | same-field figures | group_D, 06 | D-07 | no |
| 4 | Authors' replies to I-1 not addressed | added | group_C, 06 | C-02, C-04 | no |
| 5 | Small numerical slips (standard deviations, R0, Δν, error bars, heating) | as in section 2 | group_A, group_C, group_D, 00, 06 | A-05, C-04, D-03, D-06 | no |
| 6 | C-005 lacked authors; C-008 was record-only | reference completed; abstract read | citations.json, 06 | none | no |

Final sweep: no source is marked removed or in error without correction; a search of the phase files found no use of the old statement that the dispersion supports the three-magnon exclusion.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Suhl 1957), cited in D-06 and in the references file for [27] as not opened; no verdict rests on it. The recollection of the first-order threshold in D-11 is marked there as unchecked and no verdict rests on it.
