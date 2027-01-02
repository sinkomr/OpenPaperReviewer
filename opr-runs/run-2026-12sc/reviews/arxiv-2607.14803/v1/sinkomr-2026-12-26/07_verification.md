# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source cited for a statement of the review was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 to C-012 | Nie 2022; Kuo 2013; Kuo 2016; Park 2020; Ortiz 2020 | metadata | could not open (not attempted: record lookup only) | none | entries added in Phase 7; the paper's own references listed in triage, nothing rests on them; marked unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). `verify_citations.py` on 2026-12-26: 7 of 7 records matched at the first run, and all 12 after the additions; titles that the script could not compare automatically (markup) agree by eye. Recorded quotations were found in the local copies (C-001, C-002, C-003, C-005, C-006, C-007) or in the Crossref abstract fetched again in this phase (C-004).

Source statements checked beyond the recorded quotation: C-001 constants, "crude estimates only", s12/s11 = -0.44, s13/s11 = -0.28, piezo ratio 0.43, pressure derivatives, first-order transition, R - R0 normalisation; C-002 both fitted strain polynomials; C-003 mixing formula, definition of the two Poisson ratios, and a TCDW slope of -12.6 K/% not used before this phase; C-004 the abstract's sentence on a small purely in-plane response, not used before this phase; C-005 about 5 K at 0.37 GPa; C-006 33 K at 1.42 GPa; C-007 first order. The DFT constants (C-001) were read as the arXiv v1 preprint.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, I-1 | εzz = -0.34 εxx on the platform; -0.28 free | -0.340; -0.280 | (16/32)(1 - 0.32); (16/32)(1 - 0.44) | yes |
| A-03 | Ec = 28.8 GPa; ν31 = 0.10 | 28.8; 0.10 | 32 - 2·16²/160; 16/160 | yes |
| C-07, I-1 | a1(Tc) = -0.67, -0.94; a2 = -3.97, -3.79 | same | a1 = (ka + 0.34 kc)/(0.34 - 0.034); ka = 0.34 a1 - 0.28 a2, kc = -0.10 a1 + a2 from Table I | yes |
| C-04, Topic 3 | TCDW a1, a2 at ν = 0.20-0.40 | same to 0.1 | as above | yes |
| D-06, I-1 | m11+m12 22 to 20; m13 -7.6 to -8.0 | 21.8 to 20.3; -7.5 to -7.7 | M = 28 + (2ν/0.68) m13, m13 = -9.7 + 0.10 M | m13 corrected |
| C-05 | with Qian's slope a1 ≈ -2.3, a2 ≈ -4.1 | -2.4, -4.0 | ka = 0.56, kc = -3.8, ν = 0.34 | corrected |
| C-06 (new) | with Qian's TCDW slope, a1 about 0 to +3 | -0.4 (ν 0.28), +2.9 (ν 0.34) | ka = -4.72, kc = 16.45 | added |
| C-09 | TCDW a column needs 113 K, c column 83 K; 2pa+pc = -0.30 /GPa against -16.3 K/GPa | 113.5 and 113.9 K; 82.8 and 83.6 K; -16.3 | dT/dpa = (100/81)(-0.282 a1 + 0.28 a2); dT/dpc = (100/35)(0.10 a1 - a2) | yes |
| C-09 | Tc routes agree "to a few per cent" with Tc ≈ 3.8 K | 3.6-4.2 K | same formulas | corrected to about 10% |
| C-10 | 1.6-1.7 and 2.2-2.4 | 1.60, 1.72, 2.24, 2.36 | ratios | yes |
| C-02, I-2 | TCDW applied slopes 14-15 and 16-17 K/% | 14.7, 13.7; 16.8, 16.1 | back-solved | yes |
| D-04 | AT² at 6 K under 4% of ρ0; d ln ρ/d(-ε) ≈ 30 | 0.017 µΩm; 31 | 4.8e-4·36; 0.10/0.0032 | yes |
| D-05, I-4 | about 30 units at 30 K, range 16-48 | 31, range 16-47 | 30·0.45/(4.8e-4·900), ±50% | range corrected |
| D-09, I-6 | β 0.41-0.47 free; 0.54-0.56 at 92 K; 0.64-0.70 at 94 K | 0.41, 0.47; 0.54, 0.56; 0.64, 0.70 | least-squares refit of points read from Fig. 4(d,f), including those above the transition | yes |
| C-08 | Eq. (4): -16 K/GPa; measured average -43 K/GPa | -16.3; -43 | (33 - 94)/1.42 | yes |

Figure values behind Major findings (Fig. 2(h) two points; Fig. 2(a,b) values at 6 K; Fig. 4(d-f) points) were looked at again and agree.

## 3. Quotations

All 35 claim texts were matched against the paper's text: 29 exactly. A-01, A-02, A-04, C-07, D-03 and D-08 were not matched because of symbols and line breaks; all six were compared by eye with the PDF pages and are verbatim and correctly located.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py`; no disagreement remains. The synthesis table was updated for the four changed rows.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | 0.28 against 0.34 is within the accuracy of crude DFT constants | partly | none: the two boundary conditions stated in the paper are inconsistent, and the difference decides whether a1(Tc) is near zero | — |
| A-05 | uncertainties are in the supplement; the system is well conditioned | no | answered in the block (supplement acknowledged; elastoresistivity coefficients move little); severity kept, headline claim | — |
| C-07 | a1 is still several times smaller than a2 | yes | none: that is C-05, not "near-vanishing" | — |
| C-02 | per unit stress the c axis is far more efficient for both transitions | partly | answered in the block; per unit strain the TCDW margin is 1.1-1.2 | — |
| C-03 | "c-axis lattice control" means the applied c-axis deformation or stress, which leads by every applied measure | no | verdict raised to Supported (was Partially Supported, Major), confidence Medium | Sec. III, p. 4 (softer c axis, stronger intrinsic in-plane sensitivity stated) and Table I; Fig. 2(g,h). The coupling ranking stays under C-06 |
| C-06 | dominance refers to hydrostatic pressure, or to a smaller published in-plane slope | partly | answered; verdict kept: the claim cites the paper's own decomposition, whose Table I ranks a1 first | — |
| B-05 | the direction is secure, two current directions agree, intermediate strains may exist | partly | answered; kept: the size of the slope enters Table I | — |
| C-09 | signs and ordering survive any convention, so nothing concluded from the table changes | no | severity lowered Major to Minor | Table I and Sec. III, p. 4 (opposite signs, out-of-plane derivative much larger) survive recomputation; only TCDW magnitudes need correcting |
| D-04 | the 6 K rise is a geometry or contact factor | no | answered with evidence (Fig. 2(c,d) shows about 3%, not 10%) | — |
| D-05 | the increase agrees with earlier work [21] | no | answered: that covers in-plane strain, not the c-axis coefficient; kept | — |
| D-06 | the sign statement is about the ordered state (both featureless above TCDW) | partly | answered; kept: 90 and 92 K are below the quoted TCDW and the abstract gives no range | — |
| D-07 | the sentence is conditional on m13 < 0 and no conclusion uses it | no | severity lowered Major to Minor | Sec. IV, p. 6 ("because m13 is negative"; true at Fig. 4(f) points 65-88 K); not repeated in the Abstract or Conclusions, which stand without it |
| D-08 | the measured -m' rises monotonically with no peak | no | answered; kept, because the claim names m13, which dips where the in-plane response peaks | — |
| D-09 | the data fit best with a transition near 90-92 K, where β ≈ 0.5 | partly | answered; confidence lowered High to Medium; kept, since the temperature is not fixed independently and the transition is first order | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 judged an applied-control statement by the pure coefficient | Supported; removed from I-2; strengths list and headline table updated | group_C, 05, 06 | C-03 | yes: Partially Supported/Major to Supported |
| 2 | C-09 rated above what it does to any conclusion | Minor; moved from I-3 to the minor list | group_C, 06 | C-09 | severity only |
| 3 | D-07 rated above what it does to any conclusion | Minor; moved from I-5 to the minor list | group_D, 06 | D-07 | severity only |
| 4 | D-09 confidence overstated for a fit-dependent judgement | Medium; fit quality at 94 K stated | group_D, 06 | D-09 | confidence only |
| 5 | Review omitted that the TCDW ranking depends on the unprinted in-plane slope, and two source statements bearing on it | added Liu et al. -12.6 K/% and the [22] abstract | group_C, ref_22, 05, 06, citations.json | C-01, C-02, C-04, C-06 | no |
| 6 | "No uncertainties" did not acknowledge error bars in Fig. 4(a,b) or the paper's referral to the supplement | narrowed wording | group_A, 06 | A-05 | no |
| 7 | Small numerical slips (m13, C-05 pair, D-05 range, Tc agreement in C-09) | corrected | group_C, group_D, 06 | C-05, C-09, D-05, D-06 | no |
| 8 | Triage references had no citation entries | C-008 to C-012 added as unverified | citations.json, 06 | none | no |

Final sweep: no source is marked as an error; a search of the phase files found no outside source without an entry in the citations table.

## 7. Outcome

Citation verification: partial. Every source a statement of the review rests on was opened and confirmed ([22] as an abstract only); the value is partial because of the five record-only entries below.
Sources still unverified and the statements that rest on them: C-008 to C-012; none. They appear only in the Phase 1 triage of the paper's own references.
