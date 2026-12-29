# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Q. Zhao et al., PRL 133, 036003 (2024) | none | could not open | — | kept as unverified; B-08's comparison with it is marked unverified |

Valid: C-001 to C-012 and C-014 (13 sources). Records for all 14 matched on identifier lookup. C-014 was added in this phase: Phase 4 had logged "publisher server error" for ref. [23] with no open-copy search; the search now found arXiv:2501.08022v2. Its record carries a published Author Correction (Hall coefficient sign), which does not concern the Jc used. C-012 was checked at abstract and introduction level only. The C-008 quotation is verbatim in a raw-order extraction (the layout extraction interleaves columns). The sources under Critical or Major findings (C-002, C-003, C-004, C-005, C-007, C-010, C-012) were searched for the attributed statements; one wording error was found (correction 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1 | +0.25 K at 8 T | 0.246 K | 0.022 × 11.2 K | yes |
| E-03 | minimum 10.75 K | 10.75 K | 0.960 × 11.2 K | yes |
| E-01 | x = 0.2, H∥c bend 0.03 K | 0.034 K | (0.471 − 0.468) × 11.2 K | yes |
| E-01 | x = 0.4, H∥ab 0.03 K | 0.027 K | (0.891 − 0.889) × 13.6 K | yes |
| E-05 | zero-field offset 0.5 K; values at 50% level | 0.50 K; consistent | 7.85 − 7.35; Fig. 2(b): 0.9 × 0.17 = 0.153 mΩ cm near 8.9 K | yes |
| F-01 | slope ratio 1.7–2 | 1.7; about 2 | x = 0.5: 2.2/1.3; x = 0.7: 4.0/2.0 (10–50 K against 200–250 K) | yes |
| D-01 | 0.25, 0.28, 0.56, 0.41, 0.39 | as stated | read again from Fig. 3(a) | yes |
| A-02 (random) | c = 3.309, 3.745 Å | 3.309, 3.745 Å | 1.5406/sin 27.745°; 1.5406/sin 24.295° | yes |
| A-05 (random) | 0.387, 0.331 nm | 0.3866, 0.3315 nm | 3/7.76; 3/9.05 | yes |
| D-03 (random) | 265 K per unit x; residuals −7, −3, +17, 0, −7 | 265; −7, −3, +17, 0, −7 | least squares on (0.35, 33), (0.4, 50), (0.5, 97), (0.6, 106), (0.7, 126) | yes |
| D-05 (random) | 0.24 Ω; 2×10⁻⁴ | 0.25 Ω; 2.0×10⁻⁴ | 0.031 × 8; 0.05 mΩ / 0.25 Ω | yes |
| B-08 (random) | about five times | 5.4 | 170/31.6 | yes |

Figure values under Major findings (Figs. 2(b), 4(a–c)) were looked at again and agree.

## 3. Quotations

All 47 claim texts were matched mechanically against the paper's text: 42 exact, 1 (G-01) as words only, 4 not matched (B-04, C-03, D-03, F-05). The four were compared by eye with the extraction and differ only by line-break hyphens, superscripts and subscripts. None is a Critical or Major finding. No mislocation was found. Short quotations used in Major blocks ("only occurs at the edge of the overdoped region", "α = ∂ρ/∂T", "may", "likely") are in the paper.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py`; the synthesis Appendix A was compared with it by script for tier, verdict, severity and confidence after the edits: no differences in 47 rows.

## 5. Defence pass

Severity was re-rated on the rubric's tests for each Major finding. No severity changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 | The abstract says "may" and p. 5 calls the origin open | partly | kept Major: the conclusion (p. 9) says "likely", which must be weakened in a headline claim | — |
| E-01 | All four x = 0.2 and 0.4 curves visibly change slope, which cited MBE work counts as enhancement | no | answered with evidence; block and I-1 rewritten; confidence High to Medium | — |
| E-03 | The rise from 4 to 8 T is smooth over five points and MBE films also show a higher Tc in H∥ab | partly | answered with evidence: not scatter, but one criterion on a broad transition with no curves | — |
| E-04 | The logic is sound: exchange compensation cannot raise Tc above its zero-field value | yes | none: conditional on E-03 | — |
| E-05 | The H∥ab branch has many points from 5 to 30 T and the "90%" label is a slip | partly | answered with evidence: H∥ab accepted; H∥c rests on one high-field point; I-2 retitled | — |
| E-06 | x = 0.5 re-entrance is itself field enhancement on the overdoped side | no | answered with evidence: accepted; the weak side is the underdoped one (one film, one orientation); confidence High to Medium | — |
| E-07 | p. 7 states the accurate version | yes | kept Major: the abstract and conclusion do not carry the limitation | — |
| F-01 | Fig. 2(a) is nearly straight from about 50 to 300 K up to x = 0.6 | no | answered with evidence: acknowledged in block and I-5; overdoped Sr films also depart from T² at higher T [C-007], and low-T behaviour is not fitted | — |
| F-06 | Cited work establishes the role of Eu2+ moments in the field effects | yes | none; wording of the strongest reading sharpened | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-010 was said to have raised Tc or Ic; its experiment shows critical-current enhancement, and the Tc rise is theory | reworded | 03_scrutiny/group_E.md, 05_methods.md, 01_checklist_and_references.md | E-04 | no |
| 2 | E-01 said only one of four curves shows a resolvable enhancement, ignoring the clear slope changes | states slope changes in all four and a Tc rise only for x = 0.2, H∥ab | 03_scrutiny/group_E.md, 06_synthesis.md | E-01 | no; confidence High to Medium |
| 3 | E-06 and I-1 did not credit the x = 0.5 re-entrance as overdoped field enhancement | credited | 03_scrutiny/group_E.md, 06_synthesis.md | E-06 | no; confidence High to Medium |
| 4 | F-01 reading ignored the near-linear resistivity at high temperature | added, with the Sr comparison | 03_scrutiny/group_F.md, 06_synthesis.md | F-01 | no |
| 5 | B-08 judged without ref. [23], whose Jc is below the paper's value | [23] opened; verdict revised | 03_scrutiny/group_B.md, 04_references/ref_22.md, 06_synthesis.md | B-08 | yes: Unsupported to Partially Supported |
| 6 | Summary had a garbled claim list and said field enhancement was visible for one composition only; I-2 title overstated an inconsistency | rewritten | 06_synthesis.md | E-01, E-03, E-05 | no |
| 7 | Citation verification stated "all" while refs. [22] and [23] were unread and absent from the citations table | both entered; line set to partial | 06_synthesis.md, citations.json, run.json | B-08 | no |

Final sweep: no source is marked as an error, so no use of one remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Zhao et al., ref. [22]). Only the paper's statement that its Jc surpasses that film (part of B-08) is left unchecked; no Critical or Major finding rests on it.
