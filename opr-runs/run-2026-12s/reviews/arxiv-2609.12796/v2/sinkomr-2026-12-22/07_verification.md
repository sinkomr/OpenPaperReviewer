# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | arXiv:2608.29309 | full_text (passages) | error | misattributed ("et al." for a single author) | patch reference and checklist wording |
| C-011 | JCGM 100:2008 | metadata | could not open (not opened) | - | stays unverified; method benchmark only |
| C-012 | Wilkinson et al. 2016 | metadata | could not open (not opened) | - | stays unverified; method benchmark only |
| C-013 | paper's ref. [12] | metadata | could not open (record and one-line summary only) | - | added as unverified |

Valid: C-001 to C-008, C-014 (9 sources). C-013 and C-014 were named in the synthesis without an entry and were added. Record lookup: all 11 original entries matched; it compares only the first author, so it did not flag C-009.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | periods 20% above reference-like dwells | 20.4% | 8.254/6.854 - 1 | yes |
| D-01 | Ru 13% and 35% short | 12.6%, 34.9% | 1.285/1.473; 12.82/19.70 | yes |
| D-01 | proportional C rate fits within 0.6% | 0.9% | 0.0525 x 133.43 = 7.005 against 7.065 | no, corrected |
| D-04 | 0.10 nm, 1.5% | 0.101 nm, 1.5% | 6.796 - 6.695 | yes |
| D-04 (added) | +0.25 and +0.18 nm expected | 0.253, 0.178 | 6.01 s x Ru rate (0.04718 or 0.03447) - 0.55 s x C rate (0.05516 or 0.05224) | new |
| C-01, C-04, C-05 | peak fit 8.256, 6.700, 6.815 nm | 8.256, 6.699, 6.816 nm | refraction-corrected fit, Cu K-alpha | yes (rounding) |
| C-04 | margin 0.05 nm | 0.0505 nm | 6.695 - 0.97 x 6.85 | yes |
| D-05 | multilayer Ru 19-31% short | 19.3-30.7% | 0.0380, 0.0345, 0.0326 against 0.04711 | yes |
| B-06 | limit 218.4 nm | 218.4 nm | 0.97 x 225.2 | yes |

## 3. Quotations

All 33 claim texts were matched mechanically: 32 exact. C-05 is split by a page break and was checked by hand (verbatim). Quoted strings in the phase files were matched; unmatched ones are table cells split across lines (B-06, E-04) or a quotation from C-002, checked in that source.

## 4. Consistency

No differences between blocks and synthesis table after the changes below; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The control's absence is stated; the agent's dwells are what the constants give; no conclusion assigns a cause to the 20% | no | severity lowered, Major to Minor | Sec. 6 ("It was not deposited within this study, so that control is missing"); Abstract and Sec. 9 report the offset "on the calibration as given" without a cause, so they stand. Sec. 6 frames the gap as format and software; chamber drift is the review's addition and a same-session control would cover it |
| D-01 | The rule is the agent's own, not offered as a measurement; accuracy is claimed for carbon only; the Ru deficit is reported | partly | severity lowered, Major to Minor | Sec. 8.2 ("model of its own"), Sec. 8.1 (carbon only), Sec. 7.3 ("the remaining deficit of 2.3% was in Ru"); no conclusion rests on the dead time or Ru rate being right, and Sec. 9 describes what the agent did |
| D-04 | The longer Ru dwell raised Γ and the period as expected, inside a band set in advance | no | answered with evidence; verdict and Major kept | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Major despite a stated limitation | Minor | group_B, synthesis | B-02 | no (severity) |
| 2 | D-01 rated Major though no conclusion depends on the model | Minor | group_D, synthesis | D-01 | no (severity) |
| 3 | D-01 omitted that the adhesion layer gave a second Ru dwell | stated; it also disagrees with the rule | group_D, 05, synthesis | D-01 | no |
| 4 | "within 0.6%" for the no-dead-time C fit | 0.9% | group_D, synthesis | D-01 | no |
| 5 | D-04 did not address the authors' reply | added with calculation | group_D, synthesis | D-04 | no |
| 6 | C-009 cited as multi-author | single author; access recorded as full_text | citations, 01, synthesis | F-01 | no |
| 7 | Refs. [12], [13] named without citation entries | C-013, C-014 added; access wording aligned | citations, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012 (standard-practice benchmarks in Phase 5, Topics 4 and 6); C-013 (the note that ref. [12] was not read). No verdict or Major finding rests on them.
