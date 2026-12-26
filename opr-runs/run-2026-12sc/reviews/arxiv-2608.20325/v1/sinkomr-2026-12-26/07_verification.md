# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Hayes et al., Nat. Phys. 17, 58 | full_text | error | misattributed | reference carried a spurious second title; corrected to the published title; the supported statements are unaffected |
| C-010 | Čulo et al., PRResearch 3, 023069 | abstract | could not open (full text) | none | the abstract does not mention field suppression; set unverified; FeSe1−xSx example in E-06 marked unverified |
| C-014 | Pippard, Magnetoresistance in Metals | none | could not open | none | entry added (cited in B-03, not relied on); unverified |

Valid: C-002 to C-009, C-011, C-012, C-013 (11 sources). Record lookup (`verify_citations.py`): 13 of 13 identifiers matched. Quotations for C-001 to C-009 and C-011 were found mechanically in the downloaded versions; the abstracts behind C-010, C-012 and C-013 were re-read through OpenAlex. C-012 and C-013 are abstract-only and support only the narrow statements the review attaches to them.

Čulo et al.: further attempts at a full text (an arXiv author search, the APS harvest host, core.ac.uk) failed or returned a different paper; the two hosts are blocked in this session.

## 2. Numbers

Amplitudes in 10⁻⁸ Ω m/T unless stated.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, x = 0.23, 20 K | fit implies ≈0.80, plotted 0.37 | 0.86 | points ≈0.82 (3 T), 0.33 (60 T): H0 = 57/ln(2.48) = 63 T; A = 0.82·e^(3/63) | yes, within reading error |
| B-04, x = 0.23, 10 K | ≈0.8, plotted 0.41 | 0.87 | ≈0.50 (27 T), 0.26 (59 T): H0 = 32/ln(1.92) = 49 T; A = 0.50·e^(27/49) | yes |
| C-03, I-1 | x = 0.16 at about 40 % of the common fall-off | 38 % | 0.075/0.20 (×10⁻¹⁰, re-read at 600 dpi) | yes |
| C-08, severalfold in x inside the fan | 1.1, 0.7, 0.4 at x = 0.23, 0.45, 0.6, 25 K | flat inside the fan | colours matched to the inset bar; line (2) is at x ≈ 0.34 at 25 K, so 0.45 and 0.6 are outside | no: corrected |
| C-08, T dependence | about sevenfold | 7 | 1.05/0.15 (×10⁻⁹), x = 0.31, 25 and 150 K | yes |
| B-08, E-01, synthesis | AFM more than ten times the normal state | 26, 20 and 4–7 times | 2.87/0.11, 2.18/0.11, (0.41 to 0.8)/0.11, against ≈0.11 (×10⁻⁸) normal state | not at x = 0.23: corrected |
| C-01 | change of a few per cent | 0.5–7.5 % | (0.1 to 1.5 ×10⁻¹⁰)/(2×10⁻⁹) | yes |

## 3. Quotations

All 35 claim texts were compared with the extracted text: 25 matched by script (3 as words only: B-02, B-03, E-02; their numbers and symbols agree on reading). The other 10 (A-01, B-04, B-06, B-08, C-02, C-09, D-01, E-04, E-06, E-07) were checked by eye and are verbatim apart from symbol, line-break and page-break artefacts; B-02 and C-04 use an ellipsis for omitted words. No mislocation found.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after rebuilding it with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Contradicted) | R_H is plotted as a magnitude, and no conclusion rests on the carrier sign; p. 5 states compensation | verdict yes, severity no | severity lowered Major → Minor | p. 5 (compensated carrier density) and Figs. 2–3: the conclusions compare the change of the plotted R_H with field, which does not depend on which carrier dominates. The "majority holes" sentence still needs correction |
| B-04 (Contradicted, Minor) | the green traces may be scaled or offset differently | yes, in the block | none | — |
| C-01 | the red curves coincide, and x = 0.23 is underdoped | yes | none | — |
| C-03 (Contradicted) | x = 0.16 also decreases with field, unlike x = 0.10, so a fall-off does extend to it | yes: the block states the reduced decrease; the "quantum critical fall-off" is the common curve, and the figure colours x = 0.16 grey | none | — |
| C-04 | x = 0.10 rises and x = 0.16 falls, so the onset lies between them | yes: the narrower statement allows 0.10–0.23; "abrupt" and "nearly independent of x at 0.16" are not shown | none | — |
| C-08 | weak dependence is meant inside the fan and relative to the AFM state; the amplitude does decay outside | no | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 3(e): flat in x at fixed T between lines (1) and (2); Fig. 3(a–d) and p. 3 define the fan by the collapse of curves. No headline claim uses weak T dependence; the underdoped edge is rated under C-04 and E-03 |
| E-01 | the AFM amplitude varies steeply with x and the normal-state one does not | yes | none | — |
| E-03 | the onset and the dome edge agree within the sampling | yes: the narrower statement says so | none | — |
| E-04 | the sentence says only "highly suggestive" | yes: the hedge does not supply a scaling analysis or disorder measurement | none; Rosch nuance added | — |
| E-08 | Fig. 4(a) matches, and p. 3 calls it a toy model | yes: the p. 5 conclusion states the mechanism without that caveat | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 compared points outside the fan and said the amplitude changes severalfold with x inside it | re-read the map; block rewritten; moved from main problems to minor points | group_C, synthesis | C-08 | yes: Contradicted → Partially Supported, Major → Minor |
| 2 | B-03 severity did not meet the Major test | Minor; moved to minor points; defence recorded; remaining main issues renumbered | group_B, synthesis | B-03 | severity only |
| 3 | "More than ten times" does not hold at x = 0.23 | ratios given by composition | group_B, group_E, synthesis | B-08, E-01 | no |
| 4 | Rosch quoted without the limit of the disorder sensitivity (nearly constant for t ≪ x) | quotation completed and statements qualified | citations, group_D, group_E, synthesis | D-05, E-04 | no |
| 5 | Kasahara Hall sign given as shown for x up to 0.71 in one block and the synthesis | Hall data are plotted to x = 0.64 (Fig. 1d) | group_B, synthesis, ref_20 | B-03 | no |
| 6 | C-07 block referred to an exponent colour map | it is a shaded phase diagram (Fig. 2c) | group_C | C-07 | no |
| 7 | Hayes reference title | corrected | citations | none | no |
| 8 | Čulo marked confirmed although the cited statement was not checked; verification line "all" | unverified; line "partial"; marked in E-06 and synthesis | citations, group_E, synthesis, run.json | E-06 | no (rests on [32] and [34]) |
| 9 | Ref. [23] cited without an entry | entry C-014 added | citations, synthesis | B-03 | no |
| 10 | B-03 and D-05 omitted passages bearing on them | added Hayes's field-dependence expectation and the paper's own mobility caveat | group_B, group_D | B-03, D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-010 (ref. [33]): the FeSe1−xSx example within E-06, which is otherwise supported by refs. [32] and [34]. C-014 (ref. [23]): nothing rests on it.

Final counts: 13 Supported, 11 Partially Supported, 6 Unsupported, 3 Contradicted, 2 Cannot Evaluate; severities 0 Critical, 7 Major, 15 Minor, 0 Cosmetic.
