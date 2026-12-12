# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so the whole method, including this phase, was run by a single agent that had seen the reasoning behind the review (SKILL.md allows a single agent). To reduce that risk, every source quotation was re-checked by text search against the copy fetched in this run, and every number the review derived was recomputed by script rather than from memory.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Sari et al., Interactions 245, 191 (2024) [10] | metadata | could not open | — | kept as unverified; no verdict rests on it (B-06 rests on Table I) |
| C-010 | Lyubovskaya et al., JETP Lett. 46, 188 (1987) [1] | none | could not open | — | kept as unverified; E-01 and B-02 rest on C-008 and C-004 instead |
| C-011 | Tupe et al., submitted [8] | none | could not open | — | kept as unverified; claims resting on it are Cannot Evaluate (A-01, E-04, E-05) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Each quotation in `citations.json` was found by text search in the copy read in this run (arXiv PDFs for C-002, C-003, C-006; nature.com page for C-004; OpenAlex abstracts for C-001, C-005, C-007, C-008). Records were checked with `scripts/verify_citations.py`; C-003 and C-006 were reported "mismatch" only because the paper's reference text gives no year. C-005 and C-007 are used only for what their abstracts say (and, for C-007, for what it does not say); neither carries a negative verdict.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | spot 3.09 µm | 3.088 µm | 1.22 × 0.6328 / 0.25 | yes |
| B-03 | V −3.02 %, a sin β −2.83 %, bc 0.02–0.37 % | same | means of Table I rows; a sin β = a·sin β; bc = b·c | yes |
| B-04 | Br: V 0.02 %, a sin β 0.20 %, bc 0.21 %; Cl: 0.13 %, 0.26 %, 0.13 % | same | from Table I | yes |
| B-06 | ΔV 4.5 (4.6) Å3, Δb 0.32 %, Δc 0.45 %, Δβ 0.479° | same | Table I | yes |
| B-07 | a + c of Type B: 37.075 Å, β′ = 89.2° | 37.075, 89.19° | a cos β = −10.71; −10.71 + 11.235 = 0.52; a sin β = 37.071 | yes |
| C-01 | ρ = 0.555 | 0.555 | (4 − 2.89)/2 | yes |
| C-06 | 1.7, 4.2 cm−1 | 1.7, 4.2 | 1468 − 1466.3; 1468 − 1463.8 | yes |
| C-07 | ρ = 0.60 | 0.600 | (1538 − 1454)/140 | yes |
| C-08 | x = 2.921, 2.899, 2.873, 2.864 | same | 4 − 2(1538 − ν)/140 | yes |
| C-09 | 0.78; 2.1σ; 0.8σ | 0.778; 2.06; 0.77 | √2 × 0.55; 1.6/0.778; 0.6/0.778 | yes |
| C-10 | expected Br−Cl Δν 5.6–7.7; observed ≈ 2.9 cm−1 | 5.6, 7.7; 2.9 | 70 × (2.90 − 2.82), 70 × (2.89 − 2.78); 1461.7 − 1458.8 | yes |
| C-11 | predicted 1460.3–1461.0 (Br), 1452.6–1455.4 (Cl) | same | 1538 − 70(4 − x) | yes |
| C-12 | 0.15, 0.33, 0.12, 0.41 | same | Table II differences | yes |
| D-01 | Δρ ≈ 0.011, Δx ≈ 0.023 | 0.0114, 0.0229 | 1.6/140; 2 × 1.6/140 | yes |
| D-02 | ≈ 21 cm−1; factor ≈ 35 | 21; 35 | 0.30 × 70; 21/0.6 | yes |
| D-03 | ratios ≈ 9 and ≈ 33 | 8.7; 33–35 | 0.20/0.023; 0.30/0.009 | yes |
| Synthesis | 23 / 9 / 4 / 0 / 4 of 40 | same | count over `claims.json` | yes |

## 3. Quotations

All 40 claim texts in `02_claims_registry.md` and `claims.json` were compared with the paper text (paper.txt from the PDF, checked against the rendered pages for Fig. 1, Fig. 2 and Tables I–II). Subscripts and superscripts were flattened (e.g. "ν27", "xRaman", "Å3"), and ellipses mark trimming; no wording was changed. Locations were checked against the page images. The C-08 and E-05 claim texts are table-caption fragments, marked as such in the registry.

## 4. Consistency

Verdict, severity and confidence of every claim were compared between the group files in `03_scrutiny/`, Appendix A of `06_synthesis.md` and `claims.json`. No differences were found. The headline table in Section 9 of the synthesis matches the verdicts (Partially Supported → established in part; Cannot Evaluate → not established, with the reason given).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-01 / C-09 | The ν27 is the standard charge probe and hardly couples to structure; the abstract only says "indicates", the conclusion "suggests"; and the sign agrees with EDX. | yes, in D-01: [13] attributes a 20 cm−1 spread among ρ = +0.5 salts to structure (C-003), the paper's own Br−Cl comparison shows structure-scale deviations (C-10), and the only resolved pair is the structurally different pair. The paper's "suggests" in Sec. 4 is acknowledged in the registry location. | none; verdict kept |
| D-02 | The abstract says the difference is "within the fitting uncertainty", and Sec. 3.3 discloses the order-of-magnitude gap. | yes, in D-02: the disclosure is credited (D-03 Supported), but "consistent with elemental analysis" in the abstract is still only true of the sign. | none; verdict kept |
| B-07 | Five crystals show a primitive cell, C-centring violations are strong, and the 21 and c-glide conditions fit P21/c; "pseudo-orthorhombic" already acknowledges the metric. | yes, in B-07: the primitive cell is credited; the review's point is only that orthorhombic symmetry, reported for κ-HgBr in [14] and [9], was not tested, so "lower symmetry" is not shown. | none; verdict kept |
| A-01 | The morphologies are documented in [8] and [7]. | yes: [8] unavailable, [7] abstract does not mention morphologies; hence Cannot Evaluate, not Unsupported. | none |
| E-04, E-05 | Data are in [8]. | yes: Cannot Evaluate. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| — | No error found | — | — | — | no |

Final sweep: no source was marked as an error, so no removal sweep was needed; a search of all phase files for C-009, C-010 and C-011 confirmed that each use is marked as unverified or as the reason for Cannot Evaluate.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 ([10]; cited only alongside Table I for the chloride C2/c assignment, B-06); C-010 ([1]; E-01 and B-02 are judged through C-008 and C-004); C-011 ([8]; A-01, E-04, E-05 Cannot Evaluate; D-02 and D-06 use only the values as printed in Table II).
