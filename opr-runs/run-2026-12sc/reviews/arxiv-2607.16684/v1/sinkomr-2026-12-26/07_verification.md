# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files, the paper and the downloaded sources, not the reasoning behind the review.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-003 to C-018 (17 sources). The id C-002 is not used anywhere. Record lookup: 17 of 17 match after the years and identifiers were added to the reference texts (before that, all 17 were flagged for the year only). Quotations of C-003 to C-018 were matched against the downloaded arXiv texts: all found except C-009, where the text layer renders "≥" as another glyph. Passages behind the Contradicted verdicts were checked again: C-006 (text and Figs. 2 and 3), C-005, C-008, C-009 (D-04), C-007, C-011 (E-02), C-017 (G-03). Passages in C-003, C-004, C-013 and C-016 were also checked. One venue error outside the citations table: `04_references/ref_13.md` named Nat. Phys. for ref. [13]; the paper's list gives Advanced Materials (corrected).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-3: critical scattering rate | 1.5 meV at 10 K | 1.52 meV | 1.764 × 0.0862 meV/K × 10 K | yes |
| D-08: alpha velocity | about 2 eV Å | 2.05 eV Å | dashed line in Fig. 3b: 0.266 eV over 0.130 Å⁻¹ | yes |
| D-08, I-3: extra MDC width | 0.0008 Å⁻¹ | 0.00076 Å⁻¹ | 1.52 meV / 2000 meV Å; range 0.0005-0.0015 for 3-1 eV Å | yes |
| D-08: "ten times too coarse" | 10 | 13 | 0.01 / 0.00076 | yes (order of magnitude) |
| D-05, I-2: excluded doping | about 0.05 at two standard errors | 0.05 | 2 × 0.025 | yes |
| C-07, I-1: p difference | 0.05 ± 0.035, 1.4 standard errors | 0.05 ± 0.035, 1.41 | √(2 × 0.025²) = 0.0354; errors assumed independent | yes |
| A-02: Pr-excess curve | 1.19 mOhm cm at 3 K | about 1.21 at 2.6 K | vector end point, calibrated on panel b ticks | no, corrected; verdict unaffected |
| A-06: Fig. 1e levels | 90 % 12.7, 50 % 10.65, 10 % 8.7, 1 % 6.1 K | 12.7, 10.7, 8.8, 7.1 K | vector path; normal value 44.3 Ohm at 15-16 K; axis of panel f | 1 % wrong, corrected; verdict unaffected |
| F-02: dashed Pauli line | 13.25 T | 13.17 T | (223.36 − 170.35) / (223.36 − 82.45) × 35 T | no, corrected to 13.2 T |
| F-04 (random) | 12 at T/Tc = 0.6 | 12.1 | 35.1 / 2.9 | yes |
| F-06 (random) | 8.5 T | 8.48 T | Φ0 / (2π × (6.23 nm)²) | yes |
| F-07 (random) | 51 T | 51.4 T | √12 Φ0 / (2π × 6.23 nm × 3.56 nm) | yes |
| B-03 (random) | 0.45 | 0.45 | 0.0165 / 0.0365 | yes |

Figure readings behind Major findings: Fig. 3g and 3h were checked on the rendered page and by redrawing the two momentum curves from their vector paths. The narrow, separated beta peaks in (g) and the broad envelopes with shallow minima in (h) are confirmed. The (h) curve is also noisier and drawn on a different vertical scale, and no width is fitted.

## 3. Quotations

All 52 claim texts were matched mechanically against the paper's text: 50 exact, 2 matching as words only (B-10, G-03; checked by hand, only symbols and hyphenation differ), none missing.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before the corrections. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Fluxes were optimized; details are in the Methods | yes | none; no composition is supplied | — |
| B-02 | Onset matches the resistive one; configuration is in Methods and Fig. S3 | partly | answered with evidence (block now says the unavailable material may answer part) | — |
| B-09 | Uncapped and spacer films, ARPES p = 0.09, negative R_H | yes, B-09 and D-05 | none | — |
| C-06 | Ca film conducts as well as parent films; a more resistive Sr 0.01 film superconducts; S5 | partly | answered with evidence; "confirm" still goes further than a disorder measure allows | — |
| C-07 | p = 0.09 + x agrees with ref. [12] | yes | none | — |
| D-04 | The exclusion of doping rests on the ARPES count; the dome still differs in low-temperature sign | no | severity lowered, Major to Minor | Fig. 3d and p.3 ("Together, the ARPES and Hall measurements"): the ARPES count carries the conclusion, so correcting the sentence changes none |
| D-05 | ARPES places the film at the parent value | yes | none; the bound is a few per cent | — |
| D-08 | Sentence says only "unlikely"; transport shows no gross added disorder (Sr 0.01 film superconducts at higher resistivity) | no | verdict lowered, Unsupported to Partially Supported; severity stays Major | Figs. 2e, 2f, 3e: no gross added disorder stands; exclusion at the pair-breaking level does not |
| D-10 | The sentence cites the alpha panels, whose widths agree; beta comparison is by eye with unequal noise | partly | verdict lowered, Contradicted to Partially Supported; severity stays Major | p.3-4 ("comparable MDC linewidths for the α band") and Fig. 3e: holds for alpha; Fig. 3g-h does not show it for beta |
| E-04 | 10 % film is in Fig. S6 | yes | none; not supplied | — |
| E-06 | Own Ca films define the gap; optimization is argued | yes | none | — |
| G-02 | Rapid suppression by holes is itself against a simple dome | yes | none | — |
| G-04 | Wording is "suggesting"; anisotropy contrast is large | yes | none; the separate-regime premise is partly shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-10 "Contradicted" rested on a visual reading of bands the sentence does not cite | Partially Supported; caveats added to block, I-3 and figure caption | group_D, 06_synthesis | D-10 | yes |
| 2 | D-08 did not weigh the paper's transport evidence; estimate's "Tc0" could be read as the zero-resistance value; its meaning not bounded | Partially Supported; wording and limit of the estimate stated | group_D, 06_synthesis | D-08 | yes |
| 3 | D-04 rated Major | Minor; I-5 removed, entry moved to the minor list | group_D, 06_synthesis | D-04 | no (severity) |
| 4 | Fig. 1e 1 % point wrong; axis assumption unstated | 7.1 K; assumption stated | group_A, 00_extraction | A-06 | no |
| 5 | Fig. 1b end value | about 1.2 mOhm cm below 3 K | group_A, 00_extraction, 06_synthesis | A-02 | no |
| 6 | Pauli line position | 13.2 T | group_F, 00_extraction, 06_synthesis | F-02 | no |
| 7 | Ref. [13] venue | Advanced Materials | 04_references/ref_13 | B-10 | no |
| 8 | Reference texts lacked year and identifier; notes on C-006, C-009 | added | citations.json | — | no |
| 9 | Evidence added | ref. [25] sentence in F-03; Methods/S3 caveat in B-02; Sr 0.01 film in C-06 | group_F, group_B, group_C | F-03, B-02, C-06 | no |
| 10 | "A Major verdict" wording for D-04 | "A Contradicted verdict" | 04_references/ref_4, ref_7, ref_9 | D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv versions; published versions were not opened.
