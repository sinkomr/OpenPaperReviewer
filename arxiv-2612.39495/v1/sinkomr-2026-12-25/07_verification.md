# Verification log

Done in a fresh context: yes
Web access: yes (limited: some hosts were refused)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Danilkin et al. 1998 | metadata | could not open | — | marked unverified; no verdict rests on it |
| C-010 | Dew-Hughes 1974 | metadata | could not open | — | stays unverified |
| C-011 | Howard et al. IPAC 2024 | none | could not open (no registry record either) | — | stays unverified |

Valid: C-001 to C-008 (8 sources): quotations or attributed statements found in the full texts saved by the earlier phases, which this pass searched; records matched by identifier. Preprint versions for C-001, C-004, C-006. The first record lookup reported year mismatches where reference text gave only the journal year; the preprint year was added and all then matched.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | point normal about twice surface ∆κ at 800 °C | 10.6–12.8 vs 5.2–6.1 | refit of Fig. 13b rerun; 11.9/5.9 = 2.0 | yes |
| D-04 | no ∆κ at 1100, 1200 °C unweighted; returns at 1100 when weighted | same; also point ∆κ area 0.8 at 1200 weighted | rerun of the fit | yes, small addition made |
| D-04, I-3 | Fig. 21 peak 0.45–0.52 at 8–8.5 K | 1100 °C 0.50–0.52; 1200 °C 0.45–0.49 | read from 300 dpi crop | yes; wording corrected (1200 °C is mostly below 0.5) |
| B-08 | 68 to 59 HV, about 13% | 13.2% | (68−59)/68 | yes |
| B-07 | detuning doubles | 2.0 | 4.0/2.0 | yes |
| A-02 | plateau about 90% of the way from 1 to 1.7 | 89% | (1.625−1)/0.7 | yes |
| A-04 | 1000 °C gain about one sixth | 0.18 | (1.125−1)/0.7 | yes |
| C-01 | 3.7-fold | 3.66 | 128/35 | yes |

Figures looked at again: Fig. 2 (A-04), Fig. 10 1200 °C panel (C-06), Fig. 13b, Figs. 21–22.

## 3. Quotations

All 37 claim texts matched the paper text exactly (build_claims.py).

## 4. Consistency

No differences between blocks, synthesis table and claims.json after the changes below. The Phase 1 citations table listed a claim id that does not exist (B-09); corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The doped layer was removed and both cavities come from one sheet | yes | none | — |
| B-08 | 59 HV is normal for annealed niobium and detuning matches the high RRR cavity | partly | answered with evidence | — |
| C-06 | "Entirely" refers to the preference; {100} points are sparse | yes: a distinct {100} cluster is visible at 1200 °C | none | — |
| D-03 | App. C shows ∆κ-range peaks before annealing; the share does fall | partly | verdict changed to Partially Supported; Major kept | App. C, Figs. 21–22 (as received, mean h about 0.54) answer the "prior to annealing" part; Fig. 13b supports the fall. Dominance after 800 °C stays unshown |
| D-04 | The statement is for 4 K loops; App. C explains the temperature dependence | yes, now stated | none | — |
| D-05 | The paper says the zones define no cutoff | yes: Sec. IV still uses the zones to predict | none | — |
| E-01 | Sec. V words it as "correlate" | yes: the abstract says "governing" | none | — |
| E-02 | The sentence claims only co-variation, which the figures show | no | verdict changed to Supported (severity Major to none) | Table I, Figs. 9–12b and 13b: each named trend is shown, and the high-field part of Fp falls without any fit. The missing ∆κ table is a completeness point; causal overreach is judged under E-01 |
| E-03 | It is offered as a proposed diagnostic | yes: no out-of-sample test | none | — |
| E-04 | The sentence says "could inform" | yes: "extend beyond low RRR" is asserted from one sheet | none | — |
| E-05 | It is an outlook statement | yes: "any material" is stated without a model or second material | none | — |
| E-06 | RRR rises while impurity profiles stay similar (App. A, Table I, Fig. 7) | no | verdict changed to Partially Supported; Major kept | App. A and Table I support a large defect contribution; they do not show defects rather than impurities set the value |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 judged on a missing table although its trends are shown | Supported, severity none; removed from issue I-3; added to Section 2 | group_E, 06 | E-02 | Partially Supported → Supported |
| 2 | D-03 ignored the as-received evidence for part of the claim | narrowed form stated | group_D, 06 | D-03 | Unsupported → Partially Supported |
| 3 | E-06 ignored the RRR rise at nearly constant impurity signal | narrowed form stated | group_E, 06 | E-06 | Unsupported → Partially Supported |
| 4 | Fig. 21 wording implied h ≥ 0.5 at 1200 °C | ranges given per temperature | group_D, 06 | D-04 | no |
| 5 | B-08 did not answer the obvious reply | answer added | group_B | B-08 | no |
| 6 | C-009 used as if its abstract had been read | marked unverified where used | group_C, ref_23, 01, 06, citations.json | C-09 | no |
| 7 | B-09 listed in the Phase 1 citations table | corrected ids | 01 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the remark under C-09 and in Section 6 that oxygen expands the lattice); C-010 (the pinning functions, taken as the paper prints them); C-011 (the paper's oxygen comparison, not relied on).
