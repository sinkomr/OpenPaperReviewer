# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Koritsanszky and Coppens (2001) | metadata | could not open (not attempted again in Phase 7) | — | stays unverified; used only for checklist item P-8, already marked as unverified judgement |
| C-009 | Kitou et al. (2020) | metadata | could not open (not attempted again in Phase 7) | — | stays unverified; no finding rests on its content |
| C-010 | Kitou et al. (2017) | metadata | could not open (not attempted again in Phase 7) | — | stays unverified; no finding rests on its content |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-011 (8 sources). Record lookup: 11 entries; the only mismatch was the year of C-005 (arXiv record 2025; the review gave the year of version 3, 2026). The reference now gives 2025 and the note names the version read; this is a version date, not a wrong source. C-006 was re-searched in full text (F-07 is Contradicted on it): the quotation and the q ≥ 4 statement are there. Abstracts of C-002, C-003 and C-007 were reopened and match the recorded quotations. The C-011 quotation was replaced by one that supports the statement.

No outside source is cited in phases 1 to 6 without an entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-2 | rank 4 of 5; smallest relative singular value 5×10⁻¹¹ | 4.9×10⁻¹¹ | reviewer script rerun: singular values 1, 0.30, 0.24, 0.23, 4.9×10⁻¹¹ | yes |
| D-04, I-2 | octahedral c1 = 0.816; density vanishes on ligand axes with (1, 2, 0), not with c1 = 2/3 | 0.816; minimum −100 % (−94.7 % for c1 = 2/3) | √(2/3); same script | yes |
| D-03 | −17 % to +13 % anisotropy | −16.6 %, +12.8 % | same script | yes |
| C-03 | Cr–Sb 2.75 Å | 2.745 Å | √((4.123/√3)² + (5.47/4)²) | yes |
| F-03, F-04 | 0.7σ; 3.5σ | 0.67; 3.5 | 0.04/0.06; 0.21/0.06 | yes |
| F-05 | contrast 0.6–0.84, f ≈ 0.81–0.92 | 0.61–0.84, 0.81–0.92 | 2.02/3.3, 2.02/2.4; (1 + contrast)/2 | yes |
| F-01 | 29 µeV per µB at 0.5 T | 28.9 µeV | 57.88 µeV/T × 0.5 T | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's plain text: 32 exact, 6 as words only, 1 not found (B-02). The seven were then compared with spacing and hyphenation ignored: A-02, B-02, C-05, E-05 and H-02 match (B-02 was split by "X-ray" across a line break). D-05 and F-07 differ only by a page number printed in the middle of the sentence (pp. 5–6 and 24–25). All are verbatim. Paper quotations inside the Major scrutiny blocks were checked against the text.

## 4. Consistency

Verdict, severity, confidence and tier of all 39 claims were compared between the Appendix A table and `claims.json` (built from the registry and the blocks): no difference after the F-07 change below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | s only absorbs the radial normalisation; the SI may state a constraint; hybridization (c1) is still determined | yes: the block keeps c1 and the ratios; p. 23 lists s as free and no constraint is stated | none. Re-rated Major: the Discussion's "quantifies orbital hybridization" and the comparison with 2/3 must be narrowed, the departure from 1:2:0 survives | — |
| E-06 | The text says openly that the electric coefficients come from Wannier modelling of band calculations (p. 6); magnetic coefficients are measured | yes, block and Topic 3 | none. Re-rated Major: the abstract and Discussion ("direct visualization and quantification") do not carry that distinction, so the stated-limitation cap does not apply | — |
| H-02 | Eqs. (5) and (15) give the symmetry-required form; the derivation is in the SI, which exists for the published version | yes, I-4 says it is a limit of the review and not evidence against the model | none. Re-rated Major: for the text reviewed the headline claim lacks a checkable derivation | — |
| H-05 | The Discussion frames f-electron hidden order as a target of a general strategy, and the method is not specific to CrSb | yes, the block's strongest reading | none. Re-rated Major: no transition, detection limit or f-electron case is shown; the claim survives narrowed | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 block said 3.3 electrons was a sum quoted by the paper; the paper quotes no sum | reworded: the fitted fillings add to 3.3 and no constraint is given | 03_scrutiny/group_D.md | D-04 | no |
| 2 | F-07 confidence High, although the judgement rests on the reviewer's symmetry mapping and magnetoelastic first-order behaviour is not excluded for every compound | confidence Medium; alternative added; summary and synthesis say "minimal 3D model" | 03_scrutiny/group_F.md, 06_synthesis.md, claims.json | F-07 | no (confidence only) |
| 3 | H-02 block asserted the on-site route is the paper's own relative to C-011, from the abstract alone | softened to what was read | 03_scrutiny/group_H.md | H-02 | no |
| 4 | "not a first-order transition" for [48] stated more strongly than an abstract allows | "its abstract reports no first-order transition" | 06_synthesis.md | F-07 | no |
| 5 | C-005 year did not match the record; C-011 quotation did not support the g-wave statement; C-004 note did not say where the field-cooling detail was seen | reference, quotation and notes fixed | citations.json, 06_synthesis.md | F-05, G-01, H-02 (statements unchanged) | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (checklist item P-8, the noise benchmark, marked as unverified judgement); C-009 and C-010 (the remark in B-02 and H-05 that the CDFS basis papers and earlier uses were not opened; no verdict depends on them). The Supplementary Information was not available.
