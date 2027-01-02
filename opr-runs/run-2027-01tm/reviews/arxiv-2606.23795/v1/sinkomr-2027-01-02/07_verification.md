# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Li et al., Nature 597, 650 (2021), the paper's ref. 33 | metadata | could not open (not opened in this run) | none | kept as unverified; B-13 already says the statement is recalled |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

Records: `verify_citations.py` matched all 11 DOIs on first author, year and title. Quotations were compared with the text copies read in Phase 4. Eight matched mechanically; the C-001 quotation (split by the two-column layout) and the C-003 quotation (a fraction in the PDF text) were checked by eye. C-004, on which Major findings rest, was reopened for its BKT description, its amplitude-zero correspondence, its filtering description and the field-driven loss of CDW amplitude.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-2: counts of Fig. 3I | 15, 12, 5, 5, 6, 6, 9, 11 | same | points read from a 300 dpi render | yes |
| C-04, I-2: markers in Fig. 3H | 15, 12, 4, 9, 11 | 15, 12, 4, 9, 11 | by column q1+q2+q3: 5+2+8, 4+4+4, 3+0+1, 4+1+4, 6+2+3 | yes |
| C-04: ratio of ends to middle | two to three | 2.2 to 3 | 11/5, 15/5 | yes |
| Topic 4: gate capacitance | 3.5×10^11 cm⁻² V⁻¹ | 3.51×10^11 | 4 × 13.8 T × e/h = 1.33×10^12 cm⁻²; /3.8 V | yes |
| C-04, Topic 4: density step of 8 mV | 3×10^9 cm⁻² | 2.8×10^9 | 3.51×10^11 × 0.008 | yes |
| Topic 4: tip estimate | 0.6–1×10^10 cm⁻² per mV | 0.55–1.1×10^10 | ε0 × 1 mV / (e d), d = 1 and 0.5 nm | yes |
| B-08: electrons per moiré cell | 1.51 | 1.51 | 2 × 0.588 + 1/3 | yes |
| A-01: φ/φ0 at 13.2 T | 0.563 | 0.564 | B (√3/2) λ² e/h | corrected |
| A-01: φ/φ0 at 13.8 and 14 T | 0.589, 0.598 | 0.589, 0.598 | same | yes |
| A-05: densities at half flux | 0, -1, -1.5, -2 | same | C/2 + s for each label of Fig. 1C | yes |
| B-06: peak ratio | 0.58 | 0.576 (1/√3 = 0.577) | 38/66 | yes |

## 3. Quotations

All 35 claim texts were matched against the paper text: 24 exact, 4 as words only (A-05, A-06, A-07, B-13), 7 not found (A-01, B-06, B-07, B-09, D-01, D-02, E-02). The eleven that were not exact were compared by eye with the layout text; the differences are symbols, line breaks and hyphenation. Quotations inside the blocks for the Critical and Major findings (C-02, C-04, C-05, C-06) are verbatim and correctly located.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table shows the same verdict, severity and confidence for all 35 claims. No difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Critical) | Incompressible gaps are defined by peaks in the threshold gap (p. 3). In Fig. 3G the gap edges draw in away from about -0.17 V, so the outer maps approach the compressible side, where a residual threshold remains (Fig. 4A). The persisting zero-bias suppression therefore does not show the transition is unreached. | partly: the threshold was mentioned, the narrowing was not | answered with evidence: no gap value or transition voltage is given and stripes stay clear in every map of Fig. 3H; wording "the gap never closes" replaced. Severity kept: the block's strongest reading had conceded that defects take part in weakening the order, which no measurement shows; the rise in the count is C-04, not a narrower form of the mediation claim | — |
| C-04 (Major) | The rise is smooth on both sides over eight voltages and reaches a factor of three, which random miscounting would not easily give; figs. S18-S19 and section S12 may show robustness. | no | answered: one series, one filter choice, and a steady loss of amplitude or signal would also raise singularities smoothly; the supplement was not available. Verdict and severity kept: the headline statement holds as a count of marked singularities in one series | — |
| C-02 (Major) | A ±2π winding is a dislocation whatever else is present, and dislocations account for an offset in the stripes. | partly | answered with evidence: the suppressed line and the offset continue beyond both points to the map edges (Fig. 3E, 3F). Severity kept: the identification of these objects as dislocations underlies the count and the melting claim | — |
| C-06 (Major) | "Consistent with" is a weak statement, and the defect count rises as KT-like melting would suggest. | yes, in I-3 and the C-06 block | none: the Conclusion restates it as a finding ("Kosterlitz-Thouless-type defect mediated"), so that conclusion must be dropped or weakened | — |

No verdict, severity or confidence changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The synthesis said the gap never closes, without the narrowing of the threshold gap | Restated; reply added and answered | 06_synthesis.md, 03_scrutiny/group_C.md | C-05 | no |
| 2 | C-05 strongest reading conceded a weakening of stripe order that is not measured | Rewritten | 03_scrutiny/group_C.md | C-05 | no |
| 3 | C-02 gave the locked phases as "0 or π" from ρ(q) = ρ(-q) | Stated as two values differing by π; map-edge evidence added | 03_scrutiny/group_C.md, 06_synthesis.md | C-02 | no |
| 4 | Authors' reply on the smooth trend not addressed | Added | 03_scrutiny/group_C.md | C-04 | no |
| 5 | φ/φ0 at 13.2 T given as 0.563 | 0.564 | 03_scrutiny/group_A.md | A-01 | no |
| 6 | Quotation from ref. 14 carried a text-extraction artefact ("s = xy") | "s = x/y" | 04_references/ref_14.md | B-11 | no |
| 7 | Ref. 33, relied on in part by B-13, had no table entry | Added as C-011, unverified | citations.json, 06_synthesis.md, 03_scrutiny/group_B.md | B-13 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. 33): in B-13, that generalized Wigner crystals are topologically trivial, which is recalled and also stated by the paper. Refs. 36 and 37 were not opened; no statement of the review rests on them.
