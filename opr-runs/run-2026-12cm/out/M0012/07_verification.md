# Verification log

Done in a fresh context: yes
Web access: yes

Date: 2026-12-26. Source checks used the copies and abstract records saved in this run; record lookups were repeated with `verify_citations.py`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Norton et al., Physica C 217, 146 (1993) | metadata | could not open | none | stays unverified; no verdict or severity rests on its content |
| C-019 | NIST Atomic Spectra Database | none | could not open (dataset DOI has no record in the registry queried) | none | stays unverified; used only as the paper's stated source |

Valid: C-001 to C-012, C-014 to C-016, C-018 (16 sources). Record lookup: 17 match (C-013 included), C-019 not found. Titles of C-005, C-012 and C-016 carry markup and were compared by eye. Two entries were repaired without a change of status: the C-001 note gave the wrong spectrometer resolution (about 2 nm; the plume spectra used 1 nm), and the C-002 quotation did not show the line it was cited for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3, B-09 | 1.84 eV; 14-30 % | 1.84; 14-28 % | 6.19 - 4.35; ln(2.25/1.34) = 0.518; x 0.5/1.84 = 0.14, x 1/1.84 = 0.28 | yes (Sr level recalled) |
| I-7, E-01 | +1.60 %, -5.67 % | same | `sim.py` re-run | yes |
| I-7, E-01 | same sign at 1-10 km/s | -1.8/-6.0, -6.3/-18.8, -0.9/-30.5 % | `sweep.py` re-run; at 20 km/s +0.3/-16.4 % | yes, 20 km/s now stated |
| I-7 | "about a tenth" of measured | 7 to 11 times smaller | 2.25/1.90 = +18 % vs +1.6 %; 1.34/2.25 = -40 % vs -5.6 % | reworded |
| E-02 | mass and radius give essentially none of the result | width ratio Sr/Cu 0.76 at alpha 1 | spreading term of Eq. S4 at 100 m/s, radii assumed | no: see correction 1 |
| E-03 | 4.5 meV; 3.3e3 m/s | same | m v^2/2 for Sr at 100 m/s; sqrt(2 x 5 eV/m) | yes |
| I-5, C-06 | 15.7, 24.8, about 50, 44 | 15.69, 24.78, 49.56, 44.22 | `xrd.py` re-run | yes |
| B-04 | standard error about 0.08; 1.3-1.6 SD | 0.079; 1.5 | 0.25/sqrt(10); (2.25 - 1.88)/0.25 | yes |
| D-09 | 4x at 300 K, 10x or more at 15 K | 4.2x; 9.4x and 33x | 0.5/0.12; 150/16, 150/4.6 | 15 K wording corrected |
| A-03 | 11.1 and 1.41 J/cm2 | same | 0.3 J / 0.027 and 0.213 cm2 | yes |

Figure values re-read: Fig. 2a, 2e, 3b, 3d, 3e, 4d-f and S3 agree with the review within its stated reading precision.

## 3. Quotations

All 37 claim texts were matched mechanically: 32 exact. B-01, D-01, D-04, D-06 and E-01 were not matched and were compared by hand; each is verbatim, broken only by hyphenation across lines. B-01 was located in the Introduction only (the Abstract words it differently); the location was corrected. E-03 is printed as 10² m/s; the registry text now shows the exponent. Source quotations for C-001, C-005 and C-014 were matched against the saved full texts (C-014 is split by the two-column layout).

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for B-03, B-09, E-02 and E-04; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Critical) | XRD, transport and the model agree; spot shape changes composition in other oxides | yes, block and I-1 | none | — |
| B-01 (Critical) | OES is offered as a plume-state indicator, to be validated by the films | yes: no composition calibration, so selectivity stays unshown | none | — |
| B-02 (Critical) | Other Cu I lines are present, so Cu 521.8 nm should contribute | no | answered in B-02: a blend with unknown Sr share | — |
| F-01 (Critical) | The pairing is offered as a basis for later calibrated feedback | yes: depends on A-01 and B-01 | none | — |
| B-03 (Major) | The number is an instrument specification that no result uses | no | severity lowered to Minor | Sec. 2.2: the ratio uses integrated Voigt areas; correcting the specification leaves every trend as written; the blend is carried by B-02 |
| B-04, B-07 | Trends within each mode are opposite | yes, I-4 | none | — |
| B-09 | The paper calls OES a plume-state indicator (Sec. 2.1) | yes, block | confidence lowered to Medium (Sr level recalled) | — |
| C-04, C-06, C-08 | O2 pressure fixed; wording is "suggests" and "consistent with" | partly | answered in C-04 (ozone was needed in C-006) | — |
| C-07, D-11 | "Trends" means the general direction | yes, blocks | none | — |
| D-03, D-05, D-06 | XRD "suggests" the labels; XAS is offered as qualitative | yes | none | — |
| D-07, D-10 | Matched-thickness pair orders as the XRD ratio does | no for the pair | answered in D-07 and D-10; verdicts kept | — |
| E-01 | Stated as phenomenological and not quantitative (Sec. 2.5, S4) | yes: abstract and conclusion drop the caveat, and the velocity sensitivity is not stated | none | — |
| E-02 | Mass and radius do give different distributions; the role of alpha_Sr is stated | no | verdict changed to Partially Supported, severity lowered to Minor | Sec. 2.5, paragraph on the circular contours, and S4: the narrow Sr distribution comes from alpha_Sr; the abstract and conclusion do not rest on the mass and radius attribution |
| E-03 | sigma0 is a dispersion, not a mean velocity | no | answered in E-03; verdict kept | — |
| E-04 | Worded as an expectation that Sec. 2.5 tests; alpha_Sr declared undetermined | no | severity lowered to Minor | S4, "not independently determined"; the conclusion states only the lateral-length result, which E-01 judges |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 was called Contradicted from Table S1, which gives the spot-size change of the ratio, not whether Sr and Cu distributions differ | Partially Supported, Minor | group_E, 06 | E-02 | yes: Contradicted to Partially Supported |
| 2 | B-03 rated Major | Minor; moved to minor points | group_B, 06 | B-03 | severity only |
| 3 | E-04 rated Major; block said the model does the opposite of the expectation, which it does not | Minor; text rewritten | group_E, 06 | E-04 | severity only |
| 4 | B-09 confidence High while an input is recalled | Medium | group_B, 06 | B-09 | no |
| 5 | Oxygen effects stated without the condition in C-006 (ozone); a strain source cited for thickness and oxygen; "by as much" not shown | qualified | group_C, group_D, 06, citations | C-04, D-07, D-10 | no |
| 6 | "10x or more"; "about a tenth" | "about 9x or more"; "7 to 11 times smaller" | group_D, group_E, 06 | D-09, E-01 | no |
| 7 | Model velocity range and dispersion point incomplete | stated | group_E, 05, 06 | E-01, E-03 | no |
| 8 | C-001 note, C-002 quotation, B-01 location, E-03 exponent | repaired | citations, registry, group_B, group_E | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:
- C-013 (Norton, the paper's reference [6]): the flag in D-10 that search summaries suggest electron carriers; the paper's XRD-to-Sr-content mapping (C-04, C-06) could not be checked against it.
- C-019 (NIST database): line strengths of the Sr and Cu lines near 522 nm were not compared (B-02).
- Abstract only: C-006 to C-012, C-016, C-018.
- Recalled, not verified: the Sr I upper-level energy (B-09), the anomalous-dispersion factors and scattering coefficients in the XRD calculation (C-06). The hard-sphere radii and gas temperature in the model calculation are assumed.
