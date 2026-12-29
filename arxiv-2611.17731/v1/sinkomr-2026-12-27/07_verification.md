# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or unopenable. All 13 were checked against the text downloaded in this run (arXiv preprints): each quotation in `citations.json` was matched mechanically (whitespace and line breaks ignored), and all 13 records matched in `verify_citations.py`. The published version of ref 38 was not opened; the review relies on its preprint for the dispersion and for the absence of a few-layer series.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-013 (13 sources).

## 2. Numbers

Widths are those printed in the titles of Figs. S7, S8, S14, S15. The pages were rendered and the transcription compared (all monolayer titles; bulk titles of both figures): no error found. D is half the slope of the squared width.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods Topic 1 | SI width is an rms sigma | 233 nm and 216 nm | half-maximum width of the drawn 1.5 ps curves (549 nm, Fig. S7; 509 nm, Fig. S14) / 2.355, against titles 232.6 and 216 | yes; a 1/e half-width would give 388 and 360 nm full width |
| I-1 | bulk 7.6 (through 1.5 ps), 8.8 (free) | 7.58; 8.80 | 17.0/2.2; 16.2/1.8, 39 delays | yes |
| I-1 | monolayer 6.5; 9.1 | 6.54; 9.15 | 45.5/7.0; 43.2/4.7, 15 delays | yes |
| C-06 | 1.7, 2.4, 3.4, 4.7, 6.5 by window | 1.71, 2.38, 3.37, 4.66, 6.54 | same, to 5, 10, 22, 34, 53 ps | yes |
| added to D-01 | bulk 3.1, 3.2, 4.3, 5.6, 6.7 | new | same windows on bulk widths; free intercept also gives bulk above monolayer in each | added |
| B-06 | sinusoid fits 16.7-21.8 and 2.3-3.5 | 16.66-21.81; 2.30-3.46 | free frequency, with and without offset | yes |
| B-06 | (not stated) | 16.52; 2.40-2.91 | frequency fixed at 12.5 and 9 GHz | 16.5 reproduced; 3.1 not exactly |
| C-04 | 0.4 ± 2.7 from 10 ps | 0.4 ± 2.7 | free-intercept line | yes |
| I-1 | 6.6 ± 2.2, 5.5 ± 0.8, 1.1 ± 2.4 | 6.59 ± 2.22; 5.50 ± 0.79; 1.09 ± 2.36 | relative errors in quadrature | yes |
| A-07 | 1.1e17 photons/cm2; 6e14-6e15; 2.7e15 atoms/cm2 | 1.14e17; 5.7e14-5.7e15; 2.67e15 | 0.036/3.15e-19; times 0.005-0.05; 4/(3.295 × 4.544 Å2). 6.1e12/1.14e17 = 0.0054% | yes |
| D-04, D-07 | 2.1 and 0.27 cm2/s | 2.14; 0.27 | kT tau/M, 300 K, 25 fs, 0.53 and 4.16 m0 | yes |
| B-12 | 0.1-0.2, 0.2-0.45 cm2/s | 0.11-0.18; 0.21-0.45 | conductivity / 1.9e6 J/m3/K (assumed) | yes |
| C-02 | 28% and 85% excess | 27%; 85% | (2.07-1.5)/2.07; (2.07-0.3)/2.07 | close enough |

The figure `figures/monolayer_fit_window.png` agrees with the recomputed values and was kept; its caption now says which panel uses lines through the 1.5 ps point.

## 3. Quotations

`build_claims.py --paper` found 49 of 51 claim texts exactly. C-08 and D-04 were not matched because of line breaks and were checked by hand in the text: verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; the synthesis appendix was regenerated from it. The synthesis said citation verification "partial" while every entry is confirmed; now "all".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | bulk oscillates and needs a sinusoid; only "moderately larger" is said | partly | answered with evidence (matched windows) | — |
| D-03 | linear armchair dispersion implies more than 7.8 | no | answered: no such number is given; confidence High to Medium | — |
| D-04 | simulated 2.46 squares to 6.1, below 7.8 | partly | answered; "implies more anisotropy" reworded, since it compared peaks | — |
| E-06 | scattering matters on general grounds | partly | answered; confidence High to Medium | — |
| D-02 | armchair value is larger in the monolayer | yes | none | — |
| A-07 | a unit typo, µJ for mJ | yes | answered with more detail; Major kept (no fluence series) | — |
| B-06, B-08 | Fig. S9 line plus sinusoid fits both axes | partly | wording corrected: armchair also depends on window | — |
| C-03 | early fits give a stable 45-48 | yes | Major kept (one region, no fluence series) | — |
| C-04, C-06 | SI S13 states lower zigzag signal-to-noise | yes | Major kept: the quoted value and ratio ignore it | — |
| D-07, D-08 | 27 against 45.5 is order-of-magnitude | partly | answered (Fig. 5D peak at finite momentum) | — |
| E-05 | of the two samples, the monolayer is faster | yes | none | — |
| A-04 | the statement is hedged and agrees with the computed masses and prior work | partly | severity lowered to Minor | p. 3 "suggests"; p. 5 lighter armchair mass; conclusions stand with a caveat |
| B-11 | p. 4 already says no reliable heat ratio is possible | no | severity lowered to Minor | p. 4; no headline conclusion uses the heat direction |
| B-12 | heat values are order-of-magnitude only | no | severity lowered to Minor | p. 4; withdrawing the p. 7 sentence leaves all other conclusions |
| C-08 | the quoted sentence concerns the peak, which the shared amplitude does constrain | no | verdict raised to Partially Supported, severity lowered to Minor | Eq. S2 (one amplitude); the width issue stays under C-04 |
| D-11 | offered as intuition; bulk calculation prohibitive | no | severity lowered to Minor | p. 7; no abstract claim rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-11, B-12 severity overstated | Major to Minor | group_B, claims, synthesis | B-11, B-12 | no |
| 2 | A-04, D-11 severity overstated | Major to Minor | group_A, group_D, claims, synthesis | A-04, D-11 | no |
| 3 | C-08 judged on a statement the quoted sentence does not make | Partially Supported, Minor | group_C, claims, synthesis | C-08 | yes |
| 4 | Fig. S2 described as much weaker throughout; the 1 ps spot is strong and of opposite sign | reworded | group_A, synthesis | A-04 | no |
| 5 | D-04 treated peak values as implying a diffusivity ratio; omitted the 2.46 squared reply | reworded and answered | group_D, synthesis | D-04 | no |
| 6 | Armchair bulk value called stable against fit choices; it depends on window | qualified | group_B, synthesis | B-06, B-08 | no |
| 7 | D-03, E-06 confidence | High to Medium | group_D, group_E, claims, synthesis | D-03, E-06 | no |
| 8 | Surrente threshold quoted without its low-temperature condition | added | group_A, ref_other, synthesis, citations | A-07 | no |
| 9 | E-01 used an unsourced graphene comparison; E-02 leaned on ref 30 read by title only | marked as unchecked; ref 30 removed | group_E | E-01, E-02 | no |
| 10 | Verification line "partial" | "all" | synthesis, run.json | — | no |
| 11 | Fig. S9 points differ by eye from printed widths at some delays (for example 13, 76 ps) | stated as a limit of the refits | group_B, synthesis | B-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprints were read in place of published versions. Graphene's mobility (E-01) and the assumed absorbance and heat capacity are not sourced and are marked as such or as assumptions.
