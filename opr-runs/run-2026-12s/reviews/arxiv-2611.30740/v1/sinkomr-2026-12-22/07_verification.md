# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zhou, Li and Yang 2008 (ref. 36) | abstract | error | unsupported | removed; B-08 now rests on elementary binomial statistics, verdict unchanged |
| C-007 | Sengupta et al. 2017 | full_text | error | other | corrected: the thermometer is proposed and evaluated in simulation; E-03 reworded, verdict unchanged |

Valid: C-001, C-002, C-003, C-004, C-006, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017 (15 sources). The record lookup matched all 17 records on its first run (a repeat after the edits had 2 lookups fail and 14 matches, no mismatch). Shortened titles of C-008, C-009 and C-016 were completed.

How they were checked: full text opened again for C-004 (and its publisher correction), C-006, C-007 and C-012; abstracts fetched again for C-001, C-002, C-003, C-005, C-008 to C-011 and C-013 to C-017. The quotations of C-002 and C-003 differ from the index text only in how units are typeset. The publisher copy of C-001 returned HTTP 403 and the repository host for C-002 was blocked by the network policy; both rest on abstracts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-2 | 0.8%/K, 0.26 mT/K | 0.76%/K, 0.26 mT/K | 0.5 × ln 2 × ln(500/ln 2) / 300 = 0.0076; 0.76 / 2.91 | yes |
| D-06, B-01, I-1 | 1.2 mT/mV | 1.21 | 80 mT / (286 − 220) mV | yes |
| D-01 | eight times the write cycles | 8 | (20 / 5) × 2 | yes |
| B-02 | 20.6 mT band | 20.6 | 0.6 / 0.0291 | yes |
| B-09 | Bmin·√N = 15.6 mT | 15.5 to 15.7 | 1.105√200, 0.78√400, 0.49√1000, 0.35√2000 | yes |
| C-05, C-06 | 42%, 41% | 42%, 41% | (0.081 − 0.047)/0.081; (0.084 − 0.0495)/0.084 | yes |
| C-04 | MAE 0.5, RMSE 0.7 mT | 0.52, 0.69 | errors 0.3, 0.2, 0.2, 0.5, 1.4 mT | yes |
| D-04 | 0.76 points per standard error | 0.76 | √(0.907 × 0.093 / 1455) | yes |

Figure values behind the Major findings were checked against renders of Figs. 2g, 4 and 5.

## 3. Quotations

All 37 claim texts were matched against the plain-text extraction: 23 exact, 3 as words only, 11 not found. The 11 (A-05, B-01, B-02, B-03, B-06, B-08, B-09, C-02, C-04, D-05, E-02) contain symbols or line breaks and were compared by eye with the layout text and page renders, as were the 3 word-only matches (A-01, B-05, B-07); no wording error was found. The three claims with Major findings (D-01, D-06, E-03) matched.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No difference between the blocks and the synthesis appendix was found before the changes below; after them all three agree. One statement in E-04 asserted that refs. 9-14, which were not opened, support the paper's sentence; it was withdrawn. E-04 carried High confidence on abstracts only and is now Medium.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | The claim is about the map over B and write voltage, and the paper says the window is shifted by voltage | partly | verdict lowered to Supported, severity none | Abstract ("sensitive field window electrically shifted by write voltage"); Sec. 2.1 p. 7; Fig. 2g. The claim as written is what the map shows; missing blind readout is kept as a caveat |
| B-04 (Major) | "Alleviates" means the window moves without added structures, which is shown | partly | verdict lowered to Supported, severity none | Sec. 2.1 p. 7 (window "shifted directly by V_write" against biasing or closed loop); Fig. 2g. The time cost is kept as a caveat |
| C-07 (Major) | The sentence is hedged, static decoding is measured, and reset-per-cycle operation makes synthesis from static statistics reasonable | no | severity lowered to Minor | Sec. 2.3 p. 9 ("can serve", "provide a direct path"); Fig. 4b; Sec. 2.1 p. 5 (each cycle begins with a reset). The conclusion survives once the origin of Figs. 4d-4g is stated |
| D-01 (Major) | Sec. 2.4, Fig. 5 caption and the introduction say the array is simulated or modeled | yes | none: the PDF abstract ignores it, and identical ideal devices are not stated as a limitation | — |
| D-06 (Major) | A measured response was used in the system simulation | yes | none: no parameter is varied anywhere | — |
| E-01 (Major) | The Sec. 1 sentence names STT-MTJs and neural spikes; ref. 27 is SOT vector sensing and is cited | partly | severity lowered to Minor | Sec. 1 p. 3 (ref. 27 cited; approach defined for STT-MTJs and spikes). Only the wider Sec. 2.5 wording needs the precedent acknowledged |
| E-03 (Major) | "Route towards" is forward-looking and refs 45-50 support MRAM scalability | yes | none: Sec. 2.5 calls STT-MRAM a "scalable, manufacturing-ready platform" without junction spread or temperature for sensing | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Major findings on B-01 and B-04 objected to something the paper states | rated Supported with caveats | group_B, synthesis, claims.json | B-01, B-04 | yes, Partially Supported to Supported |
| 2 | C-04 claim (MAE) fits the plot; the fault is in the RMSE label | rated Supported; label kept as a minor point | group_C, synthesis, claims.json | C-04 | yes, Partially Supported to Supported |
| 3 | C-07 and E-01 over-rated | Major to Minor | group_C, group_E, synthesis, claims.json | C-07, E-01 | severity only |
| 4 | C-005 did not state what it was cited for | removed | citations.json, group_B, synthesis | B-08 | no |
| 5 | C-007 described as more established than it is | reworded | citations.json, group_E, checklist, synthesis | E-03 | no |
| 6 | Unchecked statement on refs 9-14; High confidence on abstracts | withdrawn; Medium | group_E, synthesis, claims.json | E-04 | confidence only |
| 7 | Correction notice of C-004 known only from a search summary | notice opened; note updated | ref_37 | B-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References of the paper that were only record-checked (for example ref. 31) carry no finding.
