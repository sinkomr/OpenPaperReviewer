# Verification log

Done in a fresh context: yes
Web access: yes

The outside sources were checked in the copies downloaded earlier in this run (arXiv PDFs), with a record lookup by `verify_citations.py`. The model was checked with the review's code and with a second implementation written in this phase (composite-midpoint radial grid, direct fixed-point loop on the printed equations). Neither code is part of this folder.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003 (3 sources). Records match (Crossref, arXiv). Each recorded quotation was found in the text of the copy read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, former I-1: the open circles of Fig. 2d are misplaced | model belongs at n_next 0, 0.74, 3.6, 8.5, 10.3, 11.6 | same n_next; but k_F²/π there is 0.99, 1.16, 3.31, 7.55, 9.11, 10.62 ×10^13 against 0.5, 1.15, 3.3, 7.5, 9.05, 10.75 plotted | outer crossing along q_y; n = 4·πk_F²/(2π)² = k_F²/π; model interpolated at plotted value matches the five doped circles within 0.01 eV | energies yes; conclusion no |
| C-01, C-03: model minus data | up to 0.27 eV | at matched k_F: surface 0.03 to 0.10, upper 0.07 to 0.14, lower 0.14 to 0.23 eV (at 4.45 to 8.1) | model at k_F²/π = 4.45, 6.0, 8.1 (n_next 5.07, 6.78, 9.16) minus filled circles | no, corrected |
| A-03: data k_F against model | model k_F lower than read for panels 4 to 6 | k_F²/π of the readings: 0.7, 2.4, 5.1, 6.2, 9.2 against labels 0.8, 2.1, 4.45, 6.0, 8.1 | k²/π with k in Å^-1, ×10^3 for 10^13 cm^-2 | agrees within reading error, corrected |
| F-03: U1 at n_next = 14.0, cutoff 0.18 | -1.885 eV, width 1.8 meV | -1.884 eV, 1.7 meV | second implementation | yes |
| F-03: converged U1 and Gen2 width at 14.0 | -1.23 to -1.24 eV; 24 meV, +46 meV | -1.235 to -1.237 eV; 22 meV, +41 to +43 meV | cutoffs 0.35 and 0.45 | yes, width to 2 meV |
| F-03: narrowest converged Gen2 | about 12 meV near 18 | 12.3 meV at 18, +19 meV | cutoff 0.35; 16.7 at 16, 14.6 at 20 | yes |
| F-03: 4.73 state against cutoff | changes by about 0.005 eV | U1 -0.688 at 0.18, -0.685 at 0.35 | second implementation | yes |
| G-03 | D/ε0 = 8.6 V/nm | 8.56 V/nm | 1.602e-19 × 4.73e17 / 8.854e-12 | yes |
| B-05 | 0.53 and 0.27 eV | 0.53 and 0.27 eV | -0.52 to -1.05; 0.00 to -0.27 | yes |

Fig. 2c, 2d and S2 were rendered and compared with the values above.

## 3. Quotations

All 32 claim texts were compared with the plain-text extraction: 26 exact. The other six (A-02, D-04, E-03, F-02, F-03, F-04) are split by column or figure breaks; E-03, F-03 and F-04 match once punctuation and spacing are removed, and A-02, D-04 and F-02 were checked by hand. All are verbatim.

## 4. Consistency

`build_claims.py` reports no problem. `claims.json` was built from the registry and the blocks, and the synthesis table was updated for A-03, C-01, C-02, C-03 and C-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Contradicted, Major) | "Equivalent density" is a k_F-based measure, used for data and model alike; the circles are not at n_next | no | verdict lowered to Partially Supported, severity to Minor | Fig. 2d axis and Fig. S2: the doped circles equal the model's k_F²/π (Methods p. 7 describes k_F matching). Model and data share an axis, so the comparison stands; only the description of the density needs correcting |
| C-03 (Major) | The sentence itself says quantitative differences remain | partly | verdict raised to Supported | Results p. 3 and Fig. 2d: differences at matched k_F are those visible in the figure |
| C-01 (Major) | Differences are stated; the calculations reproduce the trend | no | energy objection withdrawn; severity kept for the identification, blocked by C-04 | Results p. 3 answers the energy part only |
| C-04 (Major) | One second-layer branch enters the window; intensities follow layer character | yes | none; energy figures corrected | — |
| C-05 (Major) | "Supports" claims only consistency | yes | kept; confidence lowered to Medium; reason rewritten | — |
| B-03 (Major) | A flat segment is visible at E_F in raw and curvature panels | yes | none: it is cut by E_F and no dispersion is measured | — |
| G-01, G-02 (Major) | The paper says the bandwidth is calculated | yes | none: the abstract's "demonstrate" and "establish" go beyond that caveat; magic-density wording corrected | — |
| F-03 (Contradicted, Major) | Note 5 calls high-field densities model-dependent estimates | yes | none: that caveat does not cover a charge sum that omits occupied states; the weaker surviving narrowing is now stated in the synthesis | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The main finding said Fig. 2d's calculated points were at the wrong densities and that this made agreement look closer | Replaced: the points match a k_F²/π density; the Methods describe it wrongly. Finding moved from Major to Minor; figure redrawn; summary, plain-language text, Methods notes and sources of numbers updated | 03_scrutiny/group_C.md, 05_methods.md, 06_synthesis.md, figures/fig2d_redrawn.png | C-01, C-02, C-03 | yes: C-02 Contradicted/Major to Partially Supported/Minor; C-03 Partially Supported/Major to Supported; C-01 confidence High to Medium, blocked by C-04 |
| 2 | Model-to-data differences computed at n_next equal to the labels | Recomputed at matched k_F | group_C.md, 06_synthesis.md | C-01, C-04, C-05 | C-05 confidence High to Medium |
| 3 | k_F readings said to imply higher densities than labelled | They agree with the labels as k_F²/π | group_A.md, 05_methods.md | A-03 | no |
| 4 | "Nearest dose to the magic density is 4.45" treated labels as n_next | Reworded; on the inferred convention that panel is near n_next 5.1 | group_G.md, 05_methods.md, 06_synthesis.md | G-01 | no |
| 5 | Gen2 summary did not say a weaker narrowing survives | Added | group_F.md, 06_synthesis.md | F-03 | no |
| 6 | C-01 lacked its dependence on C-04 | Depends on line extended | 02_claims_registry.md | C-01 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining statement that the Fig. 2d points are misplaced, other than the conditional reading recorded in C-02.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the cited sources. The "roughly 1 V/nm for hBN" figure in G-03 is recalled and marked so; G-03's verdict does not need it, since [C-003] states that surface dosing exceeds gating limits. The k_F²/π reading of Fig. 2d is the review's inference from a numerical match, not a statement of the paper.
