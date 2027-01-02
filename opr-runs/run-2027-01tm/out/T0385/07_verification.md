# Verification log

Done in a fresh context: yes
Web access: yes

Access was partial for some hosts: research.tue.nl (ref. 33, as logged in Phase 4) and discovery.ucl.ac.uk (accepted version of Lanza et al.) are refused by the session's network settings.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Chua 2014 | abstract | error | unsupported | patched: kept for the pinched-loop definition only; the sweep-rate requirement and the "separate property" wording removed or marked as the review's judgement |
| C-013 | Lanza et al. 2019 | abstract | error | unsupported | patched: the abstract does not name retention or endurance; that attribution removed from E-05, Topic 2 and P-14, and dropped from the basis of E-05 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-014, C-015, C-016 (14 sources). C-015: author spelling in the reference changed from "Koenig" to "König" to match the record; all 16 records then match.

How checked: record lookup on all entries; quotations of arXiv-read sources matched against the downloaded text (C-005 by eye, because its two columns are interleaved); abstracts of C-006, C-010, C-011, C-012, C-013 and C-016 fetched again from OpenAlex. The statements attributed to C-001 (coherence length, device widths and lengths, 40 K and 60 K limits, gate training, large-bar bulk conductivity, device count) were checked in the text of the preprint. The notice on ref. 36 was confirmed on its Crossref record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: smoothed slope of Fig. 5a | ≈ 0.85 (±0.05) h/2e2 | ≈ 0.83 | black trace digitized at 300 dpi, 0.4 µA windows, about 10.7 kΩ / 12.9 kΩ (the window crossing the dashed line excluded) | yes |
| D-02: Fig. 5b maximum and value at I = 0 | ≈ 1.0 at -0.2 µA; ≈ 0.8 | same | inset viewed at 600 dpi | yes; a shoulder at 0.8 to 0.9 was not mentioned (added) |
| E-03: large-device high state | 13 to 170 kΩ, up to 13 h/2e2 | 13.2 | 170 / 12.9 | yes |
| D-04: up-sweep at zero current | ≈ 1 kΩ | 0.6 to 1.3 kΩ | (0.05 to 0.1) × 12.9 kΩ | yes |
| C-08: Fig. 4a slopes | ≈ 1.6 MΩ and 0.09 MΩ; 9 to 12 times | 1.64 MΩ, 0.093 MΩ; 9.6 and 12 | 0.126 V / 0.077 µA against 170 kΩ; 0.0096 V / 0.103 µA against 7.5 kΩ | yes |
| C-09: ratio at VBG = -2 V | ≈ 6 | 5 to 6 | 13 / 2.5 = 5.2 (Fig. 4c); about 6 (Fig. 4d) | yes |
| A-03: contact separation from Fig. 1c | ≈ 75 µm | 74 µm | arrow 242 px / scale bar 65 px × 20 µm, 600 dpi | yes |
| A-03: edge-limited estimate | 27 and 190 kΩ | 27.4 and 192 kΩ | 12.9 × 10 / 4.7; 12.9 × 70 / 4.7 | yes |
| A-02: H1 above E2 | ≈ 25 to 27 meV | 26.5 meV | -18 - (-44.5) | yes |
| C-11: ratio | ≈ 23 | 22.7 | 170 / 7.5 | yes |
| C-07: gap resistances | 80 to 230 kΩ, "many times" h/2e2 | 34 to 228 kΩ (Fig. 2c), 2.6 to 18 times | 34 / 12.9; 228 / 12.9 | range corrected |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 31 exactly and one (E-06) in words only. C-01, E-01 and E-08 were not matched because of line-break hyphenation. All four were checked by hand (pp. 8, 1, 1 and 15) and are verbatim. The quotation "similar for both sweep directions" is on p. 11.

## 4. Consistency

No claim differed in verdict, severity or confidence between its scrutiny block, the synthesis table and `claims.json`, which was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | "Stable" means a defined high resistance in the gap regime; the next sentences of p. 9 say edge transport there is not fully coherent | partly | none (Major): no passage gives time or repeat data, and the sentence carries the synaptic-weight use | — |
| D-02 | -0.2 µA is "around zero current", and the top of the peak is broad (0.8 to 1.0 from about -0.65 to 0 µA) | yes in part | answered with evidence: shoulder added to D-02 and I-1; Major stands for a headline claim shown only in a narrower form | — |
| D-03 | Ref. 30 showed length-independent and nonlocal quantization in this material | yes, D-03 and I-1 | none (Major): no test of that kind in memristor mode | — |
| D-07 | Two clearly distinct zero-current states are shown, and ref. 30 identifies the gap transport | yes | none (Major): narrower form stated | — |
| E-03 | The abstract refers to the 3 µm device; p. 9 already says the large device is not fully coherent | yes | none (Major): even in the 3 µm device "entirely" is untested | — |
| E-05 | Floating-gate charge storage is an established memory mechanism, and the floating-gate memristor of ref. 34 reports storage capability | yes in part (ref. 34 is a silicon device) | none (Major): no retention measured here | — |
| E-06 | Robustness of the edge states was shown up to 60 K in ref. 30; Fig. 5b shows the value survives memristor operation | yes, E-06 | none (Major): one trace supports "reached once", not "confirms robustness" | — |
| E-07 | p. 15 words it as "offers a route", a prospect | partly | none (Major): the same passage states as fact that information can be stored and processed locally | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Retention and endurance recommendation attributed to Lanza et al. from an abstract that does not name them | Marked as the review's judgement; C-013 removed from the basis of E-05 | group_E, 05, 01, citations.json | E-05 | no |
| 2 | Chua credited with a sweep-rate requirement and with treating non-volatility as separate | Narrowed to the abstract | group_E, 05, 01, citations.json | E-05 | no |
| 3 | E-04 called both prior chiral-edge devices dissipationless; the device of ref. 19 is partly dissipative at 2 K | Wording corrected in the block and its summary | group_E | E-04 | no |
| 4 | D-02 did not mention the shoulder in the Fig. 5b inset | Added | group_D, 06 | D-02 | no |
| 5 | C-07 gave 80 to 230 kΩ as the gap resistances | 34 to 230 kΩ | group_C | C-07 | no |
| 6 | "magnetic-angle" in the note on ref. 20 | "magic-angle" | ref_20 | none | no |
| 7 | `used_for` lists missed some claims that cite C-001 and C-005 | Completed | citations.json | — | no |
| 8 | Citation verification recorded as partial although every source entry was opened | Set to all | 06, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-012 and C-013 remain only for what their abstracts say, status corrected).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Read as abstracts or selected passages of preprints only, as listed in the limits of the review. Statements marked "recollection" or as the review's judgement rest on no opened source.
