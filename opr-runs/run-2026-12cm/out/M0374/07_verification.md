# Verification log

Done in a fresh context: yes (by a separate agent that had the phase files and the skill, not the reasoning behind them)
Web access: yes (hal.science, DTU Orbit, Springer static and challengingglass hosts blocked by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | [15] Elziere et al. 2019 | abstract | error | unsupported | G-04 literature sentence rewritten: the abstract does not name hydrogen bonds. Verdict unchanged |
| C-007 | [30] Stevels and D'Haene 2020 | none | could not open | | stays unverified |
| C-008 | [34] Stevels 2024 | none | could not open | | stays unverified |
| C-009 | [9] Van Gurp and Palmen 1998 | none | could not open | | benchmark marked as judgement |
| C-010 | [42] Favre et al. 1996 | metadata | could not open | | benchmark marked as judgement |
| C-011 | JCGM 100:2008 | none | could not open | | benchmark marked as judgement |

Valid: C-001, C-002, C-003, C-004, C-006, C-012, C-014, C-015 (8 sources). C-009 to C-012 had no table entry before this phase. C-001 was also cited in Methods Topic 3 for a statement it was not opened for; that attribution was removed.

The record lookup gave 10 matches and 4 entries without an identifier. The DOI that a working file held for [34] (10.47982/cgc.10.675) is a different work (volume 10, 2026); no phase file used it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 Me from moduli | 4.6, 6.0 kg/mol | 4.58, 5.96 | 1075 × 8.314 × 333.15 / G | yes |
| C-02 ratio; G needed for 7.9 | 1.84; 3.8e5 Pa | 1.84; 3.77e5 Pa | 7.9/4.3; ρRT/7.9 | yes |
| F-07 ΔTB; with βR = 1.84 | 14.8 K; 21 K | 14.8; 20.9 | 5 × 1.3/0.44; 5 × 1.84/0.44 | yes |
| F-07 rate part | 5-8 K | 5.0-8.3 K | ln 3 / (Ed/RT² + 2.303 × slope), T = 373 K | yes; the slope taken from C-014 was not re-read from its figure |
| D-06 dilution | 1.14 | 1.137 (1.085 per resin mass) | 0.83/0.73; 1.27/1.17 | yes |
| D-05 eq. 5 as printed, a = 0.9 | 1.00 vs 2.22 | 1.00; 2.22 | φs = 0.0354, k2 = 1.91 | yes |
| D-04 cluster size at a = 0.5 | 1.630, 1.635 | 1.630, 1.635 | eq. 5, consistent form | yes |
| E-03 S/C ratios | 0.37-0.52 | 0.37-0.52 | point by point from the read values | yes |
| B-06 gap ratios | 1.57, 1.51, 1.49, 1.21 | same | ratios of read values | yes |

Figures looked at again: Fig. 5 (B-08), Fig. 7 inset (C-01), Fig. 8 (C-03), Fig. 12 (F-02, F-08). C-01 and C-03 readings confirmed. F-02 and B-08 readings did not support Contradicted.

## 3. Quotations

All 38 claim texts were matched by build_claims.py: 35 exact, 2 (B-02, B-03) as words only, 1 (D-05) not found. B-02, B-03 and D-05 carry symbols or a footnote split across pages 9-10; D-05 was compared by hand with the page and agrees. Quotations inside scrutiny blocks were not all matched one by one.

## 4. Consistency

Synthesis table and blocks agreed before this phase on the claims checked. claims.json did not exist; it was built from the registry and the blocks. The Group B, E and F counts were updated after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The paper already reports a minor discrepancy; 0.3 decade is small against a span of over 7 | yes: larger mid-range than where the paper places it | none | |
| C-02 | The collapse uses 1.3, which the moduli support | partly | severity lowered Major to Minor | p.6 (moduli), p.9 (βR = 1.3): Fig. 8 and ΔTB do not use the wrong Me values, and Me S < C holds |
| C-03 | Mismatch belongs to the glassy region the paper excludes | yes: 2-10 rad/s lies inside the stated range | none | |
| D-06 | The wording is hedged ("would seem"); wt% may be per resin | hedge does not give support; per-resin reading added | answered with evidence | |
| E-03 | One factor superposes all points to about 20 %; no exactness is claimed | no | verdict lowered to Supported (was Partially Supported, Major) | Fig. 11 inset, eq. 9, pp.11-12: the superposition as described is shown; no uncertainty on D exists to call the residuals significant |
| F-05 | It is a stated scaling assumption citing [50], [51] | yes: the cited sources opened give no such rate | none | |
| F-06 | The conclusion says only "explain qualitatively" (p.14) | p.13 says "demonstrate ... principally responsible" | none | |
| F-07 | Offered as an order of magnitude | yes: the order is accepted, the formula is not | none | |
| F-08 | G may be the relaxation modulus defined in the SI (p.9) | not before | confidence lowered High to Medium; SI noted | |
| G-02 | Conclusion says "for the most part" | yes: the abstract says "all" | none (diffusion no longer counted as a defect) | |
| G-03 | Constants are given or recoverable (βR, p.9; C-PVB as reference, p.8) | no | TS\|C and βR objections corrected; blocked-by F-07 added; severity kept | |
| G-04 | Only plausibility is claimed and confounders are conceded (p.14) | partly | answered in the block; kept, since "support" rests on B-09 and D-06 | |

Contradicted verdicts outside Major findings were also tested: F-02 and B-08 changed (below); D-02 holds (uptake rises 7.8 times for 5 times the activity); C-02 holds.

A-01 stays Supported at Medium confidence. The size of the plasticizer difference rests on unopened sources (A-02); only its existence is supported, by the composition statement and the measured stiffness.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 read onsets from where A/A0 crosses 1.0, not where growth starts | S-PVB 110 °C agrees; C-PVB rises from about 100 °C; speculation about a different run removed | group_F, 06 | F-02 | Contradicted to Partially Supported |
| 2 | B-08 relied on the crossover alone, where the curves nearly merge | Separation 3 to 7; factor 10 not shown | group_B, 06 | B-08 | Contradicted to Partially Supported |
| 3 | E-03 treated ±20 % scatter without uncertainties as a failed claim | Supported, note kept | group_E, group_G, 06 | E-03, G-02 | Partially Supported to Supported |
| 4 | C-02 severity did not fit the rubric test | Minor | group_C, 06 | C-02 | no (severity) |
| 5 | TS\|C called undefined; βR called unusable; a remark on C1, C2 in C-01 was not a contradiction | Rewritten | group_C, group_G, 06 | C-01, G-03 | no |
| 6 | [15] said to show hydrogen bonds matter | Rewritten; C-005 corrected | group_G, citations | G-04 | no |
| 7 | F-08 said G is defined nowhere | "not in the main text; SI may define it"; confidence Medium | group_F, 06 | F-08 | no |
| 8 | Unopened benchmarks missing from the citations table; C-001 misattributed in Methods | Entries added; FAIR opened (C-012); attribution removed | citations, 05 | none | no |

Final sweep: after corrections, no phase file uses a source marked as an error for the statement that was wrong. C-005 remains only as corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 [30] (Tg 28 and 43 °C; B-07), C-008 [34] (27 and 17 wt% plasticizer; A-02, D-06 dilution figure, which uses the paper's own numbers), C-009 to C-011 (benchmarks for checklist and methods points only). No Contradicted verdict or Critical severity rests on an unverified source.
