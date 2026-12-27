# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked)

## 1. Sources

Records: `verify_citations.py` matched 11 entries of the original 13; C-005 and C-007 were rate-limited (HTTP 429) and were found on a second lookup. Quotations: C-006 and C-010 matched in the downloaded texts; the other eleven matched the OpenAlex abstract. Sources used in D-04 and A-08 had no entry and were added.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Tan et al., arXiv:2107.11034 | abstract | error | other | B-05 named the stacks "Pt/CoB"; narrowed to Pt/CoB/Ir and Ir/CoB/Pt. Source kept |
| C-012 | Zhang X et al., ref. [8] | abstract | could not open (does not show the cited point) | — | left unverified |
| C-014 | Bansal et al., ref. [29] | metadata | could not open | — | added as unverified |
| C-016 | Sapkota and Mazumdar, ref. [32] | metadata | could not open | — | added as unverified |

Valid: C-001 to C-009, C-011, C-013, C-015 (12 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, 3a vacancies, (003)/(006)/(009)/(0012) | -17/+6/+15/-19 % | -17.0/+6.0/+15.5/-19.5 % | own script: F = f_Se o(3a) + 2 f_Se o(6c) cos(2πl·0.2117) + 2 f_Bi cos(2πl·0.4008), 10 % vacancy | yes |
| A-03, 6c vacancies | +25/-2/+26/+44 % | +24.9/-1.5/+26.2/+43.6 % | same | yes |
| A-03, which site | 3a central, 6c borders the gap; Fig. S3(a) blue = 6c | same | 3a Se at z = 0 has Bi at ±0.068 c (octahedral); Fig. S3(a) red atoms sit on the cell corners, blue include the two body-diagonal (u ≈ 0.21) positions | yes |
| A-05, c from positions | 28.0 to 28.9 Å | same | c = lλ/(2 sin θ) | yes |
| A-05, other shifts | not stated | (0015) 47.5° to 47.8°, (0021) 68.7° to 69.4° | pixel positions, Fig. S2(a) at 600 dpi | added |
| A-07, Antoine | 3.2e-6, 2.0e-4, 4.3e-3 (°C); 2.5e-2, 0.18, 0.87 (K) | same | log10 P = A - B/(T + C) | yes |
| B-04 | µ0Hk = 2Keff/Ms; Ki/t 2.74e5 to 3.65e5 J/m³ | same (2.73e5, 3.65e5) | Ki/t = µ0Hk Ms/2 + µ0Ms²/2 | yes |
| B-06, Fig. S2(b) | 4.9° peak down about 2.5 times | 330 to 130 counts; in Fig. S2(a), height over floor 26 to 11 | figure reading and pixel check | yes |
| E-01, Fig. S2(a) | (003) 10 to 2, (006) 40 to 12 over floor | 11 to 2.6, 45 to 14; (009) 5.1 to 2.7; (0012) 2.4 to 2.5; (0015) 25 to 38; (0018) 2.5 to 3.5; (0021) 4.4 to 4.0 | pixel maxima over baseline at 31-36° | yes, but higher orders were omitted |
| E-02 to E-04, FFT | 570 and 350 nm; relative width 0.69 to 0.39 | 570 and 380 nm; 0.73 to 0.45; absolute width 0.64 to 0.60 µm⁻¹ | own FFT of the 600 dpi panels | yes within processing differences |
| B-02 | 1.16 to 1.22 | same | 643/555, 630/515 (values as read in Phase 0) | yes |
| C-07 | 1.24 ± 0.18 | same | 730/590, quadrature | yes |
| C-09 | 2.31e-6 Å⁻² T⁻¹ | same | 2.695 fm per µB | yes |

## 3. Quotations

All 42 claim texts were matched with `build_claims.py`: 39 exact, 3 as words only (A-01, D-01, E-12; checked by hand, verbatim), none missing.

## 4. Consistency

No mismatch found before the changes. `claims.json` was rebuilt from the registry and the blocks, and the synthesis table was edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Se loss is still indicated whichever site it is | partly | severity lowered to Minor | Sec. 4 (p. 5) says only "driven by Se loss" and the abstract names no site, so conclusions stand with the site withdrawn |
| B-05 | It is offered only as "consistent with" | no | severity lowered to Minor | Abstract and Sec. 4 make no interface statement; dropping the explanation leaves them as written |
| B-06 | Peak position and width are unchanged, so "very similar" | yes (period survives, intensity does not) | none | — |
| C-05 | The paper warns about the absolute σM | no | severity lowered to Minor | Sec. 3.2 (p. 4) caveat; abstract and Sec. 4 do not use the sharpening |
| D-01 | The loss is at the top surface, from avoidable oxidation | partly | answered in the block; confidence Medium | — |
| D-02 | No magnetic deadness appeared, which is what "effectively" means | yes | confidence Medium | — |
| D-06 | It is stated as following from sheet-film thermal stability | yes | none | — |
| E-01 | Higher-order reflections are as strong at 200 °C | no | answered with evidence; verdict kept (no electronic measurement) | — |
| E-03 | The period change is large | yes | none | — |
| E-06 | Features are called "skyrmion-like" in Sec. 3.3 | yes (abstract says skyrmion) | none | — |
| E-07 | The wording is "supports the assumption" | yes | none | — |
| E-08 | A null result needs no image | yes | none | — |
| E-09 | It is hedged as "likely" | no | severity lowered to Minor | Sec. 3.3 (p. 5) hedge; abstract and Sec. 4 do not name DMI |
| E-12 | Priority is for this class of stack | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity above the rubric's test | Major to Minor | group_A, group_B, group_C, group_E, synthesis, claims.json | A-03, B-05, C-05, E-09 | no (severity only) |
| 2 | E-01 omitted that higher orders do not weaken at 200 °C | added; summary and I-3 reworded | group_E, synthesis, claims.json | E-01 | no |
| 3 | A-05 missed that other peaks also shift rightwards; wording on positions too general | added; "in a periodic crystal" | group_A, synthesis, 05_methods, claims.json | A-05 | no |
| 4 | A-07 did not say ∼250 °C agrees with Fig. S1, nor that the Bi2Se3 row also fails | added | group_A, claims.json | A-07 | no |
| 5 | FFT figures stated more precisely than processing allows | ranges given | group_E, synthesis, claims.json | E-02, E-03, E-04 | no |
| 6 | Confidence High on judgements experts might weigh differently | Medium | group_D, synthesis, claims.json | D-01, D-02 | no |
| 7 | Stack names for C-010; "fixed" for a shared nuclear profile; garbled sentence in Topic 1 | reworded | group_B, synthesis, 05_methods | B-05 | no |
| 8 | Refs. [29], [30], [32] cited without table entries | C-014 to C-016 added | citations.json, synthesis | D-04, A-08 | no |

Final sweep: no source is marked removed or relied on where unverified.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. [8]; C-06 and the references section), C-014 (ref. [29]; D-04's description of it as a growth paper rests on its title), C-016 (ref. [32]; A-08 says it was not read). No Critical or Major finding and no Contradicted verdict rests on any of them.
