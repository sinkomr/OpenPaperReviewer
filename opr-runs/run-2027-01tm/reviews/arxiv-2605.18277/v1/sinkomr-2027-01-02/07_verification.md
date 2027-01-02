# Verification log

Done in a fresh context: yes
Web access: yes

Same model and effort as recorded in `run.json`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Rikken, Folling and Wyder, PRL 87, 236602 (2001) | abstract | error | unsupported | The review called it the Bi-helix work; its abstract names only "model systems". C-03 now rests that on Pop et al. (C-005), which attributes the value to it. Statement corrected. |

Valid: C-001 to C-003, C-005 to C-015 (14 sources). Records checked with `verify_citations.py --strict`: 15 of 15 match on first author and year; titles were compared by eye with the records returned. Quotations of C-001, C-002 and C-005 to C-014 found mechanically in the copies read; C-003 and C-004 re-read from OpenAlex abstracts. C-015 rests on the quotation recorded in Phase 4. No reference printed a title that the script could compare, except C-014.

## 2. Numbers

Figures were re-rendered at 350 dpi (Figs. 2, 3, 4).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-3: Fig. 4a maxima | 0.865, 0.385 µV; ratio 0.445 | 0.866, 0.389; 0.449 | pixel positions against the 0 and 1 µV ticks | yes |
| B-03: I² prediction | 0.16, 0.14 µV | 0.16, 0.14 | (200/500)²; Fig. 2i gives 2×0.07 at 200 µA | yes |
| D-05, C-02: Fig. 3d at 10 K | +0.34, -0.19 µV | +0.34, -0.195 | odd 0.267, even 0.073, ratio 0.27 | yes (review: 28%) |
| C-02: Fig. 3f | 0.47, 0.34, 0.115, 0.035 | 9 T curve: 0.45, 0.32, 0.105, 0.031 | the stated values were near the 3 T curve; the calculation uses 9 T | corrected |
| C-02: computed γ | 0.41, 0.46, 0.19, 0.066 | same | 2V2ω/(V1ω × 9 T × 0.5 mA), V1ω from Fig. 2h | yes |
| C-02: ratios | 0.86, 1.35, 1.6, 1.9 | 0.91, 1.4, 1.8, 2.1 | computed/9 T curve | corrected |
| C-03: γ' | 4×10⁻¹⁴ to 4×10⁻¹³ m² T⁻¹A⁻¹ | 4×10⁻¹⁴ to 4×10⁻¹³ | 0.32 × 130 nm × 1 to 10 µm | yes |
| B-05: lateral ΔT | 16 mK | 15.9 mK | 0.43 µV/(3 µV K⁻¹T⁻¹ × 9 T) | yes |
| B-05: mean rise | 2-24 mK | 2.4-24 mK | 0.21 µW × 285 nm/(κ × 5×10⁻¹¹ m²) | yes |
| B-05 (added): G(80 K)/G(20 K) needed | about 20 | 19 | ν ratio 0.15 (Fig. 4a) × R ratio 7.0 (Fig. 2h) / V2ω ratio 0.055 (Fig. 2i) | new |
| D-02: R(80 K)/R(10 K) | about 10 | 9.8 | 2.94/0.30 | yes |

Axis assignment: Fig. 2a,b and p. 4 put the current along c; Figs. 2 and 3 define x along the current and y in plane; the paper puts b along y. Ref. [9] (preprint) defines N as E_y for −∇T along x with B along z, and N_b and ν_b = 3.7 µV K⁻¹T⁻¹ by the gradient direction b, ν_c = 0.05 by c. A gradient along b therefore gives a field along c, the direction of V_xx. The Nernst argument uses the right coefficient.

## 3. Quotations

All 34 claim texts were matched against `paper_plain.txt`: 26 exact, 2 as words only (C-01, C-03), 6 not found (B-01, B-02, B-03, B-06, C-02, E-06). All eight were compared by eye with the text; the differences come from broken symbols and line breaks.

## 4. Consistency

`claims.json` was built from the registry and blocks after the corrections. The synthesis table was updated for C-02 and D-02. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 (Critical) | p. 6: Joule heating excluded (S10(b)), also frequency and contacts; V2ω(T) falls much faster above 20 K than a Nernst voltage would | partly | both points added to B-05 and I-1; verdict and severity kept, Medium confidence, stated as provisional on S10(b). The temperature argument needs the unknown heat path and flake ν | — |
| A-04 | S5-S9 show five devices | yes | none | — |
| B-03 | The sentence cites Fig. 2i, which is quadratic | partly | added: Fig. 2i also covers 200 µA, so the panels conflict | — |
| B-04 | Parity, angle, current tests and S5, S7, S10 | yes (B-05) | none | — |
| B-07 | The angle dependence follows Eqn. 2 with P along b | yes | none | — |
| C-03 | 0.5 does exceed the three values listed | partly | answered: ref. [34] gives about 1 and 100 for polar conductors | — |
| C-04 | The figures are in the supplement | yes | none | — |
| D-01 | γ in Fig. 3f reaches half maximum near 23 K, so the signal does become significant around 25 K | no | reply accepted in part: narrower statement rewritten; B-05 listed under blocked-by, since "eMChA" rests on it. Headline rule keeps Major | Fig. 3f; verdict unchanged |
| D-02 | The paper uses eMChA for the second-harmonic signal (p. 3, p. 7, Fig. 4a label), which does show a hump | no | verdict lowered from Contradicted to Partially Supported, confidence High to Medium; severity kept | p. 3 (R2ω is the eMChA), Figs. 3d, 4a: the hump exists in that quantity; it is not in γ and peaks at 20 K, so the conclusion survives only in that form |
| D-03, D-04 | Both signals are large near 25 K and linear in B | yes | none | — |
| E-01 | Eq. (11) of Supplementary Note 2 | no | added to E-01; an equation does not show a "pronounced" response in this material | — |
| E-02, E-03, E-05, E-07 | Supplementary notes and figures | yes (Cannot Evaluate) | none | — |
| C-02 (Major before) | Whatever the error in Fig. 3f, the shown data give the same maximum and a steep fall above 20 K | no | severity lowered to Minor | Figs. 2h, 3d give γ = 0.41-0.46 at 10-20 K and 0.19 at 30 K; "up to 0.5" (p. 6) and the rise around 25 K stand after correction |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 3f values not from the 9 T curve | 9 T values and ratios | group_C, 00, synthesis | C-01, C-02 | no |
| 2 | C-02 severity too high | Major to Minor; former I-4 moved to minor points, later problems renumbered | group_C, synthesis, claims.json | C-02 | no (severity) |
| 3 | D-02 read "eMChA" as γ only | Contradicted to Partially Supported, Medium | group_D, synthesis, claims.json | D-02 | yes |
| 4 | D-01 reasoning understated the paper's data | narrower statement, blocked-by B-05 | group_D, synthesis | D-01 | no |
| 5 | Counter-argument from temperature dependence missing | added | group_B, synthesis | B-05 | no |
| 6 | Bi-helix attribution rested on an abstract that does not say it | rests on C-005; noted that ref. [34] carries the same list and points to the optics paper | group_C, ref_22, citations.json | C-03 | no |
| 7 | Fig. 4b stated as another device without qualification | "apparently" | group_A, 05, synthesis | A-04, D-04 | no |
| 8 | Paper's replies not recorded | added | group_B, C, E | B-03, C-03, E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Supplementary Material, the published version and the correction to ref. [39] were not read.
