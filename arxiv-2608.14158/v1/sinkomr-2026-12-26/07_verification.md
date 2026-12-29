# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning that produced them)
Web access: yes (limited: sciencedirect.com returned 403 and www.researchgate.net is outside the session's network)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mulloni et al. 2009 (ref. 43) | metadata | could not open | — | A-05 re-judged Cannot Evaluate, because one of its two cited works was not read |

Valid: C-001 to C-007, C-009 to C-011 (10 sources). Records were looked up once in this run (11 matches) before this check; titles, years, first authors, volumes and pages were compared again with OpenAlex. Quotations for C-001, C-002 and C-003 were checked against the preprint text; C-006, C-007, C-009, C-010, C-011 against the abstracts. A keyword search of the preprint texts of C-004 and C-005 found no mention of Bi compounds.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1 | about 6.5 K (19%) | 6.5 K, 19.1% | 34 − 27.5; 6.5/34 | yes |
| D-05 | 2 K below | 2 K | 34 − 32 | yes |
| D-05, D-03 | 32 K, 27.5 K, about 1.35 kΩ at 300 K | same | read from Fig. 4b | yes |
| C-07 | 1.6 nm on about 5 µm, 1.2 nm on about 1 µm | same | Fig. 3b,d scale bars: 390/78 µm ≈ 5.0; 388/40 × 100 nm ≈ 0.97 µm | yes |
| C-04 | via 3.9 µm, box 3.8 µm | 3.9, 3.7 µm | 157/40; 149/40 (display pixels) | yes, within ±0.2 µm |
| A-03 | 1080 to 1090 µm; about 1105 µm | 1081 to 1089; 1105 µm | 1500 − 2d/tan 54.7° (d = 296, 290); 1520 − 2×293/1.412 | yes |
| D-04 | up to 38 K near x = 0.4 | 38 K at x = 0.39 | Table II of C-002 | yes |
| D-02 | c about 2.3–2.5 nm | 2.25–2.5 nm | (9 to 10)/4 | yes |

## 3. Quotations

All 34 claim texts were matched against the plain-flow text: 28 exactly, 2 ignoring numbers and symbols (A-03, D-01), 4 not found (B-03, D-03, D-05, D-06). The six were checked by hand and are verbatim; the differences are superscripts, subscripts and a line-break hyphen. D-08 was located at "p. 7–8"; it is on p. 7 (corrected). Source quotations were checked as in section 1.

## 4. Consistency

No difference was found between scrutiny blocks and the synthesis table before this check. `claims.json` was rebuilt from the registry and blocks after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Major) | The AFM thickness and its figure are stated; only the supplied material is incomplete | partly | severity lowered to Minor | Sec. II.D, p. 6 (SI Fig. S1): the measurement is reported, and no conclusion changes unless the profile disagrees |
| D-05 (Major) | Both criteria are labelled; a resistive onset would lie above 34 K | no | answered with evidence (C-002) | — |
| D-07 (Major) | The paper calls four unit cells ultrathin and states the thickness in its conclusion | no | answered; severity kept (headline sentence still narrowed); confidence High to Medium | — |
| D-08 (Major) | Metallic R(T) and a complete transition show no gross damage | partly | answered | — |
| E-01 (Major) | The Discussion hedges and ref. 14 used nitride membranes on twisted junctions | no | answered; abstract and conclusion are unhedged | — |
| E-02 (Major) | "Essential functionality" means contacting without processing | no | answered; confidence High to Medium | — |
| E-03 (Major) | "Interface-preserving" holds by design | no | answered; confidence High to Medium | — |
| C-07 (Major) | Final roughness is about 1.2 nm and suitability rests on the working device; no headline depends on the comparison | no | severity lowered to Minor | Fig. 3d and Sec. III, p. 7: the suitability conclusion rests on the device (Fig. 4b), so it stands without the before-and-after comparison |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 judged Unsupported with one of its two cited works unread, whose title concerns mechanical properties | Cannot Evaluate, Low confidence | group_A.md, ref_44.md, citations.json, synthesis | A-05 | yes |
| 2 | D-02 severity above what the rubric test gives | Minor | group_D.md, synthesis | D-02 | no |
| 3 | C-07 severity above what the rubric test gives | Minor | group_C.md, synthesis | C-07 | no |
| 4 | D-11 confidence High while its sources are recorded at abstract level | Medium | group_D.md, synthesis | D-11 | no |
| 5 | D-07, E-02, E-03 confidence High on judgements experts might weigh differently | Medium | group_D.md, group_E.md, synthesis | D-07, E-02, E-03 | no |
| 6 | D-05 applied Ono and Ando's crystal result to the parent crystals without saying so, and did not answer the resistive-onset reply | Both stated | group_D.md, synthesis | D-05, D-08 | no |
| 7 | Major findings lacked a written answer to the authors' reply | Defence paragraphs added | group_D.md, group_E.md | D-07, D-08, E-01, E-02, E-03 | no |
| 8 | D-08 location | p. 7 | group_D.md, registry | D-08 | no |
| 9 | Synthesis problem list and next steps did not match the new severities | Rewritten | synthesis | — | no |

Final sweep: no source was marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. 43). Only the statement that it could not be opened, and may support the stiffening claim, rests on it (A-05).
