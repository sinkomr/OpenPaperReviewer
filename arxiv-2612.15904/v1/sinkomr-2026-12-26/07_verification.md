# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Li et al. 2025 [23] | full_text | error | unsupported | Removed "linear kinetics show a non-protective scale, not which step is slow" (B-10); the source reads its linear stage as surface-limited. Added its WO2.9/WO3 XRD result. Redid B-09, B-10, D-05, E-02. |
| C-006 | Nobuta et al. 2022 [21] | none | could not open | | A-02 stays Cannot Evaluate |
| C-007 | Otsuka et al. 2020 [14] | none | could not open | | no verdict rests on it |
| C-008 | Weil and Schubert 2013 [31] | none | could not open | | colours taken from C-001 |
| C-009 | Nagy and Humphry-Baker 2022 [22] | none | could not open | | value taken as quoted by C-001 |
| C-010 | Abernethy 2017 [6] | none | could not open | | no verdict rests on it |

Valid: C-002, C-003, C-004, C-005 (4 sources). Records with a DOI matched on lookup; C-008 has no DOI. C-003 was read whole in this phase. C-004 was checked on its abstract only. C-002 and C-005 quotations were matched in the fetched copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 ratios, Fig. 2 | 0.66 to 1.78 | 0.65 to 1.78 | marker centres from vector paths, star centroid corrected (bounding box is 4.5 path units off) | no, small: 873 K 0.66→0.65, 973 K 1.03→1.02, 1073 K 0.85→0.84, 1173 K 1.22→1.20 (all W_3); corrected |
| Alloy/W ratios | 0.48, 0.29, 0.16, 0.43 | same | same paths, triangle centroids | yes |
| B-01, B-09 slopes, Fig. 1 | e.g. W_1 1073 K .056→.116 | .056→.116; W_1 873 K .0060→.0039 | linear fits to vector paths in 3–8, 8–13, 13–18, 18–23 min | yes, within 5% |
| B-05 | 133 ± 16; steps 98, 201, 76; mean 125 | same | least squares of ln(rate) on 1/T, R = 8.314 | yes |
| B-05 dashed line | 142 kJ/mol | 143 | 2.20 decades over 0.295 (1000/T), times ln10 × 8.314 | yes |
| E-04 Re content | about 9.9 at%, ≥16 times 0.6 | 9.88; 16.5 | (10/186.21)/(10/186.21 + 90/183.84) | yes |
| A-02 | <0.6 at% | 0.557 | 0.26 × 0.75/0.35 | yes |
| B-07 | 0.52 | 0.517 | (0.9×48/183.84 − 0.10)/(48/183.84) | yes |
| B-08 | 20 mg/min, about 50-fold | 20.0; 50 | 14/22414 × 32 g; 20/0.4 | yes |
| D-02 scale thickness | order of 30 µm | 28 µm | 2.8 mg O/48 → mol WO3 × 231.84/7.27, over 0.66 cm² | yes |

Fig. 8 reference line positions were checked by eye on the rendered page, not remeasured.

## 3. Quotations

All 30 claim texts were matched mechanically against the paper text: 26 exact, 1 as words only (B-08, checked by hand, correct), 3 not found (B-03, D-02, E-04, checked by hand: verbatim, broken by hyphenation or a page break).

## 4. Consistency

claims.json was rebuilt from the registry and blocks; no problems reported. The synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | Only a proposal; irradiated specimens too active to analyse; Re may segregate locally | partly | answered with evidence; stays Unsupported, Critical | — |
| B-01 | "Nearly linear", after an initial transient | yes: W_1 1073 K slope still doubles late in the run | none | — |
| B-02 | "Comparable" is what a factor under 2 means over two orders of magnitude in rate | no | verdict Partially Supported→Supported; Major→none; confidence High→Medium | Fig. 2 and Conclusions, first bullet ("under the present irradiation conditions"): the rates lie within 0.65–1.8×, so the conclusion needs no narrowing; missing replicates is a caveat |
| B-09 | Linear gain does exclude control by the thickening scale, which is what Sec. 4 argues; [23] reads linear kinetics as surface-limited | no; the review's own strongest reading granted a narrower form | verdict Unsupported→Partially Supported; stays Major; Blocked by B-01 removed (it does not fail only because of B-01) | Sec. 4, p. 8: the argument is about a thickening scale, and holds for it |
| B-10 | "Support" is weak; cracks let oxygen reach the interface (Fig. 5a) | partly | answered with evidence; stays Major | — |
| D-02 | Claim says only "consistent with"; sputter reduction would not remove Re | no | Partially Supported→Supported; Major→none | Conclusions, third bullet; Sec. 3, p. 6 (Re oxide volatility); Fig. 7: the signal falls as claimed |
| D-05 | WO2.9 and WO3 are very similar in practice; [23] measured identical peak positions | no | Contradicted→Partially Supported; Major→Minor | Sec. 3, p. 7 with its ref. [23]: the conclusion that these data do not distinguish the phases holds; only the plotted reference disagrees with the premise |
| E-02 | "Compatible with" claims no identification; [23] gives the same XRD for WO2.9 and WO3 | no | Partially Supported→Supported; Major→none | Sec. 3, p. 7 and Sec. 4, p. 8 ("may indicate", "plausible"): compatibility is all that is claimed |
| E-03 | Stated only as "may" | partly: no measurement links Re loss to oxygen deficiency, and XRD matches the yellow scale | answered with evidence; stays Major (a judgement experts might weigh differently) | — |
| E-05 | Three specimens agree; capsule exposure is part of irradiation | partly | answered with evidence (one shared capsule; no cleaning, Sec. 2.3); stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 judged Contradicted without the measured-powder result in the paper's ref. [23] | Partially Supported, Minor | group_D, synthesis, methods, ref_23 | D-05, D-04 | yes |
| 2 | C-001 credited with a statement it does not make | removed; source's own reading added | group_B, citations, ref_23 | B-09, B-10 | with #3 |
| 3 | B-09 Unsupported although a narrower form was granted; blocked-by misused | Partially Supported; blocked-by removed | group_B, synthesis | B-09 | yes |
| 4 | Defence pass | B-02, D-02, E-02 Supported | group_B, D, E, synthesis | B-02, D-02, E-02 | yes |
| 5 | Three rate ratios off by 0.01–0.02 | corrected | group_B, synthesis | B-02 | no |
| 6 | [30] judged "Could not access" after a partial read | read whole; Supports in part (no PBR, no violet WO2.72); minor point added | ref_30, citations, synthesis | — | no |
| 7 | Garbled phrase "16 times less or more" | corrected | group_E | E-04 | no |

Issues renumbered I-1 to I-4. Group summaries, headline table and summary paragraph updated.

Final sweep: the removed C-001 sentence appears in no phase file.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the 0.26 at% Re anchor, A-02, and through it the Re content used in E-04); C-007 (Otsuka's report of Re volatilization in W–Re); C-008 (the paper's WO2 colour); C-009 (Nagy's 118 kJ/mol, seen only as quoted by C-001); C-010 (PBR and suboxide colours as cited to [6]). C-004 rests on an abstract.
