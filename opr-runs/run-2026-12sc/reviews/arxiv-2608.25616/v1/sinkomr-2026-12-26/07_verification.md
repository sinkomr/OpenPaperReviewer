# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open in a way that changes a finding.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Werthamer, Helfand and Hohenberg (1966) | metadata | could not open (not retried: APS refuses automated access) | — | stays unverified; no finding rests on it |

Valid: C-001 to C-015 (15 sources).

- Records: `verify_citations.py` gave 15 matches and 1 year mismatch (C-002, preprint year 1998 against published 1999). The identifier was changed to the published DOI, after which all 16 match.
- Correction notice: C-001 carries a correction record; its content was not opened, as the review already says.
- Quotations: those of C-002 to C-006, C-009, C-010, C-012 and C-013 were matched in the preprint copies; C-011 was checked by hand (two-column layout); those of C-001, C-007, C-008, C-014 and C-015 were matched against OpenAlex abstracts fetched again (C-001 and C-014 differ only by TeX markup). All are within 40 words.
- Content statements: the MnP and CrAs preprints contain no two-dimensional or directional T-linear statement, but both report T^1.5 behaviour and so support the three-dimensional half of the paper's sentence, which the review had not said. [4] and [5] give both T-linear resistivity and a residual-resistivity peak. Rosch's preprint has a footnote on current perpendicular to the ordering vectors, which E-02 had overlooked.

## 2. Numbers

Values were re-extracted from the embedded figure images with separate scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 2, C-01: n, a 10 GPa | 1.02-1.08 | 1.01-1.09 | least squares ρ0 + AT^n, 0.5 K bins, from 5 K | yes |
| b 9.9 / 10.4 GPa | 1.15-1.33 / 1.10-1.25 | 1.15-1.34 / 1.01-1.12 | same | yes, except the 5-10 K window at 10.4 GPa (noted in Topic 2) |
| c 9.7 / 10 / 10.5 GPa | 1.22-1.33 / 1.37-1.48 / 1.66-1.96 | 1.21-1.27 / 1.33-1.47 / 1.65-1.94 | same | yes |
| C-02, C-05: ρ0 (b) | 43.8, 41.9, 34.2, 26.7, 20.5 μΩ cm | 44.0, 42.0, 34.2, 26.8, 20.5 | same fits | yes |
| C-05: size of the rise | two- to sevenfold | about 2.8 (a), 3.7 (c), 4 or 9 (b) times ambient | 6.9/2.5, 16/4.4, 44/11.4, 44/5 | no, corrected |
| C-02: n of the fits giving the ρ0 maxima | 2.2-3 | 2.7-3.3 | same fits | no, corrected |
| Fig. 3d, ambient b point | 11.4 μΩ cm | 11.4 | read from image | yes |
| D-04: shape of dotted curves | H0(1-t²)/(1+t²) within 0.05 T | rms 0.008 T (a), 0.012 T (c) | curve pixels against the formula, label pixels excluded | yes |
| D-04: WHH minus plotted curve (a) | 0.3, 0.7, 1.1 T | 0.25, 0.73, 1.18 T | at 1.0, 1.5, 2.0 K | yes |
| D-04: WHH fits to paper points | 16.6, 13.2 T | 16.6, 13.4 T | digamma relation, Tc free | yes |
| D-04: midpoint and 90 % fits | 10, 11 T; 14, 13 T | 10.3, 11.1 T; 14.1, 12.7 T | midpoints re-read from Figs. 3a, b | yes |
| D-04: slope cross-check | 6.5 and 5.6 T/K, 15.9 and 13.1 T | 6.4-7.5 T/K (a), 5.4 T/K (c) | depends on number of points | no, sentence rewritten |
| D-05, D-06: Pauli field, ratios | 6.5 T; 1.32, 1.26, 0.93 | 6.5 T; 1.32, 1.26, 0.93 | 1.84 × 3.54 and quotients | yes |
| D-01: 9 T plateaus | 13, 11 μΩ cm | 12.8, 10.7 | read from image | yes; "about a quarter" changed to "a quarter to a third" |
| B-02: TK at 11 GPa | about 190 K | about 192 K | log axis: 100 × 10^(59/208) | yes |

## 3. Quotations

`build_claims.py` compared all 35 claim texts with `paper.txt`: 34 exact, 1 (D-03) as words only because of a symbol; D-03 was checked by hand and is verbatim.

## 4. Consistency

No disagreement found between blocks and synthesis table before the changes. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Ambient ρ0 and RRR are the usual measure of crystal quality; ρ0 under pressure includes a critical enhancement, so comparing it with the polycrystal's ambient value is not like with like | no; the block made that comparison | verdict raised to Supported (severity none) | Sec. III A and Fig. 1c (ambient ρ0 against 9.85), Sec. III B (onsets), Fig. 3d (ρ0 peaks and falls with pressure); the disorder inference remains under E-08 |
| C-01 | At 9.7 GPa c gives 1.22, inside 9.5-10 GPa | partly | reply added; Major kept, since c reaches 1.4 at 10 GPa and no n is printed | — |
| C-03 | Sec. II says n was cross-checked, and Fig. 3d shows fits were made | yes | none | — |
| D-01 | "Normal state" means above the shifted onset; 9 T is far below the paper's own Hc2(0) | no | severity lowered to Minor | Fig. 3c (Hc2(0) of 15-20 T) and Sec. III C next sentence (transition shifts down with field); monotonic suppression stands |
| D-03 | Zero-field b at 10.4 GPa is near-linear from 5 K | no | answered with evidence; confidence Medium; Major kept | — |
| D-04 | Only "large and moderately anisotropic" is concluded | in part | severity lowered to Minor | Abstract and Sec. IV; holds for 16.6/13.2 T and for midpoints |
| D-07 | Conclusions claim only overlap and candidacy | no | severity lowered to Minor | Sec. IV ("overlaps", "natural candidate") |
| E-01 | Textbook statement for a clean system | yes (disorder under pressure is large) | none | — |
| E-02 | A directional imprint is expected from wave-vector selection, as Rosch's footnote also indicates for some geometries | no | verdict raised to Partially Supported; Major kept | — |
| E-03 | [20], [21] support the 3D clause, [14] quasi-2D T-linearity | partly | answered with evidence; Unsupported and Major kept | — |
| E-04, E-05, E-06 | Wording is hedged ("nearly", "simple", "leading source") and spectroscopy is proposed | yes | none | — |
| E-08 | ρ0 differs between axes intrinsically, so equal Tc does not show insensitivity | no | argument weakened; Unsupported and Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 finding compared pressure ρ0 with an ambient polycrystal value | Block rewritten | group_A, synthesis | A-05 | Partially Supported/Major to Supported |
| 2 | E-02 said Rosch predicts no anisotropy either way | Footnote reported | group_E, synthesis | E-02 | Unsupported to Partially Supported (Major) |
| 3 | Severity above what the rubric's test gives | Lowered (section 5) | group_D, synthesis | D-01, D-04, D-07 | severity Major to Minor |
| 4 | "two- to sevenfold" did not follow from Fig. 3d | "about three or more times ambient" | group_C, synthesis | C-02, C-05 | no |
| 5 | Exponent ranges of fits and slope estimate inaccurate | Corrected | group_C, group_D, Topic 2 | C-01, C-02, D-04 | no |
| 6 | [20], [21] rated "Does not support" for the whole sentence | "Supports in part" | ref_20, ref_21, synthesis, citations.json | E-03 | no |
| 7 | E-08 read equal Tc across axes as evidence against sensitivity | Intrinsic anisotropy noted | group_E, synthesis | E-08 | no |
| 8 | ref_7 attributed the review's observation to the authors | Reworded | ref_7 | E-07 | no |
| 9 | Synthesis ranges mixed fit windows; "one of the quoted limits" where both are affected | Aligned | synthesis | C-01, D-04 | no |

D-03 confidence went from High to Medium, and E-02 stays Medium.

Final sweep: no source is marked as an error, so none needed removal.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (WHH 1966), cited as the origin of the formula in D-04; the relation used comes from C-011. The polycrystal values of 9.85 μΩ cm and 3.8 K attributed by the paper to [11] could not be checked beyond its abstract (A-05, E-08). Fit and digitization results rest on figure images, not raw data.
