# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of misattributed, unsupported or nonexistent.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Takatsu et al. (2022), ref. [12] | metadata | could not open (HTTP 403, also for the open-access copy) | none | stays unverified; no verdict rests on it |

Valid: C-001 to C-011 and C-013 to C-016 (15 sources).

- Reopened in this phase: C-001, C-002, C-003, C-004, C-006, C-010 (full text); C-005, C-009, C-013 (abstract). The others were checked by record lookup and recorded quotation.
- Record lookup: all 16 records matched after C-001 was given the journal DOI (the arXiv record is dated 2009). On a rerun, three lookups (C-007, C-009, C-010) failed to connect; they had matched on the first run.
- C-011 (ref. [15]) has a 2006 corrigendum (doi:10.1038/nature04773, axis units in Fig. 2). The reference triage had reported no notice; corrected.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, moment per 1 µB/Eu | µ0M = 0.182 T | 0.182 T | 4π×10⁻⁷ × (1/(0.40 nm)³ = 1.56×10²⁸ m⁻³) × 9.27×10⁻²⁴ | yes |
| D-06, bounds | 0.55 and 1.4 µB/Eu | 0.55, 1.37 | 0.1/0.182; 0.25/0.182 | yes |
| D-06, M read from Fig. 4(c,d) | 0.83 and 2.3 µB/Eu | 0.83-0.89; 2.29 | 400 dpi pixel reading: 1/M(2 K) = 1.12-1.2; red curve at ±0.25 T = 2.20, 2.38 | yes |
| D-06, volume corrections | 0.73, 2.0 (factor 1.13) | 0.73, 2.0 | 0.83/1.13; 2.3/1.13 | yes; factor 1.56 (36 % low thickness) gives 0.53, 1.47, now stated |
| D-06, Weiss temperature shift | up to about 2.6 K | 2.57 K | C = µ0 n g²J(J+1)µB²/3k, N = 1 | yes |
| D-05, free-ion M(B)/M(5 T) | 0.45, 0.71 at 0.5, 1 T | 0.46, 0.72 | Brillouin J = 7/2, g = 2, 2 K | rounding corrected |
| D-05, measured M(B)/M(5 T) | 0.43, 0.62 | 0.29, 0.43, 0.63 at 0.25, 0.5, 1 T | 2.29, 3.38, 5.00 over 7.9 | corrected |
| D-03 | slope 0.709 | 0.709 | 33.2/(50 − 3.2); free ion 3kT/(g²J(J+1)µB B) | yes |
| A-04, GSO peak position | Qx = 2.521 nm⁻¹ expected, 2.485 plotted | 2.524, with Qz 7.72 | GSO orthorhombic a = 0.545, b = 0.575 nm (textbook values, recalled), (420) on a (110) surface; plot: substrate and film both Qx ≈ 2.485, Qz 7.70 and 7.50 | yes |
| A-04, c | 0.4014 nm | 0.4014 nm | 1.5406 Å / sin 22.57° | yes |
| A-06 | 3.15 %, 1.6 %, 1.3 % | same | as in the block | yes |
| C-03, maxima | −4.7, −2.8 eV, 1.9 eV apart | −4.75, −2.85 eV | 400 dpi view of Fig. 3(b) | yes; the height argument was wrong (see section 6) |
| E-03, RAHE/M, LSAT | 2.8, 2.5, 1.3, 0.75, 0.36 | 2.8, 2.5, 1.25, 0.69, about 0.3 | Fig. S8 points: 22.2/7.9, 14.2/5.7, 4.5/3.6, 1.7/2.45, 0.4/1.4 | small corrections |
| E-03, RAHE/M, GSO | 1.24, 1.0, 0.47, 0.2, <0.1 | 1.24, 1.03, 0.47, 0.16, <0.1 | 9.8/7.9, 5.85/5.7, 1.7/3.6, 0.4/2.45 | yes |
| E-06 | σxx 9900, 1805 S/cm; σAHE 5.6, 0.41; α 1.54 | 9900, 1805; 5.63, 0.41; 1.54 | σAHE = RAHE t/ρxx²; ln(5.6/0.41)/ln(9900/1805) | yes |
| E-10, mobility | 5.6, 0.87 cm²/Vs | 5.62, 0.87 | σ/(ne) | yes |
| B-05 | 1.6 % drop | 1.6 % | (102.75 − 101.1)/102.75 | yes |
| B-03 | ratio 1/5.2 to 1/5.5 | 1/5.0 to 1/5.5 | 546/108.8 = 5.0; 554/101 = 5.5 (Fig. S5) | corrected |

## 3. Quotations

All 45 claim texts were matched mechanically: 44 exact. E-10 was not found because of a line-break hyphen ("band-crossing"); checked by hand against p. 9, verbatim and correctly located.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; verdict, severity and confidence agree with the synthesis table after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Perovskite XRD, Eu2+ and reduced Ta identify EuTaO3 | yes | none | — |
| B-06 | EuMoO3 shows the same drop; 1.6 % is too small for superconductivity | partly | answered in the block | — |
| C-02 | The insulating film, sputtered alike, shows far less reduced Ta | yes | dose argument added | — |
| C-03 | The claim is a range; intensity between the reference lines shows lower states | no | verdict Unsupported → Partially Supported | Fig. 3(b): the −2.8 eV maximum is too tall to be only the 4f5/2 partner, so reduced states beyond one component exist; the exact range stays unfixed |
| C-06 | Metallic and insulating films differ in Ta signal, as in EuVO3 | yes | none | — |
| D-05 | Positive θ, no hysteresis as in EuNbO3 and EuMoO3 (p. 8) | partly | answered in the block | — |
| D-06 | Stylus thickness is uncertain by up to 36 % (p. 8, Fig. S7) | partly | answered: the factor nearly closes the excess only at about 5 µB/Eu saturation; verdict and severity kept | — |
| E-03 | RAHE and M saturate together at low T; the origin is called "likely" | no | severity Major → Minor | Fig. 4(a-c), p. 8 ("Therefore, the AHE at low T is likely induced by") and abstract: the attribution to Eu spins and the AHE headline claims do not rest on Fig. S8 |
| E-05 | "Ferromagnetic interaction" means the one giving positive θ and AHE | yes | none; the f-d exchange sign stays undetermined | — |
| E-07 (Contradicted) | The comparison is with whole series, not single values | no | verdict Contradicted → Partially Supported | Fig. 4(f): both values lie within the EuTiO3 range and among the superlattice points |
| A-04 (Contradicted) | The film could be relaxed | yes | none | — |
| E-06 (Contradicted) | 9.9×10³ S/cm is practically 10⁴ | yes | none: both points lie on the paper's own 1.6 line | — |
| A-12 (Contradicted) | Typing slip | yes (Cosmetic) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 said the −2.8 eV maximum "looks taller than a 3:4 partner"; its verdict ignored the implied extra component | Block rewritten | group_C, synthesis | C-03 | Unsupported → Partially Supported |
| 2 | E-07 overstated the gap and ignored the series ranges in Fig. 4(f) | Block rewritten | group_E, synthesis | E-07 | Contradicted → Partially Supported |
| 3 | E-03 rated Major though no conclusion depends on the plot alone | Severity lowered, issue I-6 moved to Minor points; ratios corrected | group_E, synthesis | E-03 | severity only |
| 4 | D-05 ratios and D-06 thickness alternative incomplete | Numbers corrected, 1.56 factor stated | group_D, synthesis | D-05, D-06 | no |
| 5 | B-03 ratio range; B-04 missed the spread between LSAT films in Fig. S6(a); B-06 authors' reply | Text corrected and added | group_B, synthesis | B-03, B-04, B-06 | no |
| 6 | C-02 sputter-dose behaviour not mentioned | Added | group_C | C-02 | no |
| 7 | Triage reported no notices; [15] has a corrigendum | Recorded | 01, synthesis, citations.json | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. [12]), cited by the paper for higher conductivity of PLD than MBE EuVO3 films (pp. 2, 6; noted under C-06). The review makes no finding that depends on it.
