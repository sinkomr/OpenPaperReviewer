# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Hoesch et al. 2019 | abstract | error | unsupported | B-05 attributed a persisting gap at x = 0.015-type substitution; the abstract gives no such composition. Statement rewritten (x = 0.04, as the paper reports it) |

Valid: C-001 to C-008, C-010 to C-021 (20 sources). All 21 records match on lookup; no notice was reported. C-001, C-002, C-007 and C-008 quotations were matched against full text read in this run's work folder; the others against abstracts fetched in Phase 7. No full text of C-003 was reachable (publisher returned 403; no arXiv copy found by search), so it is used at abstract level.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 | 3.49 to 3.62 K | 3.49, 3.62 K | Δ/(1.764 kB), Δ = 0.53, 0.55 meV | yes |
| E-02 | Fig. 5 gives 0.71, Q ≈ 1.75 | Q = 1.74 (0.360 THz), 1.87 (0.390 THz) | sqrt((2πf)² + Γ²)/2Γ, Γ = 0.68; panels re-rendered at 500 dpi | yes |
| E-03 | 1.0 and 1.4 combined s.d. | 0.99 and 1.43 (0.87 and 1.24 with the parent f0 error) | difference / quadrature of bars | yes, if the source bars are 1σ |
| E-04 | 0.87 ± 0.05 | 59/68 = 0.868 ± 0.059 | quadrature; parent bars taken as 1σ | yes, but the bars overstate the scatter |
| E-04, new | parent T* uncertainty below 1 K | 67.5 ± 0.4 K | unweighted mean-field fit, p = 1, residual r.m.s. 0.0032 THz, values read from Yue Fig. 3e | changed the finding |
| E-04 | 59/67 | 0.881 | ratio | yes |
| C-02 | 0.0075 (chain only) | 0.0075 | 0.015 Se per 3 Te, on 2 of 3 sites | yes |
| A-04 | N ≈ 0.24 | 0.242 | 1 − 1/1.32 | yes |
| A-06 | 3.8 K | 3.85 K | midpoint of 3.5 and 4.2 K | yes |

## 3. Quotations

54 claim texts matched by scripts/build_claims.py: 51 exact, 2 as words only (A-02, G-04: line breaks and symbols), 1 not found (B-07, a hyphenated line break, "weakcoupling"). B-07 was compared by hand with Sec. 2.2 and agrees; A-02 and G-04 compared by hand with the abstract and Sec. 2.7/3 passages.

## 4. Consistency

claims.json is built from the registry and blocks. The synthesis table was updated for every changed claim (A-03, B-05, B-10, E-02, E-03). Group summaries for A and B were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | The Se series shows Tc rising with Se, and the 4 K onset sits on it | yes: no parent control, and disorder alone can give 4 K | none; wording adds the disorder | — |
| A-03 (Contradicted, Major) | The 4 K crystals are disordered by growth, so not "pristine"; the cited crystals are not diamagnetic above 2.5 K | partly | verdict lowered to Partially Supported; severity kept Major (the statement must be restricted) | Sec. 2.1 (four crystals of ref. [34], none diamagnetic above 2.5 K) and Introduction (growth-temperature dependence): the statement holds for conventionally grown crystals. The disorder point is from C-003 itself |
| B-05 (Major) | The claim does not rest on the tunneling spectrum alone: its energies lie in the ARPES gap range at this composition, and CDW-coupled phonons narrow | the block's strongest reading conceded it | verdict raised to Supported; severity removed | Sec. 2.2 (19 to 51 meV, ref. [38]), Sec. 2.4 (narrowing). The missing reference spectrum weakens one of three supports, not the conclusion |
| B-10 (Major) | The claim states its own resolution and says "not measurably" | no | verdict raised to Supported; severity removed | Sec. 2.3 and Sec. 3 ("at a resolution of about 5 nm"). The claim as written does not assert anything below that scale; no other conclusion needs it |
| C-05 (Major) | "Indicate" is hedged; DFT favours chain sites by about 4 kT and Te1 gives a different contrast | yes: STM does not identify Se and the count does not discriminate; Sec. 3 drops the hedge | none; kept, a judgement experts might weigh differently (confidence Medium) | — |
| E-02 (Major) | The fit and the 10% use the whole series; with the parent's bars 0.71 also agrees with 0.78 | partly | severity lowered to Minor: one number needs correcting and no conclusion changes | Sec. 2.5 and Fig. 5d: the softening scale comes from the mean-field fit to all points, and the CDW-temperature ratio from resistivity |
| E-03 (Major) | The parent points scatter far less than their bars; setup and fluence differences are stated | no | severity lowered to Minor; verdict kept | Sec. 2.5 ("a different setup and a higher incident fluence"); parent points follow the curve in Fig. 5d. Only the narrow comparison is affected; E-04 carries the headline consequence |
| E-04 (Major) | 0.88 matches the resistive ratio 55/63; the setup caveat is stated; the parent data scatter little | no for the scatter | kept Major, statistical argument corrected: the abstract gives the number without the caveat and no same-setup parent exists | — |
| F-03 (Major) | Sec. 2.7 says redistribution by scattering remains possible | yes: the abstract nonetheless turns to filaments | none | — |
| F-04 (Major) | Scenarios are labelled hypothetical and not exclusive; tests are listed | yes: the abstract says the findings "favor" one without a probe of it | none | — |
| G-03 (Major) | "Promising strategy" is a suggestion | yes: sublattice selectivity is never varied | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Zhu 2013 cited without saying its crystals are disordered by high-temperature growth | added | group_A, 05, ref_uncited_1, synthesis | A-02, A-03 | A-03: Contradicted to Partially Supported |
| 2 | Te-deficient result given without x = 0.2 | added | group_A | A-02 | no |
| 3 | Hoesch composition (C-009) | rewritten | group_B | B-05 | no (B-05 changed under 5) |
| 4 | Parent error bars treated as statistical uncertainties without noting the scatter is ten times smaller | synthesis I-2, summary and blocks rewritten | group_E, 05, ref_13, synthesis | E-03, E-04 | E-03 severity Major to Minor |
| 5 | Defence pass on B-05, B-10 | verdicts and synthesis sections 2, 3, 9, appendix updated | group_B, synthesis | B-05, B-10 | Partially Supported (Major) to Supported |
| 6 | E-02 severity above the rubric's test | Minor | group_E, synthesis | E-02 | severity only |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-009 is used only in its corrected form).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts (C-003, C-004, C-005, C-006 among them); statements the paper takes from their full text (55 K, 2.6 K, 1.17 K, per-crystal magnetization) were not checked and are marked so in the blocks. Checklist card sources in the skill's core cards were not opened in this run.
