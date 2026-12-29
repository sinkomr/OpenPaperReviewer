# Verification log

Done in a fresh context: yes (Phase 7 was done by a separate agent that had the phase files but not the reasoning that produced them)
Web access: yes (record lookups with `verify_citations.py`; source texts were checked against the copies downloaded earlier in this run, not fetched again)

## 1. Sources

`verify_citations.py`: 8 records match, 1 reported mismatch (C-003: the record lists individual authors, the reference gives the collaboration name; not an error). All 9 recorded quotations were found in the source copies.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Simons Observatory Collaboration 2019 | full_text (arXiv:1808.07445v2) | valid record; the 70%/80% values were not found in this copy | none | stays unverified; no verdict rests on their absence |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources). Silva-Feaver 2023 (thesis) is the paper's reference, not opened, and supports no statement of the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Fig. 9 totals | 62,190 designed, 50,620 measured, 81.4% | 62,191, 50,620, 81.39% | PDF page 12 converted to SVG; line heights mapped with the y ticks | yes |
| C-01 | 93.1%, 86.3% | 60,949/65,471 = 93.09%; 55,630/64,480 = 86.28% | same | yes |
| C-02 | omitted module is UHF | yes | MF line matches 24 × 1,756 (implied 44,351 and 42,155 against 24 × 1,848 = 44,352 and 24 × 1,756 = 42,144); UHF matches 11 modules | yes |
| C-02 | 62,192; 60,908 | same | 35 × 1,756 + 3 × 244; 35 × 1,720 + 708 | yes |
| C-02 | 79.2% | 79.16% | 50,620 / 63,948 | yes |
| C-02 | 83.1% | 83.11%; lower bound 81.0% | 50,620/60,908; (50,620 − 1,284)/60,908 | yes; bound added |
| C-02 | 39-module optical range (added) | 78.8 to 80.8% | (49,336 to 50,620)/62,628 | added |
| E-05 | 68.1 is 5% above 65 | 4.8% | 68.1/65 | yes |
| E-05 | (added) noise increase | 8.7%; limit of 10% at 73 | sqrt(1 + (68.1/160)²) − 1; 160 × sqrt(1.1² − 1) = 73.3 | added |
| E-05 | T or R_N wrong by about 30% | +31% in T | Johnson term 36 → 41.3 pA/√Hz needed | yes |
| E-02 | knees 0.18, 0.13 Hz | 0.177, 0.126 | from the fit labels | yes |
| D-01 | 2.5×, 3.8× | 2.50, 3.80 | fit labels at 0.01 Hz | yes |
| D-01 | floor 0.64 | 0.63 to 0.64 | simulation script rerun | yes |
| D-03, D-04 | 0.11 mHz, 3.4 mHz; 900, 30 | 0.112, 3.36 mHz; 893, 30 | fit labels; 0.1 Hz / knee | yes |

## 3. Quotations

All 34 claim texts were matched by `build_claims.py` against the paper's text: 32 exact. A-01 and A-02 were not matched and were found by eye in the abstract and §3 (line breaks). The new A-04 text matches exactly. Passages in §5.3, §6.1, §6.2, §6.3 and §7 that the Major findings rest on were read in the text.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the changes below; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | §6.1 says "of TES detectors" and discloses the omitted module; dark channels are about 2% and cannot move the fraction much | partly: the size of the dark-channel effect was not given | verdict and severity kept; bounds added; confidence High → Medium | — (§6.1 answers the dark-channel point, but the abstract and §7 drop the module qualification) |
| C-03 (Major) | §6.1 states the definition and the omission; an earlier study of the system used the same definition against the same targets | partly | kept; the C-004 usage added | — (the 80% goal is not cleared securely with the omitted module counted) |
| E-05 (Major) | The paper prints both 68.1 and 65; the target exists to protect map noise, and readout is percent-level; the source of 65 allows 10% on detector noise, which 68.1 meets | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | §6.3.2 and Fig. 13: the target is derived from map-noise specifications, and readout is a percent-level part of on-sky noise; McCarrick et al. Sec. 4 puts the budget at about 73 pA/√Hz at design detector noise. The excess and missing uncertainty remain as a minor point in the synthesis |
| F-04 (Major) | §7 rests "key benchmarks" on transitions, bias-line noise and readout contribution, all of which hold; the baseline yield is cleared however counted | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | §7 and §6.1: 79% or more exceeds the 70% baseline; Fig. 13 for noise. The 80% goal and the abstract's figures are judged under C-02 and C-03 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 65 pA/√Hz was treated as the whole requirement; McCarrick et al. Sec. 4 gives a noise budget that 68.1 meets | E-05 rejudged; finding I-2 removed and replaced by a minor point; headline table and summary rewritten | group_E, group_F, ref_2, 05_methods, 06_synthesis | E-05, F-04 | yes, both |
| 2 | E-02 said the open-SQUID knees are above the 0.1 Hz requirement as if that missed it; the knee is relative to a white level half the required one | absolute levels at 0.1 Hz added (57 and 55 against about 92 pA/√Hz) | group_E | E-02, E-05 | no |
| 3 | The effect of dark channels was left open-ended ("the paper does not let a reader decide") | bounded: 81.0 to 83.1% on 38 modules, 78.8 to 80.8% on 39 | group_C, 06_synthesis | C-02, C-03 | no (confidence of C-02 lowered) |
| 4 | A-04 was "Contradicted" for a sentence (the figure shows attenuators and amplifiers) that is true | the claim judged is now the printed label "4 x ATCA crates", which §4 contradicts | 02_claims_registry, group_A | A-04 | no (claim text changed) |
| 5 | Comparison of targets omitted that C-004 uses the same yield definition against them | added | group_C, 06_synthesis, citations.json, ref_4 | C-03 | no |
| 6 | E-06 literature omitted that C-005 reports a large Q drop with noise increase in another design | added | group_E | E-06 | no |

Final sweep: no source is marked as an error, so none remains in use in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Simons Observatory Collaboration 2019): that the paper's 70% and 80% criteria and the multipole coverage come from that work. The same two percentages appear in C-004 and C-006, which were opened. All sources were read as arXiv versions.
