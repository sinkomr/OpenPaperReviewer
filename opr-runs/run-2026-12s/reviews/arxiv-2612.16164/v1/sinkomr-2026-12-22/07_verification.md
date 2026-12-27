# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012, C-013, C-015 to C-023, C-025 to C-027, C-029 to C-031 | paper references [1]-[3], [5], [6], [9], [11]-[13], [15], [16], [19]-[21], [23], [26] and the [26] correction | metadata | could not open (record only) | none | entries added as unverified; only their records and notices are stated |
| C-028, C-032 | notices on [23] and [25] | metadata | could not open (content not read) | none | entries added as unverified; the review states only that they exist |
| C-024 | Sze and Ng, [18] | none | could not open | none | entry added as unverified; nothing rests on it |

Valid: C-001 to C-011, C-014 (12 sources). Quotations for C-002, C-005, C-009, C-010 and C-011 were matched against the full texts, and the value 101 W/(m K) at 7.0e18 cm⁻³ was found in C-002. Quotations for C-001, C-003, C-004, C-006, C-007, C-008 and C-014 were matched against the abstracts, re-read through their OpenAlex records. The record lookup matched every entry with an identifier; one lookup (C-030) kept returning HTTP 429 and had been confirmed by a direct Crossref query.

No entry had a wrong or unsupported use. One statement in Phase 1 about records was wrong (correction 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-03 | diffusion time 3.5 ms; half-rise 0.5 ms | 3.44 ms; 0.48 ms | (4.6e-4)² / (101/(2329×705)); ×0.1388 | yes |
| I-1 | τ 77 to 90 s; 71.7 against 90.1 is "20% lower" | 0.796 | 71.7/90.1 | yes |
| I-2, C-05 | cold-plate rises 46 and 36 K; ratio 0.67 | 46.1, 36.1; 0.667 | (36.1/42.6)/(46.1/36.3) | yes, with the stated assumption |
| I-2, C-05 | die 0.2 K/W; 200 W for 40 K | 0.200; 200 W | 4.6e-4/(101×22.8e-6); 40/0.2 | yes |
| I-2 | Fig. S2 less than half of Fig. 5 | 0.46, 0.43 | 19.5/42.6; 15.5/36.3 (figures re-read) | yes |
| I-3, D-01 | 39.5/45.0, 51.8/62.6, 54.6/65.6 °C; 40 °C at 93 and 71 s; 50 °C at 158 and 112 s | same | figures re-read, linear interpolation | yes |
| I-3 (old wording) | τ smaller "only because the fitted rise is smaller" | not supported | a plateau height alone does not set a time constant; free refit c = 0.0182 and 0.0158 /s; half of own rise at about 100 and 104 s | no: rewritten |
| C-01 | fitted value at t=0 is 22.5 °C | 22.5 | 12.3+58/(1+e^1.54) | yes |
| C-07, C-11 | 0.72 | 0.716 | 62.4/87.1 | yes |
| D-05, I-6 | -12.4; -17 and -2.5 µV/K | -12.42; -16.8, -2.48 | least squares on read points | yes |
| D-06 | about 55 times | 54.8 | 679/12.4 | yes |
| B-02 | 99 and 392 Ω m; ratio 3.95 | same | R×22.8e-6/4.6e-4 | yes |
| A-05 | Mo/Al mass 0.38 against 0.006 | 0.378; 0.0062 | 3.06/8.1; 0.44/70.7 | yes |

## 3. Quotations

All 32 claim texts were compared with the plain-text extraction: 25 exact, 4 as words only (C-01, C-07, C-11, E-03), 3 not found (B-02, C-09, D-02). All seven were checked by eye against the layout text and are verbatim; the differences come from page breaks, line-end hyphens, reference numbers and symbols. The quoted phrase "clear thermal rectification" is on p. 25. Three abstract locations were wrong by a page (correction 5).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The only change of rating (D-01 confidence) was made in the block and the synthesis table. No other difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | only an "apparent" diffusivity, defined as 1/τ, with comparable boundaries assumed (p. 8) | partly | answered with evidence in I-1; Critical kept: the narrower τ statement is not a diffusivity, and p. 19 says interfaces were disturbed | — |
| C-05 | same geometry and constant heater power | yes, I-2 | none | — |
| C-12 | contacts caveat on p. 19; wording says "partial", "apparent" | yes, I-2: p. 25 drops the caveat | none; Critical kept | — |
| D-01 | a time constant measures speed regardless of plateau | no | argument replaced (relative half-rise, refit growth constant); verdict and severity kept; confidence High to Medium | — |
| D-02 | the arithmetic is correct and the conditions are named | yes, I-1 | none | — |
| D-03 | the curve with current differs from the one without | yes, I-3 | none | — |
| E-04 | three effects were seen in one device | yes: coexistence is not coupling, and the thermal effect is not established | none | — |
| B-02 | it is an "average" estimate from measured R; the ratio does not depend on geometry | yes, I-4 | none | — |
| C-06 | "conditions" means the heater setting | yes: strongest reading | none; Major kept, as C-05 needs equal heat flow | — |
| C-08 | the sentence is about repeats within Fig. 5 | yes: strongest reading | none; Major kept, as between-series ΔT differs by more than the effect | — |
| C-11 | only a consistency remark | yes | none; Major kept, as it is offered as corroboration | — |
| D-05 | the value is called "effective" | yes, I-6 | none | — |
| D-06 | only the sign is claimed to fit | partly: "heavily doped" and the magnitude are also implied | none | — |
| E-05 | "potential" is hedged | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 reasoned that the biased τ is smaller only because the plateau is lower | replaced by the relative half-rise and refit; "colder" wording in summary tightened | group_D, synthesis | D-01 | no; confidence High to Medium |
| 2 | Fig. S2 time ordering (reverse of Fig. 5) was missed | added | group_C, synthesis | C-07, C-05 | no |
| 3 | Sources stated about but missing from the citations table | C-012, C-013, C-015 to C-032 added | citations.json, synthesis | D-06 (C-032) | no |
| 4 | Phase 1 said background records match; the title of [21] differs | noted in triage and minor points | checklist, synthesis | none | no |
| 5 | A-01, B-01, B-02 located on p. 2 only | p. 1, p. 1, pp. 1-2 | registry, group_A, group_B | A-01, B-01, B-02 | no |
| 6 | Extraction said the Seebeck terminal polarity is not stated; pp. 4 and 8 state it | corrected | extraction | none | no |
| 7 | Some recalled values unlabelled; cold-plate rises not marked as extrapolated | labelled | group_C, group_D, synthesis | C-03, C-05, C-12, D-06 | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012, C-013, C-015 to C-032. Only statements about bibliographic records, the existence of notices and one title mismatch rest on them. No verdict or severity does. The content of [18] and of the notices was not read.
