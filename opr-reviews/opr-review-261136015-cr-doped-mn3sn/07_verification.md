# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent, as SKILL.md allows. The checks below were done by re-opening the sources and the paper, not from memory, but the checker is the agent that wrote the review.
Web access: yes

Run status: fresh run (the output folder did not exist at the start); not resumed.

## 1. Sources

No source gave an error and none failed to open. `scripts/verify_citations.py citations.json`: 8 matches, no notices. Each quotation in `citations.json` was compared with the text fetched in this run (abstract pages for C-001, C-002, C-003, C-006; arXiv PDFs for C-004, C-005, C-007, C-008).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

The paper's own reference list (35 entries) was record-checked in Phase 1: 32 via the script, [31] via a Crossref search (doi:10.1063/5.0254918), [14] duplicates [1], and [23] has no identifier. All matched; no notices.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | Table S1 mean occupancy x = 0.04 = 100.639, 2σ SEM 1.285 | 100.639; 1.285 | mean(101.922, 99.929, 100.067); 2·sd/√3, sd = 1.113 | yes |
| A-01 | x = 0.05 occupancy 100.015 ± 0.383 | 100.015; 0.383 | mean(100.235, 100.176, 99.633); 2·0.332/√3 | yes |
| A-01 | δ for o = 101.93 % ≈ 0.014 | 0.0143 | o = (3+δ)/[3(1−δ)] → δ = (3o−3)/(1+3o) = 0.0579/4.0579 | yes |
| A-01 | δ for o = 100.40 % ≈ 0.003 | 0.0030 | 0.012/4.012 | yes |
| A-01 | δ = +0.02 ↔ o ≈ 102.7 % | 102.72 % | 3.02/0.98/3 | yes |
| A-03 / Topic 1 | Table S3 uncertainty is 2σ SD, Table S1 is 2σ SEM | x = 0.04: 2·sd = 0.365, 2·sd/√3 = 0.211 | sd(4.188, 4.549, 4.417) = 0.183 | yes |
| A-03 | ICP+EDX mean x = 0.04 = 3.986 | 3.986 | mean(4.188, 4.549, 4.417, 2.792) | yes |
| A-03 | EDX–ICP gap ≈ 5× combined 2σ | 1.593 / √(0.274² + 0.211²) = 4.6 | — | yes ("about five") |
| A-06 | Mn2.888Cr0.112Sn = 3.000 per Sn | 3.000 | 2.888 + 0.112 | yes |
| C-06 | 20 Oe vs 80 Oe = 75 % reduction ("at least two-thirds") | 75 % | 1 − 20/80 | yes |
| C-06 | factors: 80 Oe vs 300–650 Oe → 4–8; 20 Oe vs 300–650 → 15–33 | 3.75–8.1; 15–32.5 | ratios | yes (rounded) |
| C-08 | Bc(100 K)/Bc(350 K) = 2.0 | 1030/520 = 1.98 | plot reading Fig. 4(b), 1600 px/T | yes |
| C-09 | Fig. 3(b) x = 0.08 Bc ≈ 710 Oe | (0.076 + 0.067)/2 T = 0.0715 T | crossings at pixels ~280 and ~600, 0 T at 450, 2247 px/T | yes, ±50 Oe reading error |
| C-10 | 10 K loop offset ≈ +140 Oe | (0.139 − 0.111)/2 T = 0.014 T | Fig. 4(b) crossings | yes |
| C-12 | n changes by factor 2.9 | 3.528/1.218 = 2.90 | Table S6 | yes |
| B-01 | step at ~284 K | (548 − 62)/1.71 = 284 K | Fig. 2 at 300 dpi, 0 K at px 62, 300 K at px 575 | yes, ±5 K |
| C-14 | x = 0.04 and 0.05 are 4.39 % and 4.74 % Cr | Table I | — | yes |

## 3. Quotations

All 41 claim texts in `claims.json` were compared programmatically with a column-ordered extraction of the PDF (`pdftotext` without layout), after normalising whitespace and dashes. All matched except fragments split by end-of-line hyphenation in the PDF ("Bi-flux", "IT-AFM", "field-dependent", a page break inside A-06, and "0.08 - 0.15" across a line), which were checked by eye and are verbatim. C-09's text was trimmed to the sentence itself; the Table S5 values are given in the location. Locations were checked against the page images.

## 4. Consistency

Verdict, severity and confidence were compared for every claim between the `03_scrutiny` blocks, Appendix A of the synthesis and `claims.json`: no differences. Blocked-by: C-13 (by C-12) in both places. Counts: 18 Supported, 11 Partially Supported, 10 Unsupported, 1 Contradicted, 1 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-06 | "Order of magnitude" refers to the typical 300–700 Oe of Mn3Sn (Fig. 3c), and x = 0.05 is 15–30 times lower than those. | yes, in C-06: the review grants this for x = 0.05 but notes the abstract names x ≈ 0.04, whose 80 Oe equals the plotted undoped Bi-flux value, and that no undoped crystal was measured | none |
| C-05 | The loops were swept only to ±0.15–0.25 T, so trapped flux is far below 30 Oe. | answered with evidence: added to C-05 that the offset depends on field history, which is not stated, and that the same set-up was used at ±7 T | none (verdict kept; text expanded) |
| D-04 | The symmetry lowering is required by the magnetometry (out-of-plane FM component under H∥c); neutron diffraction is only meant to be consistent with it, as the Introduction says. | yes, in D-04: the review's narrower reading is exactly this; the abstract nonetheless says "we show ... a magnetic phase transition near 170 K", the canting is field-induced and the neutron data are zero-field | none |
| C-07 (Minor, Contradicted) | [1] may contain a sample with 80 Oe. | yes, in C-07 (Alternatives); the paper's own Fig. 3(c) plots the same work at ~450 Oe, so the inconsistency stands on the paper alone | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 and C-11 listed a blocked-by although they do not fail only because of the dependency | removed blocked-by | 03_scrutiny/group_C.md | C-06, C-11 | no |
| 2 | E-03 was first given Supported though one of the two prior studies' off-stoichiometry could not be confirmed | changed to Partially Supported, Minor, on the merits | 03_scrutiny/group_E.md | E-03 | yes (during Phase 3) |
| 3 | A-02 cited neutron scattering lengths from memory | removed the statement | 03_scrutiny/group_A.md | A-02 | no |
| 4 | C-15 and E-01 leaned on sources not opened ([4], [6]) | reworded so no statement rests on them | group_C.md, group_E.md | C-15, E-01 | no |
| 5 | Citation-verification line first drafted as partial, though every source the review relies on is confirmed | set to all, with the unchecked paper-attributed statements listed | 06_synthesis.md, run.json | none | no |
| 6 | Phase 2 note miscounted the claims | corrected to 41 | 02_claims_registry.md | none | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the review's own sources. Paper-attributed statements that could not be checked (beyond abstracts): Mn surplus and Bc of [10], Bc of [21], growth method and δ of [14]; they are reported as unchecked in A-05, A-06, E-03 and C-06.
