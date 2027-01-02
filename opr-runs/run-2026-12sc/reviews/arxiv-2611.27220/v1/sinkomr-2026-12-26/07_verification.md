# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the opened source copies, without the reasoning that produced them)
Web access: yes (record lookups; source texts checked in the copies opened in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Zhao et al., Nat. Phys. 2026 | metadata | could not open (open-copy search logged in Phase 4) | — | kept as unverified; only F-05 (Minor) touches it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008 (7 sources). Record lookup: 7 of 8 matched at once; C-007 lacked the year in its reference string, which was added. Paper reference 24, reported not found in Phase 1, matches with the full DOI.

C-001 to C-005, C-007 and C-008: the statements attached to them were searched in the source texts. C-001 also says that mixed phases can exist between the structural types and that 4H stackings are close in energy in its calculations; A-01 now says so.

## 2. Numbers

Figure values were re-read from page renders of the paper.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 ξc, 2H and 6R | 3.1, 5.5 nm | 3.06, 5.55 nm | 4.85²/7.69; 7.45²/10.00 | yes |
| E-01 ξc, 4H | about 3 nm | about 3-4 nm | near-Tc slopes give about 3, low-temperature values of Fig. 2e about 4 | changed to 3-4 |
| E-10 6R intercepts | 1.48, 0.645; 1.15, 0.64 | same | Figs. S14d, S15d against Fig. 5g | yes |
| E-10 6R fields in tesla | 6.5, 2.8; 4.9, 2.7 T | 6.5, 2.8; 4.9, 2.7 T | intercept × 1.84 × 2.4 K (x = 0.7) or × 1.84 × 2.3 K (x = 0.8) | yes |
| E-10 "comparable with or above 4H" | — | not so for B∥ | 4H x = 0.6 near-Tc linear intercept about 10 T; near T/Tc 0.78, about 2.2 T against 1.0-1.7 T | **no**; corrected |
| E-02, E-11 ratios | 2.9, 3.2, 3.3 | 2.88, 3.17, 3.28 | 4.9/1.7; 4.6/1.45; 5.9/1.8 | yes |
| B-02 c/6 | 6.541 Å | 6.5406 Å | 39.2434/6 | yes |
| B-03 vdW gaps | 3.00, 2.91 Å | 2.997, 2.908 Å | (0.53772 − 0.46136) × 39.2434; (0.43039 − 0.31820) × 25.9219 | yes |
| E-07 slope implied by α = 5.2 | 5.3 | 5.31 | 5.2/(√2 × 0.693) | yes |
| E-07 WHH curve at T/Tc 0.06 | 0.74, 2.3 BP | 0.74, 2.30 | Eq. 3 solved again with the Phase 3 script | yes |
| D-01 to D-03 midpoints | 3.75, 2.9, 2.4 K | about 3.8, 2.9, 2.4 K | insets of Fig. 2a,d,g | yes |
| D-07 d-wave floor | about −7.8 | about −7.8 | Fig. S17d, against −γn = −6.3 | yes |
| E-03 4H out-of-plane, S12c against Fig. 2e | about 1.6 against 2.8 T | about 1.6 against 2.7-3.0 T | 0.49 × 1.84 × 3.0-3.3 | yes |
| E-09 consistent lengths | 5.4, 8.9 nm | 5.39, 8.94 nm | 4.85 × √(4.5/3.65); 7.69 × √(4.5/3.33) | yes |
| A-05 excess Nb | 4-16 % | 3-16 % | Nb/(Se+Te)/0.5 from Fig. S1b | **no**; corrected |

## 3. Quotations

All 43 claim texts were matched by script against the plain-text extraction: 36 exact, 1 as words only (E-02), 6 not found (B-04, C-04, C-06, D-05, E-05, E-07). All seven were compared by hand with the layout text and agree; the misses come from line-break hyphens, symbols and page breaks. The C-002 quotation was shortened to the part that is contiguous in the extracted text.

## 4. Consistency

No difference between scrutiny blocks and synthesis table was found before the changes below. `claims.json` was built from the blocks by script.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | "Dimensionality" means relative coherence: 6R is only more three-dimensional than 4H (pp. 17, 26), and H layers are 1.3 nm apart, not 0.65 nm. | partly | answered with evidence: ξc of 3-6 nm also exceeds 1.3 nm; pp. 16 and 25 claim quasi-2D and enhanced 2D states, so a difference in degree of anisotropy is a different claim. Critical kept | — |
| F-02 (Critical) | A roadmap is an outlook; composition does select polytype and anisotropy. | partly | kept: the sentence and p. 26 offer control of dimensionality, which rests on E-01 | — |
| E-03 (Major) | At 1.8 K the angular field over BP is higher in 4H than in 2H. | yes (narrow excess, E-03, E-14) | none | — |
| E-10 (Major) | At fixed temperature the 6R fields really are several times lower. | no | verdict lowered from Contradicted to Partially Supported; Major kept | Figs. S14b, S15b, S14d, S15d: Bc2 and anisotropy are lower in 6R, so the direction holds; only the size from Fig. 5g fails |
| E-11 (Major) | The measured ratios rise from 2H to 4H. | partly | verdict changed from Unsupported to Partially Supported; Major kept | Figs. 2c, S11f, 2f: 2.9, 3.2, 3.3 |
| D-01 | 4.5 K is an onset; the ordering of Tc is unchanged. | yes (ordering) | severity Major → Minor | Fig. 2a,d,g insets and Methods p. 7: with midpoints, 2H > 4H > 6R still holds |
| D-02 | As D-01. | yes | severity Major → Minor | as D-01; p. 16 claims only a slightly reduced Tc |
| D-03, D-04 | The suppression holds at any criterion. | yes | none (D-03 is a headline claim that stands only in narrower form; D-04 lacks data for x = 1.0-2.0) | — |
| D-07 (Major) | No conclusion uses the gap structure. | partly | severity Major → Minor | Abstract p. 2 and Conclusion pp. 25-26 state no gap result; p. 19 uses the heat capacity only for bulk superconductivity (D-06) |
| A-05 (Major) | The paper uses EDS only to track Se/Te and discloses the Nb refinement result. | no | severity Major → Minor | p. 37 (Nb occupancy above unity) and p. 24 (stacking not isolated from chemical change); confounding is carried by F-01 |
| E-13 (Major) | The paper says only that 4H is highest, with a rise from 2H and a fall to 6R, which is true. | partly | severity Major → Minor | p. 24 and Fig. S23: 5.1, 6.7, 5.65; the 6R-above-2H order is a caveat |
| B-02, B-03 (Major) | Abstract and conclusion do not use c/n or the gap. | partly | kept: these are the only structural quantities shown across the 6R-1T boundary, where no 1T diffraction is given, and p. 23 calls the collapse crucial | — |
| E-04, E-05, E-07 | "Upward" is loose wording for an enhancement; the fit is illustrative. | yes | none: pp. 16 and 26 use the curvature and the fit as support for reduced coherence | — |
| A-01, C-01, E-02, E-08, E-12, F-01 (Major) | The paper words them as compatibility and relative statements. | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 6R zero-temperature fields said to be comparable with or above 4H, and the reduction of Bc2 said to be absent | A smaller reduction exists at matched temperature | 03 group E, 06 | E-10 | yes: Contradicted → Partially Supported |
| 2 | E-11 called unsupported although like-for-like ratios rise | Narrower statement established | 03 group E, 06 | E-11 | yes: Unsupported → Partially Supported |
| 3 | Severities above what the rubric's tests give | Lowered to Minor; synthesis problems regrouped, former I-9 moved to minor points | 03 groups A, D, E; 06 | A-05, D-01, D-02, D-07, E-13 | no |
| 4 | "Every phase" is three-dimensional; H-layer spacing not considered | Limited to the measured phases; 1.3 nm added | 03 group E, 06 | E-01 | no |
| 5 | Excess Nb range | 3-16 %; 2H crystal reads x about 0.3 in Fig. S1, added | 03 group A, 05, 06 | A-05 | no |
| 6 | Fig. 5g x = 0.2 values not checked | They match neither Fig. 2c field; added | 03 group E | E-11 | no |
| 7 | Literature summary of C-001 incomplete; "onset" attributed to C-003 | Completed; "onset" removed | 03 groups A, F | A-01, F-04 | no |
| 8 | An unopened source (WHH 1966) named as the standard for α | Replaced by the paper's own Eq. 3 and definition | 05 | E-07 | no |
| 9 | Reference 24 listed as not found | All 50 match | 01 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 46), the BaTa2S5 half of F-05.
Not independently confirmed: the alpha-model heat-capacity values of D-07 were not recomputed (the negative-heat-capacity point was read from the figure); Fig. 2 and S-figure values carry reading errors of a few per cent; no person has checked the review.
