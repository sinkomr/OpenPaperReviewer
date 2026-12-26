# Verification log

Done in a fresh context: yes
Web access: yes (some publisher hosts refused by the network)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Kolahchi and Straley 1991 | abstract | could not open (full text) | none | kept as unverified; no Major finding rests on it |
| C-004 | Straley and Barnett 1993 | abstract | could not open (full text) | none | kept as unverified; the 1/4 degeneracy was reproduced independently |
| C-015 | Rossner and Yamada 2004 | abstract | could not open (full text) | none | dropped; the statement on thresholds is now reviewer judgement |
| C-016 | Bik et al. 2016 | abstract | error | unsupported | statement narrowed to duplicated panels |

Valid: C-001, C-002, C-005 to C-014, C-017 (13 sources). All 17 records match (`verify_citations.py`). C-009 had an invalid status value, now `confirmed`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-2: second 1/8 lattice | -1.568723 EJ per site, both lattices | -1.5687231, both | own XY minimisation, (2,2),(2,-2) and (3,1),(-2,2), 8×8 and 16×16 cells; vortex configuration preserved | yes |
| B-04: S(q) at 1/8 relative to ideal | 0.22, 0.10, 0.04, 0.004 (orientation convention differs) | 0.05, 0.20, 0.006, 0.011 (23×19 window); 0.09, 0.22, 0.05, 0.03 (19×22 window) | own occupancy extraction from Fig. 3(a) | qualitatively; block now gives the 23×19 values |
| B-09: peaks at 1/5, 3/10, 3/7 | as sharp as ideal | widths within about 10% of ideal; intensity 0.72, 0.90-1.00, 0.93-1.01 | occupancy from Fig. 3(b, c, e), both window shapes, against tiled Fig. 3(f) cells | widths yes; intensity at 1/5 is reduced, which the review had missed |
| A-07: one scan, two labels | same image | same image | by eye on the embedded images; raw-pixel correlation of Fig. 2(d) with S6(b) 0.92, with S6(c) 0.79, with S6(a, d) about 0.3 | yes (the 0.998 per-plaquette value was not reproduced by the same method) |
| A-02 | 82.7 and 91.6 µT | 82.7, 91.6 µT | Φ0/a² | yes |
| A-08 | mean field 41 µT | 41 µT | 0.5 × 82.7 µT | yes |
| D-05 | 0.22, 0.32, 0.005, 0.011 | 0.22, 0.32, 0.005, 0.011 | exp(-x²/2σ²), σ = 0.012 | yes |
| C-04 | -(1+√3)/2 | -1.36603 | arithmetic | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 28 exact; C-01 and C-04 matched on words; A-08, B-02 and D-04 were not matched (line breaks, figure text between columns) and were checked by hand. All five are verbatim and correctly located. Source quotations were found in the Phase 4 copies or in the OpenAlex abstracts.

## 4. Consistency

`build_claims.py` reports no difference between blocks and `claims.json` after the rebuild. The synthesis rows for B-08, B-09 and B-10 were updated with the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 (Major) | A caption label slip; coexistence is shown in other S1 images | yes, in I-1 | kept Major: the S2 assignment or the cross-device statement at 1/4 needs evidence | — |
| B-01 (Major) | The assigned cell is visible at 1/8 and the other fillings are sound | partly | kept Major; I-2 reworded to say the lattice is seen in part | — |
| B-04 (Major) | Sec. S7 attributes extra peaks and diffuse weight to disorder | no | answered with evidence: the caveat does not cover the missing (±1,0), (0,±1) peaks; kept Major, Contradicted | — |
| B-08 (Major) | Domains are shown at several of these fillings | partly | severity lowered to Minor | p. 4-5 and Figs. 3(d), S6(i-l) show walls at 3/8 and 3/7; Fig. 3(b) has a displaced region at 1/5. Only the 3/10 wording needs a caveat |
| B-09 (Major) | Typical cool-downs are less ordered than the images shown | partly | verdict Contradicted to Unsupported; severity lowered to Minor | p. 4 and Fig. S6(i-l): typical 3/7 cycles are imperfect; p. 5 broadening at 1/8 and 3/8 (B-11) stands, so the hedged "may provide" sentence survives with a caveat |
| B-10 (Major) | The sentence says only "likely contributes" | no | severity lowered to Minor; blocked-by removed (the claim fails for want of a test of its own) | p. 5 hedges the sentence, and abstract and summary (pp. 1, 5) do not rest on it; the observation in B-07 (p. 2) stands without it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 1/5 called well ordered with no domain; widths used as evidence of order, though Fig. S9 maps are each normalised to their maximum | Re-read intensity 0.72 and displaced region added; I-3 removed from Major problems and moved to Section 4 | group_B, 06 | B-03, B-08, B-09, B-10 | B-09 yes; severities of B-08, B-09, B-10 |
| 2 | B-04 numbers and "no peaks" wording | Replaced with re-read values; weaker weight beside (±1,0), (0,±1) noted; paper's S7 caveat stated | group_B, 06 | B-01, B-04 | no |
| 3 | C-015 cited for something not seen in it; C-016 cited for traceability | C-015 dropped; C-016 statement narrowed | 05, citations.json, 06 | none | no |
| 4 | C-009 status field invalid; C-014 to C-017 unopened | Status fixed; C-014, C-017 confirmed; C-015 removed; C-016 corrected | citations.json, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-015 appears only as a removed entry; C-016 only for the narrowed statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (background on ground states near 1/2) and C-004 (attribution of the 1/4 degeneracy to earlier work; C-04, methods). No Major finding rests on either.

Not checked in this phase: the area fractions and threshold enumeration (C-02, C-03, Minor), the XY energies other than 1/8, and the comparison of Fig. S7 with Fig. S6(h).
