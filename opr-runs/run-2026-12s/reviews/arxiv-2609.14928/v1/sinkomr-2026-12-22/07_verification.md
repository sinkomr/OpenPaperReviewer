# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and vendor hosts blocked by the network policy; they were not reached by any other route)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Wang et al., Chem. Sci. 2026 | full_text | error | unsupported | statement patched: ranking is from a literature-data model; validation used methanol and water, 30 to 1440 min |
| C-005 | Missaoui et al. | metadata | could not open | — | kept as unverified (E-03 Cannot Evaluate) |
| C-006 | Smales et al. | metadata | could not open | — | unverified (A-01, D-07) |
| C-007 | Sartorius Picus 2 manual | none | could not open | — | unverified (B-01, C-01) |
| C-008 | IKA data sheet | none | could not open | — | unverified (A-07 Cannot Evaluate) |
| C-013 | ISO 22412 | none | could not open | — | unverified judgement |
| C-014 | ISO 8655 | none | could not open | — | unverified judgement |
| C-015 | Kitchin | metadata | could not open | — | unverified (E-01, A-09 background) |

Valid: C-001, C-002, C-004, C-009, C-010, C-011, C-012 (7 sources). Records: `verify_citations.py` matched all DOI and arXiv entries except C-011, whose lookup returned HTTP 429 twice; its quotation was found on the saved publisher page. C-001, C-004, C-009, C-010 and C-012 quotations were re-fetched; C-002 and C-003 were checked in the saved full text. No Critical finding or Contradicted verdict rests on an unverified source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-03 (Fig. 8 heights) | 122,156,130 / 137,149,142 / 166,172,165 px; 1 and 3.5 mL/s overlap | wall contact 168,164,160 / 182,194,187 / 203,212,209; front centre, threshold 252: 150,163,143 / 160,175,165 / 174,194,182; threshold 215: 140,158,140 / 140,151,141 / 166,174,165 | column medians on the embedded image (2000 px wide), bottom at y = 430; wall columns: height where the dark side reflections end | **No** |
| Fig. 9b modes | 38, 69, 125 nm | 37.5, 68, 125 nm | 406 px per decade on the log axis | yes |
| C-05 | bin about 16 % | 1.165 | adjacent vertices 27 px apart | yes |
| D-03 | 3.5–5; 1.9–2.8; 1.1–1.5 | 3.5–5.0; 1.9–2.8; 1.05–1.5 | mode / 36 and / 25 nm | yes (rounding) |
| D-05 | 0.2 mm per week; about 3 cm | 0.23 mm; 3.3 cm | v = Δρgd²/18μ; kT/(ΔρVg); Δρ = 446 kg/m³, μ = 0.92 mPa s, d = 38 nm, 298 K | yes (inputs recalled) |
| C-01 | 1, 3.5, 11 mL/s; 5, 1.5, 0.5 s | 0.98, 3.45, 11.1; 5.1, 1.45, 0.45 | 10 mL / (10.2, 2.9, 0.9 s) | yes |
| B-01, B-02 | 2.9 %, 2.7 %; ratio 1.064 vs 1.06 | 2.9 %, 2.7 %; 1.064, 1.058 | 157.3 g/159 mL over 160.9 g/172 mL | yes |
| C-07 | 0.32 to 0.22 degrees | 0.318, 0.221 | β = Kλ/(L cos θ), L = 25, 36 nm | yes |
| B-04 | (011) at 7.35 degrees | 7.354 | a = 16.99 Å, Cu Kα | yes |

## 3. Quotations

All 37 claim texts were matched mechanically: 31 exact, 4 as words only (A-06, C-07, D-02, D-04), 2 not found (A-05, A-09). None of these six belongs to a Major finding. A-05 and A-09 were read in the layout text and are verbatim (split by page or line breaks); the numbers in the other four agree. Short quotations in the synthesis ("more than one week", "slowly added") are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the scrutiny blocks with `build_claims.py --write` after the corrections; synthesis table rows for changed claims were updated to match. No remaining difference reported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The rig ran repeatedly, weighed every dispense and set speeds numerically | partly | none; Major kept (ease and reliability unmeasured) | — |
| C-02 | Fig. 8 shows the interface ordered by speed in every round | no; the earlier measurement did not | verdict raised to Supported, severity removed | Sec. 3.2, Fig. 8: at the glass wall the three conditions do not overlap, so the stated dependence holds |
| C-03 | Spread within a condition is smaller than the gaps | no | Contradicted to Partially Supported; Major to Minor | Fig. 8: wall spreads 8–12 px against gaps of 20–44 px; only "much" for neighbouring speeds depends on the reading rule, and no conclusion rests on that word |
| C-04 | Alternating order excludes drift and random scatter | partly | verdict raised to Supported | Sec. 3.2 (alternating order) and Fig. 8; the claim is hedged with "suggests" |
| C-05 | The text reports two syntheses per condition, and Fig. 8 corroborates a speed effect | yes (I-1) | none; Major kept (size data for the repeat not shown) | — |
| C-06 | Same | yes (I-1) | none; Major kept, reasoning updated for Fig. 8 | — |
| D-01 | The paper says DLS cannot separate growth from aggregation (p. 10), and "particle formation" covers both; Fig. 8 shows a second speed effect | partly | Fig. 8 added as evidence; Major kept (replicated size data missing) | — |
| E-04 | "Can govern" needs only one demonstrated parameter effect, and the paper states it made no manual comparison | no | Partially Supported (Major) to Supported | Sec. 3.2, Fig. 8 (three alternating rounds) and Sec. 4, p. 11 (no manual comparison): a set speed reproducibly changes the product, which is what "can" asserts |
| E-05 | Speeds, masses and images are recorded, and Sec. 2.3 says all process data are logged | no | Unsupported to Partially Supported; Major kept | Secs. 2.3, 3.1, Figs. 3b, 8: part of the listed record is shown; the rest is still not |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 8 heights were read at grey thresholds inside the bright band of a curved surface; the stated overlap of 1 and 3.5 mL/s "at the thresholds tried" does not hold at the glass wall or near saturation | re-measured; C-02, C-03, C-04 rewritten; synthesis summary, established list, Major items, minor list, table and limits updated; C-06, D-01, D-05 wording updated | group_C.md, group_D.md, 05_methods.md, 06_synthesis.md, claims.json | C-02, C-03, C-04, C-06, D-01, D-05 | yes: C-02, C-04 Supported; C-03 Partially Supported, Minor |
| 2 | E-04 narrowed although the claim is modal | block rewritten | group_E.md, 06_synthesis.md, claims.json | E-04 | yes: Supported |
| 3 | E-05 rated Unsupported although part of the record is shown | verdict lowered in strength of criticism; synthesis item reworded | group_E.md, 06_synthesis.md, claims.json | E-05, A-01 | yes: Partially Supported |
| 4 | C-003 described as methanol, minute scales | corrected | group_C.md, 06_synthesis.md, ref_33.md, citations.json | C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, nor of the old Fig. 8 reading.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (recipe source and "slowly added" wording, E-03), C-006 (D-07, comparison work in A-01), C-007 (pipette speed table and random error, C-01, B-01), C-008 (340 °C hot-plate maximum, A-07), C-013 and C-014 (standard-practice judgements in the methods topics), C-015 (background in E-01, A-09).
