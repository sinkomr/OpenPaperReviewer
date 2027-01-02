# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded earlier in this run; records were looked up again with `verify_citations.py` (14 entries, all match). Quotations in the citations table were found in the copies' text by script (12 of 12).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Gu et al. 2025 | full_text (arXiv v2) | error (the synthesis's description) | unsupported | statement rewritten; finding E-02 kept and re-rated |
| C-014 | Kashiwaya and Tanaka 2000 | metadata | could not open | | no statement rests on it |
| C-015 | Lewin et al. 2023, correction notice | metadata | could not open | | used only to report the notice, which the record lookup shows |

Valid: C-001, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (11 sources). There is no C-002.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 angle, d(013), half period | 37.2°, 3.70 Å, 11.53 Å | 37.2°, 3.70 Å, 11.53 Å | arctan(13.95/18.36); (1/6.12² + 9/13.95²)^(-1/2); (18.36² + 13.95²)^(1/2)/2 | yes |
| C-10 area from scale bars | 98 × 83 nm, 8.2 × 10³ nm² | 99 × 84 nm, 8.3 × 10³ nm² | 600 dpi: bar 141 px = 20 nm; map 700 × 590 px | yes, within 2 % |
| C-10 area implied by line | 6.4 × 10³ nm² | 6.4 × 10³ nm² | 12.3 × 2.07e-15 / 4 T | yes |
| C-01 count ratios to h/e | 1.5 to 1.9 | 1.5 to 2.5 | 1-4 T: 4, 6, 9, 12 over 2.0, 4.0, 5.9, 7.9 (no tilt) and 1.6, 3.2, 4.9, 6.5 (tilt) | no; corrected |
| D-04 Zeeman splitting at 3 T | 0.35 meV | 0.35 meV | 2 × 0.0579 meV/T × 3 T | yes |
| A-03 gap against window | about 3 % | 3.2 % | 0.32 / 10 | yes |

Read again from renderings: Fig. 3d magenta spectrum (one maximum near −0.2 mV, shoulder at positive bias), guide lines on one side only, Fig. 4e heights, Fig. 1h line shapes. All agree.

## 3. Quotations

All 28 claim texts were matched against a plain `pdftotext` extraction: 24 exact, 2 as words only (A-01, D-04), 2 not found (A-05, C-01). The four were compared by eye with the text and are verbatim; page breaks, subscripts and hyphenation defeat the match. D-01 contains a marked elision. The quoted phrases in the synthesis are in the paper.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. C-09 listed C-08, which is Supported, under Blocked by; removed. A-04 and A-05 listed A-03, now Supported; removed. No other mismatch between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (Partially Supported, Major) | The claim is only that no clear gap feature is seen; the narrow type-1 dip is resolved, shallow, and addressed by a vortex test | no | verdict raised in the authors' favour to Supported; severity removed; caveat listed as a minor point | Fig. 1h (type-1 curve resolves a sub-mV dip, so a gap as deep as that of Fig. 2f would show) and p. 3 (dip named, no vortices, Fig. S5). The sentence claims no more than the spectra show. S5 itself stays unseen (A-04) |
| C-03 (Major) | Split core branches are often particle-hole asymmetric | no | answered in the block; kept | — |
| D-04 (Major) | Peak gone by 5 T without the splitting of a g ≈ 2 spin; wording is "closely related" | in part | answered in the block; kept | — |
| E-01 (Major) | Body says "consistent with", "a possible explanation" | in part | answered in the block; kept, since the abstract says "provide signatures" | — |
| E-02 (Unsupported, Major) | The sentence is conditional on a scenario defined with a dominant pa-like component, and offered as a possibility | no; the review had said the inference does not follow | verdict to Partially Supported; severity to Minor | p. 6: "dominant pa-like component", "a possible explanation", "In this scenario". The conclusion about B3u is therefore stated as conditional; the unestablished premise is carried by E-01 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 judged without the reply available from Fig. 1h and p. 3; summary and I-2 said ±10 mV spectra were too coarse for a sub-meV gap, though the type-1 curve resolves one dip | Supported; issue moved to minor points; later issue renumbered; headline table and section 8 updated | group_A, 05_methods, 06_synthesis | A-03 | yes: Partially Supported Major to Supported |
| 2 | E-02 said the inference did not follow, overlooking the scenario's stated assumption | Partially Supported, Minor; block rewritten; moved out of I-1 | group_E, 06_synthesis | E-02 | yes: Unsupported Major to Partially Supported Minor |
| 3 | Gu et al. said to favour B3u "from its own zero-energy data" | Preference rests on a-axis scattering, conditional on it being internodal | 06_synthesis, citations.json | E-02 | no |
| 4 | Count ratios and "strongly preferred", "far better", "any reasonable area" overstated or miscalculated | Ratios and wording corrected | group_C, 06_synthesis | C-01 | no |
| 5 | Field direction called unstated; the paper calls it perpendicular or out-of-plane for the vortex data | Wording narrowed | group_D, group_E, 06_synthesis | C-10, D-03 | no |
| 6 | "The same work" in E-01 pointed at the unread source | Names Sengupta et al. | group_E | E-01 | no |
| 7 | C-09 omitted that Yang et al. suggest the same mechanism on UTe2 (0-11) | Added | group_C, citations.json, 06_synthesis | C-09 | no |
| 8 | Wrong Blocked by entries | Removed | group_A, group_C | A-04, A-05, C-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the misdescription.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (cited by the paper for the Andreev mechanism; no finding rests on it) and C-015 (the correction notice on reference [8]).
