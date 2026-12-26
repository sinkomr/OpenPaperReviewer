# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the environment's network settings: publisher and repository copies of [33] and [48] could not be fetched)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Ghigo et al. 2026, [33] | abstract | could not open | — | kept as unverified; F-03 does not rest on it |
| C-014 | Torokhtii et al. 2020, [48] | abstract | could not open | — | kept as unverified; A-04 rests on the paper's own inputs |
| C-015 | publisher correction to [3] | metadata | could not open | — | added (it was cited in the synthesis without an entry); marked unverified there |

Valid: C-001 to C-011 and C-013 (12 sources). Record lookup (`verify_citations.py`) on the first 14 entries: 14 matches. Full-text quotations of C-001 to C-006, C-009 and C-013 were matched against the copies downloaded in this run; the abstracts of C-007, C-008, C-010, C-011, C-012 and C-014 were fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | Δfr/fref 0.45×10⁻⁵, ΔXs ≈ 19 mΩ | 0.38×10⁻⁵, 16 mΩ | 2×2060×0.38×10⁻⁵ | no; corrected, finding stands |
| A-04 | ΔXs error 10 and 35 mΩ; ΔRs 0.65 and 2.2 mΩ | 9.9, 35.0; 0.65, 2.2 | 2G√2·6×10⁻⁶; G√2·0.022/Q | yes |
| C-01 | agreement about 15 % | η +19–26 %, kp +15–18 %, χ within 3 % | own solver, 1.02 T, sample #2 | only in part; wording widened |
| C-03 | #1 at 82.5 K reads 13.45 mΩ; gap 11–17 % | #1 reads 14.05; gaps 8, 17, 14 % (#1–#3); 6, 1, 14 % at 76 K | Fig. 5 re-read at 500 dpi; own solver | no; corrected |
| D-10 | inset needs 140(1 − t) T; factor 1.44 | 25 T at t = 0.81 against 38 T; factor about 1.5 | ωc2τ = η/(πħn) = 0.185; Bc2 = m*ωc2/e | yes, factor reworded |
| E-04, E-05 | ratio 23; kp +20/−14 % | 23; +20/−14 % | Fig. 9; re-solve at λ0 = 120, 180 nm | yes |
| E-08 | rms 0.022–0.025 | 0.021–0.025 | fits to kp of #2, Tc free | yes |
| E-09 | Up 33 meV correct, 87 as printed | 33, 88 meV | χ = 0.08, 74 K | yes |
| D-07, D-08 | 0.32 per Cu; ωc2τ 0.18 | 0.32; 0.184 | unit cell 1.74×10⁻²⁸ m³ | yes |
| D-12 | within about 1.5; reading ±30 % | ratios 0.7–1.1 as plotted, 0.45–0.75 after D-10 | Fig. 4 of [71] | no; verdict lowered |
| E-06, B-06, F-01 | 1.04 T; 0.2–0.8 %; 0.6 | 1.03 T; 0.19–0.77 %; 0.60 | as in the blocks | yes |

## 3. Quotations

All 43 claim texts were compared mechanically with the paper's text: 40 exact; B-06, D-09 and D-10 not matched because a table, page break or second column interrupts them, and checked by hand (verbatim). F-04 was verbatim but omitted the hedge that opens its sentence ("It appears that"); extended. C-03 omits the closing parenthesis on larger noise, which its block now reports.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Major) | The measured curves repeat across three pieces, so the real precision is far better than the quoted inputs suggest | no | severity lowered to Minor | Sec. IV, Figs. 4, 5: the reproducibility shows the parameters are not in doubt; only the error description needs correcting |
| B-02 (Major) | Pieces from different sections agree, and zero-field transitions superpose | yes | none | — |
| C-03 (Major) | The fourth curve is noisier; three curves suffice | in part | severity lowered to Minor | Appendix, p.12 ("affected by larger noise"): a four-curve fit leaves η at or above literature, kp within 10 % and χ non-zero, so every conclusion stands |
| D-05 (Major) | The crystals serve as APC-free references and η is not below them | yes | none | — |
| D-06 (Major) | "Microscopic" means electronic properties; kp is a defect effect by design | no (the block counted kp) | answered with evidence: kp argument removed; confidence Medium; severity unchanged (headline narrowed) | — |
| E-08 (Major) | Tape holds nanorods, Eq. 11 fits, weak-pinning forms fail | in part | reply added to block; unchanged, since other strong pinning is not excluded and the sentence says "definitively" | — |
| F-03 (Major) | χ(T) is measured (Fig. 10); lower temperatures are stated only as expected | no | verdict raised to Supported | Fig. 10 and Sec. VI (p.11): the sentence claims a temperature-dependent role and no more |
| F-04 (Major) | The sentence is hedged and the model's limit below 10 GHz is stated | no | severity lowered to Minor | Sec. VI last paragraphs ("Mean field models can give only an upper limit"), Sec. VII ("could play a dominant role"): no conclusion rests on it |
| F-05 (Major) | [20] shows mean-field behaviour above about 5 GHz | no | verdict changed from Unsupported to Partially Supported; severity unchanged | Sec. V (p.7) and Sec. VI (p.11), citing [20]: the model form has support above the crossover; accuracy on these tapes remains untested |

No Contradicted verdict changed (A-03, D-10, E-09 re-checked against Figs. 3, 8 and 10 and Eqs. 8b, 12).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Sample #1 reading and C-03 range; 76 K agreement held for one sample only | re-read and re-solved | group_C, 00, 05, 06 | C-03 | no (severity Minor) |
| 2 | Agreement of re-inversion overstated | widened; confidence Medium | group_C, 05, 06 | C-01 | no |
| 3 | Defence pass results | as in section 5 | groups A, D, E, F, 06 | A-04, D-06, E-08, F-03, F-04, F-05 | F-03, F-05 |
| 4 | Claim text omitted "It appears that" | extended | 02, group_F | F-04 | no |
| 5 | "Excellent agreement" accepted although D-10 moves l | Partially Supported, Minor | group_D, ref_71, 06 | D-12 | yes |
| 6 | Frequency-shift value; 26.5 GHz EPR feature said not shown (it is in Fig. 3(b)) | corrected | group_A | A-03, A-05 | no |
| 7 | Spread 15–17 % (is 15–19 %); factor of five (four); factor 1.44 (1.5) | corrected | group_B, group_D, 00, 06 | B-01, D-05, D-10 | no |
| 8 | Source cited without an entry | C-015 added | citations.json, 06 | — | no |

Final sweep: no source was marked as an error; a search of the phase files found none of the superseded figures.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 ([33], χ ≈ 0.01 at 25 K, mentioned in F-03), C-014 ([48], the origin of the Q, fr and G uncertainties, A-04), C-015 (content of the correction to [3], synthesis Sec. 6). The 5 GHz value of [20] was not seen (C-04, Cannot Evaluate). No Critical severity or Contradicted verdict rests on an unverified source.
