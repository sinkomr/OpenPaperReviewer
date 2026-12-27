# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Gnanarajan et al. 2010 | abstract | error | unsupported (the direction the review read into it) | patch: the direction is now stated as unclear; F-04 re-judged |
| C-011 | Harris 1952 | metadata | could not open | — | kept as unverified; only an ad hoc checklist item rests on it |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-010 (7 sources). Records: seven matched on the first lookup (C-011 among them); C-006 and C-007 returned HTTP 429 and were confirmed by a second identifier lookup. The abstracts of C-001, C-006 and C-007 were read again; C-002, C-003 and C-005 were checked in their downloaded full text. C-004 and C-010 rest only on Minor findings or method items; their recorded quotations were kept.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-04, C-08 (Fig. 4a, 300 °C) | β 0.24 and 0.17; α111 0.72 | 0.24, 0.17; 0.72 | pixel widths scaled to 153; pair means | yes |
| C-07, E-01 (Fig. 4c, 700 °C) | 66, 50, 24, 14; β 0.58; ln +0.34 | 65.5, 50.2, 23.7, 13.5; 0.58; 0.34 | same | yes |
| C-03 (Fig. 4d, 900 °C) | 0.47 and 0.66 | 0.47, 0.66 | same | yes |
| C-10 (Fig. 4, fifteen films) | mean 0.58, range 0.2–1.5 | 0.58, 0.20–1.54 | C220/C110 per bar | yes |
| E-01 (Fig. 4 values) | ΔE ≈ 0.30 eV | 0.29 eV | (1.25 − 0.34) k/(1/773 − 1/973) | yes |
| E-01 (Fig. 5 values) | ≈ 0.9 eV | 0.89 eV | ln(59/33), ln(9/79) | yes |
| E-01 (text values) | 1.07 eV | 1.07 eV | (0.66 + 2.63) k/(1/773 − 1/973) | yes |
| E-01 (range) | 0.3–1.1 eV | 0.1–1.1 eV | (0.66 − 0.34) gives 0.10 eV | no: corrected |
| E-06 (Fig. 4 ratios) | 19, 76, 76 | 19, 76, 76 | C222 / mean(C110, C220) | yes; 500 and 700 °C carry about a factor of 2 |
| E-04 | 5 nm, 0.1, 0.5, 1.6 µm | 5.4 nm, 96 nm, 0.52, 1.60 µm | √(D t) | yes |
| A-03 | 13 times | 12.8 | 3.2×10⁻⁸ / 2.5×10⁻⁹ | yes |
| D-05 | 1.36, 1.64 | 1.36, 1.64 | 30/22, 23/14 | yes |

Figures looked at again: Fig. 4 (measured by pixel), Fig. 9 (histograms d and h), Fig. 2 (β peaks at 300 and 700 °C, visible as stated) and Fig. 5 (column values behind E-01 and the conflicts, consistent with the review).

## 3. Quotations

All 47 claim texts were matched mechanically: 44 exact. C-13, C-14 and D-06 were not matched because of hyphenation at line breaks in the extracted text; each was found by hand at its stated location and is verbatim.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the blocks after them. E-02 and E-03 lacked a Blocked by line although they depend on E-01; added.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02, C-04 | Figs 5, 6 and the text agree; Fig. 4 is the slip | yes: Fig. 2a shows the β peaks | none | — |
| C-03 | Two rows of Fig. 4d are swapped | yes: 0.66 is allowed for | none | — |
| C-07 | Figs 5c, 6, 8 and text agree on a small β weight | partly | answered with Fig. 2c | — |
| C-08 | "c ≤ 0.9" is literally true as a fraction | partly | answered: the paper calls these trace (Sec. III.D, IV.B) | — |
| C-09 | Other reversals in the same sentence hold | no | severity Major → Minor | Sec. III.C, p.11 lists 500 and 700 °C reversals, which Figs 4 and 5 confirm; the Sec. IV.A discussion of non-monotonic behaviour stands |
| C-10 | Fig. 4 may plot a different quantity from the text | yes | none | — |
| C-14, C-15 | The paper says mechanisms remain open | yes: that does not cover replication | none | — |
| A-03 | Adding 2.5×10⁻⁹ Torr has a large effect, so the background must be smaller | no | answered: pre-growth dosing (Sec. IV.A) could give the same effect | — |
| C-13 | Sec. IV.B already says phase selection depends on working-gas and other conditions | no | severity Major → Minor | Sec. IV.B, last sentence; Sec. V does not repeat the transfer statement |
| D-01 | Other microstrain trends exist (Sec. IV.C) | yes: not orientation-specific beyond one film | none | — |
| D-06 | Directions seen in the topographs; bumps spaced about 60° | partly | answered: the +24° bump is higher than the side bumps | — |
| D-07 | "Peaks" means several directions; a single hump is not alignment with the substrate | no | severity Major → Minor | Sec. V states a directional result only for α(110) |
| E-01 | The paper calls it apparent, from two points | yes: the inputs themselves conflict | none | — |
| E-02 | Sec. IV.B says consistent with, not proof | yes: the number compared is undetermined | none; Blocked by E-01 added | — |
| E-03 | It is offered as an interpretation | yes | none; Blocked by E-01 added | — |
| E-06 | Fig. 5 allows a large ratio | yes | reading precision stated | — |
| F-04 | "Reproducibly" and "to our knowledge"; prior studies show no replicates | partly | verdict Contradicted → Partially Supported; severity Major → Minor | Sec. I, p.4 wording; Sec. V makes no priority claim, so the conclusions stand once the prior work is cited |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Direction of the C-001 result stated as known | Stated as unclear | group_F, ref_79, synthesis, citations.json | F-04, F-05 | F-04 yes |
| 2 | F-04 judged Contradicted on single-film prior reports against a claim about reproducible switching | Partially Supported, Minor; problem I-8 moved to minor points | group_F, ref_12, ref_79, synthesis | F-04 | yes |
| 3 | Severity of C-09, C-13, D-07 too high | Minor | group_C, group_D, synthesis | C-09, C-13, D-07 | severity only |
| 4 | ΔE range omitted a combination giving 0.1 eV | Range 0.1–1.1 eV | group_E, synthesis | E-01 | no |
| 5 | Missing Blocked by | Added | group_E | E-02, E-03 | no |
| 6 | Replies not addressed | Added to blocks | group_A, group_C, group_D, group_E, synthesis | A-03, C-07, C-08, C-09, C-13, D-06, D-07, E-06 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the direction read into C-001.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Harris 1952, record only): the ad hoc pole-pair checklist item P-11 and the remark in Methods, Topic 2. No Critical or Major verdict rests on it alone; C-10 rests on the paper's own expectation of unity (Sec. II.B.2). The D₀ value attributed to ref. 47 was not checked (abstract only); E-04 recomputes from the value the paper states.
