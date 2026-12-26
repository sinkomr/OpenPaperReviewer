# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Every outside source cited in phases 1–6 has an entry in `citations.json` (C-001 to C-012). Records: 12 of 12 match (`verify_citations.py`). Quotations: each was found in text extracted from the copy read in Phase 4 (C-012: all but a fragment containing typeset orbital labels, checked by eye). Sources behind Major findings and Contradicted verdicts (C-002, C-004, C-005, and for numbers C-001, C-006) were opened; for [14] and [15] the relevant sections were read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Yang, Zhang, Zhang 2023 (preprint) | full_text | error | unsupported | statement rewritten, E-02 re-judged |

Valid: C-001, C-002, C-003, C-005 to C-012 (11 sources). Published versions of sources read as preprints were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, Topic 2 | FWHM 6.15 / 7.50 eV | 6.15 / 7.50 | `shape.py` rerun on `dig.npz`; re-digitising the raster reproduces `dig.npz` exactly | yes |
| B-03 | difference 1.35 ± 0.40 eV | 1.35 ± 0.39–0.40 | resampling; leave-one-out 1.20–1.65 | yes |
| B-03 | permutation p about 3% | 0.030–0.033 | `null.py` (200 shuffles) and 2 × 10,000 shuffles | yes |
| B-03 | common-shape simulation 0.0 ± 0.2 eV | −0.00 ± 0.21 | `null.py` | yes |
| C-04 | 0.940 ± 0.055; 0.84 ± 0.05; 0.78 ± 0.06; 0.67 ± 0.06 | same | `shape.py` | yes, but the table omitted the common-shape ratios with a baseline (1.04–1.05) |
| C-04, I-1 | range 0.67–0.84 | 0.80–0.85 without baseline; 0.43–0.82 with constant baseline | group limits 20–35° / 55–75°, six energy windows, unweighted sums, leave-one-out, global two-component fit (0.83; with baseline 0.73) | no: 0.67 is one window-dependent value |
| E-02 | [15] ratio 0.67–0.77 | 0.667–0.769 | 1/1.5 and 1/1.3 | yes |
| E-02 | [14] ratio near 2/3 | (1+δd)/(1.5−δd), δd not given | 0.79 at δd = 0.1, 0.92 at 0.2 | no |
| C-02 | contrast 0.73 for 2/3; 0.95 for 0.94 | 0.727; 0.954 | 4r/(r+3) | yes |
| C-05 | 3.6σ above 2/3 | 3.6 | (0.840 − 0.667)/0.048 | yes |
| D-11 | 0.90–0.95; 0.73; 0.50 | 0.901–0.955; 0.732; 0.503 | n = 2 − h | yes |
| D-08 | 0.58; 0.2 | 0.58; 0.2 | 1.08 − 0.5; 1.2 − 1.0 | yes |

## 3. Quotations

All 31 registry claim texts were matched against the paper's raw text by `build_claims.py`: 18 exact, 9 ignoring numbers and symbols, 4 not found (D-02, D-11, E-03, E-05). These were compared by a character diff: differences are glyphs, hyphenation, a page number or a figure caption inside the sentence. The diff also showed that B-01 had dropped a doubled word the paper prints ("it can can be used"); it is restored. The p. 5 sentence behind E-02 was read in context: "the latter estimate" is the equal-occupation ratio of 1.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for E-02. No other mismatch was reported by the validator.

## 5. Defence pass

Each severity was re-rated on the rubric's tests; all stay Major.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The width is data-determined; its sensitivity comes from the La tail and background (SM 4), not from direction | partly | answered with evidence: reply added; reanalysis range narrowed | — |
| C-02 | Raw ratios near z and x are equal (0.45, 0.45; p. 2) | yes: they rest on the same fixed-width areas | none | — |
| C-04 | All Table S2 variants span 0.93–1.02 | yes: none lets the shape depend on direction | wording of reanalysis corrected | — |
| C-05 | Above 2/3 in every variant, including widths 4–7 eV | yes; review now says it stays above 2/3 without a baseline | wording softened | — |
| D-04 | The text says "suggests", and DMFT and EELS support charge transfer | yes | none | — |
| D-05 | Framed "In this picture" | yes | none | — |
| D-06 | 0.94 ± 0.06 is within 1σ of 1 | yes: holds only for a common shape | wording of summary corrected | — |
| D-11 | The bound covers the width variation shown (p. 5) | yes | range corrected | — |
| E-01 | Holes in both orbitals are shown robustly | yes: also true of a filled bonding band | none | — |
| E-02 | Both orbitals take part in [14, 15]; theories are for high pressure; model orbitals are not atomic d orbitals; [14] has self-doping | no, and one statement about [14] was wrong | verdict changed to Unsupported; severity kept | p. 4 (pressure caveat) answers the contradiction, not the "strong support" |
| E-03 | Stated as a suggestion for ambient pressure | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [14]'s self-doping was said to lower hz2 and the ratio; it adds dz2 holes and raises it | rewritten | group_E, ref_14, synthesis, citations.json | E-01, E-02 | E-02 Contradicted → Unsupported, confidence High → Medium |
| 2 | Common-shape ratios with a baseline (about 1.05) were not reported | added to table and text | 05, group_C, synthesis | C-04 | no |
| 3 | "0.67–0.84" presented baseline values as a stable range | 0.80–0.85 without baseline; baseline variants said to be poorly constrained | 05, group_B, group_C, group_D, group_E, synthesis | B-03, C-02, C-04, C-05, D-03, D-06, D-11, E-03 | no |
| 4 | Near-z width differs from the paper's 5.57 eV and fits poorly; not stated | stated | 05, group_B | B-03 | no |
| 5 | B-03 argued that width sensitivity itself shows direction dependence | replaced by the paper's own explanation and why it does not test the point | group_B | B-03 | no |
| 6 | "A sister study" | "A study the paper cites" | synthesis | — | no |
| 7 | Verification line read partial although every relied-on source is confirmed or corrected | all, with the preprint limit stated | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong statement about [14].

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the listed sources. Not reached: published versions of most preprint-read sources (D-09 and D-10 stay Cannot Evaluate for this reason). Raw spectra were not available, so the line-shape refit could not be checked beyond the digitised, background-subtracted data.
