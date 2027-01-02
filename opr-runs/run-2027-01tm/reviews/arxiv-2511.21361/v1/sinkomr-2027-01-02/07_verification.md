# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Sun et al., APL 2003 | metadata | could not open | none | kept unverified; no Critical or Major finding rests on it |

Valid: C-001 to C-009 (9 sources). The record lookup matched all 10 records (C-009's title compared by hand). Quotations of C-001, C-003, C-004, C-005, C-006, C-008 and C-009 were found in the saved texts; C-002's was checked by hand (two-column layout); C-007's abstract was fetched again from OpenAlex. C-001 Fig. 1 was also re-read as an image. The published version of ref. [41] (C-008) was looked for again: OpenAlex lists only submitted versions as open, arXiv has v1 only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, Fig. 3d against c-axis inputs | about −20 | −20.7 | −1.43 µV/K / 6.1 µΩ cm + 2.7 | yes |
| E-01 (old), which σ Fig. 3d implies | c-axis | ρ ≈ 7.1, 7.4, 8.2, 9.9, 12 µΩ cm at 5, 10, 20, 34, 40 K | Szx(14 T) / (αzx(14 T) − second term of Fig. 3f) | **no** |
| c-axis ρ, 14 T, Fig. 1g | 6.1 at 20 K | 5.9, 5.9, 6.1, 6.8, 7.3 at the same temperatures | pixel reading | does not match the line above |
| in-plane ρ, [C-001] Fig. 1b, 1d (ρab(140 K) ≈ 70) | not used | zero field 6.1, 6.1, 6.4, 8.6, 9.9; 14 T, H ∥ c 8.8, 8.8, 9.0, 10.6, 11.8 | normalized curve × 70 | close to the implied values |
| E-02 range | 6–12 | about 9–15 | −1.02/6.4 + 2.8 = −13.1; −1.02/9.0 + 2.0 = −9.3; plots 14–15 | **no** |
| E-07 panel gaps | 20–40 % | 4–18 % between Fig. 3f sum and 3e | 6.9/7.2, 8.9/10.5, 12.8/14.0, 5.9/6.2, 2.2/2.4 | **no** |
| E-05 ratios | 20–40, 8–15, 4–7 | 30–50, 11–19, 5–9 | 9–15 over 0.3, 0.8, 1.7 | **no**, changed with the range |
| B-04 ΔSzz, 50–70 K | 1.5–2.5 µV/K | 1.9, 1.5, 1.2 | Fig. 2a at 50, 60, 70 K | **no** |
| B-05 ratio | 7 | 7.1 | 10⁴ / 1400 | yes |
| B-05 on manganite definition, 60 K | about 100 % | 99 % | (1.5 − 0.015)/1.5 | yes, at 60 K only |
| C-02 Wiedemann–Franz | −4.8 | −4.8 to −5.2 | L0·T·(1/6.1 − 1/3.8 or 1/3.7) ×10⁸ | yes |
| G-01 ZT, in-field | 5×10⁻⁵ | 5.4×10⁻⁵ | (1.43 µV/K)²×1.64×10⁷×20/12.5 | yes |
| F-06 μ0M | 0.028 T | 0.028 T | 0.07 μB per 29.1 Å³ | yes |

## 3. Quotations

All 39 claim texts were matched against `plain.txt`: 38 exactly. C-03 was checked by hand on p. 5 and is verbatim (a hyphenated line break defeats the match). Source quotations as in section 1.

## 4. Consistency

Verdicts, severities and confidences in the blocks, Appendix A and `claims.json` were compared by script after the repair; no differences. E-03 had been rated Unsupported and Critical although its own strongest reading kept a narrower form, which the rubric rates Major.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | σzz is a labelling slip; crystals of both orientations were measured and the plotted α is not what c-axis data give | no | severity lowered, Critical to Major | Sec. 4, "both ab-plane and c-directional orientation"; Fig. 3d (−14.7, where c-axis inputs give −21). The number may stand; the data behind it are still not shown |
| E-02 | Fig. 3e shows 14 ± 1 | partly | range revised, 6–12 to 9–15; severity kept | — |
| E-03 | 14–15 exceeds every bar in Fig. 4c; the introduction says "one of the largest" | no | verdict Unsupported to Partially Supported; severity Critical to Major | Introduction, p. 3; Fig. 4c: a large value survives, only first place is open |
| E-05 | "one or two orders" holds for Mn3X; the conclusion does not repeat it | no | severity lowered, Major to Minor | Fig. 4c; Conclusion, p. 10 |
| E-07 | the two routes agree | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 3e, 3f: agreement within 18 %; the c-axis mismatch belongs to E-01 |
| F-02 | the text says a much larger value might exist; only some structures were computed | no | answered in the block; none | — |
| B-04 | the percentages are correct as ratios and the field effect is large below Tcant | yes | none | — |
| B-05 | the sentence is a passing comparison | yes, the definitions differ | none | — |
| B-06 | introductory remark, not repeated in the abstract | yes | none: it is a priority claim with no comparison set | — |
| D-05 | the signal saturates and vanishes above Tcant; the earlier study calls a joint two-band fit hardly possible | not the last point | added to D-05, F-04 and I-4; none | — |
| F-04 | simultaneous sign changes are unusual | yes | none | — |
| G-02 | closing outlook sentence | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said 15 A/K·m was computed with the c-axis conductivity and corrected it to 6–12. Fig. 3d cannot come from c-axis data and is close to in-plane values, so the correction may have been applied twice | E-01 to E-05 rewritten; Critical finding withdrawn; synthesis reorganised | group_E, 05, 06, ref_31 | E-01, E-02, E-03, E-04, E-05, E-08 | E-03 and E-08 yes; severities of E-01, E-03, E-05 |
| 2 | E-07 called the panels inconsistent, which rested on assuming c-axis σ | rewritten | group_E, 05, 06 | E-07 | yes |
| 3 | E-08 was marked down for the component, which does not change the statement | Supported | group_E | E-08 | yes |
| 4 | F-03 read "such spin textures" as all spin textures; it refers to spin-flop textures (preceding sentences). F-02 and the synthesis used it against the abstract | F-03 rewritten; the argument removed from F-02 and the synthesis | group_F, 06 | F-02, F-03 | F-03 yes |
| 5 | F-05 was marked Unsupported because a preprint lacks the calculation | Cannot Evaluate | group_F, ref_41, citations.json, 06 | F-05 | yes |
| 6 | The earlier study's statement that a joint two-band fit is hardly possible was left out | added | group_D, group_F, ref_31, 06 | D-05, F-04 | no |
| 7 | ΔSzz range and "about 100 %" lacked precision | 1.2–2 µV/K; "at 60 K" | group_B, 06 | B-04, B-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the Ag2−δTe value of 500 %, quoted from the paper in B-05; the verdict does not depend on it). Refs. [14] and [50] (the same work as C-010) were not opened.
