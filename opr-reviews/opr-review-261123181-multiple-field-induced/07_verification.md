# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run in one agent, as SKILL.md allows. The checks below were done against the source files and the paper rather than from memory, but the checker is the agent that wrote the review.
Web access: yes
Run history: a fresh run (the output folder did not exist at the start); not resumed.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Wang, Guo and Wang, J. Alloys Compd. 902, 163623 (2022) | metadata | could not open | — | kept as unverified; no verdict rests on it (A-03 rests on C-001) |
| C-007 | Pecharsky and Gschneidner, J. Magn. Magn. Mater. 200, 44 (1999) | metadata | could not open | — | kept as unverified; E-02 judged on the paper's own evidence |
| C-008 | Klepp and Parthé, Acta Cryst. B 38, 1105 (1982) | metadata | could not open | — | kept as unverified; used only for the citation-form remark that a 1982 RPtSi paper is called "recent studies" |

Valid: C-001, C-002, C-003, C-004, C-005, C-009 (6 sources). All nine records were re-checked with `scripts/verify_citations.py` on `citations.json`: 9 matches, no notices. For each valid source the supporting quotation in `citations.json` was compared with the downloaded text (C-001, C-002, C-003, C-009 full text; C-004, C-005 abstracts) and found verbatim. Elsevier hosts (sciencedirect.com, linkinghub.elsevier.com) were not reachable from this session.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09 | de Gennes TN(Dy) ≈ 13.5 K (Gd 30 K) / ≈ 15.7 K (Gd 35 K) | 13.49 / 15.74 K | dG = (g−1)²J(J+1): Gd 15.75, Dy 7.083; 30 × 7.083/15.75; 35 × 7.083/15.75 | yes |
| D-09 | R ln 17 = 23.55 J/mol K (paper 23.43) | 23.557 | 8.31446 × ln 17 | yes |
| D-09 | R ln 16 = 23.05 (paper's value correct) | 23.053 | 8.31446 × ln 16 | yes |
| D-10 | 25% of R ln 16 = R ln 2 = 5.76 J/mol K | 5.763 | ln 16 = 4 ln 2 | yes |
| D-09 | Ho plateau ≈ 15.5 J/mol K ≈ 66% of R ln 17; 11.88 = 50% | 65.8%; 50.4% | 15.5/23.557; 11.88/23.557 | yes |
| E-04 | 23 J/kg K = 6.1 J/mol K | 6.08 | 23 × 0.26454 kg/mol (Ho 164.930 + Al 26.982 + Ge 72.630 g/mol) | yes |
| E-04 | Maxwell estimate of order 10–20 J/kg K | 14.8–22.2 | (0.10–0.15 µB/K) × 7 T × 5.585 J/(mol T µB) ÷ 0.26454 kg/mol | yes |
| B-04 | θavg(Dy) ≈ −11.6 K | −11.56 | (11.07 − 24.12 − 21.62)/3 | yes |
| C-04 | gJ·J = 10 µB; 9 µB = 90% | 10.0 | Dy: (4/3)(15/2); Ho: (5/4)(8) | yes |
| A-02 | lattice parameters 0.1–0.3% below [27] | 0.14–0.30% | (4.0376 − 4.028)/4.0376 etc. for all five overlapping values | yes |
| D-02 | factor ≈ 7 between TN2 and TN1 CP peaks | 7.2 | 108/15 (read from Fig. 7(b)) | yes |
| D-07 | γT at 10 K ≈ 10 (Dy) and 6 J/mol K (Ho) | 10, 6 | 1.0 × 10; 0.6 × 10 | yes |
| C-07 | Ma ≈ 6 × Mb, Mc at 7 T (Dy) | ≈ 5.7 | ≈ 4 µB / ≈ 0.7 µB read from Fig. 4 | yes |

## 3. Quotations

All 51 claim texts in `02_claims_registry.md` were compared with the paper's extracted text by a script that normalises whitespace, ligatures and line-break hyphens. 43 matched directly. The other 8 were checked by hand against the rendered page images: A-02 ("a- b- and c-axis" is rendered "a- band" by pdftotext), B-01, B-02, B-09 (Unicode form of "é"), C-04, D-01, G-02 (sentence interrupted by a figure or page break in the extracted text), D-02 (line-break hyphen in "δ-function"). All are verbatim. One quotation exceeded the 60-word limit (C-05, 63 words) and was trimmed with an ellipsis in the registry, `group_C.md` and `claims.json`. Quotations of the paper in the scrutiny files were spot-checked against the same text (B-05 inset values, D-05 Conclusion sentence, F-04 field direction, E-05 abstract value): all correct.

## 4. Consistency

A script compared tier, verdict, severity and confidence for every claim between the scrutiny files (source of `claims.json`) and Appendix A of the synthesis: no differences. The headline flags (15) agree between the registry, `claims.json` and §9 of the synthesis. The verdict counts in the group summaries add to 24 Supported, 14 Partially Supported, 10 Unsupported, 2 Contradicted, 1 Cannot Evaluate (51).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-04 (Major) | The δ-like CP spike at TN2 is itself near-conclusive for a first-order transition, and an independent study reaches the same conclusion. | yes, in D-04: the review accepts the transition is very probably first order and credits [C-001]; it faults only the "strong evidence" wording resting on hysteresis not shown. A sharp continuous transition can also give a large narrow relaxation-calorimetry peak. | none |
| D-05 (Major) | DyAlGe also shows a sharp CP spike and an abrupt χa drop at TN2 (Figs. 3(a), 7(a)), and [27] suggests first order for Dy too. | yes, in D-05: the review notes both features and [C-001], but the paper's own Conclusion says "unlike DyAlGe", so the abstract and body disagree; the narrower form stands. | none |
| E-05 (Major) | "5" may be the magnitude of the largest |∆SM| for DyAlGe, which is what the abstract's "maximum ∆SM" (without a minus sign) could mean. | yes, in E-05: the review identifies the ≈ −4.7 J/kg K extremum as the only value near 5, and notes that the range then mixes the inverse extremum for Dy with the conventional one for Ho and disagrees with §III.C. | none |
| G-05 (Major) | The sentence is hedged ("may serve"), and the RAlGe family is widely called a Weyl family; magnetic order breaks time reversal and could create Weyl points even in a centrosymmetric structure. | yes, in G-04/G-05: the review notes the time-reversal route as a possibility not shown, and the cited sources [C-002, C-009] place Weyl states in the tetragonal structure. Kept at Partially Supported, Major, because the topological qualifier is a stated conclusion of the abstract. | none |
| D-07 (Contradicted, Minor) | The "fits" might be intended as a rough upper bound, not a Sommerfeld coefficient. | yes: the paper calls it "the Sommerfeld coefficient, γ" and uses it to infer correlations (D-08); the contradiction rests on CP/T ≥ γ and the paper's own Fig. 7(a) inset and Fig. 8 fits. | none |
| B-05 (Contradicted, Minor) | "Most negative" could be a typo for "least negative". | yes: the verdict judges the claim as written; "would settle it" names the correction. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 claim quote 63 words, over the 60-word limit | trimmed the opening clause with an ellipsis | 02_claims_registry.md, 03_scrutiny/group_C.md, claims.json | C-05 | no |
| 2 | Registry count "46 claims" after Phase 2 | corrected to 51 | 02_claims_registry.md | none | no |
| 3 | F-04 and G-04 marked headline in Phase 2 | set to non-headline in Phase 3, with reasons in the group summaries (F-04 is not in the abstract or Conclusion; G-04 is framing on which no conclusion rests, the conclusion that uses it being G-05). This changed their severity from what a headline failure would carry, on the merits of the claims' role, not to satisfy the validator. | 02_claims_registry.md, group_F.md, group_G.md | F-04, G-04 | no (severity set once, after the change) |
| 4 | D-05 listed D-04 under Blocked by, though D-05 fails on its own grounds (the DyAlGe part) | removed the Blocked by line | 03_scrutiny/group_D.md | D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error); the three unverified sources are used only as noted in §1.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (ref. [23]): the paper's statement that its lattice parameters "correspond well" to [23] (A-03); the review's check of A-03 rests on C-001 instead.
- C-007 (ref. [44]): the paper's interpretation in E-02; the review's verdict rests on the paper's own data.
- C-008 (ref. [10]): the cosmetic remark that a 1982 paper on RPtSi is cited as "recent studies" of RAlGe.
