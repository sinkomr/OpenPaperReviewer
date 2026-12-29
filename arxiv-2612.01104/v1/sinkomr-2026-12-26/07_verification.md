# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` matched all 10 DOIs; no correction or retraction was reported.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Stasi et al. 2025 (preprint) | full_text | error | unsupported | review's description corrected (it has parallel RL branches); E-02 re-judged |
| C-007 | Perrenoud et al. 2021 (preprint) | full_text | error | unsupported | same |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009, C-010 (8 sources). C-004: Fig. 5 of the preprint viewed (38 to 140 ps, 830 to 100 ns, 10 Mcps). C-005 and C-008: abstracts re-read through OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 ratio bound | 1.085 | 1.085 | 51/47 | yes |
| B-07 Fig. 3d times | 14.3/11.9, 25.7/16.5, 31/18.7 ns | 14.1/11.8, 25.3/16.2, 30.5/18.4 ns | pixel positions on the log axis; ratios 1.19, 1.56, 1.66 | yes |
| C-04, Topic 1 | load = R at all frequencies | same | (R+1/sC) in parallel with (R+sL), L = R²C | yes |
| Topic 1 | zero 6.9 ns, minimum -0.125 at 13.9 ns | same | exp(-t/10) = 1/2 and 1/4 | yes |
| C-06 | 38 to 140 ps | same | Fig. 5(b) of C-004 preprint | yes |
| D-03 | 250 MHz; SDE 0.12 | 250 MHz; about 0.12 | 50 ohm / 200 nH; Fig. 6 | yes |
| C-01, C-02 | MCR 26.6 uA; conv. 26.6 to 23.3 uA | 27.0 uA; 27.0 to 22.2 uA | Fig. 4 pixels, perspective set by the front and back frames; MCR gives 27.0 ± 0.1 at all six depths | no, corrected |
| C-03 | 25.8, 25.1, 23.8 uA at 3, 6, 12 Mcps | 26.5, 25.9, 24.8, 24.0 uA at 2, 4, 9, 12 Mcps | 27.0/(1 + r × 10 ns) | no, corrected |
| B-02 | 0.90, 0.83, 0.76 | 0.90, 0.83, 0.76 | numerical high-pass | yes |
| C-05 | 45 and 28.5 ps | same | Fig. 5 | yes |

## 3. Quotations

All 25 claim texts were matched against `paper_raw.txt`: 23 exactly. A-04 (equations) and E-03 (page break) were checked by hand against the layout text and are verbatim. Source quotations were matched against the downloaded texts, or the OpenAlex abstracts.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | The claim says only "somewhat shorter", and nothing concluded depends on the g2 speed | partly | severity lowered to Minor | Sec. 4 (Conclusion): no conclusion uses the speed difference or its cause, and the unchanged-recovery statement rests on Eqs. (2)-(3). The verdict stays, since loading cannot give the measured ratio |
| C-04 | The RL branch is part of MCR, and short memory does keep the output baseline from piling up | yes: the claim is narrowed, not rejected | none | — |
| C-06 | The text says "consistent with" and "helps maintain"; [18] shows baseline noise adds jitter | partly | [18] wording extended | — (the mechanism explains a headline result and no baseline is shown) |
| D-03 | No latching up to a rate near R_L/L_k | yes | none | — |
| E-01 | No cited circuit states the matched rule | yes (strongest reading keeps it) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refs. [9], [24] said to have no parallel RL network; both connect wires with series resistors in parallel | description, citation verdicts and E-02 corrected | group_E, ref_9, ref_24, citations.json, synthesis | E-02 | yes: Partially Supported (Minor) to Supported |
| 2 | Fig. 4 currents and curve rates misread | values replaced; C-03 estimate and C-05 bias values redone, with the limits of the DC-shift argument stated | 00_extraction, group_C, synthesis | C-01, C-02, C-03, C-05 | no |
| 3 | B-07 rated Major although no conclusion depends on it | Minor; issue moved to section 4, issues renumbered, section 8 reordered | group_B, synthesis | B-07 | no (severity only) |
| 4 | Summary said only one of the earlier circuits is cited by the paper | all are | synthesis | E-01 | no |
| 5 | Citation verification "partial" although every listed source is confirmed or corrected | "all" | synthesis, run.json | none | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the two wrong descriptions or the old current values, other than in this log.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: preprint versions were read for seven works where stated in `citations.json` notes, and C-005, C-008 and C-010 as abstracts only. Paper refs. [26] and [28] were not judged and no finding rests on them.
