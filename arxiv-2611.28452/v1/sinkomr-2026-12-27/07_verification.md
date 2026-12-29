# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the writing context)
Web access: yes, with some hosts blocked by the network proxy

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Delmas et al. 1980 | metadata | could not open | | kept, unverified; only a Cosmetic claim (E-02) touches it |
| C-009 | Li et al. 2026 | metadata | could not open | | kept, unverified; B-14 judged on the paper |
| C-010 | Zou et al. 2025 | metadata | could not open | | kept, unverified; B-14 judged on the paper |
| C-014 | Cui et al. 2011 | metadata | could not open | | added: cited in B-13 but missing from the table |
| C-015 | Ma et al. 2022 | metadata | could not open | | added: cited in B-13 but missing from the table |

Valid: C-001 to C-007, C-011 to C-013 (10 sources). Abstracts of C-001, C-002 and C-007 were re-read in this phase; for C-004 the passages in the local accepted manuscript were re-read; the others rest on the recorded quotations. No source error found. Records: `verify_citations.py` matched all 13 original entries; C-014 and C-015 match in the Phase 1 record check of the paper's references (refs. 36, 37). No search for open copies of refs. [36], [37] was logged or made: nothing rated above Minor rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-03 | rank correlation 0.37 | 0.371 | Spearman on six (iCOHP, hull) pairs from Tables S1, S3 | yes |
| I-1 | hull and iCOHP table | as Tables S1, S3 | direct comparison | yes |
| B-07 (added here) | more than 200 / 600 pairs | 240 / 665 | (2 − 0.08)/0.008; (5.4 − 0.08)/0.008 | yes |
| C-02 | 10.3, 11.85 eV | 10.30, 11.85 | 1.85 + 8.45; 3.4 + 8.45 | yes |
| C-03 | about 13.4 eV | 13.35 | 4.9 + 8.45 | yes |
| C-02 | 527.7-528.6 eV | 527.7-528.6 | emission minus deep-state energy, six cations | yes |
| C-01 | offsets 6.9, 7.0, 6.0 eV | 6.9, 7.0, 5.95 | 10.2 − 3.3; 11.85 − 4.85; 11.9 − 5.95 | yes |
| B-10 | Sb share about 5 % | 4.5 % | 0.089 / 2 | yes |
| D-03 | 5.8-8.4 eV | consistent | Fig. S7 peaks re-read | yes |

Figures re-read for Major findings: Fig. 2, Fig. 3, Fig. S7.

## 3. Quotations

All 36 claim texts were matched against the paper's plain text: 32 exact, D-05 as words only, B-12, D-01 and D-04 not found by the script. Those four were checked by a letters-only match: B-12 and D-01 are verbatim (hyphenation); D-05 is verbatim apart from the marked ellipsis; D-04 is verbatim but split by the page break and Fig. 4 caption.

## 4. Consistency

No difference between blocks and claims.json after rebuilding. The synthesis table was updated for the six changed claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Critical) | p-block substitutes are "all more stable than LFVO", and Sb-O survives charging | partly | answered with evidence: one d-block case, different compositions, no trend with bond strength | — |
| B-04 (Critical) | Sb-O bond and local Sb structure persist on charging (computed and EXAFS) | yes | none | — |
| E-01 (Critical) | the p-block state is shown across six cations | yes (first half established, stabilizing role not) | none | — |
| A-05 (Major) | "state" means the a1g split-off state discussed just before; the caption says "no comparable V-O bonding state" | partly | verdict lowered to Partially Supported; severity lowered to Minor | Fig. 2 caption and Sec. II.A paragraph before the sentence: the Sb-V contrast survives as absence of a split-off state |
| B-07 (Major) | Fig. 2b and Table S1 show O-O bonding essentially unchanged; a bonded pair would move the mean iCOHP | no; the block treated the mean as able to hide it | verdict lowered to Partially Supported; severity lowered to Minor | Sec. II.B (pCOHP sentence), Fig. 2b, Table S1: mean iCOHP −0.076 to −0.084 eV; what stays open is a search for dimerized minima |
| B-09 (Major) | offered only as "We suggest" | yes | none: Sec. III states the scaffolding role without the hedge | — |
| B-11 (Major) | offered as "We interpret" | yes | none: Sec. III states the charge channel without the hedge | — |
| B-12 (Major) | recent direct work, including [20], has replaced the anionic-redox reading | no | severity lowered to Minor | Sec. I, "Recent work has challenged this framework" [20–22]: the premise rests on a later direct study; a discussion of [7] is owed, no conclusion changes because of it |
| C-01 (Major) | measured feature is suppressed by lifetime broadening; positions agree | partly | answered in the block; kept | — |
| D-02 (Major) | feature is strongest at Fe-O resonances, which the screen uses; Fig. S7 caption says the same | partly | verdict lowered to Partially Supported; severity lowered to Minor | Sec. II.D, "As previously discussed for LFSO", Fig. 4b, Fig. S7 caption: screening survives on Fe-O resonances |
| D-04 (Major) | the highlighted candidates Ge and Sn are within 5 meV/atom; Table S3 gives all values | no | severity lowered to Minor; verdict stays Contradicted | Sec. II.D following sentence and Table S3: the family claim does not need Pb or "all" |
| D-06 (Major) | presented as "pointing to" a family | yes | none (headline rule) | — |
| D-07 (Major) | offered as a proposal | yes | none: reversibility is asserted without any charged-state result | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 said a few strong pairs could hide in the mean and that O-O bonding was visibly larger | arithmetic and Fig. 2b do not support this | group_A, synthesis | A-04 | yes: Partially Supported (Minor) to Supported |
| 2 | A-05 rated on the sentence out of context | defence added | group_A, synthesis | A-05 | yes: Contradicted/Major to Partially Supported/Minor |
| 3 | B-07 ignored the mean iCOHP | added | group_B, synthesis, 05_methods | B-07 | yes: Unsupported/Major to Partially Supported/Minor |
| 4 | B-12 severity | re-rated | group_B, synthesis | B-12 | severity Major to Minor |
| 5 | D-02 ignored the Fe-O qualification; Bi's high-energy peak called barely visible | corrected | group_D, synthesis | D-02 | yes: Unsupported/Major to Partially Supported/Minor |
| 6 | D-04 severity | re-rated | group_D, synthesis | D-04 | severity Major to Minor |
| 7 | C-01 said the stated offset range does not cover the third feature; it is within reading error | reworded | group_C | C-01 | no |
| 8 | B-03 did not answer the substitutes-below-LFVO reply | answered | group_B, synthesis | B-03 | no |
| 9 | refs. [36], [37] not in the citations table | added as C-014, C-015 | citations.json, group_B, synthesis | B-13 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the note that [29] is a notation source, E-02); C-009, C-010 (what refs. [34], [35] report, B-14); C-014, C-015 (topics of refs. [36], [37], B-13). No Critical severity or Contradicted verdict rests on them. Critical findings use C-001 and C-002 at abstract level alongside the paper's own tables.
