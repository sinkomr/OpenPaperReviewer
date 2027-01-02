# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all ten citations matched in `verify_citations.py` (C-005's title was compared by hand). Quotations were matched against the opened copies or the OpenAlex abstracts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Honda et al. 2019 | full_text (preprint) | error | unsupported | The review said the source shows only anomalies coupled to magnetization. Its Results (Fig. 9) also report a resistivity bump with no counterpart in M, Hall or Cp. Statement corrected; D-11 re-judged. |
| C-009 | Xia et al. 2025 | metadata | could not open | — | stays unverified; nothing rests on it |
| C-010 | Prokleška et al. 2010 | metadata | could not open | — | stays unverified; D-11 does not depend on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008 (7 sources). The C-001 quotation was shortened to remove a text-extraction artefact.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-03 (Fig. 4a, 0 T) | peak 31.2 K, shoulder near 29 K | peak 31.2 K; slope minimum near 29.4 K | vector points; 24.02 pt per 15 K | yes |
| B-04 | about 12 µB | 12.1 µB | 1/χ 25.70 to 31.14 over 99 K, slope 0.055, C = 18.2, (8C)^0.5 | yes |
| B-04 | χ0 about 0.012 reconciles 7.68 µB | 0.0127, θ about −79 K | C = 7.37 solved at 200 and 300 K | yes |
| B-04 | M/H about 0.010 below χ | 0.009-0.011 | M(5 T)·5585/50000 = 0.044, 0.029, 0.022 against 0.053, 0.039, 0.032 | yes |
| D-03 | odd slope 0.10 µΩ·cm/T at all T, 17 % of ρyx | 0.103 at 2 K, about 0.087 at 32 K; 17 % | Fig. 2d vector; scale from 16 % of 29.7 µΩ·cm at 14 T; 1.44/8.3 | in part: wording corrected |
| D-06 | M(2 K, 14 T) about 1.41 µB | 1.41 | 2.825 tick intervals × 0.50; interval checked against Fig. 5c (−7 T, −0.755) | yes |
| D-06 | inset agrees at ±5 T | 0.59 (inset), 0.55 (main, relabelled), about 0.70 (main, as printed) | Fig. 3c vector | in part: wording corrected |
| E-04, C-04 | B4 = (30 K, 11.4 T); TN3 about 29.6-30.3 K | as stated | Fig. 6 at 700 dpi | yes |
| A-01 | resistivity ratio 2.2; Laha 3 | 66/29.7 = 2.22; source gives 3 | — | yes |

## 3. Quotations

All 39 claim texts were matched with `build_claims.py` against the paper's text: 36 exact. A-02, E-04 and F-01 were not matched (hyphenation, a column or page break, symbols) and were read by eye in the text: verbatim.

## 4. Consistency

`claims.json` was built from the verdict blocks. The synthesis table agrees after the D-11 change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | ρxx has a kink at 31 K and a second boundary is clear in high field | yes, in the block and I-1 | none | — |
| B-03 (Major) | TN1 = 31.9 K is the midpoint of the drop in Cp, so the feature at 31.1 K is the second one; "shoulder" is loose wording for the broad feature where the T2 guide starts | partly: Fig. 6's 30.3 K is noted | none: at 31.1 K the curve is at its maximum, and the broad feature is 1-2 K lower | — |
| C-04 (Major) | the dendritic shape rests on many points from three probes; B3 lies on the TN2 line | no: the block treated B3 as a separate unsupported branch | reasoning and wording corrected; verdict kept (junctions and B4 not established); a Partially Supported headline claim is Major | — |
| D-14 (Major) | Sec. III says "likely" and "may be linked" | yes | none: the Abstract states it without the hedge | — |
| E-04 (Major) | the 30 K jump sits on the TN3 line | yes | none | — |
| F-03 (Major) | the attribution is hedged ("possibly"; Sec. I "may potentially stem from"; Sec. IV "probably") | partly | none: the hedges cover DM more than the stated interplay, no analysis bears on the field-induced diagram, and the headline rule makes a Partially Supported headline claim Major | — |
| F-05 (Major) | Sec. IV says only "may offer" | yes | none: the Abstract says "establish" and "demonstrate" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [31] described as showing only anomalies coupled to magnetization | It also reports one uncoupled resistivity bump; C-005 marked corrected | group_D.md, ref_31.md, citations.json, 06_synthesis.md, claims.json | D-11 | yes: Unsupported to Partially Supported (Minor, unchanged) |
| 2 | Odd term said to have the same slope and size at all T | Similar slope, about 0.10 to 0.09 µΩ·cm/T | group_D.md, 06_synthesis.md | D-03 | no |
| 3 | Inset of Fig. 3c said to agree with the corrected calibration | Closer to it than to the printed labels (values given) | group_D.md | D-06 | no |
| 4 | B3 treated as an unsupported single-point branch | B3 lies on the temperature-sweep boundary; the open points are B4 and the junctions | group_C.md, 06_synthesis.md, claims.json | C-04 | no |
| 5 | Unchecked statements about refs. [25] and [32]-[34] | Removed or marked as not read | group_D.md, group_E.md | D-14, E-04 | no |
| 6 | Synthesis lacked the Critical subsection | "3.1 Critical: None" added | 06_synthesis.md | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the corrected statement about C-005; no source is marked removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the HoSb comparison in B-06) and C-010 (the CePtSn half of D-11). No Contradicted verdict and no Critical severity rests on either.
