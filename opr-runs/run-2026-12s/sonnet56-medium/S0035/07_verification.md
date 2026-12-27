# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Records of C-001 to C-010 were looked up with `verify_citations.py` (10 matches; the C-009 title matches the v1 cited, not the retitled current record). Supporting text was re-read for C-001, C-003 and C-008 (files fetched in this run), C-004 (abstract via OpenAlex) and C-009; a search of the C-005 text again found no mention of avalanche or ionization.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Migliato Marega et al. (2023), correction notice on ref. 12 | metadata | could not open (notice not opened) | — | added to the table as unverified; statement says record only |
| C-012 | Iannaccone et al. (2018), correction notice on ref. 13 | metadata | could not open (notice not opened) | — | same |

Valid: C-001 to C-010 (10 sources). C-009 quotation completed (it was cut at a line-break hyphen).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 slope | 32 | 32.2 | (3.3 - 0.4) / (2.935 - 2.845) | yes |
| C-03 range | 17-24 V, V_B about 19 V | 17.2-24.0 V, 19.1 V | e^2.845, e^3.18, e^(2.935 + 0.4/32) | yes |
| B-01 ratios | 2.1, 2.7 | 2.13, 2.69 | 183/86, 183/68 | yes |
| B-02 | about four times median | 3.8 | 175/46 | yes |
| B-06 | 1.8 and 0.7 MV/cm | 1.83, 0.68 | 183/1e-4 cm, 68/1e-4 cm | yes |
| B-07 | 1.5 GV/cm | 1.5 | 183/1.2e-7 cm | yes |
| C-01 power | 2.7 mW | 2.75 mW | 183 V x 15 uA | yes |
| C-05, C-06 | factor about 2.4 | 2.4 | 71/29 | yes |
| D-04 charging time | 0.18 s | 0.18 s | 1 pF x 18 V / 0.1 nA | yes |
| E-05 | about 80% | 82% | 1 - 10/57 | yes |
| F-01 | 74%, 23% | 74%, 23% | 1 - 18/70, 1 - 54/70 | yes |
| F-02 | 9 kW/cm2 | 8.9 | 70 uW / (pi x (0.5 um)^2) | yes |

Figure values behind Critical and Major findings (Figs. 1d, 1f, 2a, 2c, 2d, 2i, 3e, 4) were looked at again; one reading of Fig. 2i was wrong (section 6).

## 3. Quotations

All 46 claim texts were matched mechanically: 42 exact, 2 as words only (C-03, D-05), 2 not found (A-03, C-07). All four were checked by hand against the text; the differences are symbols and line-break hyphens.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table was updated for D-05 and D-08.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | "Thyristor-like" describes a shape that is shown, in a grown p-n-p-n stack | partly | reply added to block; kept Critical: p.5 asserts regeneration and the title claims a thyristor | — |
| C-02 | Positive temperature coefficient is read by ref. 36 as confirming avalanche | partly | reply added; kept Critical (sign reverses at CG = 2 V, fit not traceable, map at 0-4 V) | — |
| C-03 | Caption slip; the fit is from another open-gate curve | partly | answered in block (no Fig. 1d data below 30 V; n would not describe the 183 V device) | — |
| D-04 | On-state voltage after the gate pulse is independent of CG; on state persists at low current | no | reply added and answered (no-pulse curve identical; Fig. 2i keeps the gate on); kept Critical | — |
| D-05 | Fig. 2i is a dual sweep that does not return to blocking | no, and misread | verdict raised to Partially Supported, severity lowered to Major | Fig. 2i and p.7: hysteresis is shown at CG = 8 V, so a narrower form of the bistability claim stands |
| B-01, B-02 | p.4 says "maximum"; Fig. 2d is at CG = 0, not open gate | partly | answered with p.9 and Fig. 4 (open-gate dark about 70 V); Abstract and Conclusion omit "maximum" | — |
| B-04 | Fig. 1d open-gate holding is about 5 V | yes | none (Fig. 4b dark, also open gate, holds near 32 V) | — |
| B-06 | p.5 gives an order of magnitude for the CG = 0 device | no | answered in block and I-6 | — |
| A-03 | Curves may be in the supplement | yes (Cannot Evaluate) | none | — |
| A-04 | Stated as an outlook ("promising pathway") | yes | none; kept Major because direct integration needs a transfer step the paper does not show | — |
| C-04 | Comparison may be in the supplement | no | answered in block; kept | — |
| C-06, C-08 | Positive coefficient and J2 photocurrent are expected for avalanche | yes | none | — |
| D-03 | Gate lowering of turn-over is textbook thyristor behaviour | yes | none | — |
| D-06 | p.7 describes how both currents are measured | yes | none | — |
| D-08 | An explanation offered for an observation that stands without it | no | severity lowered to Minor | Conclusion, pp.10-11, does not use the ramp-rate explanation; the trend itself (Figs. 2f, 2g; D-07) is Supported |
| E-05 | Snapback is still seen at 160 C (Fig. 3) | yes | none | — |
| F-02, F-03 | Light clearly lowers turn-over; fits may be in the supplement | yes | none | — |
| G-02, G-03 | Outlook statements | yes | none; stated as properties of the device | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2i was read as having no separate reverse sweep and as returning to blocking at low current; the plot has a path at about 1-2 V down to about 1 nA | Block, synthesis, extraction and methods rewritten | group_D.md, 06_synthesis.md, 00_extraction.md, 05_methods.md | D-05 | yes: Unsupported/Critical/High to Partially Supported/Major/Medium |
| 2 | D-08 rated Major although no conclusion depends on it | Minor; moved to minor points | group_D.md, 06_synthesis.md | D-08 | severity only |
| 3 | Ref. 22 judged "Does not support" although its abstract supports the general statement about thyristors | Supports in part | ref_22.md, 06_synthesis.md | none | no |
| 4 | Correction notices on refs. 12, 13 cited without table entries | C-011, C-012 added, unverified | citations.json, 06_synthesis.md | none | no |
| 5 | Replies from the paper not addressed (open gate against CG = 0, CG = 0 field estimate, ref. 36 on temperature coefficient, comparison in supplement) | Added and answered | group_B.md, group_C.md, group_D.md, 06_synthesis.md | B-01, B-06, C-01 to C-04, D-04 | no |
| 6 | D-06 (Major) was listed only among the minor points | Moved into issue I-3 | 06_synthesis.md | D-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012, only the sentence in synthesis section 6 that refs. 12 and 13 carry corrections. No verdict rests on them.
