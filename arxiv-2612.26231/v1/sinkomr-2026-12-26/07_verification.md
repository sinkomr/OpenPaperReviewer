# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Szytuła et al. 1996 | metadata | could not open | none | kept as unverified; summarised through C-002 |
| C-010 | Kaštil et al. 2014 | metadata | could not open | none | kept as unverified; no Critical or Major finding rests on it |
| C-011 | Fujii et al. 1990 | metadata | could not open | none | kept as unverified; no Critical or Major finding rests on it |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-012 (9 sources). The record lookup matched all 12 after the accent in "Szytuła" was restored in the reference string. Abstracts of C-001, C-009 and C-012 were fetched again; the quotations for C-002 and C-004 to C-008 were found in the preprint texts opened in Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-06 | field ratios 0.78, 0.81, 0.80 | 0.78, 0.81, 0.80 | 0.47/0.60, 0.55/0.68, 0.76/0.95 (Fig. S5d, re-read) | yes |
| I-1, D-06 | M ratio 0.70; χ ratio 0.71 | 0.70; 0.71 | 0.80/1.15; 1.5/2.1 (Figs. 5a, 6a,b) | yes |
| I-1, D-06 | 1/cos 38° = 1.27 | 1.269 | 1/0.788 | yes |
| I-1, D-06 | paramagnetic factor 0.73; 0.69-0.75 for r = 0.2-0.35 | 0.727; 0.697-0.754 | 0.621 + r × 0.379 | yes |
| I-1, D-06 | r ≈ 0.28 near 7 K | about 0.29 | 1.34/4.6 emu/g (Figs. S2a,b) | yes |
| I-1 | 30° gives 1.15, 45° gives 1.41 | 1.155, 1.414 | 1/cos | yes |
| I-2, D-03 | 0.24 T gives about 2.50 K | 2.49 K | 0.3 cos 38° = 0.236 T; between 2.8 K (0.05 T) and 2.4 K (0.3 T) on Fig. S5a | yes |
| D-07 | 13 % of the moment at 7 T | 13 % | 1 − 7.1/8.2 (Fig. 6f) | yes |
| C-11 | about 0.6 µΩ cm | 0.65 | 0.05 × 13 µΩ cm | yes |
| C-12 | 90° value is 30 % of 0° value | 31 % | 0.20/0.65 at 5 T (Fig. 4f) | yes |
| B-02 (Contradicted) | 0.42, 0.48, 0.72 T | same | re-read, Fig. 2a | yes |
| D-02 (Contradicted) | about 6.75 K against 7.30 K | same | re-read, Figs. 5b, 5d, S5a-c | yes |
| A-02 (Contradicted) | Ho-Ho 3.91 Å | 3.905 Å | 7.42 × √(u² + v² − uv), u = 0.4053, v = 0.5947 | yes |
| A-09 | 9.9 and 11.0 µB | 9.86 and 10.98 | 2.828 √C from fit slopes of Figs. S2c,d | yes |
| A-10 | B₂⁰ ≈ −0.34 K | −0.339 K | 10 × (−29)/(3 × 15 × 19) | yes |

Angle convention of Figs. 4f,g: the inset of Fig. 4g measures θ from the normal to I ∥ c, and the text puts c at 90°. In Fig. 4f the 0° curve matches the 2 K, B ∥ ab curve of Fig. 4e (about 0.65 µΩ cm at 5 T), the 90° curve has steps at the B ∥ c fields (0.4-0.8 T), and the 45° step is near 0.72/sin 45° = 1.02 T. The reading used by C-12 holds.

Tilt hypothesis: the arithmetic holds and the review labels it a hypothesis with a falsifying test. One further check was made: at 7 T the 1.23 GPa moment (7.1 µB) lies between a pure projection (8.2 cos 38° = 6.5 µB) and that plus an independent in-plane term (about 8.8 µB), and still rises with field. This is compatible with a tilt but does not test it.

## 3. Quotations

All 53 claim texts were matched against the paper's text: 49 exactly, 2 (B-05, C-07) with symbols and numbers ignored, 2 (B-06, C-06) not found. B-05 and C-07 were compared by eye. B-06 and C-06 are verbatim; a figure caption splits them in the text extraction. The paper passages quoted in the severity notes of D-07 and C-13 are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks after the changes below. The Appendix A rows for D-07 and C-13 were updated with them. The bookkeeping script reports no problem.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Critical) | All runs are labelled B ∥ c; a rod-shaped crystal along c aligns itself in the cell; fields still rise from 0.5 to 1.23 GPa; pressure can act strongly and then saturate | partly | answered with evidence: the within-series change is 0.01-0.03 T without uncertainties; the mounting is not described. Severity and verdict kept | — |
| D-08 (Major) | TN1 is visible at higher fields under pressure (Figs. 6a-c) | yes, shares the D-06 reference problem | none; sampling-grid point added | — |
| D-03 (Major) | At 0.3 T, within the pressurized runs, TN2 rises from 2.52 to 2.70 K and Fig. 5c shows the loop moving up | yes, in I-2 (kept as the narrower claim) | none | — |
| D-05 (Major) | TN1 is flat while TN2 moves within one series | yes (narrower form stated) | none | — |
| F-05 (Major) | TN2 and the lowest critical field move from 0.5 to 1.23 GPa | yes | none | — |
| C-11 (Major) | The 2 K curve is clearly unlike the linear 4-10 K curves | yes (kept as the narrower claim) | none | — |
| C-12 (Major) | The angle may mean something else in Fig. 4f; misalignment is small | yes, the convention was checked against Figs. 4e,g | answered with evidence | — |
| C-13 (Major) | The paper only "suggests" the origin and leaves it open | no | severity lowered to Minor | III.C, p. 12: "the microscopic origin of this behavior remains to be clarified"; the abstract and Sec. IV do not repeat the attribution, and the coupling conclusion rests on the B ∥ c MR |
| D-07 (Major) | It is offered only as a possibility | no | severity lowered to Minor | III.D, p. 15: "may indicate"; neither the abstract nor Sec. IV uses it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 rated above what a hedged side reading carries | Major to Minor | group_D, synthesis, claims.json | D-07 | no (severity) |
| 2 | C-13 rated above what a hedged attribution carries | Major to Minor | group_C, synthesis, claims.json | C-13 | no (severity) |
| 3 | B-02 read the axis-pointer arrows of Fig. 2a as a sweep direction | Replaced by the hysteresis of Fig. S2e | group_B | B-02 | no |
| 4 | The tilt discussion lacked the authors' reply (labelled B ∥ c, rod-shaped crystal), the small within-series change, and the 5-10 % spread among ambient data | Added | group_D, synthesis | D-06 | no |
| 5 | The C-12 convention was inferred from one match only; D-08 did not note the sampled fields | Added the step positions and the sampling point | group_C, group_D, synthesis | C-12, D-08 | no |
| 6 | Accent missing in an author name | Restored | citations.json | F-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (the primary neutron report behind F-02 and the phase names in D-10; F-02 rests on the review C-002 at Low confidence), C-010 (the TbNiAl comparison, D-05 context) and C-011 (the CePdIn comparison, III.B). No Critical or Major severity and no Contradicted verdict rests on them.
