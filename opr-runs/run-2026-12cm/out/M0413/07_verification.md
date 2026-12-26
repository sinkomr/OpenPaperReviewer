# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run with `verify_citations.py`; source texts read from the copies saved earlier in this run)

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009 (8 sources). All eight records match after the two record edits below (corrections 6 and 7). Each recorded quotation was found in the saved source text; that of C-005 was checked by hand because a page break splits it. C-001, C-002, C-003 and C-005 bear on Major findings or the Contradicted verdict and their relevant passages were opened. C-003 was read as the 2002 BIPM working draft and C-005 to C-009 as preprints.

No outside source is cited in phases 1 to 6 without an entry in `citations.json`. References 30 and 32 are named as not read; nothing is attributed to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, I-1 | 7.7×10^-6 | 7.75×10^-6 | 0.100 / 12906.4 | yes |
| A-02, I-1 | \|s\| < 0.0044 | 0.0044 | 3.4×10^-8 × 12906.4 = 0.439 mΩ; / 100 mΩ | yes |
| A-05, I-3 | 10^-6 to 10^-5; 10^-13 A | same | 10^-11 and 10^-10 A over 10^-5 A; 10^-8 × 10^-5 A | yes |
| B-03 | 34×10^-9 | 33.6×10^-9 | √(1 + 4 + 5.29 + 1) × 10^-8 | yes |
| B-03, I-2 | span 621 ppb; at most 264 ppb | 621; 264 | 0.0080170 / 12906.4; 23.15 × √(2 × 65) | yes |
| C-01 | +14.9×10^-9 | +14.9×10^-9 | (12906.403922 − 12906.403730) / 12906.4 | yes |
| C-01, I-1 | Fig. 3d values | same within 0.02×10^-6 | re-read from the Fig. 3 image | yes |
| C-01 | "5 to 40 bar widths" | about 5 to 30 half-widths for the six departing points | 0.18/0.037 = 4.9 (40 K); 1.42/0.048 = 30 (1.5 K) | no, corrected |
| C-04 | 29×10^-9; 2.1 | 29.3; 2.1 | √(256 + 100 + 400 + 100); 61 / 29.3 | yes |
| D-03, I-4 | 126 meV; 4.8-5.6×10^6 m/s | 125.7 meV; 4.8-5.6×10^6 | √(2eħ × 12 T) × 10^6 m/s; 600 and 700 / 125.7 | yes |
| D-03, I-4 | 250-380 meV for 2-3 times | arithmetic right, range incomplete | the cited experiment allows 3-5 times: 377-629 meV; 50 meV × √120 = 548 meV | no, corrected |
| D-03 | 6.6 meV; 6.4 meV is 74 K | 6.64 meV; 74.3 K | k_B × 77 K; 6.4 meV / k_B | yes |

## 3. Quotations

All 24 claim texts were matched against the paper's text with `build_claims.py`: 15 exact, 6 as words only, 3 not found. The 6 (A-01, A-04, B-03, C-01, C-06, E-02) were checked by hand, numbers included, and agree. B-02 joins two passages with ellipses, each verbatim; D-03 and D-04 differ only in how the extraction renders the radical and kBT. Page locations of the p. 4 mechanism passages were confirmed page by page. No claim text was wrong.

## 4. Consistency

`claims.json` was built from the registry and the blocks. After the repairs, `build_claims.py` reports no problem and `validate_review.py` checks the synthesis table against the blocks. The summary's "the other temperatures ... depart by 10^-7 to 10^-6" included 20 K (6×10^-8) and was corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The 100 mΩ is a plotting-scale sweep value; Rxx at the operating point may be far lower. | yes, in A-02 (alternatives) | none; Unsupported, Major stand | — |
| A-05 | Static leakage cancels on current reversal and the measured currents are at the instrument's low end. | yes for cancellation; the bias-dependent part stays unbounded | none | — |
| B-03 | 0.023 ppm is a standard deviation of the mean, a proper Type A term, and the listed terms sum correctly. | yes, B-03 allows that reading; the missing dissipation term stands | none | — |
| C-01 | p. 4 itself says the mean values scatter and proposes a cause. | now stated in I-1 | answered: the abstract and conclusion (pp. 1, 5) give the 50 K value without that caveat, so the stated-limitation rule does not reduce it to Minor | — |
| C-02 | 23 ppb is meant as repeatability and p. 3 gives the full budget. | yes, C-02 | none; the headline figure has to change from 23 to 34 ppb | — |
| C-03 | p. 4 and Fig. 3d call it a deviation; agreement within 2 ppm is what is meant. | yes, C-03 gives that narrower form | none; the abstract's "exhibits QHR with ... uncertainty" is still narrowed | — |
| C-05 | The sentence is only a suggestion ("may arise"). | no | severity lowered Major → Minor; verdict unchanged | p. 4, "We suggest that this behavior may arise from uncertainties..." and "might be further optimized": no conclusion rests on the explanation, and the effect of the departures on the headline values is carried by C-01 |
| C-06 | 50 K is "near" liquid-nitrogen temperature and Fig. 3d shows 10^-8 level there. | yes, C-06 and I-5: 60 K is already off by 3.5×10^-7 and nothing is at 77 K | none | — |
| D-01 | Refs. 22 and 25 establish the enhanced vF. | yes, D-01 | none | — |
| D-03 | p. 4 rests on refs. 22 and 25 ("a few times higher"), and ref. 22 gives 3-5 times in m*, with an estimate that scales to about 550 meV at 12 T. | no: the review used 2-3 times | verdict lowered Unsupported → Partially Supported, confidence High → Medium; severity stays Major | p. 4, "a few times higher Fermi velocity ... supported by ... our previous studies22, 25": supports a gap of a few hundred meV. It still does not reach 660 meV at 77 K, so the finding stands for E-05 |
| E-05 | The sentence says "may work", and p. 4-5 says improvements are needed to lower the field. | partly, E-05 treats it as a suggestion | none: the abstract still says "free of conventional compressor refrigerators" with no data near standard grade above 60 K | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 understated the cited support (2-3 times, though ref. 22 allows 3-5 times and estimates 50 meV at 0.1 T) | Block and I-4 rewritten with 380-630 meV and 550 meV | group_D.md, 06_synthesis.md, ref_25.md, claims.json | D-03 | yes: Unsupported → Partially Supported; confidence Medium |
| 2 | C-05 rated Major for an explanation worded as a suggestion | Minor; moved from I-1 to the minor points | group_C.md, 06_synthesis.md, claims.json | C-05 | severity only |
| 3 | "5 to 40 bar widths" overstated | "about 5 to 30 error-bar half-widths" | group_C.md | C-01 | no |
| 4 | Summary implied all other temperatures depart by 10^-7 or more | "six of the other seven temperatures" | 06_synthesis.md | C-01 | no |
| 5 | E-04 note said the radar plot's criterion is not met; the measured deviation (15×10^-9) is of that order, the uncertainty is 34×10^-9 | Reworded | 06_synthesis.md, group_E.md | E-04 | no |
| 6 | C-002 reference lacked the authoring body | Added; record now matches | citations.json | — | no |
| 7 | C-005 gave the journal year with the preprint identifier | Identifier set to the journal DOI; preprint URL and note kept | citations.json | — | no |
| 8 | I-3 paraphrased the leakage requirement as for "comparable gated devices" | Now states the draft's condition (gate voltage far above the Hall voltage) | 06_synthesis.md | A-05 | no |
| 9 | Citation verification was recorded as partial although every source the review relies on is confirmed | Set to all | 06_synthesis.md, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was so marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two statements rest on no opened source and say so: E-01's negative literature statement (a web search) and E-05's background remark on cooling of 12 T magnets.
