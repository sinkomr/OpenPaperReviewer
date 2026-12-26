# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them; same model as the earlier phases)
Web access: yes (record lookup only; sources were re-read from the copies saved in Phase 4)

## 1. Sources

No source has the result error or could not open among those a verdict relies on.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Blonder, Tinkham and Klapwijk 1982 | metadata | could not open (no open copy logged in Phase 4) | — | stays unverified; no verdict rests on the record; marked as not opened in the synthesis |

Valid: C-001 to C-011 (11 sources). All 12 records match the registry lookup (`verify_citations.py`; for C-012 the lookup's longer title was not compared). The quotation of each of C-001 to C-011 was found in the saved copy. For the sources behind Major findings and Contradicted verdicts (C-002, C-004, C-005) the relevant passages were read again. C-007 and C-010 rest on the abstract only.

The limits section mentions a later posting on a similar device that was not opened. No statement rests on it, so it has no entry in the citations table.

## 2. Numbers

Figure values were re-read from the 600 dpi crops; Fig. 4a was digitized again with an independent script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1: P with R∥ = 5 kΩ | 1.04 → 0.58 nW | same | I_sw²/(N × 154.96 µS + 200 µS), I_sw = 456 … 864 nA | yes |
| D-03: triangles imply G0 | 384 µS (2.6 kΩ) | same | (855² − 438²)/7 = 77 030 nA² per mode; 438²/0.498 nW = 385 µS | yes |
| D-03: fit with G0 free | 0.50 nW, 2.5 kΩ | 0.502 nW, 407–417 µS (2.4–2.5 kΩ) | line fit of I_sw² against N | yes |
| D-04: critical voltage | 1.18 → 0.59 mV | same | 456/385, 864/1469 | yes |
| A-02, I-1: estimate from Figs. 3 and 4a | 2.1 kΩ | 2.1 kΩ | (822 − 569) nA / 525 µV = 482 µS | yes |
| E-01: I − 26.3 e²/h × V at 120, 200, 300, 400, 450, 500, 575 µV | 33, 54, 63, 59, 53, 45, 37 nA | 32, 53, 61, 58, 52, 44, 36 nA | trapezoidal integral of the digitized trace | yes, within 2 nA |
| E-01: deficit needed | 29 e²/h | 29 e²/h | 45 nA / 40 µV = 1.13 mS | yes |
| E-02, I-2: dashed lines | slope 27.7 e²/h, offset 47 nA | 27.65 (green), 27.9 (orange); offset 45–47 nA | pixel line fits | yes |
| E-05 | 24.8 nA; Δ = 135 µeV for 28 nA | same | (4/3)(154.96 µS)(120 µV) | yes |
| B-03 | τ = 0.84; 1.49 at 0.9; 1.40 at 0.88 | same | 2τ/(2 − τ)²; 1.25τ² − 7τ + 5 = 0 | yes |
| E-07: BTK excess current per mode | 16.7 nA (τ = 0.88), 14.6 nA (τ = 0.84) | 19.0, 17.4 nA | numerical BTK integral, normal conductance 4e²/h per mode | **no**, corrected (correction 1) |
| C-01 | 22 nA with Δ = 107 µeV | 22.1 nA | 24.8 × 107/120 | yes |
| C-05 | B∥ data to 75 mT; dip moved 9 % | about 90 mT (−80 to +90); 10–12 % | axis ticks and dip pixels of the Fig. 2c map | **no**, corrected (correction 2) |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 29 exact. D-03 was not matched because the sentence is interrupted by the Fig. 3 caption; checked by hand on PDF page 4, it is verbatim. Two locations were wrong by page (correction 3). The 11 source quotations were found in the saved copies.

## 4. Consistency

Verdict, severity, confidence and tier of all 30 claims agree between the scrutiny blocks, the synthesis table and `claims.json` (compared by script).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The corrections are detailed in the supplement, which may explain the value used. | yes: the verdict is Cannot Evaluate and the conflict is visible in the main text | none; Major kept, as D-03 and D-04 rest on it | — |
| D-03 | G_QPC in the model is the measured, Andreev-enhanced conductance, or P is the power in the QPC alone. | partly | answered here: at N = 0 the QPC is closed, so neither changes the 1.04 nW; an enhanced G_QPC gives a slope that no longer matches 0.5 nW; the QPC-only power would be zero at pinch-off, while the inset is flat there. A misprinted R∥ is possible and the review says the data fit 2.5 kΩ. Contradicted, Major kept | — |
| D-04 | "Consistent with" is modest, and I_sw² is linear in N with the expected slope. | yes, in I-1 and the block | none | — |
| E-01 | R is a normal-state resistance measured elsewhere, so the slope of the line need not be 26.3 e²/h; heating reduces the excess current gradually. | partly | answered here: the curve's slope above the dip is the measured 26.3 e²/h, so it cannot follow a line of slope 27.7; the 40 mT trace (Fig. 2d) averages about 26 e²/h, which gives no steeper normal state; in the figure the curve is still a few nA above the green line where it leaves the panel. Contradicted, Major kept | — |
| E-02 | The difference of two parallel lines avoids extrapolation error, and the trend in Fig. 4b does not depend on it. | yes: E-03 is Supported; the absolute values are what is weakened | none | — |
| C-03 | Above-gap dips are commonly attributed to the loss of excess current (p. 3, with references). | yes, in I-2 and the block | none | — |
| F-01 | The paper's own mechanism (p. 4) is that the channel sets G and the contact switches; "govern" means just that. | yes, in I-3 | none; headline claim holding in a narrower form, so Major; a reader could weigh the wording differently (confidence Medium) | — |

No severity or verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | BTK excess current per mode had been scaled by τ although the normal conductance was taken as 4e²/h per mode | 17–19 nA instead of 15–17 nA; remaining factor 1.9–2.1 instead of 1.6–1.9 | 03_scrutiny/group_E.md, 06_synthesis.md | E-07 | no (Unsupported, Minor) |
| 2 | In-plane field range of the Fig. 2c map | about 90 mT; dip moved about 10 % | 03_scrutiny/group_C.md, 00_extraction.md | C-05 | no |
| 3 | Locations of A-02 (p. 1–2) and D-03 (pp. 4) | p. 2; p. 4 | 02_claims_registry.md, 03_scrutiny/group_A.md, claims.json | A-02, D-03 | no |
| 4 | BTK-based statement in the synthesis did not say the original was not opened | marked [C-012] | 06_synthesis.md | B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (BTK 1982). The review's BTK relations (B-03, E-07) are its own calculations; no verdict rests on the record.

Not checked: the values read from Fig. 1c (A-03, E-04), the supplement and numerical data (not available).
