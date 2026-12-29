# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kringhøj et al., Phys. Rev. B 97, 060508(R) (2018) | full_text | error | misattributed | patched in place: the published title says "superconducting qubit", not "gatemon qubit" (the arXiv title, which the paper's reference list also uses). Content and arguments unaffected |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources).

Record lookup (`verify_citations.py`): first pass 7 matches and 1 mismatch (C-005, year, because the arXiv record is dated 2024 and the reference 2025). Crossref gives the published DOI 10.1103/d68y-sqzm (2025); with it, 8 of 8 match. Quotations: C-001, C-003, C-004, C-006, C-007 and C-008 matched the source text mechanically; C-002 and C-005 were found by hand (two-column line breaks). C-008 was read as abstract only, which covers what rests on it. C-001 and C-003 (under E-02) were opened again, as were the figures taken from C-003 and C-005.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05: image span | 7.0 to 7.3 GHz | 7.000 to 7.300 | PDF axis ticks at x = 433.96 and 523.48 pt; image from 433.9 to 523.43 pt (373 px, 0.80 MHz/px) | yes |
| B-05: fq, f02/2 | 7.160, 7.117 GHz | 7.159 to 7.161, 7.117 to 7.118 | parabola fits to column minima of the embedded image, power bands where both lines are resolved | yes |
| B-05: α | −86 ± 4 MHz | −85 to −86 | 2 × (7.117 − 7.160) GHz; −120 MHz would need f02/2 = 7.100 | yes |
| B-05: third line | near 7.07 GHz | 7.07 to 7.08 | fq + α = 7.074 | yes |
| B-07: ΣT²/ΣT | 0.77 (0.55) | 0.77 (0.55) | (4/3)(1 − \|α\|/204 MHz) | yes |
| D-04: curve | 0.86 µs at 5 GHz, 0.21 µs at 10 GHz | same | 95 fF / ((2πf)² (1.5 fF)² 50 Ω); matches the dashed curve in Fig. 4 | yes |
| D-04: points above | 11 of 13; 0.63 to 2.4, median 1.4 | same | T1 read from the vector markers (QB2 square read from the rendered figure), divided by the curve | yes; 2 of the 11 (5.50, 8.30 GHz) are within their error bars, now said |
| D-04: rates at 8.92 GHz | 1.6 and 3.7 µs⁻¹ | 1.59, 3.72 | 1/0.63, 1/0.269 | yes |
| D-02: Pearson r | −0.63 | −0.63 | 13 points | yes |
| D-09: median, mean | 0.63, 0.58 µs | 0.63, 0.58 | 13 points | yes |
| B-03: EJ/h, Ic | 33 to 57 GHz, 67 to 114 nA | 33 to 57, 67 to 114 | (fq + EC)²/8EC; 4πe EJ/h | yes |

## 3. Quotations

All 27 claim texts were matched against the paper: 23 exact, 1 as words only, 3 not found by the script. B-02 (citation superscripts omitted), A-02 (subscripts and line breaks) and D-05 (hyphenated line break) were checked by hand and are verbatim. C-03 was a garbled extraction of the square-root formula; its text was rewritten as the formula appears on p. 3 (the script still cannot match a formula).

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | The paper claims only that the channel "may contribute" or that the estimate "suggests" it does, and says the curve is not a strict bound | partly | severity lowered, Major to Minor | p. 4 ("rather than a strict upper bound on T1"; "may contribute") and Fig. 4 caption state the limitation, and the Conclusion keeps the hedge ("suggests"). The conclusion survives because an estimate of this size makes a contribution plausible; its share and the role of junction loss remain caveats |
| D-05 | The sentence is a caution against reading T1 as the junction's limit | no | severity lowered, Major to Minor | p. 4 ("should not be intepreted as the intrinsic coherence limit") and Fig. 4 caption. The caution stands; only the attribution to the circuit needs the caveat that junction loss may set part or all of T1 |
| E-02 | "Introduce ... as a probe" announces a platform; p. 2 calls the gatemon a sensitive cQED probe; frequency, anharmonicity and repeated T1 are read through the junction | no | answered with evidence; verdict and Major kept (headline claim) | — (static quantities are not dynamics; Fig. 5 fluctuations are not assigned to the junction; p. 4 lists probing as future work) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04, D-05 rated Major although the paper states the limitation and hedges the conclusion | severity Minor; reply and reason added; synthesis issue moved to Minor points; summary rewritten; remaining issue renumbered I-1 | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-04, D-05 | no (severity only) |
| 2 | "11 of 13 above the curve" did not say that two are within error | "nine by more than their error bars" added | group_D.md, 06_synthesis.md | D-04 | no |
| 3 | E-02 did not answer the authors' likely reply | reply added | group_E.md, 06_synthesis.md | E-02 | no |
| 4 | C-001 title differed from the published record | title corrected, status corrected | citations.json, ref_22.md, 06_synthesis.md | B-05, B-07, E-02 | no |
| 5 | C-005 lacked the published DOI | DOI added | citations.json, ref_34.md, 01_checklist_and_references.md | B-02, D-07, D-08 | no |
| 6 | C-03 claim text garbled | formula restored | 02_claims_registry.md, claims.json | C-03 | no |
| 7 | Citation verification marked "partial" although every source relied on was opened and is confirmed or corrected | set to "all" | 06_synthesis.md, run.json | none | no |

The figure `figures/fig2c_anharmonicity.png` and its caption were checked: line positions, axis, orientation and the CC BY 4.0 licence agree with the paper. No change.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (C-001 is corrected and remains in use.)

Not re-done in this phase: the refits of Fig. 3 (T1, T2* under both envelopes) and the novelty web search.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References of the paper that the review only checked as records (Refs. 8–18 and background) carry no statement of the review.
