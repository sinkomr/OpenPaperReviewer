# Verification log

Done in a fresh context: yes. A separate agent had the phase files, the outputs of Phases 0 to 6, the paper and the sources, and not the reasoning behind them.
Web access: yes

## 1. Sources

No source has a result of error or could not open.

Valid: C-001 to C-012 (12 sources). The record lookup (`verify_citations.py`) matched all 12 (first author, year, title). Each recorded supporting quotation was found in the text of the arXiv copy that Phase 4 read. The statements attached to C-001 (nonlinearity without a critical current), C-002 (states at 1.50°) and C-003 (hBN encapsulation, same Pauli formula, triplet argument) were also checked against passages of those copies. The published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, E-09: zero-field pocket area, 0 T | 0.043–0.047 ν·V/nm | 0.043–0.047 | Embedded Fig. S14 image, colours mapped to the colour bar, connected region below thresholds up to about 80 Ω | yes |
| Same, 1.35 T | 0.016–0.025 | 0.018–0.028 | same method | close; replaced |
| Same, 1.1 T | 0.021–0.033 | 0.024–0.037 | same | close; replaced |
| E-01: resistance at ν = −1.9 at 0.55 and 1.1 T | about 80 and 160–215 Ω | 70 and 105 Ω at D = 0; 130 and 195 Ω at D = −0.01 V/nm | colour-bar lookup | no; corrected |
| E-01: Fig. 4c,d dome width in Vt | 1.5 V to 1.0–1.3 V | 1.45 V to 0.8–1.3 V | colour-map lookup at 25 mK, four thresholds | close; replaced |
| E-04: Fig. 4e base above offset | 22, 48, 65 Ω | 22, 49, 64 Ω | pixel positions against the axis | yes |
| E-04, E-05: Fig. 4f inset Tc | 130, 134, 124 and 0, 98, 104 mK | 131, 135, 125 and 0, 99, 105 mK | marker centres against the axis | yes |
| E-03: Pauli limit and ratio | 0.30 T; 4.5 | 0.298 T; 4.5 | 1.25 × 1.381e-23 × 0.16 / 9.274e-24; 1.35 / 0.298 | yes |
| C-02: FFT peak | fν ≈ 0.37 | 0.37 | Fig. S7d axis positions | yes |
| C-10: ξ | 64 nm | 64.1 nm | sqrt(2.068e-15 / (2π × 0.080)) | yes |
| E-08: area | 0.21 µm² | 0.207 µm² | 2.068e-15 / 0.010 | yes |
| C-04: ΔT/Tc | 0.75 | about 0.65 | 10–90% of the drop in Fig. S10c, about 110 to 205 mK, over 154 mK | close; replaced |

## 3. Quotations

`build_claims.py` matched 39 of 42 claim texts exactly. Not matched: C-10, D-04 and F-02, all Minor, which contain a formula, a line-break hyphen or a page break. D-04 and F-02 were found by eye in the text; C-10 was compared with the passage on p. 5.

## 4. Consistency

The scrutiny blocks, the synthesis table and `claims.json` are generated from one source and agree. `claims.json` was rebuilt with `build_claims.py`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The sentence is collective: states of both kinds occur somewhere in the range, and Table S1 shades the weak ones | no | answered: developed states from this work are at 1.18° only; the abstract ignores the shading | — |
| B-05 | \|C\| differs with angle in Fig. 1e and with filling within D1 | partly | none; kept Major | — |
| C-02 | The FFT branch in S7d lies above 1/4, and the wording is "consistent with" | no | verdict lowered to Partially Supported; severity lowered to Minor | Fig. S7d, FFT map and red trace (p. 16): a dominant frequency above the four-fold value inside the halo. The statement about a symmetry-broken metal stands |
| C-09 | Figs. S14a and S15a come from different magnet systems and show the same pocket | no | verdict raised from Unsupported to Partially Supported; severity lowered to Minor | Fig. S14a, Fig. S15a (p. 20) and Methods, Transport measurements (p. 9): recurrence in gate space across two systems is visible, so no conclusion changes once the citation and the missing traces are supplied |
| C-12 | Title and abstract say "incipient" and the finite resistance is stated openly | yes | none; kept Major because the Discussion says "Cooper pairing" and "strong evidence" | — |
| E-01 | Up to 0.55 T the pocket is as large or larger and shifts, and a second region appears | partly | answered in the block; kept Major | — |
| E-04 | The pocket is still there at 1.35 T, so the critical field is beyond the range whatever Tc does | no | severity lowered to Minor; verdict kept | Results, p. 6, and Fig. S14d (p. 20): a floor-colour region at 1.35 T. The conclusion holds; only the Tc argument needs a caveat |
| E-06 | The wording is "consistent with" and "supports"; Pauli violation and halo growth are real | partly | reasons revised; kept Major, because "supports" rests on pairing that C-12 does not establish | — |
| E-07 | The side lobes are there, filled in by background current | no | answered: faint shoulders near ±11 and ±19 mT now reported; kept Partially Supported, Major | — |
| E-09 | "Up to" describes a growth seen at lower field | partly | answered: growth to 0.55 T stated; the loss at 1.1 and 1.35 T remains | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the Fig. S5f guide line (C = −2) is shown at ν = 5/2 and conflicts with Table S1. It follows the ν = 3 feature | Removed; only the absence of a ν = 5/2 guide line remains | claims, scrutiny B, synthesis, methods | B-04 | no |
| 2 | "Integer and fractional states shown at 1.18° and 1.33°": every non-zero 1.33° entry in Table S1 is underdeveloped | Restated | claims, scrutiny B, synthesis | B-04, B-05 | no |
| 3 | E-07 said no structure at the stated spacing | Faint shoulders reported; "panels exchanged" alternative dropped | scrutiny E, synthesis | E-07 | no |
| 4 | E-08 said 10 mT cannot be read from the figure | Roughly consistent with the faint shoulders | scrutiny E, synthesis | E-08 | Unsupported to Partially Supported |
| 5 | Resistance values at the former Tc maximum were wrong, and "suppression gone by 1.1 T" overstated | "Largely lost", with values | scrutiny E, synthesis | E-01, E-03, E-04 | no |
| 6 | E-04 rated Major although survival at 1.35 T supports its conclusion | Severity Minor | claims, synthesis | E-04 | Major to Minor |
| 7 | C-02 treated a frequency above 1/4 as no evidence, and called the outside-halo trace the other side of the insulator | Restated | scrutiny C, synthesis | C-02, E-06 | Unsupported/Major to Partially Supported/Minor |
| 8 | C-09 overlooked the agreement between Figs. S14a and S15a | Restated; former main problem I-5 moved to minor points | scrutiny C, synthesis, methods | C-09 | Unsupported/Major to Partially Supported/Minor |
| 9 | D-02 said no distinct maximum at ν = −2.06; Fig. S11a shows one | Restated | scrutiny D, synthesis | D-02 | no |
| 10 | Base-resistance fraction, ΔT/Tc and the data-availability wording were imprecise | Restated | scrutiny C, synthesis | C-04, C-12 | no |

Final sweep: no source was marked as an error. The phase files were searched for the removed ν = 5/2 statement; only the Phase 0 question that prompted it remains, answered by correction 1.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened for the sources read as preprints.
Limits of this check: figure readings come from colour maps without source data. The novelty statements were not searched again. The authors' "source data" were not available.
