# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Jin et al., PRB 104, 165424 | full_text (arXiv v2) | error: the recorded quotation concerns the c-axis (AFM-z) state, not the in-plane order it was used for | other | quotation replaced by the AFM-x statement; the A-06 sentence stands |
| C-004 | Hossain et al., Nat. Commun. 16, 3998 | full_text (arXiv v1) | error: quotation not verbatim ("recently discovered" dropped) | other | quotation corrected; C-05 stands |

Valid: C-001, C-002, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (13 sources). Quotations of C-001, C-002, C-005 to C-009, C-011 and C-014 were matched by program against the downloaded files, and C-003 was read in the text; the C-010 abstract was read again through OpenAlex; C-012, C-013 and C-015 rest on the recorded abstract quotations, which support the statements attached to them. The record lookup (`verify_citations.py`) gave 17 matches.

Could not open (unverified, as recorded before): C-016, C-017. No statement of the review rests on either.

Attributions to refs [29] and [42] checked in the text: the 1.05 meV gap is for the AFM (0,0,1/2) state with SOC, near Γ–A (correct). The nodes that [42] places above the measured E_F are the Weyl nodes of its helical phase, not the Dirac point of this paper's calculation (wording made explicit).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, B-02, I-1: Dirac point | E_DP − E_F ≈ +0.5 eV | +0.5 eV | Fig. 1b: node at 0.0, dashed line at −0.5; 0.0 − (−0.5). Fig. 3b maxima (−0.52 eV) correspond to the band near −1.0 eV in Fig. 1b, the same sense of shift | yes |
| B-04, E-06, I-5: measured radii | 0.10 ± 0.01, 0.20 ± 0.02 Å⁻¹ | inner 0.09–0.105 (one s-pol side 0.127), outer 0.19–0.20 | radial intensity profiles of Fig. 5a along ±k_x, ±k_y; 813 px per Å⁻¹ | yes |
| B-04, E-06: calculated radii | 0.057, 0.177 Å⁻¹ | about 0.056, 0.175 | pixel diameters in Fig. 5a, lower panels | yes |
| C-02, I-3: folded k_z | each energy anywhere in −0.37 to +0.32 | no | k_z = 0.512·√(hν − 4.3 + V0), V0 = 10–20, period 2π/8.09 = 0.777: 9 eV −0.37 → +0.21; 21 eV +0.32 → boundary → 0.00; 32 eV +0.04 → boundary → −0.35 | corrected |
| C-01 | 39% of Γ–A | 38.6% | 0.15 / (π/8.09 = 0.388) | yes |
| C-03 | Γ maximum −0.52 → −0.43 eV | same, to reading accuracy | Fig. 3b | yes |
| D-01 | Δk ≈ 0.006 Å⁻¹ | 0.0058 | 0.512·√4.7 × 0.3° in radians | yes |

Fig. 5a was looked at again for E-02: under p light the outer ring is strong at ±k_y (the horizontal parts of the contour) and under s light at ±k_x (the vertical parts). The paper's sentence is swapped for the outer pocket and fits the inner one.

## 3. Quotations

All 40 claim texts were matched by program against the paper's text: 36 exact, 2 as words only (C-01, E-07), 2 not found (E-04, F-01). The four were checked by hand; the differences come from line-break hyphenation ("kz-dependence", "As-px", "time-reversal"). The quotation in E-11 about experimental correspondence is verbatim.

## 4. Consistency

Before the corrections, no difference was found between blocks, synthesis table and `claims.json` for the Major findings checked. `claims.json` was rebuilt from the registry and blocks after the changes, and the synthesis rows were edited to match. Headline severities follow the rubric: B-02, C-02, C-07, E-06 and E-08 are Partially Supported and Major; no headline claim is Unsupported or Contradicted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | "Close to the Fermi level" refers to the computed E_F, and the shift is disclosed | yes | none | — |
| A-06 | A 1.05 meV gap is negligible, and in-plane AFM states keep topological surface states ([27], [29]) | no | answered in the block; Major kept | — |
| B-02 | The claim is hedged ("consistent with", "Dirac like") and the branches look straight | partly | answered; confidence High → Medium | — |
| C-02 | The abstract says only "hint", and features change with hν | partly | answered; confidence High → Medium; Major kept, because a narrow form survives | — |
| C-04 | Fig. 3a arrow shows the upward trend | yes | none | — |
| C-07 | The analysis is in the SI | yes | none | — |
| E-05 | "Dominant" refers to the p-polarized intensity, where parity favours p_x | no | argument restated and answered; confidence High → Medium | — |
| E-06 | Orbital projections are the usual sense of "reproduced" | yes (pattern match is conceded) | none | — |
| E-08 | Cross-sections do change with photon energy | partly | answered in the block | — |
| E-09 | The evidence is in the SI | yes (Cannot Evaluate) | none | — |
| E-11 | Fig. 5b supplies the data along the same directions | no | answered in the block; confidence High → Medium | — |

No severity of a Critical or Major finding was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Folded k_z range for the three photon energies was wrong | recomputed per energy | group_C, 06 | C-02 | no |
| 2 | E-05 read "dominant" only as dominance over a ring, and called p_x, p_y a degenerate pair at general k | reworded: intensity reading first; ring averages equal by rotation | group_E, 06, claims.json | E-05 | no (confidence Medium) |
| 3 | [42] nodes described as "the topological nodes" | "Weyl nodes of its helical phase" | group_A, group_B, 06 | A-03, B-02 | no |
| 4 | [42] shift given as 0.5 eV without noting that its introduction says about 0.8 eV | noted | group_A, 05, ref_42 | A-04 | no |
| 5 | C-003 quotation from the wrong magnetic state | replaced; status corrected | citations.json, ref_27, group_A, 06 | A-06 | no |
| 6 | C-004 quotation not verbatim | corrected; status corrected | citations.json, ref_39, 06 | C-05 | no |
| 7 | E-02 rated Minor, though it is a wording swap that affects no conclusion | severity Cosmetic | group_E, 06, claims.json | E-02 | no (severity Minor → Cosmetic) |
| 8 | Fig. 5a panels called "normalised", which the figure does not state | "Min–Max scale without values" | group_E, 05, 06 | E-05 | no |
| 9 | E-11 did not mention Fig. 5b as the likely data comparison | added | group_E, 06 | E-11 | no (confidence Medium) |
| 10 | D-04 omitted that [29] also says "Ag-d, As-p" for its A-type state | added | group_D | D-04 | no |
| 11 | "Exist only as preprints" had not been checked | "read as arXiv preprints" | 06, ref_29, ref_42 | — | no |
| 12 | B-02 and C-02 confidence High on a judgement experts could weigh differently | Medium | group_B, group_C, 06 | B-02, C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-003 and C-004 remain in use with corrected quotations.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (ref. [36]) and C-017 (ref. [37]); no statement of the review rests on them.
