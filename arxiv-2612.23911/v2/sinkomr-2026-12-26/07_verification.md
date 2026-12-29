# Verification log

Done in a fresh context: yes
Web access: yes (partial: some publisher hosts refused or blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Cherifi et al. 2014 (ref [23]) | metadata | could not open | — | stays unverified; D-04 rests on C-007 |
| C-010 | Data DOI (ref [51]) | none | could not open | — | handle not found and Zenodo 404 again; G-07 kept |
| C-014 | Richardson et al. 1973 | none | could not open | — | no finding rests on it |
| C-015 | JCGM 100:2008 | none | could not open (not attempted) | — | statement already marked unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-011, C-012, C-013 (11 sources). Record lookup: 12 DOI or arXiv records match, C-010 not found, C-014 and C-015 have no identifier. Quotations of C-001, C-003, C-004, C-005, C-007, C-011, C-012 were searched in the downloaded preprint texts; C-002, C-006, C-009 were re-read as abstracts through OpenAlex; C-013 was opened for the first time (arXiv abstract).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-2: average of Fig. 3(d) over 4.8 ps | bare 0.00, 0.1 K; capped 0.23, 10.5 K | bare 0.001, 0.1 K; capped 0.223, 10.4 K | vector paths of Fig. 3(d) extracted from the PDF (independent of the Phase 3 digitisation); mean × 1.17 GPa × 40 K/GPa | yes |
| E-03: bare segments | +0.19 and −0.18 | +0.185 and −0.18 | (1 − 0.63)/2; (−0.63 + 0.27)/2 | yes |
| E-03: positive part only, bare | 7 K | 8.1 K | mean of max(δP, 0) over 4.8 ps | no: corrected to 8 K |
| E-04: bare/capped at 2.4, 3, 4.8 ps | 9/23, 2/18, 0/11 K | 8.6/22.9, 2.0/18.0, 0.1/10.4 K | same curves | yes |
| I-2: bare totals | about 15 K and 7 K | 14.8 and 6.8 K | 12.8 + 1.9 + 0.1; 5.9 + 0.8 + 0.1 | yes |
| B-04: Clausius–Clapeyron | 8.9e7 J/m³ | 8.9e7 | 368 × 0.0097 / 40e-9 | yes |
| B-04: calorimetry; APL Materials value | 6.2e7; 4.2e7 J/m³ | 6.2e7; 4.2e7 | 17 × 9.9e3 × 368; 4.2 × 9.9e6 | yes |
| B-04: ratios | 2.6–3.7 | 2.6, 3.7 | 2.3e8 / 8.9e7; 2.3e8 / 6.2e7 | yes |
| B-04: extra shift | about 20 and 6 K | 19.7 and 6.3 K | 1.68e8 × 0.41 / 3.5e6 and / 1.09e7 | yes |
| D-06: volume terms from low-T steps | within about 15 % of Table I | bare +32 % (3 mJ), +15 % (10 mJ); capped −1 %, −11 % | ∆T = (∆d/d)/(1.95 × 9.7e-6); × 1.05e-5 × 7.8e3 K | no: corrected |
| D-06: effect of Qtr on volume + shape | not stated | about 2 K bare, under 1 K capped | ∆(∆T) 20 and 6 K × about 0.1 K/K | added |
| A-05: reference difference | 13 and 12 K | 13 and 12 K | 368 − 355; 396 − 384 | yes |
| A-08: Fig. 1 against Fig. 2 | about 2 mÅ | bare 2.3 mÅ after excitation (under 1 mÅ before); capped 1.5–2 mÅ before | pages 2 and 3 rendered at 400 dpi | yes |
| F-05: shares with calorimetry | 100 % and 280 % | 101 % and 274 % | 6.3e7 and 1.7e8 over 6.2e7 | corrected to 270 % |
| F-04: dashed–solid gap, Fig. 2(a) | about 1 mÅ | up to about 1.8 mÅ | page 3 render | corrected to 1–2 mÅ |
| D-04: b | 4.9 K/%² | 4.93 | 11.4 / (1.95² − 1.22²) | yes |
| A-02: area ratio | 15.6 | 15.6 | 980000 / 63000 | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's plain text: 28 exact, 4 as words only (A-02, B-03, E-02, G-06), 4 not found (A-01, B-02, E-01, E-04). The eight were compared by eye with the layout text and are verbatim apart from symbol extraction. Page locations were checked against per-page text; none was wrong.

## 4. Consistency

No claim differed between its block and the synthesis table before the defence pass. `claims.json` was built from the registry and blocks after it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Qtr is read directly from these films' own step and one value serves all four datasets; literature values are for other samples | yes: the Clapeyron check uses the paper's own inputs, and the block allows that the sink absorbs something else | none | — |
| E-03 | "≈3 K" is a small term, and some other averaging rule was used | yes: no rule tried gives both 3 and 12 K at 4.8 ps, and the paper states no other rule | none | — |
| E-04 | The paper says t_c is its only assumption and affects only the fluence-independent term (p. 5); the 10 K difference is reproduced | partly | none: the summary (p. 5) says the elevation "follows quantitatively", so the stated assumption is not carried into the conclusion | — |
| A-05 | A region AFM before the pulse switches at its heating-side threshold; using 355 K would only enlarge the shift | partly | verdict lowered (Unsupported to Partially Supported); severity stays Major | p. 2, "Since each pump pulse heats the film from this state …": a reasonable first estimate, so the claim holds in that weaker form; it remains unmeasured |
| C-02 | ∆Ttr = 0 misses all four datasets, including the capped film without direct photoexcitation; both films saturate before being read (p. 2) | yes: the block grants that some shift is needed | none: saturation does not exclude finite-rate superheating | — |
| D-06 | No parameter is adjusted to ∆Ttr; one Qtr for all datasets; volume and shape "remain free of adjustable parameters" (p. 5) | no | verdict lowered (Partially Supported to Supported; severity Major to none) | p. 3 and p. 5. Qtr enters δ but moves volume plus shape by only about 2 K (bare) and under 1 K (capped), so the statement survives; Qtr itself stays under B-04 |
| F-01 | 18 K is a parameter-free prediction that matches the data, which is stronger than a fit | yes: the 3 K part fails and the inputs are contested | none | — |
| F-03 | Table I and Fig. 2 show different shifts for two fluences and two stacks, each reproduced | yes: model outputs, 1 K change when capped | none | — |
| F-04 | Both fluences are reproduced with the calculated 10 and 18 K | yes: no test against a single shift | none | — |
| G-04 | Lateral clamping is generic to such experiments, and the text says control is "a route" offered (p. 5) | yes: the general consideration is granted | none: the abstract says "demonstrate a route" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 treated dependence on Qtr as defeating "no free parameter" without estimating its size | verdict Supported; size of the dependence added; I-1, section 2, section 9 and Appendix A updated | group_D.md, 06_synthesis.md | D-06 | yes |
| 2 | "within about 15 %" for recomputed volume terms | replaced by the per-film figures | group_D.md | D-06 | with 1 |
| 3 | A-05 judged Unsupported without the authors' reply | Partially Supported; reply added to block and I-3 | group_A.md, 06_synthesis.md | A-05 | yes |
| 4 | Entropy value attributed to Cooke et al.'s own measurement | described as the earlier value they quote and agree with | group_B.md, ref_45.md | B-04 | no |
| 5 | 7 K, 280 %, 1 mÅ | 8 K, 270 %, 1–2 mÅ | group_E.md, group_F.md | E-03, F-05, F-04 | no |
| 6 | V2O3 preprint cited unopened | abstract read; confirmed | group_G.md, 06_synthesis.md | G-02 | no |

Final sweep: no source was marked as an error, so none needed removal.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (origin of b, alongside C-007; D-04 rests on C-007); C-010 (the negative lookup behind G-07); C-014 (only a checklist note); C-015 (a general remark in Phase 5, Topic 2, marked unverified). No Critical or Contradicted result rests on them.
