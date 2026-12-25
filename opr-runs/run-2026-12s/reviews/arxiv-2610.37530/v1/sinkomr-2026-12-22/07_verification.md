# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Bégon-Lours et al. 2024 ([9]) | abstract | error | unsupported | patched: removed for "[9] data are replotted from earlier work" (D-05), for WOx interlayers (B-01) and for the electrodes of [9] (B-02) |
| C-004 | Broyles et al., arXiv:2608.23430 | full_text (local copy of the file fetched in this run) | error | unsupported | patched: synthesis I-1 cites it for area scaling only; the Merz-kinetics remark is now the review's judgement |
| C-012 | Yang et al. ([16]) | metadata | could not open | — | stays unverified; no finding rests on it |
| C-018 | Wang et al. ([11]) | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-002, C-003, C-005 to C-011, C-013 to C-017, C-019 (15 sources). The recorded quotation of every source with one was matched mechanically: against a freshly fetched OpenAlex abstract, or against the full-text copy for C-002, C-004 and C-006. The passages behind Major findings (C-002, C-004, C-006) were read around the point cited. Record lookup: all 19 identifiers resolve; the one mismatch flagged (C-007) is the family-name form "Hyuk Park" for "M. H. Park", not an error. The published correction of ref. [2], noted in Phase 1, was confirmed in the Crossref record (10.1038/s41565-020-0756-8 corrects 10.1038/s41565-020-0655-z).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, 450 °C, 5-95 % (pot., dep.) | 0.10, 0.20 | 0.095, 0.203 | vector points of Fig. 6(a); max distance from the end-to-end line / rise | yes |
| D-07, 500 °C, 5-95 % | 0.18, 0.18 | 0.155, 0.242 | same | no; corrected to 0.16, 0.24 |
| D-07, full ramps (added) | — | 0.59, 0.48 (450); 0.40, 0.28 (500) | same, no trimming | added |
| D-07, trim 1 / 2 / 10 % (added) | — | 450: 0.18/0.31, 0.14/0.28, 0.10/0.13; 500: 0.23/0.27, 0.19/0.24, 0.08/0.15 | same | finding robust |
| D-05, 10-90 % widths | 0.40/0.32, 0.52/0.62 V | 0.39/0.31, 0.53/0.60 V | vector points | yes, to ±0.02 V |
| D-06, half-height midpoints | −0.46, −0.21 V | −0.47, −0.22 V | (−1.255+0.321)/2; (−0.900+0.468)/2 | yes |
| E-02 | 13.0 points | 13.0 | 82.0 − 69.0 | yes |
| A-05 | 13-14 % | 13.4, 14.4 % | (84−97)/97; (83−97)/97 | yes |
| A-06 | 30-40 pA | 3-4e-11 A | read again from Fig. 2 | yes |
| D-01 | −1.95 V peak, about −3 V sweep | same | read again from Fig. 5(a) | yes |
| C-02 | 17.9, 14.7 µC/cm² | 17.9, 14.7 | 21.5/1.2e6 and 17.6/1.2e6 (areas not re-integrated) | yes |
| C-06 | −0.49, −0.40, −0.41, −0.40 V | −0.49, −0.395, −0.405, −0.40 V | means of the peak positions | yes |

## 3. Quotations

All 33 claim texts were matched against several extractions of the PDF (raw, default, and column by column). 32 matched. E-01 is split by a page break and figure text ("It allows the neural / network to exhibit…") and was checked by hand: verbatim. Quoted strings in the scrutiny files and synthesis were matched the same way; the ones not found are from the abstract of [9], Fig. 5(b) axis labels, or not quotations.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the corrections; verdict, severity and confidence in it agree with the blocks and Appendix A (no problem reported by `build_claims.py`).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | PUND is specific to switchable charge; the other two observations are consistent with it; Sec. III-C hedges | partly | answered in the block; stays Major (one PUND device, no phase data, "three independent observations") | — |
| C-05 | The sentence already says "likely paired with charge trapping and ionic redistribution" | yes | stays Major: the share is not measured and the title and Summary do not carry the hedge | — |
| D-01 | "Is achieved" is an existence statement; the pulse width and its effect are shown in the body | no | verdict lowered to Supported, severity Major → none; kept as a note | Sec. III-B and III-D (500 µs pulses); Fig. 5(a) with caption (500 ns to 500 µs). The claim holds as written for the conditions the paper reports |
| D-07 | Full ramp from 0 V, each branch scaled to its first and last pulse, is a legitimate definition | partly | answered with evidence from the vector data; stays Major | — |
| E-02 | Equal noise is a declared design choice and the claim concerns simulation | partly | answered in the block; stays Major through the window dependence | — |
| E-03 | MP-SGD equality is reported and Sec. III-D says "can significantly impact" | partly | answered in the block; stays Major: the Summary drops the scope | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 rated Partially Supported / Major although the paper states the condition | Supported; Major finding I-2 removed, later finding renumbered; note added to the minor points | group_D, 06_synthesis, claims.json | D-01 | yes |
| 2 | 500 °C trimmed-window deviations (0.18, 0.18) wrong | 0.16, 0.24; other trim levels added | group_D, 06_synthesis | D-07, E-02 | no |
| 3 | Not noted: 500 °C curves have about 0.1 V spacing to ±1.25 V against the stated 25 mV and ±1.2 V | note added | group_D, 05_methods, 06_synthesis | D-07, D-08 | no |
| 4 | C-001 cited for statements its abstract does not contain | see Sources | group_B, group_D, citations.json | B-01, B-02, D-05 | no |
| 5 | C-004 cited for Merz-compatible kinetics | see Sources | 06_synthesis, citations.json | C-04 | no |
| 6 | Synthesis §6 said [18] supports its use; its note says in part | moved to "in part" | 06_synthesis | F-03 | no |
| 7 | Defence-pass replies not recorded in blocks | added | group_C, group_D, group_E | C-04, C-05, D-07, E-02, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 ([16]) and C-018 ([11]), only in the assessment of the paper's references; no verdict or finding rests on them.

Final counts: 33 claims; 13 Supported, 13 Partially Supported, 0 Unsupported, 2 Contradicted, 5 Cannot Evaluate; severity 0 Critical, 5 Major, 15 Minor, 0 Cosmetic, 13 none.
