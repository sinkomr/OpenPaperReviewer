# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Jünger et al. 2019 | full_text | error | other (recorded quotation abridged, not verbatim) | quotation replaced; statement unchanged; status corrected |

Valid: C-001, C-003 to C-018 (17 sources). C-004 and C-012 rest on published abstracts, re-read through OpenAlex.

Records: `verify_citations.py` matched all DOI and arXiv entries. It has no record for the Zenodo DOI (C-001); the Zenodo API gave the same title, year and first author.

Other changes to sources. C-018 (Banszerus et al. 2020, ref. [45]) was cited in D-07 and the synthesis as "record checked only" with no table entry; it was opened (arXiv:1911.13176v4), added and confirmed. C-014 and C-015: the recorded quotations did not bear on the field scale they were cited for in B-07; both sources give the critical field of their aluminium (about 20 and 9 mT), and B-07 now says so. C-010: the range in C-09 was widened to roughly 15 to 40, as read from its Fig. 5b.

## 2. Numbers

Recomputed with a new script from the deposited arrays; the notebook was read as text only.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09, I-1 | 0.051 / 0.013 / negative / 0.006 at Gn ≈ 0.15 | 0.0513 / 0.0131 / -0.038 / 0.0058 | zero-bias value minus offset; 4x²/(4-x)² | yes |
| B-09 | raw minimum 0.043 | 0.0432 | minimum over 101 gate points | yes |
| B-09 | ratio 1.0 to 1.5 above 0.5 | 1.03 to 1.53 (0.045), 1.07 to 1.43 (0) | data / model | yes |
| B-09 | 4e2/h model 2.4 to 5 times below, whole range | 2.2 to 5.4 above 0.3; up to 7.5 (0.045) or 22 (0) below | data / (8x²/(8-x)²) | no, corrected |
| B-09 | 0.3 to 1.5 within about 50 % | ratio up to 2.5 near 0.3 with no offset | as above | only above 0.5, corrected |
| D-02, I-4 | four to five times | 3.2 to 6.4 at ±30 to ±60 µV (4.1 to 6.4 at ±45 to ±60); 1.4 to 1.9 with no offset | maximum over gate at each bias | depends on offset, corrected |
| D-03 | 73 µeV for FG2 | 72.9 | (51.7 + 94.0)/2 | yes |
| D-05, I-2 | v = 5.2e4; χ² = 29 and 7 | 5.17e4; 28.9 and 7.0 | weighted fits, six points | yes |
| D-05 | dot only χ² = 3 and 0.1 | 3.0 and 0.1 | weighted fits, three points | yes |
| D-05 | χ² = 69 with FG2 read by the rule | 71 with 73 µeV | as above | no, corrected |
| D-05, I-2 | vF ≈ 7e5 m/s, factor 14 | 7.08e5, 13.6 | ħ√(πn)/m*, n = 5.74e15 × 2.4 m⁻² | yes |
| D-06 | drawn curve about 950 nm; fit 1.0 ± 0.1 µm | curve pixels follow 110 exp(-x/943 nm); fit 1.02 ± 0.12 µm | 400 dpi render; weighted log fit | yes |
| D-07 | 246 nm | 246 nm | ħ√(πn)/eB | yes |
| C-08 | about 300 and 510 nm | 302 and 506 nm | √(4/(DOS × 55 µeV)) | yes |
| B-08 | 0.26 µm², factor 2.6 | 0.258, 2.6 | h/2e / 8 mT | yes |

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 30 of 35 claim texts matched exactly, A-01 matched as words only, B-01, B-08, C-08 and D-08 did not match. These were compared by hand: the differences are symbols, subscripts and line breaks. None of them belongs to a Critical or Major finding. Quotations of the paper added in this phase ("cannot be excluded") were found on p. 6.

## 4. Consistency

Before this phase the blocks, synthesis table and `claims.json` agreed for the claims checked. After the changes, `claims.json` was rebuilt from the blocks and the synthesis table updated for D-07.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | p. 5 allows for excess conductance at low Gn; dropped points are noise (notebook comment); only "reasonable agreement" is claimed | partly | answered with evidence; Major kept, now resting first on the unjustified 2e2/h mode (C-018 shows 4e2/h steps) | — |
| C-06 | lines recur at three transitions (Fig. S11c); slope parallel to the lead edge | yes, in the block and I-3 | none; Major kept | — |
| C-07 | the wording is "consistent with"; levels outlasting the gap are expected for size quantization | yes | none; Major kept: nothing shown is specific to Andreev states, and this is a main conclusion of the resonance analysis. A judgement experts might weigh differently | — |
| D-02 | monotonic decrease from FG1 to FG3, weaker dip at FG4, two methods | yes, but the dot-data factor depended on an offset not stated there | numbers qualified; Major kept: no passage gives a switch-off test at FG3 | — |
| D-05 | wording is "roughly follows"; S7 says the laws cannot be distinguished; dot points alone fit 1/x | partly | answered in I-2; Major kept: neither the poor fit with all six points nor the velocity is stated by the paper | — |
| D-07 | diffusion "cannot be excluded"; S7 says the comparison cannot establish the regime; 250 nm is a likely lower estimate | no | severity lowered Major to Minor | p. 6, "Nevertheless, diffusive contributions cannot be excluded"; SI S7, p. 17-18. The abstract and conclusion make no regime claim, so no conclusion of the paper changes beyond the wording "favors" |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 4e2/h comparison overstated as 2.4 to 5 times across the range; agreement range given as 0.3 to 1.5 | restated; B-09 finding and I-1 reframed around the degeneracy and the offset; notebook's reason for dropping points added | group_B, 05, 06 | B-09 | no |
| 2 | D-07 rated Major although the paper states the caveat | severity Minor; moved from I-2 to the minor points | group_D, 06 | D-07 | verdict no, severity yes |
| 3 | FG3 suppression factor did not say it depends on the 0.1 e2/h offset | qualified | group_D, 06 | D-02 | no |
| 4 | χ² = 69 computed with 72 µeV | 71 | group_D | D-05 | no |
| 5 | "tick labels after 1250 nm are wrong" (2000 and 2250 are right) | restated | group_D, 05, 06 | D-08 | no |
| 6 | critical fields of aluminium presented as comparable gap field scales | restated | group_B, 06, ref_63, ref_64, citations | B-07 | no |
| 7 | C-002 quotation not verbatim; ref. [45] used without an entry | fixed; C-018 added | citations, 06, group_D | C-02, D-07 | no |
| 8 | not noted: the notebook zeroes the Fig. 3f tunneling points by hand outside -10 to +9 mT | added | group_C, 06 | C-04 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as removed or unverified, and none of the replaced statements.

## 7. Outcome

Citation verification: all (every entry in `citations.json` is confirmed or corrected; the drafting phases had recorded partial).
Sources still unverified and the statements that rest on them: none among those the review relies on. References [43], [44] and [46] to [52] of the paper, and most background references, were checked as records only; the synthesis says so and no verdict rests on them. The published versions of sources read as preprints were not opened.
