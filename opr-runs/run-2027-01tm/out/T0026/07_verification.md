# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | arXiv:2306.13136 (Jacob) | full_text | error | misattributed | patched: author and title added; the statement and B-06 stand |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013 (12 sources).

How checked: `verify_citations.py` on all 13 records (first pass 12 matches, 1 mismatch; after the fix 13 matches). Quotations of C-001, C-003 to C-007, C-010 were matched mechanically against the Phase 4 copies; C-011 and C-009 were read at the passage (line breaks defeat the match); C-008, C-012, C-013 and C-002 against abstracts fetched again from OpenAlex (C-002 differs only by math markup in the formula name). C-001 was also checked for the 300 mK temperature, the 10 meV area-to-area spread, and its axis convention (its a axis is the 12.6 Å cross-chain direction), so "dispersion perpendicular to the chains" is right.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, synthesis 1 | shifted band -87 to -10 meV | -84 to -7 meV | green-pixel centroid of Fig. 4h at 600 dpi; 1090 px per eV | yes within reading error; restated as -85 to -10 |
| E-03 | streak about -22 meV, flat to 0.25 1/Å | -21, -21, -27 meV | intensity maxima in abs(qy) bins 0-0.05, 0.05-0.15, 0.15-0.25 | yes |
| D-02, E-02, B-12 | Td band -25 to -5 meV (about 20 meV) | -33 to +3 meV (about 35 meV) | orange-pixel centroid of Fig. 4d | no; corrected |
| D-02 summary | "several-fold" larger variation | about 2 | 75 / 35 | no; corrected |
| B-06 | T_K about 41 K; width about 24 meV at 40 K | 41 K; 23.9 meV | kT_K = 5/√2 = 3.54 meV; 2√((π·3.45)² + 2·3.54²) | yes |
| 05 methods | thermal width 1.4 meV (4.5 K), 12 meV (40 K) | 1.36; 12.1 | 3.5 kT | yes |
| A-05 | c near 13.1 Å; label "(010)" | 13.1 Å; label confirmed on the page | d = 1.5406/(2 sin 36°) = 1.31 Å, times 10 | yes |
| B-07 | zone boundary 0.249 1/Å | 0.249 | π/12.6 | yes |
| C-05, C-07 | shifted vs Td at zero bias | about 0.5 vs 1.3 nS | read from Figs. 4e, 4a | yes (added) |

Figures: Figs. 3d, 4a, 4d, 4e and 4h were rendered again at 600 dpi. The dip of Fig. 3d and its absence in Fig. 4e, and the lack of a dispersing branch in Fig. 4h, hold.

The two images in `figures/` were not faithful enough and were rebuilt from the page render. `fig4h_qpi_overlay.png` showed no energy axis and not the calculated panel it was digitized from; it now shows all of Fig. 4h with axes, and the dashed line was redrawn from a new digitization (script: the work folder's `v7_overlay.py`; no earlier overlay script was found there). `fig3d_vs_fig4e.png` had the Fig. 4e y-axis labels and title cut off and carried fragments of neighbouring panels; it was cropped again.

## 3. Quotations

All 40 claim texts were compared with the paper: 37 matched exactly. B-08, E-03 and E-04 did not match because a figure caption or page break interrupts them; all three were checked by hand and are verbatim and correctly located.

## 4. Consistency

No claim differed between block and synthesis before the changes below. `claims.json` was built from the registry and blocks by `build_claims.py`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | The Td streak at EF is gone in the shifted cut, and the Fig. 4 caption says the highlighted bands reproduce the measured dispersions | partly | answered with evidence: loss of the streak agrees with loss of the peak but shows no dispersion; Critical kept | — |
| E-04 | Calculation and spectra together support the mechanism | yes, E-04, E-05 | none: the "direct momentum-space verification" has no measured dispersion | — |
| B-08 | Chains are visible (Fig. 1c), calculated density forms 1D rows (III.C), and Wang et al. see anisotropy | yes, B-08 | none: none of these shows these bands along Γ-X | — |
| B-12 | ARPES and DFT are flat along Γ-Y and QPI shows a streak | yes, B-12 | none | — |
| C-02 | The half-cell offset is seen directly at a boundary (Fig. 3a, b) in several regions | yes, C-02 | none: registry alone does not exclude another domain type | — |
| C-05 | Both shifted spectra have less weight at EF than Td | yes, C-05 | answered with evidence in the synthesis; verdict kept, since Fig. 4e has no gap-like shape | — |
| C-07 | "Suppression" is present in Fig. 4e (0.5 against 1.3 nS at zero bias), the Td peak recurs, and Fig. S2 was not supplied | no | verdict lowered: Contradicted to Partially Supported; Major kept | Figs. 4a, 4e at zero bias and III.C (Fig. S2): the recurrence of the peak and its loss hold; only the gap-like shape and the tip comparison are not shown |
| C-08 | The region is called a domain "measured at a separate location" and lacks the peak like Fig. 3 | yes, C-08 | confidence High to Medium, since Fig. S2 was not seen | — |
| D-03 | A more dispersive band naturally broadens the DOS | yes, D-03 | none: the band still flattens below EF and no DOS is shown | — |
| D-05 | Fig. 4c, g show the rearrangement | yes, D-05 | none | — |
| D-06 | Spacing changes by only 0.05 Å, so strength is unchanged | yes, D-06 | none | — |
| E-05 | Dispersion grows in the calculation and the peak is lost | yes, E-05 | none | — |
| E-07 | It is offered only as the alternative to a topological explanation; the conclusions attribute the change to increased dispersion and do not rest on band edges | no | severity lowered: Major to Minor (still Unsupported) | IV, which does not repeat the band-edge explanation, and III.C p. 5 ("does not clearly point to a QSHI state"): every conclusion stands if the sentence is worded as a possibility |
| F-01 | "Can be tuned" states a prospect, and natural domains differ | yes, F-01 | none: a headline claim still has to be narrowed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 had no author or title | added; status corrected | citations.json | B-06 | no |
| 2 | "Contradicted" rested on one reading of "gap-like suppression" | Partially Supported | group_C, synthesis counts | C-07 | yes |
| 3 | E-07 rated Major | Minor | group_E, synthesis | E-07 | severity only |
| 4 | C-08 confidence High with Fig. S2 unseen | Medium | group_C | C-08 | confidence only |
| 5 | Td band width read as about 20 meV; "several-fold" | about 35 meV; about twice | groups B, D, E | B-12, D-02, E-02 | no |
| 6 | Shifted band start -87 meV | -85 meV | groups D, E, synthesis | D-02, E-03 | no |
| 7 | Both figure images incomplete or badly cropped | rebuilt; captions updated | figures/, synthesis | E-03, C-05 | no |
| 8 | Grid stabilization inferred from topograph settings | stated as not given | 05_methods | E-01 to E-03 | no |
| 9 | Synthesis did not mention what the shifted QPI cut does show | added | synthesis, group_E | E-03 | no |
| 10 | `used_for` omitted the synthesis for six sources; verification line said partial | completed; set from the table | citations.json, synthesis, run.json | — | no |

Final sweep: the only source with an error (C-009) was corrected, not removed; no phase file uses a removed source.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-008, C-012 and C-013 were read as abstracts only; the assignment of the -50 meV feature (B-04) therefore stays Cannot Evaluate. References that no finding relies on were checked for their records only.

## Note on the synthesis

The draft synthesis did not follow the `synthesis-outline` template and failed the validator (no header table naming the model, no "What the paper establishes" or "3. Main problems" section, no table of every claim). It was rearranged into the outline: the concerns became issues I-1 to I-6, and the tables of claims and sources were generated from `claims.json` and `citations.json`.
