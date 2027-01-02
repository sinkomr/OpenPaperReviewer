# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010, C-011, C-012, C-014 | Pan 2027; Legros 2008; Bizana 2023; Izadi 2017 | metadata | could not open (Phase 4 search logged) | — | kept as unverified |

Valid: C-001 to C-009, C-013, C-015, C-016 (12 sources). Records: 16 of 16 match (verify_citations.py). Quotations were matched against the downloaded text (C-003, C-004, C-005), the current abstract (C-006 to C-009, C-013, C-015, C-016), or read by hand (C-002; C-001 refetched from PubMed Central, since the saved copy of [28] was not the article).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | 1.7 to 2.3 | 1.72, 2.30 | 0.062/0.036; 0.076/0.033 | yes |
| A-10 | 0.10 nm/s; 28 s | 0.10; 28.2 | 0.31/3.1; 0.31/(0.033/3) | yes |
| A-09 | 1.2 and 1.9×10⁻⁵ s⁻¹; 5–8× | 1.21, 1.86; 5.4–8.3 | 0.16%/132 s; 0.26%/140 s | yes |
| D-07 | slope × size 138, 189, 147° | 137.6, 188.7, 146.9 | 8.60×16; 3.43×55; 1.58×93 | yes |
| D-07 | 57.3/ℓ °/nm | 70/ℓ | 120° junction, fixed arm ends: RMS opening-angle change 1.22 D/ℓ rad (numerical) | no, corrected |
| B-03 | 112%, 164% from b | rate ranges 0.37, 0.40 | ln 2.12/2.03; ln 2.64/2.42; match Fig. 5c | yes |
| A-05 | 28% traceable | 0.278 | 0.22/0.79 | yes |
| A-12 | 5,518 | 5,518 | 593+3,219+1,706 | yes |
| A-02 (new) | Fig. 1e bar ≈ 240 nm | 243 nm | bar 218 px × 0.889 = 194 px of [19]; 399 px = 500 nm; map match r = 0.94 | — |

Figures reread at 300–600 dpi: 1, 3, 5, 6, 7 and Fig. 1 of [19]. Fig. 7c1 labels confirmed (D-04).

## 3. Quotations

All 42 claim texts were matched against the plain text: 38 exact, 1 as words only (A-02, line break in "Al-200"), 3 not found (A-03, C-04, D-09: page break or hyphenation), each confirmed verbatim by hand.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; the synthesis appendix was updated for A-10 and C-07. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Authors traced their own films; Fig. 1e is illustrative | partly | kept; evidence added (Fig. 1e is [19]'s map) | — |
| A-10 | Accumulation before magnitude; plotted values imply a small floor | no | severity Major → Minor | SI S1; Fig. 5a (Ni reaches 0.009 nm/s); Fig. 3d stationary boundaries. The reported falls and the Al contrast survive a floor of that size; only Δt and calibration need stating |
| A-11 | 5,518 tracks with time histories; Ni examples in Fig. S4 | yes | none | — |
| B-05 | Both Al films stay flat despite different size and thickness | no | answered; kept | — |
| B-06 | Offered as "likely" and "may"; Sec. 4 says contributions are hard to establish | partly | kept: Conclusion 2 says "likely" | — |
| C-06 | Same material in both Al films | yes (thickness) | none | — |
| C-07 | "Mobile" means moving; separating driving force and mobility is named as further work | no | Unsupported/Major → Partially Supported/Minor | Sec. 4, last paragraph; Conclusion 3 claims velocity and distance only, so the conclusions do not rest on mobility. Grain size is judged under C-06 |
| D-07 | Tentative wording | yes, in I-2 | kept; derivation corrected | — |
| D-09 | "May"; more junctions per length in fine grains | no | answered; kept | — |
| E-01 | Sec. 4 separates overall contribution from single-boundary activity | no | answered; kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 missed that Fig. 1e is cropped from [19] and that the scale bars disagree | added, with figure | group_A, ref_19, citations, synthesis, figures/ | A-02 | no |
| 2 | A-10 rated Major | Minor; moved to minor points; I-3 retitled | group_A, 05_methods, synthesis | A-10 | severity |
| 3 | C-07 | as in section 5; removed from I-1 heading | group_C, synthesis | C-07 | yes |
| 4 | Junction-rotation estimate used 57.3/ℓ | 70/ℓ | group_D, synthesis | D-07 | no |
| 5 | B-04 "rate varies about threefold" (Al-100 varies less) | "up to about threefold" | group_B | B-04 | no |
| 6 | C-05 "fitted lines are shallow" (Al exponents are not small) | reworded | group_C | C-05 | no |
| 7 | Defence replies and small additions | added | groups A–E | A-11, B-05, C-01, D-09, E-01 | no |
| 8 | Order of open questions followed the old severities | reordered | synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [38] (E-01 support, E-02), [33] (B-09), [35] (cited beside C-08), [10] (background). The junction mechanism of [37] (D-08) is not in the abstract read.
