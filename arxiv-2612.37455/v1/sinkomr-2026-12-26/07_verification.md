# Verification log

Done in a fresh context: yes
Web access: yes (publisher pages refused access; hosts blocked by the network policy were not retried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Yamaguchi et al., J. Phys. Soc. Jpn. 94, 043701 (2025) | metadata | could not open (as logged in Phase 4) | — | stays unverified; no finding rests on it |

Valid: C-001 to C-015, C-017, C-018 (17 sources). Records: verify_citations.py matched 17; the Zenodo DOI (C-017) has no record in that registry and was checked against the deposit's description and files. Titles with markup (C-003, C-004, C-006, C-007, C-016) agree by eye. Full-text quotations of C-001, C-002, C-004 to C-007, C-009 to C-011, C-014 and C-015 were matched against the saved copies; abstracts of C-003, C-008, C-012, C-013 were read again through OpenAlex. C-018 was added for the statement that Ref. 1's article number is 79, which had no source. The C-012 quotation shows only the scope of that abstract, which is all the review uses it for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-03 free fit, Fig. 2d points | 74 ± 5 T, −0.17 ± 0.27 | 74.3 ± 4.5, −0.17 ± 0.27 | least squares, n = 2–6 | yes |
| C-02 raw minima, five / four | 70 ± 6, 0.02 ± 0.35 / 81 ± 6, −0.47 ± 0.30 | 70.2, 0.02 / 81.2, −0.47 | same | yes |
| C-03 maxima, indices 3,4,5,6,8 | 80 ± 2 T, 0.12 ± 0.14 | 80.3 ± 2.1, 0.12 ± 0.14 | same | yes |
| C-03 σxx extrema from Fig. 3 data | "σxx minima at ρxx maxima" | σxx minima at 16.2, 19.6–20.0, 28.8, 31.9 T; ρxx minima at 16.1, 19.8, 28.0, 31.7 T | σxx = ρxx/(ρxx² + ρxy²), antisymmetrized 29Nov05/29Nov03 | **no**: removed |
| C-03 spin splitting "shifts SdH phases" | phase alternative | cos(1.6π) = +0.31 | first-harmonic spin factor keeps its sign | **no**: reworded |
| B-06 refit | paper indices 59 ± 5, 1.2 ± 0.35; even 83 ± 2, −0.08 ± 0.13 | 59.1, 1.18; 83.3 ± 1.6, −0.08 | Fig. 2d points | yes |
| B-08 rotated Hall values | 14% above quantized | ν = 4, 5 values 5–6% below; ν = 6 step 0.81–0.84 of ν = 5 | file list gives 12 nA for these sweeps, 10 nA had been used | **no**: B-08 re-judged |
| A-03 field reversal | up to about 2 times | 1.3 to 2.8 times (5–32 T) | 379/646, 169/438, 22/62 and others | **no**: corrected |
| C-01 spread | 5–15% | a few per cent | 80.3 against 82.8 T; 81.2 against 82.8 T | **no**: corrected |
| D-04 4 BL ν = 3 and 5 | merged by 32° | second ν = 3 minimum is a shoulder from 32° to 37°; ν = 5 pair separate to 37° | deposit sweeps replotted | **no**: D-04 re-judged |
| D-08 | 3.2/250 = 0.013; 0.009 needs g ≈ 356 | 0.0128; 356 | division | yes |
| D-02, D-03 | 3.09–3.27; 1.54–1.63 | 3.09, 3.27; 1.54, 1.63 | 4 cos θc, 2 cos θc | yes |
| E-02 | 2.0 nm, 1.1 nm, about 0.1 meV | 1.96, 1.07 nm, 0.1 meV | E = e²B²⟨z²⟩/2m* | yes |
| B-04, C-08 | 1.23, 1.20 e16 m^-2; 182 Ω/T | 1.23, 1.20; 182 | 1/(eR_H); 0° fit | yes |

## 3. Quotations

All 41 claim texts were matched mechanically: 20 exact, 18 as words only, 3 not found (B-03, B-06, C-10), which were compared by hand and are verbatim apart from line-break hyphens and the marked ellipsis. Pages of the Critical and Major claims were checked against the text's page numbers. Fig. 2–4, 6–8 were viewed for the findings that rest on them.

## 4. Consistency

claims.json is built from the blocks by build_claims.py; synthesis Appendix A was rewritten from the same blocks. The registry texts did not change. The generator script used in Phases 2–3 (outside the review folder) was not updated, so rerunning it would undo these corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | "predominantly" pure, and averaging removes mixing | yes: ρxx itself differs by 1.3–2.8 times | none | — |
| B-05 | transition is defined by ρxx = 0 and plateaus | yes | evidence added (low-field slope in the 27.3° pair) | — |
| B-06 | low-field minima may be indexed 7, 8 | yes: F/B = 8.0 and 9.9 | none | — |
| C-01 | equal within the ±1.3 T error bar | partly | narrower statement corrected; Major kept by the headline rule | — |
| C-02 | ν = 6 feature is obscured by holes, so four points | no | verdict lowered (Contradicted → Partially Supported), severity Major → Minor | Sec. III A, p. 9: without the fifth point the stated values are recovered within their uncertainty |
| C-03 | maxima at integer, minima at half-integer filling | no | verdict lowered (Unsupported → Partially Supported), Critical → Major, High → Medium | Figs. 2c, 2d (p. 23) and 3 (p. 24): the phase shift is in the data; the Berry-phase reading and the carriers remain unshown |
| C-04 | the π phase appears at the transition | no | answered with evidence (integer maxima continue below 15 T) | — |
| C-05 | no valley splitting, so one band; Ref. 14 sees S1 near Γ | yes | none | — |
| C-06 | antisymmetrization is the standard remedy | partly | answered in the block; confidence High → Medium | — |
| C-10 | offered only as one possibility | no | severity Major → Minor | Sec. IV A, pp. 12–13 ("could be"): no conclusion rests on it |
| C-11 | one of four options; M states later said to be empty | no | severity Major → Minor | Sec. IV A, pp. 12–13: conclusions stand once the attribution is corrected |
| D-04 | only "similar" is claimed; shoulders remain | no | verdict lowered (Contradicted → Partially Supported), confidence Medium | Sec. III B, p. 10 and Fig. 6 (p. 27): ν = 5 closes alike, ν = 3 within about 5–7° |
| D-05 | same ratio in both | yes (holds for 100 BL) | text updated after D-04 | — |
| D-06 | "extrema structure" includes shoulders | partly | text narrowed to shoulders, sweep end, 33.4° pair; confidence Medium | — |
| D-07 | "bulk" means the bulk-derived states of the 41 nm film | no | verdict lowered (Unsupported → Partially Supported), Critical → Major, Medium | Sec. IV A, p. 12; Sec. III B, p. 10: similarity holds for Bf and g m*, not g and m* separately |
| D-08 | masses remain "physically reasonable" | yes: the arithmetic and the agreement are wrong | none | — |
| E-01 | alternative (diamagnetic shift) is stated | no | severity Major → Minor | Sec. IV C, p. 14 and Sec. V, p. 16 ("could be"): no headline conclusion uses 9 T |

C-03 is the closest call: a referee who requires a reliable σxx before any Berry-phase statement would keep it Unsupported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | σxx minima said to fall at ρxx maxima; the deposit's data give the opposite | removed; C-03 re-judged | group_C, synthesis | C-03 | yes |
| 2 | spin splitting of 1.6 given as a source of phase shift | reworded | group_C, synthesis | C-03 | with 1 |
| 3 | five-point 4 BL fit used a point that is not a reliable index 6 | four-point and maxima fits stated | group_C, synthesis, methods | C-01, C-02, C-03 | yes (C-02, C-03) |
| 4 | 10 nA used for sweeps taken at 12 nA; ν = 6 plateau said to be uncheckable and not shown | recomputed; plateau is visible | group_B, synthesis | B-08 | yes: Partially Supported/Minor → Supported |
| 5 | 4 BL shoulders missed; ν = 5 not examined | rewritten | group_D, methods, synthesis | D-04, D-05, D-06 | yes (D-04) |
| 6 | "up to about 2 times"; "5–15%" | 1.3–2.8; a few per cent | group_A, group_C, methods, synthesis | A-03, C-01 | no |
| 7 | severities above the rubric's tests | C-10, C-11, E-01 to Minor | scrutiny, synthesis | C-10, C-11, E-01 | severity only |
| 8 | D-07 ignored the paper's use of "bulk" | narrowed statement | group_D, synthesis | D-07 | yes |
| 9 | F-05 blocked by C-03 only | blocked by C-05 | group_F | F-05 | no |
| 10 | Ref. 1 article number had no source | C-018 added | citations, synthesis | — | no |
| 11 | limits section gave 10 and 20 nA | 10/12 nA (100 BL), 20 nA (4 BL) | synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (Ref. 34); only the statement that it could not be judged.

Not checked: published versions of sources read as preprints; which contacts and sweeps the paper's figures use (inferred from peak positions); the current actually applied (taken from the deposit's file list; at 12 nA the plateaus read 3–9% off their quantized values).
