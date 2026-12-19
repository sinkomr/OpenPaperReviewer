# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including Phase 1 Part A and this phase, was run in one agent, as SKILL.md allows. This was not a resumed run: the output folder did not exist at the start.
Web access: yes

## 1. Sources

All ten sources were opened in this run and their records were re-checked with `scripts/verify_citations.py citations.json` (10 matches, no notices). For each, the statement the review attaches to it was compared with the text read (quotations in `citations.json`). Two notes:
- C-007 (Lawler et al.): the first draft quotation in `citations.json` was a truncated fragment and was replaced with the full sentence (row 1 of the corrections table). The source supports its use.
- C-010 ([32]) and C-005 ([42]): only the abstracts were read. Both abstracts state what the review uses them for.

No source was in error and none could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, synthesis | g0 ≈ 12.5 nS expected at 85 nA from the Fig. 1(d) line | 12.4 | R_J = 30 mV / 85 nA = 0.353 MΩ; 1/R_J² = (2.83 µS)² = 8.0 µS²; slope of the through-origin fit to digitized points = 1.55 → 12.4 nS | yes (map maximum 12.51 nS) |
| B-03, synthesis | power-law exponent ≈ 1.8 in 1/R_J | 1.84 | least-squares fit of ln g0 vs ln(1/R_J) to 14 points digitized from Fig. 1(d) with 1/R_J² ≥ 1.8 µS² | yes |
| B-03 | points 5–10 µS² lie 1.5–2.5 above the line | 1.6, 2.5, 2.0 | residuals at 5.4, 7.1, 9.0 µS² against slope 1.55 | yes |
| Extraction, B-01 | 1/R_J range 0.33–5 µS | 0.33–5.0 | 1/(3.00 MΩ) to 1/(0.20 MΩ) | yes |
| C-06, synthesis | O site 1.35 Å from the Cu–Cu diagonal | 1.354 Å | distance from (a/2, 0) to x = y is a/(2√2) = 3.83/2.828 | yes |
| A-04 | sample gap ≈ 18.6 meV | 18.6 | 20 meV (peak in SIS spectrum) − 1.4 meV (tip gap) | yes |
| C-01 | contrast 3–5 along path A | 2.8–4.5 | O peaks 5.6–10 nS / Cu values 1.9–2.6 nS (read from Fig. 2(c)); "about 3–5" | yes, approximately |
| C-02, D-05, synthesis | Ox/Oy peak ratio ≈ 1.5 | 1.5 | mean path-A O peaks (6.9, 7.9, 5.6, 9.9) = 7.6 nS; mean path-B O peaks (4.4, 6.4, 5.8, 3.6) = 5.05 nS; ratio 1.50 | yes |
| C-09 | peak heights along A vary by ~1.8 | 1.79 | 10.0 / 5.6 | yes |
| Topic 3, synthesis | overlaid Cu–Cu spacing ≈ 3.2 Å from scale bars | 3.18 Å | in a 600 dpi crop of Fig. 2(a): 2 Å bar ≈ 115 px, Cu–Cu ≈ 183 px → 2 × 183/115 | yes (±0.1 Å reading) |

## 3. Quotations

All 30 claim texts in `02_claims_registry.md` (and so in `claims.json`) were compared programmatically, after normalizing whitespace and punctuation, with a non-layout text extraction of the PDF: 29 matched directly; C-01 spans a page break ("intra-" / page number / "unit-cell") and was confirmed verbatim by hand. The quotations "detailed peak amplitudes vary between the two paths" (p4 L) and the abstract sentence in E-01 were checked by hand. Locations were checked against the rendered pages.

## 4. Consistency

A script compared verdict, severity and confidence for every claim across the scrutiny blocks, the synthesis Appendix A and `claims.json`: no differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 (Major): concluding claim stronger than the evidence | The paper says "complementary evidence" and "consistent with"; d-wave pairing is already established; [38] shows the Cu-site and diagonal zeros are symmetry-generic signatures of dx2−y2 pairing; the same pattern was seen independently in [46]. | yes, in E-01 (Literature) and synthesis §3.2 | none. The review grants these points: that is why the verdict is Partially Supported rather than Unsupported, and why D-05 and D-06 are Supported. The remaining gap is the abstract's "reveal", resting on one field and one setpoint, with no competing-state calculation and the unexplained Ox/Oy asymmetry. None of these is answered from the paper. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 quotation in citations.json was a truncated fragment | Replaced with the full sentence from the source | citations.json | D-05 | no |
| 2 | D-06 first draft attributed "well established" d-wave to background references [6], [14], [15], which were not opened in this run | Reworded to the paper's own premise without relying on those sources | 03_scrutiny/group_D.md | D-06 | no |
| 3 | C-10 block carried an empty "Blocked by: none" line | Removed, per template | 03_scrutiny/group_C.md | C-10 | no |
| 4 | Phase 2 status note gave 13 headline claims | Corrected to 11 | 02_claims_registry.md | none | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there were none) and no reliance on references [6], [14], [15] as verified sources.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. The paper's own references [7], [35] and [43] had their records not checked (Phase 1). The review relies on none of them.
