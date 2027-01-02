# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Luukanen et al. 2000 | metadata | could not open | — | stays unverified; F-05 stays Cannot Evaluate |
| C-012 | Stegen et al. 2017 meeting abstract | none | could not open (host blocked by network settings) | — | stays unverified; E-07 stays Cannot Evaluate |

Valid: C-001 to C-010, C-013, C-014 (12 sources). Record lookup: 13 match, C-012 has no identifier. C-013 and C-014 were unopened in the draft and were opened here (C-014 abstract only; the publisher page returned HTTP 503 and the PubMed Central host is not allowed). Quotations of C-001 to C-005 were matched against the downloaded preprints, those of C-006, C-007, C-008 and C-010 against the abstracts on OpenAlex, and C-009 was checked by hand (two-column text).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 (Fig. 8b) | one sample at 70; 102 and 90 beside it; 87 to 96 sustained | same | re-rendered p. 10 at 300 dpi | yes |
| C-01, B-01 (Fig. 8a) | 109 mK at zero current | about 115 mK | zero-current crop at 900 dpi; 109 is the reading at 0.1 uA | no, corrected |
| C-01 (Fig. 10, 125 mK) | 13 to 14 mK drop | 14 to 22 mK | 6.3 uV / (0.29 to 0.47 uV/mK) | no, corrected |
| E-01 (Fig. 8) | data up to 25 mK above model | about 38 mK at 0.1 uA; 10 to 20 mK from 0.3 uA | 109 - 71; panel a and b readings | no, corrected |
| C-01, C-02 (Fig. 12a) | -17 at 120; -76 at 250; -97 near 271 | same | re-read | yes |
| C-02 | 268 mK | 268 mK | (0.25^4 + 650e-9/5.2e-4)^(1/4) | yes |
| D-01, D-08 (Figs. 11, 13a) | 0.51 mW/K^4; 179/304/349/432 mK | same | 975e-9/(0.209^4 - 0.05^4) = 0.51; (T_bath^4 + P/0.51e-3)^(1/4) | yes |
| D-04 | 17 uA, 21 mV | 17.3 uA, 21.4 mV | sqrt(370e-9/1242); I x 1242 | yes |
| D-05, D-06 (Fig. 13a) | 370 nW, 1.55 uW, 0.239 | same | 370/1550 | yes |
| D-07 | T_h 307 mK; 3.8 % ; 2.0 % | same | 0.19 x (T_h - 275)/275 | yes |
| D-11, D-12 | 21 uW/cm^2; 0.77 mW/cm^2 | same | 370 nW / (2242 x 786 um^2); 21 x 36.5 | yes |
| E-03 | 0.2 against 4.4 W m^-2 K^-1 | 0.21 and 4.40 | Eq. 2 at y = 16.6; 0.12^3/3.925 per cm^2 | yes |
| A-08 | 80.1 % | 80.1 % | 309.0/(2242 x 0.172) | yes |

## 3. Quotations

All 48 claim texts were matched against the paper's text by script. The six not found (C-03, D-01, E-03, E-06, F-01, F-06) and the words-only matches were checked by hand. D-08 spliced two sentences and was replaced by one verbatim sentence. E-03 abbreviated the symbol in the quotation and was restored. The others differ only by page breaks, hyphenation, reference superscripts, symbols or marked omissions.

## 4. Consistency

Verdicts, severities and confidences in the blocks, the synthesis table and claims.json agree after the changes below (claims.json was rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The model gives 71 to 72 mK at this bias | no | answered with evidence (fitted parameter; neighbouring samples) | — |
| C-02 | p. 15 says the hot temperature is calculated from an earlier calibration | partly | answered; severity kept, confidence High to Medium (the estimate reproduces, but abstract and comparison drop the caveat) | — |
| D-04 (and D-06, D-07) | Far above the gap the junction is Ohmic and the electrodes drain little or all heat into the cold chip | partly | answered; bound softened; p. 15 efficiency caveat noted | — |
| D-05 | p. 15 and Fig. 13a give 370 nW correctly | yes | kept Major: the summary's figure must change by a factor 4.2 | — |
| D-11 | An "in principle" projection, not quoted in abstract or summary | no | severity lowered to Minor | p. 15 ("in principle") and summary p. 17 (fill factor and resistance named without figures): the direction of the improvement survives |
| D-12 | A follow-on projection, not quoted in abstract or summary | no | severity lowered to Minor; verdict unchanged | summary p. 17 names lower junction resistance only qualitatively; that conclusion survives |
| E-01 | The model follows the heating branch and V shape | yes | kept Major; residual corrected upward | — |
| E-03 | The text claims only better agreement | partly | kept Major: the summary's proposal (2) depends on the electronic channel | — |
| E-08 | The claim is hedged with "may" | yes | kept Major (headline, magnitudes not shown) | — |
| A-05 | Gap uniform across a chip; four cool-downs in two fridges | partly | kept Major; p. 7 cross-sections added | — |
| F-01 | Conductance scaling with contact area is textbook; best results at 50:1 | partly | answered; confidence High to Medium | — |
| F-03 | 76 mK against 83 to 100 mK is "comparable" | yes | kept Major: p. 17 says "match", and p. 15 mixes hot-side and bath references | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Zero-current reading of Fig. 8 | 109 to about 115 mK | group_B, group_C, 05_methods, 00_extraction | B-01, C-01 | no |
| 2 | Fig. 10 drop computed with one slope | 14 to 22 mK | group_C, synthesis | C-01 | no |
| 3 | Model residual understated | 38 mK at 0.1 uA | group_E, synthesis, 00_extraction | E-01 | no |
| 4 | Severity of two projections | Major to Minor; issue removed, later issues renumbered | group_D, synthesis | D-11, D-12 | no (severity only) |
| 5 | Confidence | High to Medium | group_C, group_F, synthesis | C-02, F-01 | no |
| 6 | Claim texts not verbatim | restored | registry, group_D, group_E | D-08, E-03 | no |
| 7 | Replies from the paper not addressed | added to blocks | group_A, group_C, group_D, group_F, synthesis | A-05, C-01, C-02, D-04, D-07, F-01, F-03 | no |
| 8 | C-013 and C-014 unopened | opened and confirmed; C-014 wording "accessible" to "reusable" | citations.json, 05_methods, synthesis | methods | no |
| 9 | Source description of Hätinen power density | marked as an estimate of order | ref_44 | D-12 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the Luukanen value, F-05) and C-012 (the source of Sigma and n, E-07).
