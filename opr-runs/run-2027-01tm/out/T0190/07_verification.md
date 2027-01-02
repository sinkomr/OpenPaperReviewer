# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Wang and Law 2021 (reference 64) | metadata | error | misattributed | DOI added during this phase from the Phase 1 working list belonged to another article; replaced by doi:10.1021/acs.cgd.1c00663 and rechecked |

Valid: C-001 to C-007 and C-010 (8 sources; records looked up, supporting statements checked for C-001, C-002, C-003, C-004, C-006, C-010; abstracts reread for C-005, C-007). Record only, unverified: C-008, C-009, C-011, C-012, C-013, C-014.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01 H1 SHG position | 6.40 THz | 6.42 ± 0.02 THz | Fig. 5 raster, x ticks at 6 and 12 THz, 44.9 px/THz | no, corrected |
| F-01 H2 SHG position | 6.60 THz | 6.58 ± 0.02 THz | same | nearly, corrected |
| F-01 height over largest spike | 1.5 | 1.5 | 1.0 / 0.67 | yes |
| F-02 "no larger than other excursions" | both samples | H1 about 1.8 times its neighbours | 0.65 / 0.37 | narrowed |
| F-05, F-06 A/B | 1.3 ± 4.6 | 1.27 ± 4.6 | 1.27 × sqrt(3.6² + 0.14²) | yes |
| F-10 χ3 for A, H1, H2 | 5.7, 8.2, 6.9 × 10⁻⁹ | same | γ 4cn/(3πν), γ = E0 sqrt(CE)/(L E0³) | yes |
| F-11 E0 | 2.5 W on 0.4 mm | 8.7 × 10⁴ V/m | sqrt(377 × 2.5 / (π × (0.2 mm)²)); 0.7 mm gives 5.0 × 10⁴, χ3 × 3.1 | yes |
| D-02 background, zero-field value | 3.0 and 2.5 × 10⁻⁵ | same | read from Figs. 3c, 3g | yes |
| B-04, B-05, B-07 figure readings | 0.08 at 3.6 THz; 19 to 9; 13 | same | Figs. 1a, 1g, 1h, S3, S5c at 300 dpi or more | yes |
| F-07, E-04 figure readings | step near 2.1 W; indices 6.5 to 10 | same | SI Figs. S9a, S7d | yes |
| D-04 power at 0.4 kV/cm | 1.6 W | 1.63 W | (4 × 10⁴)² × 3.85 × 10⁻⁷ / 377 | yes |
| E-03 density | 2.22 and 1.11 × 10¹² cm⁻² | same | g e F / h, F = 46 T | yes |
| Methods topic 4, sapphire k | 100 times | 99 times | 0.029 / (145 m⁻¹ × c / (4π × 12 THz)) | yes |
| F-12 | about six orders | 6.15 | log10(10⁻⁹ / 7 × 10⁻¹⁶) | yes |

## 3. Quotations

All 51 registry texts were matched against the paper's text by `build_claims.py`. D-02 and E-03 match as words only; their numbers agree with the text. C-04 and F-12 had lost a "×" sign in the registry ("0.510-5", "710-16"); it was restored from the rendered pages (pp. 6-7, 15), and the matcher now misses them only because the text extraction drops the sign. E-04 is split by a page break and a figure; checked by hand on SI S9. All three are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | H1's line is at exactly twice the pump and stands above its neighbours; SSRRs show nothing | partly | answered with evidence: one trace, no repeat or polarization null; H2 is off frequency | — |
| F-02 | H1's feature at 9.64 THz is broad and locally prominent | partly | answered in the block and synthesis; H2 shows nothing | — |
| G-01, G-03 | Even orders are forbidden in the bulk, so SHG must be from surfaces | yes (F-01, I-2) | none: even orders not established, odd orders not separated | — |
| F-04, F-08 | Third harmonic is solid for sample A | yes | none | — |
| F-05, F-06 | The fit is only a consistency check | yes | F-05 verdict changed to Unsupported (a coefficient consistent with zero does not contradict a quadratic term); severity kept, as it is the only power-law support for SHG | — |
| F-07 | The third harmonic rests on frequency and polarization, not the fit | no | severity lowered to Minor | Section 2.2, p. 6, Fig. 2c: line near 3ν, co-polarized only, two devices; the third-harmonic conclusion stands without the fit |
| D-02 | The numerical model replaces the rough analytical one | partly | severity lowered to Minor | Section 2.3, p. 10, Fig. 3g (red): the numerical curve vanishes at zero field and matches the experimental order, so the model comparison stands once the analytical number is corrected |
| B-04, B-05 | A shift arises from fabrication; SI S3 says the peak is decreased | no | answered: neither covers Fig. 1a against 1h, or the loss of the peak | — |
| B-07 | Intensity enhancement reaches two orders | partly | answered: Section 2.4 and Fig. 4e give a field ratio | — |
| C-03, F-11 | Gains and aperture were accounted for; χ3 is for the combined system | yes | none | — |
| A-01 | The novelty is distinguishing bulk from surface | yes: [C-001] used a trivial control | none | — |
| A-02 | "Bi2Se3 sample" means this film | no | answered in the block; synthesis wording made exact | — |
| E-04 | H2's intercept is three standard deviations from zero | no | answered: only two from 1, also trivial by the SI's criterion | — |
| E-05, G-02, G-05 | Odd orders are natural in a centrosymmetric film | yes | none | — |
| G-06 | Integration with other pumps is offered as an outlook | yes | none: the quoted sentence says the range is demonstrated | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 5 line positions; H1 and H2 described alike | 6.42 and 6.58 THz; local prominence of H1 stated | group_F, synthesis | F-01, F-02 | no |
| 2 | F-05 rated Contradicted | Unsupported | group_F, synthesis | F-05 | yes |
| 3 | F-07 rated Major | Minor; moved to the minor list | group_F, synthesis | F-07 | no |
| 4 | D-02 rated Major | Minor; moved to the minor list | group_D, synthesis | D-02 | no |
| 5 | Authors' replies not addressed | added | groups A, B, E | A-02, B-04, B-05, B-07, E-04 | no |
| 6 | Dropped "×" in two claim texts | restored | registry | C-04, F-12 | no |
| 7 | C-006 quotation omitted the value it supports | quotation from the abstract with the value | citations.json | F-12 | no |
| 8 | References 14, 30, 64, 2, 28 named but not in the citations table | added as unverified | citations.json, synthesis | F-10, F-11, B-01, E-05, A-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (reference 14: the χ3 relation and graphene value are not checked, F-10, F-11), C-009 (reference 30: film parameters, B-01), C-011 (notice on reference 31, no claim), C-012 (reference 64, E-05), C-013 and C-014 (background, A-06). No Contradicted verdict or Critical severity rests on any of them.
