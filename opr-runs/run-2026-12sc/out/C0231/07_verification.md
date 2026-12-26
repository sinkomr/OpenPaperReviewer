# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning behind the review)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Yabuno et al. 2023 | metadata | could not open (record only) | — | kept, marked unverified |
| C-010 to C-014 | refs. 23, 25, 27, 31, 33 of the paper | metadata | could not open (records only, not read) | — | entries added; no verdict rests on them |
| C-015 | ref. 34 of the paper, as printed | none | could not open | — | entry added; missing record now reported in the review |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records were looked up with `verify_citations.py`: 14 match and ref. 34 (C-015) is not found. The quotations of C-001, C-002 and C-004 to C-008 were matched mechanically against the copies read in this run (C-002 and C-005 in the unformatted text extraction). C-003 was re-read as the OpenAlex abstract. C-001 passages on jitter, rail polarity, heating and temperature, and C-007 on delay ordering, were re-read in the preprints.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Fig. 3c (0 mA), fast minus slow | −15 ps | −14 to −16 ps | pixel centroids in the two slew bands, three weightings | yes |
| C-02, Fig. 3d (14.4 mA), fast minus slow | +16 ps | +12 ps (densest core), +17 ps (colour or pixel weighted) | same | approximately; wording changed |
| I-1, Fig. 3a peak separation | 24 ps | 24 ps | +11 − (−13) | yes |
| B-04, straight-ramp time walk | −33 ps | −32.9 ps | 100 × (1/0.935 − 1/0.715) | yes |
| A-03, Fig. 1b fitted widths | 13.5 and 21 ps | about 13.3 and 20.5 ps | read from Fig. 1b | yes |
| E-01, simulated lead | 25 ps | 24.6 ps | 10 × ħ/(k_B × 3.1 K) = 10 × 2.46 ps | yes |
| B-09, slew spread | 30% | 30.8% | (935 − 715)/715 | yes |
| D-03, plateau widths | 9 and 25 µA | 9 and 25 µA | 378 − 369; 414 − 389 (recorded read values) | yes (arithmetic only) |
| B-05, early-to-late peak ratios | 0.69, 0.85, 0.96 | 0.71, 0.87, 0.98 | heights divided by the late peak (about 0.98) | no; corrected |
| I-2, uncorrected widths at −100 mV | 28–49 ps | 59 ps (Fig. 2b) and 28–49 ps (Fig. 3) | read values | no; corrected |

## 3. Quotations

All 41 claim texts were compared mechanically with the paper's text: 37 exact, 1 as words only (C-06), 3 not matched (A-04, D-06, F-05). All four were checked by hand and are verbatim; the misses come from line-end hyphenation and subscripts. Quotations in the synthesis were checked; one in section 4 (A-04, "Rivaling much narrower devices") was a paraphrase set as a quotation and was corrected. The arXiv listing's "20.5 ps" was confirmed on the saved abstract page.

## 4. Consistency

`claims.json` was rebuilt from the blocks. After the changes, verdict, severity and confidence agree between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Slew correction is ordinary time-walk correction; p. 12 mentions a two-threshold system | yes, in I-2: no algorithm, IRF or raw widths anywhere | none (Major) | — |
| B-02 | Fig. 1c,d shows a clear position dependence; a finite spot mixes populations | yes, in the block and I-3; spot size is not given | none (Major) | — |
| B-10 | p. 10 calls expanding domains and current redistribution general features of wide wires | partly: that concerns the model, not the measured bimodality; one device | none (Major) | — |
| C-02 | The double peak vanishes; p. 10 says the difference is "partially mitigated" | now stated | answered with evidence (Major: the abstract says "minimizes" without the qualification) | — |
| C-04 | "Counteracting" means offsetting the delay effect of the slew difference | no | severity lowered, Major to Minor | p. 10, end of the TDGL section: the longer initial delay means "the time delay difference from the slew rate difference is partially mitigated". The tuning result and Fig. 3a,b stand; only the p. 7 wording needs correcting |
| E-03 | p. 9 says "qualitatively simulate", p. 10 "not quantitatively representative", p. 12 "qualitative framework" | yes; the abstract's "elucidates" drops the qualification, and a headline claim that stands only in narrower form is Major | answered with evidence (Major) | — |
| E-05 | Worded "helps explain"; the rail effect is shown experimentally | no | severity lowered, Major to Minor | p. 12, Conclusion, and Fig. 3a,b: the rail result is presented as an experimental demonstration and the model as a framework for the position dependence, so no conclusion rests on a rail simulation; a caveat suffices |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Delay mismatch at 14.4 mA stated as unchanged in size | "similar size", with the +12 to +17 ps range | 00, group_C, 05, 06 | C-02 | no |
| 2 | C-04 rated Major | Minor, with the authors' reply added | group_C, 06, claims.json | C-04 | no (severity only) |
| 3 | E-05 rated Major | Minor, with the authors' reply added | group_E, 06, claims.json | E-05 | no (severity only) |
| 4 | I-2 gave 28–49 ps as the range at −100 mV, omitting 59 ps in Fig. 2b | both stated | 06 | A-03 | no |
| 5 | B-05 peak ratios were peak heights | ratios recomputed | 00, group_B | B-05 | no |
| 6 | Ref. 14 latency histograms described as covering 5–20 µm | histograms are for 20 µm; widths cover 5–20 µm | group_B | B-10 | no |
| 7 | Ref. 37's opposite delay ordering stated only as "different in some cases" | stated: near-edge absorption slowest at low current | group_E, ref_37, 06 | E-01, E-03 | no |
| 8 | Ref. 34 recorded as "not checked"; its DOI has no record | reported in the reference triage and synthesis | 01, 06, citations.json | B-09 (paper-based verdict unchanged) | no |
| 9 | Ref. 32 wording implied the journal has no record | the printed DOI has no record | 06 | — | no |
| 10 | Sources mentioned without a citations entry; ref. 14 tag missing on F-03 | C-010 to C-015 added; tags added | group_B, group_F, 06, citations.json | B-08, B-09, F-02, F-03, F-05 | no |
| 11 | Paraphrase set as a quotation (A-04) | verbatim words | 06 | A-04 | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009: the correct record for ref. 41 (registry record only).
- C-010, C-011: refs. 23 and 25, noted as records only under F-02.
- C-012: ref. 27; F-05 says, from its title, that it concerns longitudinal imaging. The F-05 verdict rests on Fig. 1d.
- C-013, C-014: refs. 31 and 33, noted as not read under B-08 and B-09.
- C-015: ref. 34; the statement is only that no record was found.
No Contradicted verdict and no Critical finding exists. No Major finding rests on an unverified source.
