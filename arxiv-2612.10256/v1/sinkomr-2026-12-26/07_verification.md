# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review folder, the paper and the downloaded sources, without the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zhang et al. 2022 | full_text | error | unsupported | patched: the B-08 words "below the vacancy count" removed; other uses stand |
| C-004 | Tüğen et al. 2025 | full_text | error | unsupported | patched: spacer range corrected; C-05, D-07 and I-2 re-judged |
| C-017 | Jin et al., Author Correction 2019 | metadata | could not open | — | added in this phase (cited in the review without an entry); marked unverified |

Valid: C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016 (14 sources). Records: `verify_citations.py` reported 16 matches. Quotations for C-001 to C-009 were matched mechanically against the downloaded texts, and C-010 to C-016 against the OpenAlex abstracts. The wider check of the paper's own reference list (Phase 1) is not part of this table.

## 2. Numbers

Values read from figures are approximate (renders at 300-600 dpi).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | x = 4.03e12, E = -0.083 | 4.03e12, -0.0834 | Eqs. 1-3, Device 1, Vt 4.9, Vb 0.72 | yes |
| B-03 line cuts | 2/3 and 1/3 points | (3.01, -0.113), (1.80, -0.140) | Eqs. 1-3, Vb -0.58 and -1.95 | yes |
| B-07 ridge past onset | 8-11 mV/nm | about 6-11; 1/4 about 4-7 | colour values against the colour bar, Fig. 3(i) | no, corrected |
| B-07 line cuts past onset | 1-3 mV/nm | about 1-4 | points above against the red line | no, corrected |
| B-07 shift of nu_m lines | 0.3-0.6e12 | about 0.25-0.55e12 | slope 0.041-0.049e12 per mV/nm times 6-11 | no, corrected |
| B-03, Fig. 3(e) dip | about half of neighbours | about 30% below the local recovery | line profiles at 600 dpi | no, corrected |
| B-03, Fig. 3(b) | no local minimum at 2/3 | plateau, no minimum | line profiles | yes (numeric series replaced by ratios) |
| E-04, Fig. S14 | not stated | WSe2 negative trions from about +1 V; nu_m = 1 at 2.5 V | crop at 600 dpi | new finding |
| B-05, Fig. S5 | boundaries coincide | coincide | 300 dpi | yes |
| D-02/D-03, Fig. S10 | 0.108e12 probe-only near 1/3; 5% of offset | same | 4.5e10 x 0.105 / 0.092 | yes |
| A-03 | 2.66 and 3.56e12; ratio 1.32 | same | as in the block | yes |
| E-06 | 0.20, 0.11, 0.021 | same | a_M = 6.54 nm, G = 0.640 nm^-1 | yes |
| D-02 rate estimate | 0.15 us | 0.16 us | 4.5e10 / 2.8e17 | yes |

## 3. Quotations

All 38 claim texts were compared with the paper's text by `build_claims.py`: 28 exact, 3 as words only (A-04, A-05, B-02), 7 not matched (B-01, B-03, C-01, C-04, E-06, E-07, F-01). The unmatched and words-only texts were read by eye in the extracted text; the differences are symbols, line breaks and hyphenation. Other quotations from the paper in the review were not all matched.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for B-02, D-06, E-02 and E-04.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (was Unsupported, Major) | the claim is "suggests"; Fig. 3(i) shows the ridge at 1 running past the onset, and the integer state has precedent | partly | verdict and severity lowered | p. 6, Fig. 3(i), ridge at nu_t = 1; p. 6 citations [41,54]. The nu_t = 1 state survives on the map; what the block adds is a caveat on the trion argument |
| B-03 | a weak trion at onset is what bound charge predicts, and 1/3 shows a dip | partly | kept Major; description corrected | — (the pairing reading still has no resolved dip at 2/3) |
| B-07 | Fig. S5(d) shows monolayer electrons at points on the 1/3 and 2/3 ridges; the abstract says "can be interpreted" | no, S5(d) was missed | evidence and synthesis rewritten; kept Major | — (1/4 barely passes the onset, densities unmeasured, pairing inferred) |
| D-06 (was Major) | WSe2 excitation and unshifted fillings are shown; "hot" describes non-resonant excitation | partly | severity lowered | p. 8 with Figs. S11, S12; SM Note 4 (non-resonant pumping). The conclusion that WSe2 excitation drives the rise, not a filling change, stands without "hot" |
| D-07 | the summary says "consistent with", Note 10 "possible explanation"; [44]'s optical doping needed µW power and thinner spacers | no | kept Major; description of [44] and of the alternative corrected | — (the abstract states trapping without hedge) |
| D-08 | Note 11: hBN or defect charging would not depend on exciting WSe2 | partly | kept Major; reply added to the block | — (traps fed by WSe2 carriers remain) |
| E-02 (was Unsupported, Major) | equilibrium gating cannot explain the trend: WSe2 gains gate electrons only beyond about -0.08 V/nm | no; the review's alternative was wrong | verdict and severity lowered | p. 6, Fig. 3(i) and Fig. S5(a) boundary. The field dependence of charge separation stands; only the word "binding" is not singled out |
| E-04 | main text says only "consistent with"; Note 14 gives the decay law | no, a stronger objection was missed | kept Unsupported, Major; confidence raised to High on Fig. S14(b) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S5(d), monolayer electrons at hybrid points, not considered | added | group_B, 05, 06 | B-07 | no |
| 2 | Device 3 monolayer doping (Fig. S14(b)) not considered | added; 0.046 against 0.043 argument removed | group_E, 05, 06 | E-03, E-04 | confidence of E-04 |
| 3 | E-02 alternative said gating adds holes at positive field | replaced by interlayer energetics | group_E, 06 | E-02 | yes: Partially Supported, Minor |
| 4 | [44] said to show MoSe2/WSe2 separation up to seven layers | 1 and 3-5 layers, µW power | group_C, group_D, ref_44, citations, 06 | C-05, D-07 | no |
| 5 | "Paper's alternatives omit" electron transfer | the paper dismisses injection in one sentence | group_D, 06 | D-07 | no |
| 6 | "Below the vacancy count" for [41] | removed | group_B, citations | B-08 | no |
| 7 | Ridge extent, line-cut offset, line shift, dip depth | see Numbers | group_B, 06 | B-03, B-07 | no |
| 8 | [41] said to be cited for the integer case only | also cited for intralayer states | group_B, ref_41 | B-07 | no |
| 9 | B-02, D-06 ratings | lowered, see Defence pass | group_B, group_D, 06 | B-02, D-06 | yes |
| 10 | Correction to ref. [20] had no citations entry | C-017 added | citations, 06 | none | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the two wrong statements attributed to C-001 and C-004.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (the notice itself; only the Crossref record was read). It supports only the remark that ref. [20] has a published correction; no verdict rests on it. F-01's sources were read as abstracts only.

Verdicts after verification: 19 Supported, 15 Partially Supported, 4 Unsupported. Severities: 0 Critical, 5 Major, 14 Minor, 0 Cosmetic.
