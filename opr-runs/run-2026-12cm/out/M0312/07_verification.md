# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Litvyak et al. 2023, n-GaAs local field | full_text (preprint) | error | unsupported | E-01 said the source "found the Knight contribution" by varying polarization; it found it insignificant. Statement corrected in E-01 and ref_12. |
| C-011 | Ref. [20], GaAs:Mn conference abstract | none | could not open | — | Added to the table; a title search found bibliography entries only. No statement rests on its content. |

Valid: C-002 to C-010 (nine sources). Records of C-001 to C-010 were looked up with `verify_citations.py`: all match; C-001 and C-005 titles carry MathML in the registry record and were compared by eye. Recorded quotations of C-001 to C-007 were matched mechanically in the preprint texts. C-009 and C-010 had no Phase 4 record; their quotations were taken from the downloaded preprints in this phase. C-008 rests on the abstract recorded in Phase 4 and was not re-fetched; no Major finding rests on it. C-004's hyperfine constants were used to redo the temperature calculation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, group B: θf with bulk g | 51.7, 31.1 μK | 54.6, 32.8 μK with C-004 constants | θ = I(I+1)/3 · h Bx ΣxAf / (kB g μB BN) | yes; C-004 constants now used |
| I-1: θf with g = 0.1 | 227, 137 μK | 240, 145 μK | × 0.44/0.1 | updated |
| B-03: row 2 ratio from Eq. (1) with Be | 3.13 | 3.81 | (122² + 14²)^½ / (19² + 14² + 22²)^½ | no; corrected |
| B-02, I-1: "15 μK does not follow; 19 μK" | 19 μK | 15.5 (Be off at zero field), 19.0 (from θf without Be), 25.9 (Be on) | three readings of Eq. (1) | no; statement replaced |
| B-03: table ratios | not stated | 1.56, 4.22 if BL² is dropped from the denominator, against 1.57, 4.25 | Eq. (1) variant | added |
| A-02, I-2: baseline and width | 17.4 %; 4900 G | 17.38 %; 4907 G | 22.12 − 2 × (22.12 − 19.75); 1700/(22.12/19.75 − 1)^½ | yes |
| A-04: Eq. (3) at BN = 1500, Bx = 100 G | 11.7 % | 11.67 % | 22/(1 + (1600/1700)²) | yes |
| A-05: BN from the Fig. 3 dip | about 1000 G | 970–1055 G | 1700 (ρ0/15.8 − 1)^½ − 9.5 | yes |
| F-05: τc | 7.9 ns; 2π × | 7.93 ns; 49.8 ns | (ξ − 3)^½ / 3.2 × 10⁸ | yes |
| F-05: source long-τc value | 17 ns | 16.7 ns | 2 × 9.4^½ × 2.72 ns | yes |
| C-01–C-03: Fig. 4 widths | 13.8, 16.2 G; 12–17 G | 13.8, 16.2 G; independent reading of the 22 % points 13.6 G | unweighted fit of Bx/(Bx² + B²)^½ | yes |
| D-01, D-02: Fig. 5, 22 % | BKL 38–56 G | 29.5 (\|Bz\| ≤ 80 G), 38.5 (≤ 130 G), 49.5 G (all) | refit of digitized circles | partly; range widened to 30–56 G |
| D-02: Fig. 5, 11 % | BKL 35–57 G, consistent with 43 G | 42–46 G (template points); 42–58 G (crosses read by eye, centre added) | refit, two readings | only partly; reported as 42–60 G, reading-dependent |
| F-01, I-4: ξ | 5–22 | about 3–25 | (30/17)² to (60/12)² | no; corrected |
| D-03: zero crossings | 22 G; 10–12.5 G | −23 G; −11 to −14 G | linear fit to central points | yes |
| B-06: source-based local field | about 40 G | 39.9 G | 65 kHz / (5^½ × 729 Hz/G) | yes |
| E-05: 75As field at ε = 4 × 10⁻⁴ | 25 G | 26 G with QS11 from C-009 | eQS11ε/(ħγ √15) | yes; source value now used |

The scripts' point lists for Figs. 4 and 5 were compared by eye with the figure images. The Fig. 2 crop used in the synthesis was compared with its caption: the caption is accurate.

## 3. Quotations

All 33 claim texts were matched against the paper's text: 32 exactly, one (E-01) as words only. E-01 was checked by hand (pp. 7–8, across a page break) and is verbatim. Table 2, Eqs. (1), (4) and (5) and the passage giving τc were checked on the page images.

## 4. Consistency

`claims.json` was rebuilt from the registry and the scrutiny blocks after the changes; `build_claims.py` reports no problem. The synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | A nuclear field reappearing along a new transverse axis after demagnetization to zero is itself the test of a spin temperature; a frozen longitudinal polarization would not do that | no; the block said no measurement could have failed | Supported (was Partially Supported, Major) | p. 4, the two-stage protocol; Figs. 4 and 5. A dwell-time series is an optional control, which the rubric does not count against a verdict |
| B-04 | The temperatures are offered as estimates, the cooling fields are low, and "microkelvin range" holds even with g = 0.1 | partly | Supported (was Partially Supported, Major) | p. 2 ("we estimated"), p. 10 Table 2: every corrected value stays between 1 μK and 1 mK |
| C-02 | Eq. (6) includes the Knight part in BL, and halving the polarization does not reduce the width | no | Supported (was Partially Supported, Major); the Be conflict stays under D-03 | Eq. (6), p. 7; Fig. 4: the measured width is BL by the paper's definition |
| E-01 | Widths that do not fall on halving the polarization bound the Knight part | partly | Supported (was Partially Supported, Minor), for consistency with C-02 | Fig. 4 |
| E-02 | Three terms in Eq. (6); dipolar is 1–2 G, Knight is bounded by the polarization test, so quadrupole remains | partly | Supported (was Partially Supported, Major) | pp. 7–8, Eq. (6), Fig. 4: exclusion holds whatever the Fig. 5 Be is |
| F-05 | τc is a side estimate the paper says it did not test, and the long-correlation reading survives with 8 ns | no | severity lowered to Minor; verdict stays Contradicted | p. 9 ("no separate experiments"); conclusions p. 11 do not use the value, and ωNf τc ≈ 2.5 > 1 |
| A-02 | A Lorentzian fit with an offset is ordinary | yes | none | — |
| A-04 | The setup's own Hanle curve may differ and have no baseline | yes | none | — |
| B-02 | 15 μK follows from θi if the Knight field vanishes at zero field | no | block and I-1 rewritten; verdict and severity unchanged because of the g-factor scale | — |
| B-03 | Small arithmetic slips; bulk g used on purpose | partly | answered with evidence; unchanged | — |
| D-02 | 43 G is quoted as approximate | yes | none; range updated | — |
| D-03 | a⊥ ≈ 8 nm gives 20 G | no | answered: it does not remove the conflict with the 14 G width; unchanged | — |
| F-01 | The full-range fits give an even larger ξ | partly | wording updated; unchanged | — |
| F-02 | "Known for bulk GaAs" may rest on Ref. [20] | no | wording corrected; unchanged, since no value is stated | — |
| F-03 | The 1–4 range is cited to the literature | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Row 2 ratio from Eq. (1) given as 3.13 | 3.81; added that dropping BL² reproduces both ratios | group_B, synthesis | B-03 | no |
| 2 | "15 μK does not follow; the paper's inputs give 19 μK" | Depends on the treatment of Be; restated | group_B, synthesis | B-02 | no |
| 3 | Temperatures computed with constants from no opened source | Constants of C-004; 240 and 145 μK with g = 0.1 | group_B, ref_8, synthesis | B-02, B-03 | no |
| 4 | C-001 misdescribed | Corrected; citation status "corrected" | group_E, ref_12, citations | E-01 | no (see row 8) |
| 5 | BKL ranges and "11 % data agree with 43 G" depended on one reading of the crosses and on the fit range | 30–56 G (22 %), 42–60 G (11 %); ξ 3–25 | group_D, group_F, methods, synthesis | D-02, F-01 | no |
| 6 | "No bulk value is given or cited" | No value stated; Ref. [20] is cited for a range and was not opened (C-011) | group_F, synthesis, citations | F-02 | no |
| 7 | B-01 too severe | Supported | group_B, methods, synthesis | B-01 | yes |
| 8 | B-04, C-02, E-01, E-02 too severe (see defence pass) | Supported; blocked-by removed from C-02, E-01, E-02 | groups B, C, E, synthesis | B-04, C-02, E-01, E-02 | yes |
| 9 | F-05 rated Major | Minor | group_F, synthesis | F-05 | severity only |
| 10 | E-05 used quadrupole moments from memory | QS11 from C-009 | group_E | E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The one source with an error (C-001) is used only in its corrected form.

## 7. Outcome

Verdicts: 11 Supported, 16 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate. Severities: 9 Major, 13 Minor, none Critical.

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-011 (Ref. [20]): no finding rests on its content; F-02 and F-03 note that it could not be read. Also not verified: published versions of the preprints read; Ref. [2] beyond its abstract (F-06, confidence Low); Table 1 and its Ref. [23] (E-04); the digitized refits, which depend on how overlapping points in Fig. 5 are read.
