# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

No source was found in error. "Could not open" below means that what is needed to judge the paper's sentence was not reached (abstract only); each was already marked so before this phase.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Li et al. 2026 (ref. 9) | abstract | could not open | — | stays unverified; E-01 rests on C-001 |
| C-004 | Lei et al. 2022 (ref. 40) | abstract | could not open | — | stays unverified; E-01 rests on C-001 |
| C-006 | Wang et al. 2020 (ref. 24) | abstract | could not open | — | stays unverified; B-13 stays Cannot Evaluate |

Valid: C-001, C-002, C-005, C-007 to C-015 (12 sources). Records: `verify_citations.py` reports 15 matches of 15. C-001, C-002, C-012, C-013 and C-014, which lie behind Major findings or Contradicted verdicts (or did before this phase), were opened or re-read in this phase; for the others the recorded quotation was checked against the statement it supports. C-002 confirms only what its abstract says, not the band position. The pages for C-001 and C-013 saved in the work folder by the earlier phases are browser-check pages with no article text, so both were fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-11 circle velocity | 0.118 um/s | 0.118 | 0.0114 x 60013 = 684 um2/s; 228 x 2 sqrt(pi x 51.2) = 5784 um | yes |
| B-11 triangle velocity | 0.092 um/s | 0.092 | 228 x 3 x sqrt(4 x 51.2 / sqrt 3) = 7437 um | yes |
| B-11 half static | 0.18 um/s | 0.180 | (228 x 51.2 - 114 x 14)/114 = 88 um2; 114 x 33.3 um = 3.80 mm | yes (assumed split) |
| B-09 peak rate | 1.14 % per s | 1.137 | (22.49 - 17.00)/(2 x 70/29 s) | yes |
| B-05 coverage at 967.2 s | 8.1-8.3 % against 9.0 % plotted | 8.3 against 8.98 | Fig. S5 398 x 12.5 / 60013; Fig. 3d digitised again; all other frames agree within 0.35 % | yes |
| B-07 coverage at 1010.7 s | 22.4 % | 22.4 | 197 x 68.3 / 60013 | yes |
| D-03 WO3 fall | 38 % at 300 °C | 38 % at 300 °C, 17 % at 200 °C | Fig. S8: 0.62, 0.83 | yes, but 300 °C is not "below 300 °C" (correction 3) |
| D-08 800 °C peaks | 346 and 413 cm-1 | Fig. 5a 345.8 and 414; Fig. 5c about 351 and 413 | tick calibration on the embedded image | 5a yes; 5c differs for the first peak (correction 6) |
| D-08 expected shift | about 346 and 411 | 345.8, 411.5 | 353 - 0.0093 x 775; 421 - 0.0122 x 775 | yes |
| A-11 plateau | about 65 s | about 64-65 s | Fig. S2 dashed lines near 963 and 1028 s | yes; pixel scale in the block corrected |
| B-03 panels without overlay | 13 of 30 | 13 | Fig. S4 at full resolution, 960.0-988.9 s | yes |
| B-14 conversions | 0.24, 0.50 um/s | 0.24, 0.50 | 14.4/60; 30/60 | yes |

## 3. Quotations

All 51 claim texts were matched by `build_claims.py`: 48 exact, 1 as words only (A-09), 2 not found (D-01, D-08). The three were checked by hand and are verbatim; page breaks, a figure caption and symbols defeat the match. Quoted strings in the synthesis, methods and scrutiny files were matched too. One was not verbatim (D-03 in the synthesis) and was corrected.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json`, before or after the corrections. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Fig. 1c, p. 7 and p. 9 describe the MCP server and tool calls; code is linked | yes; the repository was not opened and the videos are not supplied | none | — |
| A-07 | The demonstration is in Video 2 | yes; it is not in the arXiv record, and it is the only cited demonstration of agent operation | none (kept Cannot Evaluate, not shown false) | — |
| B-01 | Masks can be seen in Fig. 3c and S4; the rise agrees with the clustering time; precursor background is disclosed | partly; no overlap score or threshold test exists | confidence lowered to Medium | — |
| B-11 | The paper says the geometry and active perimeter were not determined, calls the value an ensemble estimate and urges caution | no | severity lowered, Major to Minor | p. 12-13; the abstract and conclusion quote no velocity, and the "moderate range" placing survives a factor of about 2 |
| D-05 | The paper says assignments need reference spectra and calls the intermediate proposed | partly, and the synthesis wrongly said the conclusion omits the caveat | severity lowered, Major to Minor | p. 18 ("the intermediate assignments require comparison with reference spectra or complementary chemical analysis"); conclusion ("Further validation of the proposed intermediate"); abstract says only "assigned" |
| D-06 | Same caveats; repeatability is left to future data | yes for composition; no for the single observation behind "phase formation" | none (headline claim, holds in a narrower form: Major); reasoning no longer attributes a route-to-WS2 statement to it | — |
| D-07 | The claim says only that the precursor transformed further, and the band does disappear; the conclusion claims formation before WS2, not conversion | no | verdict raised to Partially Supported; severity lowered, Major to Minor | p. 16 claim wording with Fig. S8; conclusion ("before detectable WS2 formation"; "Further validation of the proposed intermediate"). The Fig. S8 caption's product sequence needs a caveat only |
| E-04 | The claim asserts human-AI collaborative study, not an agent running the reactor; segmentation (Note S1) and the human-run Raman study are that, and the scope is stated | no; the objection repeated A-02 and A-07 | verdict Supported; severity Major to none | Abstract, last sentence; conclusion ("automated experimental execution and AI-assisted analysis rather than fully autonomous mechanism discovery") |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Synthesis said the conclusion states the intermediate sequence without a caveat; it calls the intermediate "proposed" and asks for validation | Statement removed; D-05 re-rated | group_D, 06_synthesis | D-05, D-06 | no (severity) |
| 2 | B-05 judged Contradicted although quoted coverage values do follow the segmentation; only plotted points are adjusted | Partially Supported | group_B, 06_synthesis | B-05 | yes |
| 3 | D-03 used the 300 °C value against a claim about temperatures below 300 °C; synthesis misquoted the sentence | Partially Supported, 17 % at 200 °C stated, quotation fixed | group_D, 06_synthesis | D-03 | yes |
| 4 | D-07 and E-04 judged against more than the claims say | As in section 5 | group_D, group_E, 06_synthesis | D-07, E-04 | yes |
| 5 | Severity of B-11, D-05 did not apply the stated-limitation rule | Minor; moved to section 4 of the synthesis; main problems renumbered | group_B, group_D, 06_synthesis | B-11, D-05 | no |
| 6 | D-08 did not mention that Fig. 5c puts the first peak near 351 cm-1 | Added; the 421 against 413 discrepancy holds in both panels | group_D, 06_synthesis | D-08 | no |
| 7 | B-01 confidence High for a judgement experts might weigh differently; thresholds said to be "set on the data" without saying how this is known | Medium; reworded | group_B, 06_synthesis | B-01 | no |
| 8 | A-11 pixel scale wrong (0.47 px per s; about 0.39) | Corrected; 65 s unchanged | group_A | A-11 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 and C-004 (what refs. 9 and 40 show about sodium tungstates; E-01 rests on C-001 instead), C-006 (the 0.092 um/s ribbon rate; B-13, Cannot Evaluate). No Major finding or Contradicted verdict rests on an unverified source.
