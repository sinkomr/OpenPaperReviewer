# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Tsvetkova, Rodionov, Grigoriev, arXiv:2501.00341 | full_text | error | misattributed (year 2025; the arXiv record is 2024) | patched; statement unchanged |
| C-004 | Gallo–Frantz et al. 2024 | full_text | error | unsupported (cited for substrate constraint on transverse strain, which it does not state) | citation removed from that statement; reworded as the reviewer's reasoning |
| C-010 | Lee and Lakes 1997 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-005, C-006, C-007, C-008 (6 sources). Records were checked by identifier (verify_citations.py). Quotations were compared with the opened text (C-002, C-003, C-004) or the OpenAlex abstract (C-001, C-002, C-005, C-006, C-007, C-008, journal version of C-003).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | b, c weights 0.10, 0.04 | 0.102, 0.043 | log-derivative of d(8 -1 0), d(601) with b, c | yes |
| A-05 | γ ± 0.1° ≈ ∓0.5 % in b; β ± 0.1° ≈ ±0.06 % in a | −0.54 %; +0.062 % | solve d-spacing at fixed \|q\| | yes |
| A-05 | b ≈ −0.4 % from \|q\| under c load | −0.38 % (−0.47 % with +0.01° reading) | a from (800), b from (8 -1 0), fitted angles | yes |
| A-06 | Ec/Eb = 1.67 σc/σb | same | (σc/0.45 %)/(σb/0.75 %) | yes |
| C-02 | two-slope term of c/a (1.4 ± 1.3) × 10⁻⁴ N⁻¹; χ² 2.9, 9.9, 8.3 | (1.35 ± 1.38) × 10⁻⁴; 2.8, 9.0, 7.6 | weighted fits to points re-read from Fig. 4 | yes, within reading error |
| D-03 | Δα1 ≈ 0.02 | 0.018 | 0.32 × 8/145 | yes |
| E-01 | 5–6 K/% | 5.2 K/% | 3.35 K over 0.75 % × 17/20 | yes |
| B-07 | α1 0.32, α2 0.72 | 0.318, 0.723 | (85.5 − 58.3)/85.5; (68.3 − 18.9)/68.3 | yes |
| B-07 | digitised Fig. 6 α2, c load 0.64–0.76 | 0.66–0.76 | rerun of the trace script; the 20 N b trace is unusable (α2 > 1) | yes |
| E-02 | about 2.9 % | 2.9 % | 29 K / (10 K/%) | yes |
| B-02 | offset 1.5–1.8 K | 1.4–1.65 K | Fig. 7 against Fig. 6 end points | no, corrected |
| B-04 | 10.9 %, 11.7 % | same | 6.45/59.0; 6.7/57.3 | yes |

## 3. Quotations

All 26 claim texts were matched against the plain-text extraction: 23 exact. B-01, B-03 and E-01 were not matched because of line, column and reference-list breaks; all three were checked by eye and are verbatim at the stated locations. Passages quoted in the Critical and Major blocks agree with the paper.

## 4. Consistency

No difference between blocks, registry and synthesis table before the changes below. `claims.json` was rebuilt with build_claims.py after them. A-07 and other minor claims were not re-judged.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | 3D peak vectors, not 2θ alone, fix the parameters; b falls by about five error bars over the c loads | in part (directions and angles named; the 2θ tension is stated as 2–3σ) | none: no uncertainty on ν and no independent check of b | — |
| A-06 | Forces are equal, and reciprocity gives the ratio | yes | none | — |
| C-02 | b alone keeps one slope, as Tc1 does; a and c do not | yes (c-load b is itself unconfirmed; two-slope terms are weak) | none | — |
| D-03 | α2 falls as Tc2 rises, opposite to BCS; p.7 states the condition α ∝ \|∆\| | no | answered with evidence: the conclusion drops the condition, and C-003 ties the increment to velocity | — |
| D-04 | The abstract only "suggests" it, and [32] attributes the increment to a renormalised spectrum | no | answered; confidence High → Medium, severity kept: no curvature under strain is measured or shown | — |
| B-06 | Deformation transfer is offered as a second explanation, and B-04 rests on own data | no | severity lowered Major → Minor | p.5, "poorer sample quality and by a non-perfect deformation transfer": the c-axis result stands without the α2 factor; the literature conflict is carried by E-01 |
| B-07 | The conclusions use the variation of α, not its absolute value | no | severity lowered Major → Minor | p.6, "around 20% variations … global decrease (resp. increase)": the c-load fall is reproduced from Fig. 6, so every conclusion stands after the values are corrected |
| C-01 | Fig. 8 caption: linear within error bars | yes | none | — |
| C-03 | The premise on tb is in the supplement | yes | none | — |
| C-04 | p.6 admits the c/a dependence is unexplained | yes | none: the calculations are still not shown | — |
| D-01 | [30] is also cited for unchanged τ; [32] mentions a density of states near the metallic value | no | answered with evidence in the block | — |
| D-02 | p.7 says "can suggest" and gives the mass reading as an alternative | no | severity lowered Major → Minor | p.7, "But it can also suggest an increase of the effective mass": the caveat is stated, and the conclusion rests on D-04, judged separately |
| E-01 | The rescaling is stated openly (p.6) | yes | none: the conclusion does not carry the limitation | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 cited for a statement it does not make | citation removed or reworded | group_A, 05_methods, 01_checklist, ref_13, synthesis, citations | A-05 | no |
| 2 | C-003 year | corrected | citations, synthesis | D-01 | no |
| 3 | Severity of B-06, B-07, D-02 | Major → Minor | group_B, group_D, synthesis (issues I-5 to I-7 reorganised) | B-06, B-07, D-02 | severity only |
| 4 | Authors' replies on D-01, D-03, D-04 not addressed | added; D-04 confidence Medium | group_D, synthesis | D-01, D-03, D-04 | no |
| 5 | B-02 offset range | 1.4–1.7 K | group_B, synthesis | B-02 | no |
| 6 | "GUM" named with no entry | replaced by a plain description | 05_methods | — | no |
| 7 | E-03 synthesis line spoke of the sources beyond their abstracts | limited to abstracts | synthesis | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (title and record only); only the description of Ref. [26] in the reference triage and deep-dive. A-07 rests on C-005.
