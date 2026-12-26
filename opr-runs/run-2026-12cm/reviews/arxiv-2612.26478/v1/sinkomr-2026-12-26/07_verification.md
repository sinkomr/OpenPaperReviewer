# Verification log

Done in a fresh context: yes
Web access: yes (record lookups in this phase; source texts were read from the copies Phase 4 downloaded)

## 1. Sources

No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Licciardello et al., Nature 567, 213 (2019) | metadata | could not open (Phase 4 attempts; not retried, no Major finding rests on it) | — | stays unverified; B-06 stays Cannot Evaluate |

Valid: C-001 to C-006, C-008 to C-016 (15 sources). Source texts searched again in this phase: C-001, C-002, C-003, C-004, C-005. For the others the recorded quotation was checked against the statement attached to it. The record check gave 14 matches and 2 year mismatches (C-001, C-014: no year in the reference text; added), after which it was rerun. Titles of C-010 and C-016 carry markup in the record and were compared by hand. The record check of the paper's own reference list (Phase 1) was not repeated.

## 2. Numbers

Figure values were re-read with a separate script from the PDF vector graphics unless stated.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 | 3.5×10²⁰ cm⁻³ | 3.55×10²⁰ | 0.0276 / (155.6/2 Å³); a²c = 5.3228² × 5.494 = 155.66 Å³ | yes |
| C-05 | plotted 1.72×10²⁰; ratio 2.06 | 1.723; 2.06 | Fig. 5(a); axis ticks checked. Fig. 4 volume 3.3: 2 × 3.3/(2π)³ / 155.6 Å³ = 1.71×10²⁰ | yes |
| C-03 | drop 57 % (45, 27) | 57.0, 45.5, 27.2 % | Fig. 5(a) | yes |
| I-4 | 2.0 and about 4 times | 2.03; 4.2 | 3.6/1.774; 3.6/0.86 | yes |
| D-01 | n share 41, 51, 42 %; to Ts/2 55, 60, 37 % | same | ln ratios of n and ρ (reviewer's script on freshly converted pages) | yes; for x = 0.152 the 37 % uses 15.5 K, below the paper's 20 K limit; caveat added |
| D-01 | τ⁻¹ reproduced to 1 % | within 1 % | ne²ρ/6mₑ | yes |
| B-03 | Tmin bands 85.9–88.8, 48.9–54.6, 28.6–42.5 K | 85.7–88.7, 48.5–54.5, 28.5–42.5 K | band vertices in Fig. 1 | corrected; conclusion unchanged (x = 0.127: Ts 1.6 K outside; x = 0: 0.2 K outside) |
| B-03 | x = 0.127 minimum 47–50.5 K | 47–50.5 K | Fig. 7, windows 4, 8, 14 K; broad minimum | yes |
| A-07 | 90.6, 57.6, 20.8 ± 1.3 K; α = 12.67 | same | 12.7 δ(0)²; unweighted fit through origin: 939.5/74.17 | yes |
| A-05 | g = 0.43, 0.31, 0.46 (Ts free) | 0.43, 0.31, 0.50 (10 K window) | own least-squares fit | x = 0.152 depends on one boundary point (0.46–0.52). With Ts fixed at Table 2: 0.46–0.49, 0.41–0.42, 0.49–0.50, not reported before; added |
| A-02 | splitting 0.0136 Å at x = 0.152 | 0.0136 Å | 2 × 1.28×10⁻³ × 5.30 | yes |

## 3. Quotations

All 25 claim texts were matched mechanically (`build_claims.py --paper`): 20 exact, 4 as words only (A-06, B-03, D-01, D-05) and 1 not found (A-04). All five were checked by hand against the extracted text and are verbatim (A-04 runs across a page break; D-01 uses an ellipsis). The §3.1 phrase added to B-03 is verbatim.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the repairs; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The minority phase is reported openly, xc comes from [16, 17], and blurring near xc is acknowledged | partly | severity lowered, Major to Minor | §2, p. 3; §3.1, p. 10; §4, p. 12. No conclusion rests on the sentence; it needs data or softer wording |
| A-05 | The claim is visual agreement; tails are acknowledged; with Ts as tabulated the exponents are near 0.5 | no | severity lowered, Major to Minor; refit with Ts fixed added | §2.1, p. 5 and Fig. 2(b). Two crystals agree with 0.5; the square-law statement needs an exponent and uncertainty |
| A-06 | β is only a fit-quality parameter and its drift is explained by doping spread; "mean-field form" means shape | partly | none (Major kept) | — the conclusion says "for all samples"; β = 1.25 and the worse fixed-β fit at x = 0.152 mean it holds only approximately |
| A-07 | The caption says "approximately linear"; α may vary with x | yes | none | — the text claims proportionality and "universal" behaviour; the miss is 10 K |
| B-03 | The values are "closely coincident"; offsets are a few kelvin | yes | none | — §3.1 says "to within the fitting error", and x = 0.127 is outside it |
| B-04 | The range is bounded (x < 0.15, 50–90 K) and the minimum is deep | yes | none | — one same-crystal S-doped comparison, offset 4 K |
| C-03 | The wording is "the model suggests", and §3.3 says the model may overestimate the loss | partly | answered with evidence (§3.3 noted; [29]'s 70–80 % areas added) | — the absolute disagreement with quantum oscillations is not stated in the paper |
| D-01 | A single-band model is stated to be insufficient and the result qualitative (§3.4) | partly | answered in I-4; none | — the Abstract states "largely attributed" without that limit |
| D-03 | The wording is "suggest"; Hall and optical work already show Drude weight or n changing | yes | none | — "arise directly from the evolving Fermi surface" still rests on the unchecked model |
| C-05 | Every conclusion from Fig. 5 is a relative change | yes ("percentage drops do not change") | severity lowered, Major to Minor | Abstract; §4, p. 12. No absolute density or rate is compared with data, so the rescaling leaves conclusions as written |
| E-01 | No priority claim in title or abstract; the contribution is XRD with ρ on the same crystals | partly | severity lowered, Major to Minor | §1, p. 2, last paragraph. A qualifier and citation correct the sentence; no physical conclusion changes |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Four Major ratings exceeded the rubric's test | Lowered to Minor (section 5); synthesis main problems renumbered I-1 to I-4 | group_A, group_C, group_E, 06, claims.json | A-03, A-05, C-05, E-01 | no (severity only) |
| 2 | Exponent refit reported only with Ts free | Added Ts-fixed values and the range for x = 0.152 | group_A, 06 | A-05, A-06 | no |
| 3 | Tmin band values slightly off | Vector values | group_B, 06 | B-02, B-03 | no |
| 4 | [15]'s proposal stated as its reading | "Suggests ... may be apparent" | 06 | C-03 | no |
| 5 | Model source's own statement on areas not used; §3.3 caveat not mentioned | Added | group_C, 06, ref_29, citations.json | C-03 | no |
| 6 | "37–60 %" used a point below the paper's 20 K limit | Caveat in D-01; synthesis quotes 55 and 60 % | group_D, 06 | D-01 | no |
| 7 | Reference text lacked years (C-001, C-014) | Added | citations.json | — | no |
| 8 | Ref note tied E-01 to a Major verdict | Reworded | ref_uncited_wang | E-01 | no |

Final sweep: no source was marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (reference [17]): B-06 (Cannot Evaluate) and the paper's statement that the minimum persists at 35 T.
