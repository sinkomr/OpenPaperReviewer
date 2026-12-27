# Verification log

Done in a fresh context: yes (separate agent with the phase files and outputs, not the reasoning)
Web access: yes (source files already fetched into the work folder in this run were opened; record lookups run with `verify_citations.py`)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). All seven records match. Each quotation was found in the opened text (C-003 by hand, because two-column layout breaks a text match). The C-004 quotation in `04_references/ref_12.md` ended mid-word and was completed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | fluences 3.9 times too high for the flux | 3.9 | 10^12 × 3600 = 3.6e15 against 1.4e16; 8.4e17 / 216000 = 3.9e12 | yes |
| C-04, C-05, I-1 | background supplies ~55% at H2 1/e time | 54% (data) | 470/870 = 0.54 | yes (restated as 54%) |
| C-05, synthesis | background "at least as large" as the dipolar term | comparable, not larger in the simulation | Fig. 8b: at 410 ns, (410/1310)^0.53 = 0.54 interaction, 410/850 = 0.48 nuclear | no: reworded |
| C-04, I-1 | background-removed exponent ~0.3 | 0.31 (200–1000 ns), 0.44 (100–500 ns) | (t/470)^0.69 − t/870 at the window ends | partly: window dependence added |
| Fig. 8b values | 1.31 µs, 0.53; 0.41 µs, 0.83 | same | read at 300 dpi | yes |
| E-03, I-3 | H2/H3 at 1 µs ≈ 4; intrinsic ≈ 1.7 | 4.0; 1.7–1.8 | 0.18/0.045; 0.58/0.34 (Figs. 3d, 17) | yes |
| E-03 | extrinsic factors 0.34, 0.13 | 0.34, 0.13 | 0.2/0.58; 0.045/0.34 | yes |
| E-03, I-3 | H3 spin-lock factor ~0.23 at 1 µs | ~0.25 | Fig. 16 at 300 dpi | no: corrected |
| E-02 | L3 C^ZZ ~0.2, H3 ~0.045 at 1 µs | same | Figs. 13, 14b | yes; spin-lock envelopes ~0.68 and ~0.25 (Fig. 16) added |
| B-03 | M2 gap about 5 standard errors | 5.5 | (0.83 − 0.61)/0.04 | yes |
| B-05 | 2.44 GHz; −3.0 GHz | same | 3.48 − 28 × 0.037; 3.48 − 176 × 0.037 | yes |
| C-09 | DROID extension 1.8-fold | 1.76 | 683/388 | yes |

## 3. Quotations

All 37 claim texts were matched against `paper_raw.txt`: 25 exact, 4 as words only (A-04, C-01, C-05, F-03), 8 not found (A-03, B-03, C-03, C-06, D-05, E-01, E-06, F-04). The 12 non-exact ones were compared by hand; each differs only through line-end hyphens, symbols, page breaks or column artefacts. No claim text was changed. The main paper quotations in the Major blocks and the passages cited for the lowerings were checked in the text.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py`. After the severity changes, the synthesis table and blocks agree for B-03 and C-06. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The claim only says nuclear dynamics "can also" limit, the text calls it a possible explanation, and the failure of the saturation diagnostic is shown by DROID whatever the mechanism. | partly | severity lowered Major → Minor | p.2–3 ("can also limit", "providing a possible explanation") and Supp. Sec. II.B, Fig. 2c–e: the conclusion that saturation is not diagnostic is measured, so it stands with a caveat on the mechanism. The 850 ns background used elsewhere is measured in L2, L3 and M2. |
| C-04 | Only H2 is sub-exponential, at the same fluence as the exponential H3; an exponential background cannot make a decay stretched, so a 2D interaction term is present. | partly (C-03 Supported) | none | Fig. 8b and Supp. Sec. IV support a sizeable interaction term, not the match of the raw exponent to 2/3. |
| C-05 | Fig. 8b and Supp. Sec. IV say both processes matter, and the interaction term is slightly the larger at the 1/e time. | partly | answered with evidence; "at least as large" removed; severity kept | Supp. Sec. IV states the background is "not negligible" even here; the abstract's "dominated" goes beyond that, so the caveat does not reduce the finding to Minor. |
| C-06 | The paper does not rest the regime on saturation; all swept samples saturate in 8–16 ns, and H2 and H3 are far below 850 ns. | no | severity lowered Major → Minor | p.3 (the decay profile is used "To distinguish these possibilities") and Supp. Sec. II.A, Fig. 1: the observation that dense samples are below the nuclear limit stands with the missing sweep noted; DROID and sweep remain under C-04. |
| E-02 | The paper does not rely on the hierarchy alone: L3 fixes the extrinsic model, and H3 C^ZZ follows C1·C2·C3 with C2 measured (Supp. Sec. VI.C, Fig. 14b). | partly | answered with evidence; verdict and severity kept | The no-interaction curve for H3 is not shown, C^XX departs from the model (E-04), and the H3–L3 gap is largely expected from H3's lower envelope. The paper therefore lacks the evidence that sizes the transport part. A judgement call (confidence Medium). |
| E-03 | Fig. 3d model curves include extrinsic effects and match both samples; Fig. 17 shows slower intrinsic 2D transport. | partly | none | The envelope used for H2 is not stated and no H2 spin-lock data are shown; the intrinsic ratio is about half the measured one. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said H2 extraction coefficients are not given; Supp. Sec. VI.C.3 says H2 uses H3's, Eqs. (66), (68). | Reworded everywhere. | group_D, group_E, 00, 05, 06 | D-05, E-03 | no |
| 2 | "Nuclear background at least as large as the dipolar term" is not true of the paper's simulation. | "Comparable, about half each". | group_C, 06 | C-04, C-05 | no |
| 3 | Effective exponent 0.3 given without its window dependence. | 0.3–0.45. | group_C, 06 | C-04 | no |
| 4 | H3 < L3 in C^ZZ was taken to show interaction decay; envelopes differ. | Reworded. | group_E, 06 | E-02 | no |
| 5 | Spin-lock factor 0.23. | ~0.25. | group_E, 00, 05, 06 | E-03 | no |
| 6 | B-03 severity. | Major → Minor; finding I-2 moved to minor points, others renumbered. | group_B, 06 | B-03 | severity only |
| 7 | C-06 severity. | Major → Minor. | group_C, 06 | C-06 | severity only |
| 8 | C-004 quotation ended mid-word. | Completed. | ref_12, citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
Severity after verification: 0 Critical, 4 Major (C-04, C-05, E-02, E-03), 18 Minor, 2 Cosmetic.
