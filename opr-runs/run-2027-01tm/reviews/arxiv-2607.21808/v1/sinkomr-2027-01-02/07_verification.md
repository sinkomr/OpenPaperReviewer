# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (full text, copies read in this run), C-008 (publisher abstract, re-fetched in this phase) (9 sources). Record lookup: 9 of 9 match. The titles of C-004 and C-005 in `citations.json` are those of the records.

Quotations were matched against the downloaded text of each source (C-008 against the publisher page). C-004, C-005 and C-006 were also checked for the specific content the findings use: bulk flux-grown crystals and no thin-flake data (C-004); Table I tau orders and the list of Seebeck channels (C-005); the value of about 2×10⁻¹⁵ V m/K² in Fig. 5 (C-006).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-3 | 2.4% | 2.4% | 0.205/8.65 | yes |
| B-01 | r = 1.047 | 1.049 | (1+0.0237)/(1−0.0237) | yes |
| B-01, I-3 | 60, 65 µV/mA²; 9% | 60.0, 65.2; 8.7% | 360/2.45², 345/2.30² | yes |
| B-01 | ratios 1.8 and about 5 | 1.80; about 5 | (17/2.17²)/(12.7/2.52²); 4.4/0.9 | yes |
| B-03, I-4 | 0.036, 0.053; 0.032, 0.027 | same | 0.61/17, 0.67/12.7, 11.5/360, 9.3/345 | yes |
| D-02, I-6 | slopes 57, 8.2, 1.85; 3.0, 4.9, 8.4 | 57.5, 8.1, 1.8; 3.0, 5.0, 8.4 | dashed lines of Figs. 1h-j, 2e-g | yes |
| D-02, I-6 | 0.47, 2.2, <0.15; 2.8, 0.56, 0.57 | same | Fig. 3 / (slope × 10⁻⁷) | yes |
| E-05, I-2 | intercept about 0.35×10⁻⁶ | about 0.3 (band about 0.15-0.55) | Fig. 3b inset | yes |
| B-06 | 28% | 28% | 0.37/0.29 | yes |
| B-07 | 13% | 12.6% | 6×0.044/2.1; factor 6 from Eq. 14 | yes |
| A-07 | factor 1.5-1.7; 2-3 | 1.64; 2.7 | 1/(1−0.39), squared | yes |
| D-06 | 2×10⁻⁷ µV cm/K² | 2×10⁻⁷ | 2×10⁻¹⁵ × 10⁸ | yes |
| D-08 | about 100 K | 101 K | 9.5×(2.45/0.75)² | yes (an extrapolation) |
| D-04 | twelvefold | 12.1 | 4.25/0.35 | yes |

## 3. Quotations

All 39 claim texts were compared with the paper by `build_claims.py`: 35 exact, 4 as words only (A-01, E-02, E-04, E-05; reference numbers and symbols), none missing. The four were compared by hand with the extracted text and agree.

## 4. Consistency

No difference between the scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks after them. The synthesis title did not match the paper's title (row 1 below).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | SI XI states that the data allow only two parameters and that more study is needed | no, but the abstract says "demonstrate" and ignores the caveat; NLS having no Berry-dipole term does not show a Berry contribution elsewhere | none (Critical stays) | — |
| A-07 | XII.C quotes a difference below 5% | that figure compares anisotropic with isotropic flake | answered with evidence | — |
| B-01 | the two heaters are nominally symmetric and 2ω normalizes them | yes, their responses differ and flake heating is not measured | none | — |
| B-03 | a separation using the field-induced Nernst signal is proposed; ∇aT exceeds ∇bT tenfold | yes; no result shown, and the argument does not cover the dS/dT term | none | — |
| B-04 | SI VI.B says the non-reversing signal can come from a parasitic gradient | yes; it does not restore the transverse-Seebeck attribution, and conclusions still use the NLN channel | none | — |
| B-06 | capacitive pickup is odd-harmonic; Si/SiO2 data are frequency independent to 107 Hz | partly | answered with evidence; verdict and severity lowered | SI VIII (Fig. S12) and SI IX (Fig. S14), with identical 2ω panels in Fig. S13: the exclusion of capacitive coupling stands, and a 28% difference in one unsymmetrized 5 K sweep changes no conclusion on whether a signal exists |
| C-03, F-03 | worded "within our experimental resolution"; second geometry explained by allowed terms | yes; one material and temperature, explanation untested | none | — |
| C-04, D-08, D-09 | symmetrized signals survive and scale with gradient squared | yes, the remainder scales the same way | none | — |
| D-01 | values are called lower bounds (SI VI.E) | yes (D-07); the main text states them without that caveat and D-02 remains | summary reworded | — |
| D-02 | Fig. 3 may use other sweeps or devices | yes; none is named, and SI II states a single 2√2 prefactor | answered with evidence | — |
| E-01, E-02, E-03 | the source of σ is stated; two-parameter fit chosen for few points | yes | none | — |
| E-04 | the first sentence (no Berry-dipole term in NLS) is correct and supported by C-005 | yes, in the block | verdict lowered to Partially Supported; severity stays Major | SI XI, p. 31: the first sentence holds; the exclusion of the linear term does not follow from it |
| E-05 | true for WTe2; the TaIrTe4 intercept is small beside the NLN one | yes; 0.3 exceeds most TaIrTe4 NLS values below 55 K | verdict lowered to Partially Supported (rubric: a narrower form holds); severity stays Major | Fig. 3a inset: the WTe2 NLS intercept is near zero |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Synthesis title was not the paper's title | Paper's title | 06 | — | no |
| 2 | B-06: reply in SI VIII and Fig. S14 not weighed; a narrower form holds | Contradicted, Major → Partially Supported, Minor; I-7 removed from main problems and added to minor points | 03 B, 05, 06 | B-06 | yes |
| 3 | E-04 judged Contradicted although its first sentence is supported | Partially Supported (Major); summary reworded | 03 E, 04 ref_29, 06 | E-04 | yes |
| 4 | E-05 judged Contradicted although it holds for WTe2 | Partially Supported (Major); summary reworded | 03 E, 06 | E-05 | yes |
| 5 | D-01 "at least a factor of 2" is not established | "could be a factor of 2 or more" | 03 D | D-01 | no |
| 6 | I-6 said the flake changes the b gradient by 39% | 39% smaller than the a gradient, otherwise equal | 06 | A-07 | no |
| 7 | D-02 and A-07 did not meet two passages (SI II prefactor; the 5% figure) | Added | 03 A, 03 D | D-02, A-07 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 was read as an abstract only. Ref. 36 (TaIrTe4 thin-flake symmetry) was not opened and the review does not rely on it: the TaIrTe4 half of A-01 rests on the shared space group.

Not re-checked in this phase: the digit-level pixel readings of Figs. S13 and S15 at 300 dpi (checked at lower resolution, S15 not re-opened); the searches behind F-01 and F-02, which were not logged and cannot show absence. Run record: the session tool reports claude-sonnet-5-6 at effort medium, as in `run.json`.
