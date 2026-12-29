# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Pappas et al. 2024 | full_text (arXiv v4; supplement not opened) | error | other: C-03 called its junctions "Manhattan/Dolan-type", which the text read does not say | patched C-03; argument unchanged |
| C-002 | Kennedy et al. 2025 | full_text (arXiv v3) | error | other: A-01 gave the drive as about 10²–10⁴ Hz; the source confines it to 1 kHz and below and also uses 103 Hz | patched A-01; verdict unchanged |
| C-005 | Zeng et al. 2015 | full_text (arXiv) | error | unsupported: B-06 cited it for "thinnest spots set breakdown"; it discusses tunnelling, not breakdown | reworded as the reviewer's inference |

Valid: C-003, C-004, C-006 (3 sources). Records of all six matched by `verify_citations.py`. C-001, C-003, C-004 and C-005 were downloaded again and the arXiv page of C-006 fetched; C-002 was read in the copy saved in the work folder by the run. Each quotation was matched against the source text. The three sources in the table are recorded as corrected.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | 19.8, 16.5, 16.6, 14.6 %; spread 5.2 | same | 19.8 − 14.6 = 5.2; values checked on Figs. 2b, 3a, 4a, 4c at 300 dpi | yes |
| A-05 | aspect-ratio range 4.4 points | 4.4 | 18.5 − 14.1 | yes |
| B-05 | p = 0.2 and 0.47 | 0.20, 0.47 | two-sided Fisher test, 3/8 and 2/8 against 0/8 | yes |
| B-05 | about 26 junctions; probability of order 10⁻¹⁰ | 26 points; 2.7 × 10⁻¹⁰ | points counted on Fig. 2a; (3/7)^26 | yes |
| B-05 | 57 % and 100 % at 1.10 V | same | read on Fig. 3b | yes |
| B-06 | RN 8.1 and 9.9 kΩ | same | read on Figs. 2a, 4c | yes |
| B-01 | activation energies 0.7, 0.55, 0.50 eV | 0.73, 0.55, 0.50 | k ln(r₂/r₁)/(1/T₁ − 1/T₂) | yes |
| C-01 | a + b/L, about 6 % + 13 %·µm/L | 6.9 + 13.0/L | least squares on the nine points of Fig. 4a | yes (approximate) |
| C-03 | edge term predicts stronger dependence below 1 µm | 33 % at 0.5 µm, 50 % at 0.3 µm | same fit, extrapolated | yes |
| A-02 | about ±4 % | ±4.1 % | (8.34 − 7.69)/2 / 8.015 | yes |

## 3. Quotations

All 24 claim texts were compared with `paper.txt`: 21 exact, 1 (A-01) matching apart from numbers and symbols, 2 (B-05, C-03) not found mechanically because they run across a page break. All three were checked by hand and are verbatim.

## 4. Consistency

No differences between scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The claim is about variations within sweeps, which are smooth and much larger than their scatter; the review itself accepts those trends | no | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | Figs. 4a and 4c, p. 5: smooth dependences within one series. Every trend conclusion stands; only the transfer of absolute values between series is not shown, which is a caveat |
| B-05 | Different heat history explains the Fig. 2a comparison; onsets are ordered | yes (B-05 alternatives) | none: without counts the trend is still not established | — |
| B-06 | Thicker barriers with exposure are established, and the supplement gives Jc against exposure | partly | answered in the block and synthesis; kept (headline claim holding in a narrower form is Major) | — |
| C-03 | The claim is a comparison with published sub-micron results obtained with the same protocol | yes (C-03) | none: process differs as well as size | — |
| C-07 | The text says "primarily" and admits unclarified mechanisms (p. 4) | yes (C-07) | none: the conclusion still states the role as unveiled, and neither sidewall is measured | — |
| C-08 | The geometry follows from shadow evaporation; supplement covers fabrication geometry | yes (C-07, C-08) | none: interface quality is not shown by geometry, and the headline explanation rests on it | — |
| D-04 | Abstract and conclusion use "will contribute" and "may contribute" | no | answered in the block; kept, since p. 5 states a framework for precise control | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 rated on cross-series differences alone | Partially Supported, Minor; main problem I-1 moved to the minor points, other issues renumbered I-1 to I-5 | 03_scrutiny/group_A.md, 06_synthesis.md | A-05 | yes |
| 2 | A-05, B-01 and the extraction said the pulse number was not stated for Fig. 2b; p. 2 gives 20 groups of 10 as the general protocol | reworded | 00_extraction.md, 03_scrutiny/group_A.md, group_B.md | A-05, B-01 | no (part of 1) |
| 3 | Drive frequency of C-002 | about 100 Hz to 1 kHz | 03_scrutiny/group_A.md | A-01 | no |
| 4 | Breakdown attributed to C-005 | marked as the reviewer's inference | 03_scrutiny/group_B.md | B-06 | no |
| 5 | Junction type attributed to C-001 | replaced by what the source says (intrinsic Si substrate, other process) | 03_scrutiny/group_C.md | C-03 | no |
| 6 | Authors' replies for B-06 and D-04 missing | added | 03_scrutiny/group_B.md, group_D.md, 06_synthesis.md | B-06, D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a corrected statement. No source was removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The supplement of C-001 and the paper's own supplement were not opened (C-02 and C-06 remain Cannot Evaluate). C-006 was read at abstract level only.
