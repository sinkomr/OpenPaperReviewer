# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; sources were re-read from the copies downloaded earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | CCAT-Prime Collaboration 2023 | full_text | could not confirm: per-feed-line figure not found | — | stays unverified; A-03 does not rest on it |
| C-007 | Wilson et al. 2020 | metadata | could not open | — | stays unverified |
| C-009 | Albert et al. 2024 | metadata | could not open | — | stays unverified |
| C-010 | Gale and Shapley 1962 | metadata | could not open | — | stays unverified; B-05 rests on C-011 and a derivation |
| C-012 | Glenn et al. 2025 | metadata | could not open | — | stays unverified; A-01 is Cannot Evaluate |
| C-019 | Cothard et al. 2024 | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-011, C-013, C-014, C-015, C-016, C-017, C-018, C-020 (14 sources).

Record lookup: 19 matches and 1 reported mismatch (C-003, year: arXiv 2017 against the journal's 2018, which is the year cited; not an error). The quotations of C-001, C-002, C-003, C-004, C-005, C-008, C-011, C-013 to C-018 and C-020 were found in the downloaded texts. C-001 (basis of E-02) and C-002 were opened for the method and numbers attributed to them (both trim lithographically). Two recorded quotations did not cover the statement attached to them (C-014, C-016) and were replaced; see section 6.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1 | c ≈ 0.004 | 0.0039 | 1/(1+(2·1.6e4·5e-4)²) = 1/257 | yes |
| E-03, I-1 | 1.5e-5; ≤0.8% | 1.5e-5; 0.78% | c²; 2c (one neighbour) | yes |
| I-1, Q_r = 5e3 | 0.15%; 8% | 0.148%; 7.7% | c = 1/26; c²; 2c | yes |
| E-03, I-1 | median drop 14% to 36% | 14% to 36% | 1−0.86; 1−0.64 (Fig. 6 readings) | yes |
| E-03 | about 135 within 1e-4 | 135 | 914−779 | yes |
| Q_r estimate | 1.6e4 | 1.6e4 | 1573 MHz / 0.1 MHz (width read from Fig. 2) | yes |
| E-02 | 3e-17 /Hz, about 15% | 14% | 3e-17/2.2e-16 | yes |
| E-02 | 72%; 63% | 71.7%; 63.1% | 554/773; 89/(914−773) | yes |
| F-01/F-03 | 11 to 14 s per shot | 10.6 to 14.1 | 3 to 4 h / 1023 | yes |
| D-07 | 581 → 908, gain about 330 | 327 | Fig. 5 bottom at 3e-4 | yes |
| D-05 | 90.3%, 91.4% | 90.3%, 91.4% | 842/932, 842/921 | yes |
| B-05 | 101 against 4 | 101; 4 | 1+100; 2+2 | yes |
| A-03 | about 140; about 2000 | 142.5; 2000, 2044 | 1140/8; 10000/5; 20440/10 | yes |

Values re-read on Figs. 5 (bottom) and 6 agree within the stated reading errors.

## 3. Quotations

All 32 claim texts were matched exactly against the paper's text. Quoted strings in the synthesis, methods and scrutiny files were matched mechanically; those not found in the paper are quotations from sources (in the reference files, and the C-008 phrase in A-06). No mislocation was found among the claims behind Major findings.

## 4. Consistency

The synthesis table matches `claims.json` for all 32 claims (tier, verdict, severity, confidence), and `claims.json`, rebuilt from the registry and blocks, matches the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Major) | No negative effect was observed (Sec. 3, Fig. 4 caption); post-trim dips in Fig. 5 top are deep, so Q did not degrade; only Nb capacitor tines are cut, not the Al inductors, so responsivity should not change | no (dips and responsivity argument missing) | answered with evidence: untrimmed dips deepen too, and no Q_i, responsivity or NEP is given. The statement that no Q information exists was reworded. Verdict kept; Major follows from a Partially Supported headline claim | — |
| E-03 (Major) | The cause is hedged as "likely"; removing extreme collisions removes outliers and so reduces the variance (Sec. 3) | partly | answered: the variance argument is now conceded in I-1; it does not explain the median shift. Untrimmed dip depths added as further evidence of a change between sweeps | — |
| E-04 (Major) | Both populations improve (Fig. 6 bottom), so the effect is array-wide | yes (E-03, I-1) | none; a common shift does not identify crosstalk. Re-rated: Major, since the Fig. 6 caption states as a result a benefit of trimming that would have to be withdrawn or shown, although neither the abstract nor Sec. 4 repeats it | — |
| F-01 (Major) | Earlier FIRESS arrays were trimmed and the plan is consistent across devices (Sec. 2.2); durations are given (Sec. 4) | yes (I-3, C-02) | none: no data for those arrays are shown | — |

No severity or verdict was lowered or raised.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 and I-2 did not address what Fig. 5 top shows about dip depth, or that only capacitor tines are cut | Added both, with why the verdict survives | group_E, 06, 05 | E-02 | no |
| 2 | Untrimmed resonators' deeper dips after trimming (evidence of a change between sweeps) were not noticed | Added as a rough pixel reading, with the sampling caveat | 00, group_E, 05, 06 | E-03 (E-04) | no |
| 3 | "The high-frequency roll-off moved" was more specific than the ratios show | "The spectral shape changed, not only the level" | group_E, 05, 06 | E-03 | no |
| 4 | C-014's quotation did not contain the 24 to 235 µm range it was cited for | Quotation replaced | citations.json, ref_5 | A-02 | no |
| 5 | C-016's quotation did not show horn coupling, as A-04 says | Quotation replaced | citations.json, ref_13 | A-04 | no |
| 6 | "On 112 pixels" for the Shu et al. residual, where only identified resonators of a 112-pixel array enter | "On a 112-pixel array" | group_D | D-04 | no |
| 7 | List of unread references omitted refs. 2, 3 and 6 (and ref. 17 in one place) | Completed | 06 | none | no |

Final sweep: no source was marked as an error in the sense of being misattributed, nonexistent or unsupported in substance; the two replaced quotations are no longer used in `citations.json` or the corresponding reference files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 and C-007 (whether refs. 10 and 11 reach about 1000 detectors per line, A-03, stated as not confirmed); C-009 (content of ref. 12: the earlier coupling and old pipeline, B-02, B-06); C-010 (the original algorithm paper, B-05); C-012 (mission gain factors, A-01); C-019 (ref. 17, lens coupling, A-04). No Critical or Major finding and no Contradicted verdict rests on them.
