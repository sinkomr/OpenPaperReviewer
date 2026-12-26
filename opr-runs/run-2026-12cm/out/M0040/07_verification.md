# Verification log

Done in a fresh context: yes
Web access: yes (orca.cardiff.ac.uk blocked by the session's network settings)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Borisenko and Hesketh (1997), p. 117 | metadata | could not open | — | stays unverified; F-03 remains Cannot Evaluate |

Valid: C-001 to C-011, C-013 (12 sources). C-001 to C-003 support the Major finding on F-01 and the Contradicted verdict on E-06 and related XPS statements: the C-001 abstract (re-fetched) names noncongruent evaporation and Ga droplets; C-002 Table I and the C-003 text (downloaded copies) give the quoted Bi 4f positions. The full text of C-001 was not reached. The other quotations were checked against the statements attached to them as recorded in Phase 4, without reopening the sources. Record lookup: 10 matches; 3 mismatches from incomplete reference text (C-002, C-003 lacked the year; C-013 lacked the authors), now completed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, B-06, I-1: Fig. 2b, 300 mW at 550/600/650/700 °C | 34, 5, 15, 15 | same within ±1 | read again from a 300 dpi render | yes |
| Same, 10 mW | 7.5, 1.5, 3.8, 4.7 | same within ±0.5 | as above | yes |
| §2: gain at 550 °C | about 30 times | 34 | 34/1 (300 mW only; 10 mW has no as-grown point) | yes, wording narrowed |
| B-05: 600 °C relative to maximum | about one seventh | 0.15; 0.20 at 10 mW | 5/34; 1.5/7.5 | yes |
| B-06 summary: 700 °C "less than half" of 550 °C | < 0.5 | 0.44 at 300 mW, 0.63 at 10 mW | 15/34; 4.7/7.5 | no at 10 mW, corrected |
| E-06: oxide-metal shift | about 2 eV | 2.04 eV | 158.97 − 156.93 | yes |
| D-04: offset | ≈142 nm | 141.6 nm | 200/tan 54.7° | yes |
| A-02: mismatch | 2.6% | 2.63% | (5.6535 − 5.5050)/5.6535 | yes |
| A-01: GaAs0.581P0.419 | 5.568 Å | 5.568 Å | 0.581×5.6533 + 0.419×5.4505 | yes, but the comparison was invalid (see §6) |
| A-01: full composition, strained | ≈5.55 Å | 5.554 Å | a = 0.533×5.6533 + 0.419×5.4505 + 0.048×6.33 = 5.601; c = 5.601 − 0.9×(5.6535 − 5.601) | new |

## 3. Quotations

All 42 claim texts were matched by program against the paper's text: 40 exactly; E-07 and G-05 only as words (a page break falls inside each) and were checked by hand: verbatim. Quotations in the synthesis were compared by hand: the one in I-3 was a paraphrase and the one in I-1 had dropped words; both are now verbatim.

## 4. Consistency

`claims.json` is built from the registry and the blocks by `build_claims.py`; the synthesis table was updated to the same values. No remaining difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Fig. 1(c) already shows a first small blister at 600 °C, which p. 10 cites; so the onsets coincide | no; the review said the panel had none | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor), confidence Medium | p. 10 and Fig. 1c: a feature is visible at 600 °C, so the coarse coincidence of onsets survives; its consequence for the ceiling is carried by B-05 |
| B-05 | The 550 °C maximum is stated in the results; 600 °C is still above as-grown and is only a flatness ceiling | partly | answered with evidence; kept Major (headline claim standing in narrower form); confidence Medium | — |
| B-06 | The preceding sentence sets 600 °C as the reference, and the data do rise from 600 to 700 °C | partly | severity lowered (Major to Minor), confidence Medium | Sec. 4, p. 24 (sentence before) and p. 10 ("maximum at 550°C"): the gain over 600 °C holds and needs only its reference stated |
| F-01 | TC is the usual upper limit of congruent evaporation; droplets appearing after ~670 °C is what that means | no | answered in the block and I-2; verdict and Major kept (headline claim: the event seen leaves Ga, so is not congruent); confidence Medium | — |
| G-01 | "Structural and chemical" is distributive over surface and interface; intermixing is hedged on p. 11 | no | answered in the block; kept Major (headline rule); confidence Medium | — |
| G-02 | Most films without careful matching are strained (p. 7), so this one is typical | partly | answered in the block; kept Major (headline rule) | — |
| G-04 | Openings along dislocations were frozen in (Fig. 4f); p. 18 words the application as "may have" | no | verdict lowered (Unsupported to Partially Supported; the review itself stated an established narrower form), severity lowered (Major to Minor), confidence Medium | Sec. 3.2.2, pp. 16-18, Fig. 4f: partial selective opening is shown; the missing control is a caveat on an outlook remark, and no measured conclusion depends on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said no blisters at 600 °C; Fig. 1c has one small dark feature on a stripe | Statements revised | group_B, synthesis, 00_extraction | B-03, B-04, B-05, B-08 | B-04 yes |
| 2 | p. 10 call-outs to Fig. 1(c), 1(d) reported as one panel off | Remark removed | synthesis, group_B, 00_extraction | B-04 | with #1 |
| 3 | A-01 compared a relaxed lattice constant with an out-of-plane spacing of a tensile film ("Bi only enlarges it") | Redone with strain: discrepancy about 0.05 Å, resting on recalled constants | group_A, synthesis | A-01 | no |
| 4 | "Less than half the PL of 550 °C" true at 300 mW only | Summary rewritten | group_B | B-06 | no |
| 5 | B-06, G-04 severity and G-04 verdict (defence pass) | Lowered; Topic I-5 removed to Sec. 4; I-1 limited to B-05 | group_B, group_G, synthesis | B-06, G-04 | G-04 yes |
| 6 | Two inexact quotations in the synthesis | Made verbatim | synthesis | B-05, G-01 | no |
| 7 | "Two laser powers agreeing" on a 30-fold gain | Gain attributed to 300 mW; 10 mW shows the trend | group_B, synthesis | B-01 | no |
| 8 | Incomplete reference text; open-copy record for [17] omitted a listed repository | Completed | citations.json, ref_17, synthesis App. C | — | no |
| 9 | Group G verdict counts; checklist close-out listed B-04 under P-6 | Updated | group_G, 05_methods | G-04, B-04 | no |

Final sweep: after corrections, a search of the phase files found no source marked as an error (none was) and no remaining use of the superseded statements about B-04.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (GaP TC ≈ 680 °C, claim F-03, Cannot Evaluate). No Contradicted verdict or Critical severity rests on it.
