# Verification log

Done in a fresh context: yes
Web access: yes (sources checked against the copies downloaded in this run; records looked up with verify_citations.py)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Klimovich et al. 2024 (ref [33]) | metadata | could not open | none | keep as unverified; no finding rests on it |

Valid: C-001 to C-011 (11 sources). Quotations of C-001 to C-004 and C-006 to C-011 were matched mechanically against the downloaded text; the C-005 quotation is split by a page number and was checked by eye. The one record mismatch (C-005, Crossref surname "Ho Eom") is a quirk of the record, not an error in the review. C-004 (ref [16]) and C-005 (ref [4]), on which Major findings lean, were opened and searched.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, Fig. 4 mean rejection | -14.4 / -13.2 dB | -14.4 / -13.2 dB | re-digitised, mean of dB and of power | yes |
| C-03, Fig. 4 against Fig. 7 | +0.8 / -1.0 dB | +0.9 / -1.2 dB | peak envelopes in 25 MHz windows; above 3 GHz 1.8 dB both | restated |
| D-04, ripple bins 2.4-3.2 GHz | 3.4, 3.2, 4.2, 7.3 dB | same | 97th minus 3rd percentile, 0.2 GHz bins | yes |
| 00_extraction, first ripple bin | 10.0 dB | 4.0 dB | the blue y-axis had been counted as data | corrected |
| D-04, factor 2cos δ − 1 | 0.97 (10°), 0.84 (23°) | same | direct | yes |
| A-02, bandwidth factor | 1.70 | 1.70 | 1.4 / ((2.95−1.8)/2 + 0.25) | yes |
| E-04, leaked fractions | 4%, 40%, 0.8% | 4.0%, 39.8%, 0.79% | 10^(dB/10) at -14, -4, -21 | yes |
| B-06 | 0.025% | 0.025% | half of 0.05% | yes |
| C-02 | 21.1 dB | 21.1 dB | 49.8 − 28.7, from the recorded peaks | yes |
| B-07, I* | 4.5 mA | 4.5 mA | sqrt(0.0102 / 5e-4) | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text (33 exact).

## 4. Consistency

No differences between blocks, synthesis table and claims.json before the changes below; claims.json was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | "Approximately -15 dB" describes Fig. 4; Fig. 7 is only a similar biasing condition (App. 6.3) | partly | answered with evidence (gain envelopes of Figs. 4 and 7 coincide) | — |
| C-05 | Fig. 3 shows the TWPAs add the leakage; Eq. 34 makes a mismatch ripple when reflections are present; Fig. 6 measures the mismatch | no: the review said a static mismatch could not produce the swing | severity lowered Major to Minor; argument replaced | Sec. 4.2, Eq. 34; Fig. 3; App. 6.2. The conclusion that arm mismatch limits rejection survives; only the hybrid share and film versus wiring need a caveat |
| A-02 | Doubling is a property of the ideal architecture (Sec. 2.2, "effectively doubling") | yes: factor 2 in the ideal limit; abstract says it is demonstrated | none | — |
| E-04 | The balanced layout needs no filter to separate the idler | yes: leakage levels remain | none | — |
| D-04 | Claim is limited to 2.4-3 GHz; bound of 35° allows a factor 0.64 | no | answered with evidence; the 3.0-3.2 GHz argument removed | — |
| E-02 | Proof of concept, "preliminary demonstration" (App. 6.2) | yes: the conclusions claim a practical approach without that limit | none | — |
| E-03 | "Route towards" states a prospect | no | answered; confidence High to Medium; severity kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 said the periodic swing showed a cause other than static mismatch; the paper's Eq. 34 produces such a swing | rewritten; Major to Minor; moved from main problems to minor points; main problems renumbered | group_C.md, 06_synthesis.md, claims.json | C-05 | no (severity only) |
| 2 | D-04 used the 3.0-3.2 GHz bin, outside the 2.4-3 GHz regime the paper claims | argument restated within the claimed range, with the reply and another alternative | group_D.md, 06_synthesis.md, claims.json | D-04 | no |
| 3 | Fig. 4 to Fig. 7 offsets slightly understated; "different sweeps" alternative not tested | restated; gain-trace coincidence added | group_C.md, 06_synthesis.md | C-03 | no |
| 4 | First digitised ripple bin included the axis | corrected | 00_extraction.md | none | no |
| 5 | E-03 confidence too high for a judgement on wording | High to Medium | group_E.md, 06_synthesis.md, claims.json | E-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref [33]); no finding rests on it.
