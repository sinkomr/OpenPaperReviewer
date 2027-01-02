# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records looked up with `verify_citations.py`: 10 of 10 match (title differences for C-001, C-003 and C-010 are markup only). Quotations matched by text against the copies read in earlier phases (C-001 to C-005, C-008 to C-010), the Crossref abstract (C-006) and the Europe PMC full text (C-007).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Allen et al. 2013 | full text | error | other: listed as used, cited by no statement | removed |

Valid: C-001, C-002, C-004 to C-010 (9 sources). C-001 is now cited with the pressure and temperature of the sample its numbers come from. No source marked as an error remains in use.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 intercepts (minima) | 0.97, 0.77 | 0.98, 0.81 | own digitization at 400 dpi: ST 0.227, 0.474, 0.674; RO 0.106, 0.192, 0.276, 0.360 T⁻¹; γ = N − F/B | yes, within the stated uncertainty |
| C-05, other readings | none given | ST 0.57, RO 0.30 (maxima) | maxima ST 0.291, 0.568, 0.795; RO 0.150, 0.235, 0.317; N = 2, 3, 4. Sign reversal of the minima values (0.03, 0.23) does not match | added |
| C-06 convention | trivial ±1/8 (minima) | same | C-005: peaks integer, φ = ∓1/8 Dirac, ∓5/8 parabolic; minima add 1/2 | yes |
| C-06, envelope shift | none given | ST 0.86-0.90, RO 0.57-0.63 | numerical -d2/dB2 of √B R_T R_D cos(2πF/B), paper's parameters | added |
| 05 Topic 2, ST amplitude | 10⁻⁴-10⁻³ against 0.7 | 2×10⁻⁴ against 0.68 | (0.62/0.26)⁴ exp(−30.8×0.36) × R_T ratio 0.48; pixel swings 108/160 | yes |
| 05 Topic 2, RO amplitude | 0.1-0.4 against 0.1 | 0.22-0.36 against 0.11 | 0.34 against 0.13 T⁻¹, with and without √B | no; restated |
| C-03 degeneracy | 3, 9, 14% | 4, 9, 11% | max difference of ln(R_T R_D), amplitude free, 300 points | no; restated |
| B-04 resistivity | 0.027 against 0.0127 | 0.0266 | 1/(e Σnµ) | yes |
| C-08 | factor about 4 | 3.5-4 | Fig. 3b inset ≈0.045-0.05 against 0.0127 | yes |
| B-05 mean free path | 39 µm, 10⁴ d | 38.6 µm; 34 µm with plotted n | ħ(3π²n)^⅓µ/e | yes |
| B-06 size estimate | 0.0116, 0.079 Å⁻¹, 152 nm·T/B | same | kF = (2eF/ħ)^½; π/d; 2ħkF/eB | yes |
| B-06 spread densities | 2×10¹⁶, 3×10¹⁷ | 1.4-2×10¹⁶, 3.4-6×10¹⁷ | n d / 0.5 mm, one or both channels | partly; restated |
| C-07 | 5.24×10¹⁶, 2.21×10¹⁷ | same | kF³/3π² | yes |
| C-09 | 6 T/meV, 0.7 meV | 6.05, 0.73 | m*/ħe; ħeF/m* | yes |
| B-01 | 8×10³, 2.6×10³ | 7.9×10³, 2.6×10³ | ratios | yes |

## 3. Quotations

All 31 claim texts compared with the paper by `build_claims.py`: 29 exact, 1 as words only (B-05; checked by hand, page break and superscripts), 1 not found (B-07; checked by hand, verbatim across a hyphenation and page break on pp. 6-7).

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis tables and `claims.json`. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The text flags a possible SrTiO3 contribution (p. 7); the sample does show this mobility | partly | none: the abstract still assigns it to the films | — |
| B-06 | Insulating SrTiO3 control in their SrNbO3 work; higher pressure and lower temperature than Herranz's 10⁻⁶ mbar sample; mobility far above it; hole channel; light masses | partly | answered with evidence: added; verdict kept, as no control was run on these samples | — |
| B-07 | Worded as "suggests" | yes | none | — |
| C-03 | The paper says the ST temperature dependence is unusable | yes | none: p. 8-9 still count a light mass as evidence | — |
| C-05 | Values come from Fig. S5, or from maxima (caption: "extrema") with a label swap | no | answered with evidence: reading added; verdict and Critical kept, since the text specifies minima and no reading supports the values as attributed | — |
| C-06 | Both films show nonzero intercepts | yes | answered with evidence: envelope shift added | — |
| C-09 | The chemical-potential shift is stated openly | yes | none: agreement is still offered as support | — |
| D-03 | Methods p. 14 ties the two structures to the strained and relaxed films, and Ref. [28] gives the strain link | yes | none: no strain path or structures, and nodal lines not identified (D-02) | — |
| E-01, E-02, E-04, E-06 | DFT and symmetry support the design idea whatever the transport shows | yes (strongest reading) | none: the claims assert experimental demonstration | — |
| E-03 | The samples do show these features | yes | none; Partially Supported credits the observations, while B-05 judges attribution to the 4 nm film | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 did not report the reading that nearly recovers the text's values | added | group_C, methods, synthesis | C-05 | no |
| 2 | Comparing the derivative-minima intercept with trivial values ignored the envelope shift | replaced | group_C, methods, synthesis | C-06 | no |
| 3 | Herranz numbers given without their growth conditions | added | group_B, synthesis | B-05, B-06 | no |
| 4 | Counter-evidence missing (mobility, hole channel) | added | group_B, synthesis | B-06 | no |
| 5 | Substrate-spread densities and C-03 percentages inaccurate | restated | group_B, group_C, synthesis | B-06, C-03 | no |
| 6 | RO amplitude check overstated as self-consistent | restated | methods | C-04 | no |
| 7 | C-003 listed but unused | removed | citations, registry, synthesis | none | no |
| 8 | Ref. [6] judged "Does not support"; it covers graphene's Dirac spectrum | "Supports in part" | ref_6, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006 was read as an abstract only and supports only the two rotation patterns; published versions of C-001 to C-005 and C-008 to C-010 were not opened.
