# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened. `verify_citations.py` matched all five records (for C-002 the title, which it did not find automatically, was compared by hand). Supporting passages for C-001 (resolution, scalar-chirality mechanism with Yb spins) and C-003 (1.85(2) muB) were found again in the downloaded full texts; C-002, C-004 and C-005 rest on the quotations recorded in Phase 4 (abstracts, confirmed there with URL).

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 moment | 2.6-3.4 muB; "about 70 times" | 1.7-3.4 muB; over 25 times | (2,0,0.5)/(2,0,1): \|F_N\| about 33 fm, magnetic 3 x 2.695 x 0.63 x m, sin^2 0.94, Lorentz: 0.024 m^2 against 0.14-0.28 gives 2.4-3.4. (1,0,0.5)/(1,0,0): \|F_N\| 5.6 fm, one net Fe, f 0.87, sin^2 0.78: 0.12 m^2 against 0.36-0.5 gives 1.7-2 | Partly: contradiction holds, range widened |
| F-02 cancellation | chirality of the two layers cancels | yes | Mirror z -> -z plus time reversal keeps B along x, maps spins (Sx,Sy,Sz) -> (Sx,Sy,-Sz) between the AF layers without moving in-plane positions, so the triple product changes sign | yes |
| F-04 ratios, 3 meV | 0.37 to 0.13 | 0.37 to 0.12 | 22/59; 12/103 (Fig. 6(b)) | yes |
| F-05 | 60 to 103; M(B) changes little | 59 to 103; low-field M and chi_ab fall strongly | Figs. 6(b), 2(c), 2(e) | no for the bulk statement |
| B-04, a at 7 T | -0.13, -0.33, -0.04, +0.016 | -0.13, -0.32, -0.04, +0.014 | (rho_yx - bM)/B from Figs. 2(g), 2(h) | yes |
| A-03 | about sixfold | 6 | 0.19 x 5585 x 3 / 90000 = 0.035 against about 0.0057 | yes |
| E-03 M_c | about 59 counts | 59 | (115 - 0.064 x 940)/0.936 | yes |
| E-03, SF against NSF | 15 against 87 | 23 against 88 | Fig. S9 (a), (d) | corrected |
| E-05 | about 200 | 188 | (585 + 148 - 608) x 3/2 | yes |
| Figs. S5/S6 (h)-(j) | same points | same points | rendered both pages; raw 300 K values give -12 at 2 meV, not the plotted value | yes |

## 3. Quotations

`build_claims.py` matched all 31 claim texts exactly. Quotations inside the blocks were not separately matched.

## 4. Consistency

The script reported no difference between blocks and registry. The synthesis table was refreshed for C-04, F-03, F-04, F-05 and B-03. The synthesis referred to the weak temperature limit as I-3 (two gaps); it is the Hall issue.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Fig. 4(e) shows a 4-10 meV plateau at 200-300 K; Sec. III.C hedges the two branches | no | answered with evidence; block wording corrected | — (abstract and Sec. V state the structure without the caveat) |
| F-02 | The mechanism is offered as a proposal; kagome sites may cant inequivalently | yes | answered with evidence (symmetry holds for any kagome-site inequivalence) | — |
| F-05 | Bulk chi_ab and low-field M fall on warming, so canting falls; the gap lies below the measured range | no | verdict lowered (Contradicted to Unsupported); Critical kept | Figs. 2(c), 2(e) and Sec. III.C (gap "below 2 meV"): the data are not inconsistent with less canting or an unseen gap, but show neither a gap nor its link to 150 K |
| F-07 | Collinear order without reorientation is shown | yes | none | — |
| B-01 | The residual is plainly visible | yes | none | — |
| B-03 | Residual vanishes above 2 T and by 180 K as measured | yes | wording narrowed to 140-180 K | — |
| B-04 | a is negative at most temperatures; +0.014 is small | yes: the spread from -0.32 is not a single band | none | — |
| C-04 | Estimate used IN20 integrated intensities; no conclusion uses the value | no | severity lowered (Major to Minor); numbers corrected | Secs. IV, V and the abstract never use the moment; direction rests on Sec. III.B, Figs. 3(h)-(j), so all conclusions stand |
| D-01 | The maps do show a Y shape | yes | none | — |
| D-05 | Sec. III.C says "likely" and names the resolution limit | yes: Sec. V relies on the gap without the caveat | none | — |
| E-03 | The abstract speaks of intensity, which does grow | yes: narrower statement given | none | — |
| E-06 | Intensity reaches the lowest energy measured | yes | none | — |
| F-03 | Sec. I cites the B along c null; the sentence supports no conclusion | no | severity lowered (Major to Minor); blocked by F-02 | Sec. I (null attributed to ref. 70); not repeated in abstract or Sec. V |
| F-04 | 10 and 20 meV ratios rise | no | answered with evidence; confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 said the paper's susceptibility data contradict it and that M(B) changes little | Bulk fall stated; neutron point narrowed | group_F, 05, 06 | F-05 | Contradicted to Unsupported |
| 2 | Moment range and factor overstated; extinction dismissed; paper's reference pair not used | Recomputed; severity Minor | group_C, 05, 06, ref_FeSn | C-04 | No (severity Major to Minor) |
| 3 | F-03 rated Major | Minor, blocked by F-02 | group_F, 06 | F-03 | No |
| 4 | F-04 omitted 20 meV | Added; confidence Medium | group_F, 06 | F-04 | No |
| 5 | D-02 said each scan has one broad maximum | 300 K plateau described | group_D, 06 | D-02 | No |
| 6 | SF/NSF and incoherent readings | 23 against 88; 188 | group_E, 06 | E-03, E-05 | No |
| 7 | Not noted: Fig. 6(a) is twice the average in Eq. (4) | Added as a note | group_E, 05 | E-05 | No |
| 8 | B-03 summary said "above about 100 K" | 140 and 180 K | group_B, 06 | B-03 | No |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-004 and C-005 were read as abstracts only.
