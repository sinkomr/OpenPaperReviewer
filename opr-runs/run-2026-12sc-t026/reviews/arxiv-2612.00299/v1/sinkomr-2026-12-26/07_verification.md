# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kennard et al. 2026 (read as arXiv:2601.16307v2) | full_text | error | unsupported | patched in place: C-05 had called 589 and 900 meV pulse-tube-off predictions; Table 2 gives them as fitted resolutions. Verdict unchanged |
| C-005 | Simchony et al. 2024 (ref. 25) | metadata | could not open | - | stays unverified; no finding rests on it |
| C-006 | Abele et al. 2026 (ref. 17) and its correction | metadata | could not open (not opened) | - | stays unverified; mentioned only as a notice |

Valid: C-002, C-003, C-004 (3 sources). C-001 as now cited is supported (status corrected). The record lookup (`verify_citations.py`) matched all six records and reported the correction on C-006. C-001 and C-004 supporting passages were read again in the downloaded preprints; the C-004 quotation was replaced by one from its abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fig. 4 values (C-02, C-06, C-07) | seven bins | same | figure re-rendered at 300 dpi and re-read | yes |
| Fig. 7 values (E-05, E-10, E-02) | R, A at f = 0.2, 0.5, 0.64 | same within 0.01-0.02 | embedded image re-read | yes |
| C-06 | rise by factors about 2.1 and 1.5 | 2.12, 1.52 | 0.36/0.17; 0.32/0.21 | yes |
| C-07 | +0.12 and +0.06 | 0.117, 0.058 | 0.284 − 0.167; 0.359 − 0.301 | yes |
| C-02 (new) | 6.02 ± 0.08 against 5.65 ± 0.02 eV | 6.4%, 4σ | inverse-variance means of bins 6-7 and 3-5 | new |
| E-05 | leakage grows 3-4 times | 3.0-4.0 | (0.19-0.24)/(0.05-0.08) | yes |
| E-06 | accepted events up 2.6-2.8 times | 2.56-2.8 | (0.5·A(0.5))/(0.2·A(0.2)) | yes |
| E-10 (new) | same edge region leaks at least 1.9-2.5 times more | 1.9, 2.1, 2.4, 2.5 | (1 − R(0.5)) / [(1 − R(0.2))·0.8/0.5] per curve | new |
| E-02 | p = 0.80 and 0.63 | 0.80, 0.625 | (f − (1−R))/(A − (1−R)) at f = 0.64 | yes |
| C-04 | 5.33 eV below all bins | lowest bin 5.61 | a weighted mean cannot lie below its smallest term | yes |
| C-05 | 3.54 and 3.57 eV give 5.0 eV | 5.03 | √(3.54² + 3.57²) | yes |
| C-12 | 2.0σ and 2.7σ | 1.96, 2.71 | 41/√(6² + 20²); 25/√(6² + 7²) | yes |
| A-04 | about 29 V in 144 h | 28.8 V | 144 × 0.2 | yes |

## 3. Quotations

All claim texts were matched against the paper's text with `build_claims.py`. Those not matched mechanically (B-04, E-02: line breaks and hyphenation at a column or page break) were compared by hand and are verbatim. Page numbers in several registry locations were one higher than the PDF page (A-04, D-03 to D-06, E-01 to E-06, E-08 to E-10) and were corrected.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The outer two bins are worse than the mid-radius ones by far more than the bars | no; the block noted it but judged Unsupported | verdict lowered to Partially Supported, severity to Major, confidence Medium | Fig. 4 middle: bins at r ≈ 5.3 and 6.3 mm against r ≈ 2.4-4.4 mm; a narrower form of the headline claim therefore survives |
| C-03 | The abstract says only "consistent with"; the raised bins are on the corner side, where the holder touches | partly | answered with evidence; Blocked-by C-02 removed, since it fails on its own | — |
| C-06 | The central dip is heating (V.A.1); "bulk" excludes it | partly | answered with evidence | — |
| C-07 | Trapping is higher near the edges, as written | partly | answered; verdict and severity kept | — |
| C-08 | Sec. VII hedges ("likely due to"); dicing damage is a common explanation | yes (no measurement bears on it) | none | — |
| B-04 | Figs. 2 and 14 agree closely | yes (tuned per bias, shifted; Fig. 15 re-read, 50 V maps differ) | none | — |
| D-01 | App. C already says it is an inner/outer estimator | yes; the abstract's event-by-event wording does not carry that limit | none | — |
| E-02 | App. C defines the ML operating points; weighting may differ | no | answered with evidence in the E-02 block and I-4 | — |
| E-05 | "Constant" means the cuts agree with one another | yes (the sentence says each efficiency stays constant out to 50%) | none | — |
| E-10 | The statement is about edge-localized backgrounds, where the outer region may still be rejected | partly | answered with a bound from the paper's own curves | — |
| E-06 | "In this example", it is about passage fraction | yes | none | — |
| E-07 | Sec. VII does give an optimization rule | no; the block said no objective was defined | block and I-5 corrected; verdict and severity kept, since no exposure is maximized or computed | — |
| E-08 | Labelled positions replace estimates from known bulk events | yes (face illumination only) | none | — |

Severities of the other Critical and Major findings were re-rated on the rubric's tests and kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 judged Unsupported although a narrower form holds | Partially Supported, Major, Medium; I-1, summary and tables rewritten | group_C.md, 06_synthesis.md, 05_methods.md | C-02, C-03 | yes (C-02) |
| 2 | C-01 spread included the outer bins that C-02 finds worse | stated as ±3% inside r ≈ 4.5 mm | group_C.md, 06_synthesis.md | C-01 | no |
| 3 | Ref. 1 resolutions described as predictions | described as fitted values | group_C.md, citations.json | C-05 | no |
| 4 | "No objective function is defined" overlooked the rule in Sec. VII | restated | group_E.md, 06_synthesis.md | E-07 | no |
| 5 | E-02 said the paper states no definition for the ML points | App. C definition added | group_E.md, 06_synthesis.md | E-02 | no |
| 6 | E-10 left the fixed-region leakage open | bound added | group_E.md, 06_synthesis.md | E-10 | no |
| 7 | Registry page numbers | corrected | 02_claims_registry.md, group_A.md | A-04, D-03 to D-06, E-01 to E-06, E-08 to E-10 | no |
| 8 | Refs. 25 and 17 mentioned but not in the citations table | C-005, C-006 added as unverified | citations.json, 06_synthesis.md | C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its wrong form (the earlier "predictions" wording of C-001 is gone).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. 25) and C-006 (ref. 17 and its correction). No verdict or finding rests on either.
