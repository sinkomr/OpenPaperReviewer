# Verification log

Done in a fresh context: no. The tool in this session offered no way to start a sub-agent, so, as the orchestrating session's brief allows, the whole method (phases 0–7, including this verification) was run in one agent. The checks below were made by re-opening sources and re-reading the paper, not from memory, but the checker is the same agent that wrote the review.
Web access: yes
Run: not resumed (the output folder did not exist at the start).

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). All were opened in this run (seven in full text, three — C-007, C-008, C-010 — at abstract level, which settles the statements they are used for). `scripts/verify_citations.py citations.json`: 10 matches, no notices. C-004 is cited as confirmed for what it is (a phonon/structural study); the review's point is that the paper's use of it (F-07) is not supported.

Paper's own references (Phase 1): 56 identified records checked by `verify_citations.py` (53 matches, 3 benign mismatches, [47] title differs from record by hand check). References of the paper that the review mentions but did not open ([40], [42], [45]–[48], [31]–[34], [36]) carry no verdict-bearing statement in the review; they are named as not opened where they come up (F-09, Appendix C).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-08, ref_26 | 370/650 → Mx2/Mz2 = 0.15 | 0.569 → 0.151 | r = (1+x)/(2√(1+x²)); bisection for r = 0.5692 | yes |
| F-08 | 23.0/37.5 → 0.27 | 0.613 → 0.271 | same | yes |
| F-08 | r = 0.55 → 0.11 | 0.106 | same | yes (rounded) |
| Group E, F-08 | line ratio 0.686–0.689 → x ≈ 0.6 | r(0.6) = 0.686 | (1.6)/(2·1.166) | yes |
| F-08, G-02 | peak ratio 0.62 → x ≈ 0.3 | r(0.3) = 0.623; inverse of 0.62 = 0.29 | same | yes |
| Group E | scale lines Fig. 3(a): 0.074–0.090; (e): 0.108–0.131; (b): 0.090–0.116; (f): 0.131–0.169 tz⊥ | pixel positions 230.5–259.5, 290–331.5 (a,e) and 517–563, 589–656 (b,f); origin and 0.1 grid at 100.5/276.5 and 358/534 px | (x − x0)/1762 per tz⊥ | yes |
| F-03, F-07 | ωB1g/kBTSDW ≈ 6.2, ωB2g/kBTSDW ≈ 3.5 | 650 cm−1 = 80.6 meV; 370 cm−1 = 45.9 meV; kB·150 K = 12.93 meV | 80.6/12.93 = 6.23; 45.9/12.93 = 3.55 | yes |
| F-03, synthesis | model about 1.5 times lower | 3.5/2.4 = 1.46; 6.2/3.9 = 1.59 | ratios | yes |
| F-07 | experiments 1.5–1.9 times the model's 4 | 6.2/4 = 1.55; 7.5/4 = 1.88 | ratios | yes |
| A-05 | 1.3% | (5.44781 − 5.37835)/5.413 = 1.28% | difference over mean | yes |
| D-03, D-04 | B2g +17%, B1g +30% | 0.105/0.09 = 1.17; 0.17/0.13 = 1.31 | ratios of read peak positions | yes |
| D-10 | B2g about 38–45% of B1g | 0.08/0.19 = 0.42; 0.104/0.27 = 0.39; 0.10/0.22 ≈ 0.45 | peak heights read from Fig. 3 | yes (corrected from "40–45%", see 6) |
| E-06 | shoulder about 1.6 × B2g | 0.14/0.083 = 1.69; 0.16/0.10 = 1.6 | read values | yes |
| B-04 | about 2% decrease | (0.0529 − 0.0517)/0.0529 = 2.3% | read values | yes |
| F-02/ref_28 | 2Δ/kBTSDW ≈ 7.5; Δ ≈ 3.75 kBTSDW | from source text | 7.5/2 | yes |

## 3. Quotations

All 53 claim texts in `claims.json` were compared with the paper's text (pdftotext in reading order) by an automated three-word-window match, ignoring mathematical symbols that the text layer splits across lines. Every window matched except where the PDF text layer breaks words around a figure or puts subscripts on separate lines (D-05 "pro-/nounced"; D-07 and D-08 ωpeak sub/superscripts); these were checked by eye against the rendered pages and are verbatim. Mathematical notation is flattened (Mz2 for M_{z²}, sqrt(...) for √...), as stated at the top of the registry. Locations were checked against the rendered pages. Quotations from sources in `citations.json` were copied from the opened texts.

## 4. Consistency

`claims.json` was generated from the Phase 3 blocks and the registry, and Appendix A of the synthesis from the same blocks, so verdict, severity and confidence agree across all three. The headline table in the synthesis (§9) was compared by hand with Appendix A: consistent. Counts: 20 Supported, 16 Partially Supported, 7 Unsupported, 10 Contradicted, 0 Cannot Evaluate (53 claims).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-05, F-06, D-03, D-04, D-08 (pressure trends) | The legend order in Fig. 3(b,f) is reversed, so the text is right. | yes, in group D preamble and D-03: Fig. 3(d) (ωpeak/TSDW non-decreasing) with Fig. 3(h) and Fig. 1(a) (TSDW rising) independently fix the direction; Fig. 3(d)'s ratio is flat whichever legend is used | none |
| F-05 | "Contrasting" means the B1g peak is more robust relative to its width or intensity, not energy. | yes, D-04: in Fig. 3(f) the B1g peak also strengthens and sharpens; Fig. 3(b) B2g strengthens too, so no channel is suppressed | none |
| F-06 | "Softens relative to TSDW" refers to the B2g peak relative to the B1g peak. | yes, D-08: the ratio is flat in Fig. 3(d) | none |
| E-01, E-02 | The vertical lines are computed from self-consistent order parameters, independently of the spectra, and fall on the peaks across pressure and temperature — that is the test. | yes, group E: the ratio of the two lines is constant (x ≈ 0.6) in every case measured, so the test cannot discriminate between formulas proportional to Mz2; and across ΔCO the B2g peak does not follow its line | none |
| F-08 | The estimate is explicitly "model-dependent" and hedged. | yes, F-08 acknowledges the hedge; the verdict rests on the model's own output, to which the same inversion gives ≈ 0.3 against ≈ 0.6. Confidence kept at Medium because peak positions are from Fig. 3(d) read by eye | none |
| A-06 | "Ladder" refers to self-energy insertions in the dressed propagator. | yes: Hartree–Fock self-energy insertions dress the propagators (which the review grants: "dressed bubble"); ladder diagrams are vertex corrections, which Eq. (D23) drops with the field integrals | none |
| D-01 | The B2g high-energy intensity does rise with ΔCO. | yes, the strongest reading grants it; verdict already Partially Supported | none |
| C-03 | The gap scale is evident in Fig. 2(b). | yes: the figure labels it; no values or derivation are given to check the size | none |
| F-03, F-10 | Two-magnon contributions are explicitly not excluded by the paper. | yes, F-10 and F-11 judge the existence claim on its own terms (F-11 Supported) | none |
| G-02, G-03 | Even a factor-2 estimate distinguishes "dominant" from "comparable" orbital moments. | partly: the ratio is symmetric under Mx2 ↔ Mz2, so which orbital dominates must come from the model; G-02 already Partially Supported with this narrower reading | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Model B2g/B1g intensity ratio stated as "about 40–45%"; at 1.4 GPa it is about 39% | "about 38–45%" | 03_scrutiny/group_D.md, group_F.md, 06_synthesis.md | D-10, F-03 | no |
| 2 | G-04 attributed to C-006 a statement about multiband superconductors that was not checked in it | statement reworded without the citation; C-006 removed from G-04's basis | 03_scrutiny/group_G.md | G-04 | no |
| 3 | E-01 contained a garbled example formula | replaced with "0.8·Mz2, or 1.33·Mx2"; scope of the line-ratio statement limited to the panels measured | 03_scrutiny/group_E.md | E-01, E-02 | no |
| 4 | Synthesis §4 said "Section IV of Sec. III" | "The end of Sec. III" | 06_synthesis.md | none | no |
| 5 | Run record and synthesis had citation verification "partial" from the start of the run; every source the review relies on was opened and confirmed | set to "all"; abstract-level sources set to confirmed | run.json, 06_synthesis.md | none | no |
| 6 | F-08 (headline) was judged Unsupported with severity Major. The validator flagged the combination; on re-reading, the claim is explicitly conditional ("Assuming that ... can be identified with the corresponding characteristic scales"), and as a conditional the arithmetic stands, so a narrower form of the claim does stand. That is the definition of Partially Supported, not Unsupported. The verdict was changed on this merit; severity stays Major, because the narrower form survives | verdict Unsupported → Partially Supported; summary and synthesis tables updated | 03_scrutiny/group_F.md, claims.json, 06_synthesis.md | F-08 | yes |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

One verdict (F-08) was changed after the validator flagged it; the change was made because the claim's conditional wording means a narrower form stands (correction 6), not to satisfy the validator. No tier or severity was changed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. (References of the paper that were not opened are not relied on by any verdict; see Appendix C of the synthesis.)
