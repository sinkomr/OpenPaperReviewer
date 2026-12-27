# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Liu and Kee, Phys. Rev. B 107, 054420 | metadata | could not open | — | stays unverified; A-07 does not rest on it |
| C-011 | Fu et al., Phys. Rev. B 112, 024402 (paper's ref. 43) | none | could not open; identifier in the table was not a real record | other | constructed DOI removed; stays unverified; F-04 rests on C-001 and C-002 |
| C-012 | Lu, Yin and Wang, unpublished | none | could not open | — | stays unverified; A-01 is Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-013 (10 sources). C-001 keeps its earlier status, corrected. Records were looked up with verify_citations.py (the C-003 and C-010 title notes come from markup in the registry titles and were compared by hand). The journal DOI of C-002 (10.1103/gsk8-1k9q) was also confirmed. Quotations of C-001 to C-006, C-010 and C-013 were matched against the saved source texts; those of C-007 and C-008 (Minor or background use) were not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, E-04 (Fig. 8 re-read at 600 dpi) | slopes 0.078, 0.062, 0.039, 0.034, 0.075 per T | 0.078, 0.060, 0.040, 0.032, 0.075 | differences of points 0.225, 0.38, 0.48, 0.60, 0.68, 0.76, 0.91 | yes, within reading error |
| E-02 | last two slopes differ by 1.3 standard errors | about 1 | 1.1 with independent slopes; 0.9 allowing for the shared 18 T point | no, corrected |
| I-1, E-05 | slope near 15.5 T half the average | average over 0-26 T is 0.040 | 1.02/25.5; the reduced slope is half its neighbours, not half the average | no, corrected |
| D-03, I-2 | 0.76 at 18 T, 0.91 at 20 T | same | Fig. 8 | yes |
| D-03 (added) | 0.78 after linear term | 0.785 | (0.76-0.25)/(1.01-0.36) | yes |
| D-02 | 2.45 K/T, g 3.6, zero near 14.7 T | 2.45, 3.65, 14.7 | fit to 13.5, 17, 22.5, 28 K at 20-26 T | yes |
| D-05 | about 1.2 K (8 T), 1 K (6 T) | 1.15, 0.99 | ln(8.8/0.6)/(1/0.3-1); ln(4/0.9)/1.5 | yes |
| C-08 | 7.6 K | 7.64 | ln(900/12)/(1-1/2.3) | yes |
| B-07 | exponents 0.87, 1.0 | 0.85, 0.95 | ln(97/65)/ln 1.6; ln(21/6.4)/ln 3.5 | yes |
| B-10 | 23-29 | 22.7, 29.1 | 52.3/2.3; 52.3/1.8 | yes |
| B-02 | theta about 50 K | 51 | 2.45(15+θ)=1.6(50+θ) | yes |

Figure readings behind Critical and Major findings (Figs. 3, 4, 5, 6, 7b, 8, 9) were re-cropped. They agree with the blocks, with one addition: the TN arrows of Fig. 5 (about 2.2 and 2.3 K at 10 and 11.5 T) do not match the Fig. 9 points (3.1 K) at those fields.

## 3. Quotations

All 43 claim texts were matched against the paper's text: 39 exactly. A-05, C-01, E-05 and F-02 were not matched and were checked by hand: they are broken by a displayed formula (A-05), superscripts (C-01), a page break with figure captions (E-05) and hyphenation (F-02). Wording and locations agree. The short paper quotations added in this phase were checked against the text.

## 4. Consistency

claims.json was built from the registry and blocks with build_claims.py. The synthesis table and headline list were compared with it after the corrections; no difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | V.B says transition fields are not determined; powder anisotropy and Van Vleck term delay saturation | partly | answered with evidence; Critical kept, since abstract, VI and VII ignore the caveat | — |
| E-04 | derivative is only a guide; plateaus need magnetization data (VI) | yes | answered in the block; Critical kept (I and Fig. 9 assert the phase; a slope maximum is not a smeared minimum) | — |
| E-05 | VI: plateaus "may be realized" and need verification | partly | block now states the caveat; Critical kept because the introduction asserts the plateau and no narrower plateau statement stands | — |
| B-09 | the paper says HC1 is not precisely determined; no peak at 4 T | yes | none; VII asserts the transition; "no anomaly at 4 T" is an observation, not a narrower transition | — |
| B-06 | 4 T is the upper bound of the range, not a field with a peak | yes | none; no data between 2 and 4 T, headline rule gives Major | — |
| B-07 | linear fits down to 0.3-0.4 K | yes | none | — |
| B-08 | wording is "suggesting" and "candidate"; single crystals requested (III.B, VII) | yes | none; headline rule gives Major while the verdict is Partially Supported, and the cited support does not show a linear law | — |
| C-01 | shoulder visible at 8 T below 1.6 K | yes | none | — |
| C-02 | 1.6 K is close to TN at 8 T; colder spectra show a shoulder | partly | answered in the block; single lines at 10 and 11.5 T remain below TN | — |
| C-03 | fitted frequencies jump at TN (Fig. 4c,d) | yes | none; fit components are not shown | — |
| C-04 | IV.B already says the dome is not well established; a maximum may lie above 15.5 T | no | verdict Contradicted to Unsupported; severity Major to Minor | IV.B, last paragraph (p.4): "although not well established by our data"; abstract and VII do not use a dome |
| C-06 | rates fall by orders of magnitude below a few kelvin | yes | none; no feature at the marked TN | — |
| C-07 | error bars overlap; the methods coincide at 11.5 and 13.5 T | no | verdict Contradicted to Partially Supported (Fig. 9: ±0.5 K bars touch; a maximum difference of 1 K is not a contradiction); severity re-rated Major, kept | Fig. 9 error bars answer the contradiction only; the differing trends still weaken the boundary |
| D-05 | V.B states a limited fit window | yes | none; no 5 T data and large low-temperature departures at 6 and 8 T are not stated | — |
| E-02, E-03 | VI calls the derivative qualitative | yes | none; the abstract drops the caveat | — |
| F-02 | AFM3 is labelled "possible" and "AFM3?" | no | severity Major to Minor | VI (p.6) and Fig. 9: the paper does not claim the phase as established; AFM2 and the critical fields are judged under C-02, B-09, D-03 |
| F-03 | field dependence is real and worth study | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | DOI for ref. 43 built from volume and page | removed | citations.json, 01, ref_43, 06 | F-04 | no |
| 2 | "half the average" slope | "half that on either side" | 06, group_E | E-05 | no |
| 3 | 1.3 standard errors | about one | group_E | E-02 | no |
| 4 | dome claim called Contradicted and Major | see defence pass | group_C, 06 | C-04 | yes |
| 5 | TN agreement called Contradicted; Fig. 5 values ignored | see defence pass; Fig. 5 and Fig. 9 mismatch added | group_C, 05, 06 | C-07 | yes |
| 6 | stated caveat rated Major | Minor | group_F, 06 | F-02 | no (severity only) |
| 7 | "1.6 K below TN for 8-15.5 T" | "at (8 T) or below" | group_C | C-02 | no |
| 8 | paper's ref. 42 author error not noted | added | ref_42, 01, 06 | E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed identifier. No source is relied on after being found in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (one of two references for the Ising-like coupling statement, A-07); C-011 (second reference for the selenite plateaus, F-04, supported independently by C-001); C-012 (crystal structure, A-01 and the three P sites in A-06). No Contradicted verdict or Critical severity rests on an unverified source.
