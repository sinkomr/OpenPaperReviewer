# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the downloaded sources, not the reasoning that produced them)
Web access: yes

## 1. Sources

List of sources with result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Nagamatsu et al. 2001 | metadata | could not open | — | stays unverified; no finding or verdict rests on it |

Valid: C-001 to C-011 (11 sources). Records of all 12 entries matched (`verify_citations.py`). Quotations of C-002, C-003, C-004, C-005, C-008, C-010 and C-011 were matched against the downloaded full texts; the abstracts behind C-001, C-006, C-007 and C-009 were fetched again from OpenAlex and support the statements attached to them. The sources behind Major findings (C-002, C-003, C-004) were opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-14 | 0.62 and 0.51 T/K at 15.3 GPa; 4.0 T per unit T/Tc | 0.62, 0.51, 4.0 | 2.0/(0.50×6.5); 3.3/6.5; linear fit of the five points, −4.03 | yes |
| B-14, B-15 (2.4 GPa) | −0.3 T/K assuming Tc 6–7 K; slopes differ about 2× | Tc not stated; Run IV has 3.1 K at 2.4 GPa, giving 0.6 T/K | 1.87/3.1; 1.6/3.1 = 0.52 | no, corrected |
| B-12 | 9.99 and 14.3 nm | 9.99 and 14.35 nm | sqrt(Φ0/2πHc2) | yes |
| B-13 | about 12 T | 12.0 T (5.7 T for 3.1 K) | 1.84 × Tc | yes |
| A-04 | volume step about 12 % | 12.1 % | 1 − 82.1/93.4 | yes |
| C-03, 00_extraction | nh 1.0e25 m⁻³ at 0.8 GPa | 8.9e24 | marker centre against log-axis ticks in the embedded Fig. 5 image | no, corrected (other hole values re-read too) |
| C-03, methods 2 | no fit with fixed densities; 12 % Hall error, MR 0.002 % | with ρ0: 12 %. To ρyx alone: 4 % rms, with unphysical ρ0 and MR. To ρyx + MR(9 T): 12 % | least squares, several hundred starts | partly; statement narrowed |
| C-03 | free fit: ne 7e24, nh 1e24, 3.5 % | 7.4e24, 9.7e23, 3.5 % | same | yes |
| C-05 | 1.3e25 "at 9 T" | the 0.8 GPa curve ends near 8.5 T; 1.2e25 at 8 T | B/(e ρyx) | no, corrected |
| C-04 | only electrons peak at 2.9 GPa | holes also have a local maximum there (2.3, 3.2, 2.7e25) | pixel positions | no, corrected |
| F-02 | listed values not monotonic | 39/1.781, 7.7/2.779, 5.8/2.795, 2.45/2.943 are monotonic | ref. 8 Table 3 | no, corrected |
| D-07 | r = 0.50 and 0.84; 15 % | 0.50, 0.84, 15 % | interpolated Tc against DOS | yes |
| F-05 | dTc/dP ≈ −1.11 K/GPa | −1.11 ± 0.02 | C-002 text | yes |

## 3. Quotations

`build_claims.py --paper`: 53 of 54 claim texts exact, B-11 matched as words only (symbols; not Critical or Major), none missing. The synthesis misquoted F-05 as "Compression universally enhances Tc"; replaced with the paper's words.

## 4. Consistency

`claims.json` was built from the registry and blocks. A script compared all 54 rows of synthesis Appendix A (tier, verdict, severity, confidence) with it: no differences after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | Refinements are in Fig. S2b | yes: not available | none | — |
| B-06 | Runs I and III peak at 2.6–2.7 GPa at 6.4–7 K; "approximately" | no | verdict raised to Supported, Major removed | Fig. 5d (p. 13): Runs I and III peak at 2.6–2.7 GPa, Run II plateau contains 2.5; run spread stays under B-09 |
| B-07 | Fig. 5d shows 8.1 and 7.85 K, above Run III's first maximum | partly | wording corrected (two pressures, not one); kept: one run, curves not available | — |
| B-09 | All runs superconduct | yes | none | — |
| B-14 | A units slip that does not touch the abstract or conclusion | no | severity Major → Minor | p. 8: the slopes feed only the hedged "may differ fundamentally"; pp. 2 and 15 do not use them, and Hc2(0) and ξ recompute |
| B-15 (consequence) | — | — | text corrected: the difference may vanish altogether | — |
| C-03 | Only ρyx was fitted, and that can be roughly matched within reading error | no | verdict Contradicted → Unsupported; Major kept | p. 9: the claim is a fit of ρyx(B) with four free parameters; the densities still fail against Fig. 2a |
| C-04 | Both densities do peak at 2.9 GPa in Fig. 5a | no | Contradicted → Unsupported; Major → Minor | Fig. 5a (p. 13); the conclusion (p. 15) does not use carrier densities |
| C-05, C-07 | ρyx becomes linear above 7 GPa | yes (curvature fades, sign unchanged) | none | — |
| D-03 | Figs. S6–S7 hold the calculation | yes | none | — |
| D-05 | The paper says "calculations indicate" | noted but rated Major | Major → Minor | abstract (p. 2) and conclusion (p. 15) already attribute topology to calculation, so a rewording on p. 12 leaves them standing |
| D-07 | DOS dip and peak match Tc | yes | none | — |
| E-01 | MR and Hall curvature change near 7 GPa | yes | none | — |
| E-02, E-03 | Calculated hole pocket supports hole-like transport qualitatively | yes: pocket at 15.6 GPa, change claimed at 7 GPa | none | — |
| E-04 | "Following" states a sequence: Tc falls after the transition | no | verdict raised to Supported, Major removed | Fig. 3a (p. 10) completion at 2.8 GPa; Fig. 5d Runs I and III decline from 2.6–2.7 GPa |
| E-05 | Transition spans 1.7–2.8 GPa; Run II reaches 7 K by 2 GPa | partly | answered with Runs I and III; Major kept; confidence High → Medium | — |
| E-06 | First maximum does coincide with the transition | yes | none | — |
| F-04, F-06 | Bands are labelled visual guides; "approximately" | yes | none | — |
| F-05 | Refers to Table S1 systems | partly | KZnBi counterexample removed (no honeycomb in Pnma); MgB2 suffices; Major kept | — |
| F-07 | "Diverse structural manifestations" covers the Pnma phase | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Hole density at 0.8 GPa read high; "no mobilities fit" overstated | Re-read; test restated with ρyx-only and ρyx+MR fits; figure redrawn | 00, 03 C, 05, 06, figure | C-03, C-05 | C-03 to Unsupported |
| 2 | Hole peak at 2.9 GPa overlooked | Block rewritten | 03 C, 06 | C-04 | Unsupported, Minor |
| 3 | 2.4 GPa slope assumed Tc 6–7 K | Run IV value given; conclusion conditional | 03 B, 05, 06 | B-13, B-14, B-15 | B-14 severity Minor |
| 4 | E-04 and B-06 rated below what Fig. 5d supports | Raised to Supported; finding I-1 recast | 03 B, 03 E, 05, 06 | B-06, E-04, E-05 | yes |
| 5 | D-05 severity too high for a wording point | Minor | 03 D, 06 | D-05 | severity only |
| 6 | F-02 said listed values were not monotonic | Replaced | 03 F | F-02 | no |
| 7 | F-05 used a counterexample from a phase without honeycomb | Removed | 03 F, 06 | F-05 | no |
| 8 | "Only one point reaches 8 K" | 8.1 and 7.85 K, both Run III | 03 B, 06 | B-07 | no |
| 9 | Misquotation of F-05 in the synthesis | Paper's words | 06 | F-05 | no |

Major findings went from 22 to 17; no finding is Critical. Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (MgB2 discovery paper), bibliographic record only; no statement of the review relies on its content.
