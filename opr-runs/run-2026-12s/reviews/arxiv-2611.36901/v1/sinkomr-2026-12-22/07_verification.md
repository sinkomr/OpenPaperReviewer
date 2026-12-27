# Verification log

Done in a fresh context: yes (a separate agent with the skill's phase files and the review outputs, without the reasoning behind them)
Web access: yes (limited: one repository host used for C-004 was refused by the network settings)

## 1. Sources

No source had a result of error or could not open. `verify_citations.py` reported 13 of 13 records as matching (for C-009 and C-011 the title comparison was not automatic because of markup in the record; both were compared by eye). Two recorded quotations were repaired (rows 6 and 7 of section 6); in neither case was the statement attributed to the source wrong.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (13 sources).

How the quotations were checked in this phase: C-001, C-002, C-003, C-005, C-007, C-008, C-010, C-011, C-012 against copies of the source text; C-006 against the article page; C-004, C-009, C-013 against the abstract in the OpenAlex record.

The paper's other references were not opened. Phase 1 compared their records only, and no finding rests on them. Statements marked as recollection (cubic symmetry of KTO in A-04; nuclear spins of Ta and K in A-07) are not sources and stay unverified. A-06 rests on a brief search, which was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-2: slope of the surviving family at high gate voltage | -0.87, -1.02 | -0.84 to -1.04 | own projection of the embedded Fig. 3a image (570 x 310 px), several windows at high Vsg2 or Vsg6; no second peak of comparable strength there | yes |
| E-01: slopes over the whole map | -3.36, -0.92 | -3.1 to -3.5, -0.9 to -1.1 | same method; each family gives a double peak | yes, within the spread; text now gives ranges |
| E-03: merged slope, equal SG6 capacitances | -2.1 | -2.12 | (3.25 + 0.99)/2 | yes |
| E-03: merged slope, C6L/C6R = 1/3 | -1.55 | -1.55 | (3.25/3 + 0.99)/(4/3) | yes |
| E-03: ratio needed for a slope within 0.15 of -0.99 | 0.08 | 0.071 | 3.25r + 0.99 = 1.14(r + 1) | no; changed to 0.07 |
| F-02, I-3: side-gate capacitances | 49 aF, 7 aF | 49 aF, 6.7 aF | e/3.3 mV; e/(0.87 V / 36) = e/24 mV; spacings read again from Fig. 4d (steep 2.8 to 3.3 mV, horizontal 0.8 to 1.0 V) | yes |
| F-02, I-3: gate to islands, island separation (Fig. 4b) | 430 nm, 100 nm | about 430 nm, 110 nm | scale bar 31 px = 200 nm at the rendering used; 66 px and 17 px | yes |
| D-03, I-6 (now I-5): distances in Fig. 2a | 0.31, 0.52 um | 0.33, 0.53 um | scale bar 27 px = 200 nm; 44 px and 71 px | yes; the figure is captioned a schematic, caveat added |
| F-04: periods without a crossing line | 1 to 2; about 3 | 1 to 1.8; 3 | first steep line at 6 to 9 mV from a 3 mV window edge; (38.6 - 36)/0.87 | yes |
| C-04: marked bias values against charging energy | ±2.9, -4.3/+4.8 mV; 0.45 to 1.0 meV | confirmed | Fig. 1a markers; Table S1 | yes |
| C-05: Table S1 sums and ratios | 161.82 against 160.70 aF for D1 | 161.82; 248.34, 223.02, 355.44 aF; e/CΣ and Cg/CΣ reproduce EC and α | arithmetic on Table S1 | yes |

## 3. Quotations

All 40 claim texts were matched against `plain.txt` with `build_claims.py`: 32 exactly, 8 as words only (A-09, B-01, C-04, F-01, F-02, F-04, F-05, G-01; symbols, subscripts or line breaks), none missing. Those 8 were compared by eye with the text and agree. Fig. 1, Fig. 3 and Fig. 4 passages used by the Major findings were also read on the rendered pages.

## 4. Consistency

The synthesis appendix was compared row by row with `claims.json` (40 rows: tier, verdict, severity, confidence): no difference after the changes below. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Diamonds at higher VBG close nearly completely (p. 3) and Fig. S2 shows cells at high field. | yes | none | — |
| C-04 | The bias is shared with a series dot, so the marked values need not be main-dot energies; no conclusion uses them. | partly | severity lowered to Minor | p. 8, "so current flows only once the bias pulls one of its levels into the bias window". This accounts for the mismatch with Table S1; no conclusion in the abstract or discussion uses Δ(N) or the edge biases, so a corrected caption leaves them standing. |
| C-08 | It is offered only as a possibility. | no | severity lowered to Minor | p. 8, "can instead arise from a small accidental dot". The only conclusion near it (C-07) is itself hedged and judged separately, and C-01 does not depend on the explanation. |
| D-03 | D1 and D2 show strongly different couplings to two nearby objects. | yes for D1; D2 added | answered with evidence | — |
| D-04 | The trend is a passing remark; Fig. 2 shows the nearer gate coupling more. | yes | none: the local-gating headline leans on it and no other cooldown is shown | — |
| E-03 | One family survives, as a merged dot would give. | yes, slope argument | none | — |
| E-04 | p. 8 states that the side gates tune the interdot barrier. | yes (schematics, no measurement) | none | — |
| F-02 | Unequal island areas or screening explain the asymmetry (p. 7). | partly: screening named; area difference would favour the paper's "larger" QDR less, not more, side-gate coupling for the "smaller" QDL | none | — |
| F-04 | Lines of each family persist for one to three periods with no further crossing line. | yes | none | — |
| F-05 | Interdot segments are stated to be too short to resolve (p. 8). | yes | none: the qubit-relevance conclusion does not carry that limitation | — |
| G-01 | It only summarises the two devices. | yes, through E-03 and F-04 | blocked-by added | — |
| G-02 | KTO has no ferroelastic domains, the cause of long-range gating in STO (p. 2). | yes (D-03, C-007) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 treated peaks at diamond edges as a fault; a peak is the usual signature of an edge in dG | Wording corrected; the energy mismatch stands as the finding | group_C.md, 06_synthesis.md | C-04 | no; severity Major to Minor |
| 2 | C-08 rated Major although hedged in the paper and carrying no headline | Severity lowered; summary reworded; former problem I-4 moved to minor points, later problems renumbered | group_C.md, 06_synthesis.md | C-04, C-08 | no; severity Major to Minor |
| 3 | Capacitance ratio 0.08 | 0.07; added that SG6 is stated to be centred on the barrier | group_E.md, 06_synthesis.md | E-03 | no |
| 4 | Image-derived slopes quoted more precisely than the method allows | Ranges given | group_E.md, 06_synthesis.md | E-01, E-03 | no |
| 5 | Fig. 2a distances used without noting it is a schematic; D2 selectivity not mentioned | Caveat and reply added | group_D.md, 06_synthesis.md | D-03 | no |
| 6 | C-005 quotation not verbatim ("occurring"; source has "occuring") | Fixed | citations.json, ref_52.md | C-03 | no |
| 7 | C-007 quotation was a fragment that did not show the attributed factor | Replaced by the sentence part giving the factor of about 10 | citations.json, ref_27.md | A-02, D-03 | no |
| 8 | G-01 did not list what blocks it | Blocked by E-03, F-04 | group_G.md | G-01 | no |
| 9 | Citation verification marked partial although every source relied on is confirmed | Set to all; limits reworded to say what was not opened; URLs of C-004, C-009, C-013 set to the record where the quotation was confirmed | 06_synthesis.md, run.json, citations.json | — | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the two replaced quotations.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. C-004, C-005, C-006, C-009, C-011 and C-013 were checked at abstract level only.
