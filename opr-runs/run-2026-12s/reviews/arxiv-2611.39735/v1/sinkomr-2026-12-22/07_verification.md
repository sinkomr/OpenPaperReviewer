# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Alvarez et al., Small Methods 2021 | abstract | error | unsupported | dropped from the one sentence in 05_methods.md (Topic 2) on reporting fit diagnostics; its other uses stand |

Valid: C-002 to C-013 (12 sources). C-008 to C-010 were unverified in the draft and were opened now (two abstracts, one full text). C-011 to C-013 (paper's refs 10, 37, 38) were mentioned without entries; abstracts read and entries added. The record lookup on citations.json gave 13 matches. All 50 references of the paper were also looked up: all match (one needed a second try), no notices. The addendum on C-010 was not read.

Not reached: opus.bath.ac.uk and hdl.handle.net (refused by the proxy), www.bipm.org (refused), pubs.acs.org (HTTP 403), the Wiley PDF of C-001 (an HTML page was returned).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, E-06: Rrec×Φ | 116, 74.5, 80 | 116.4, 74.5, 79.6 | 8.2×37.83/2.666; 14×14.18/2.666; 5.7×37.22/2.666 | yes |
| D-04: Rrec×j_ph | 39, 53 mV | 38.8, 52.9 | j = a·ηsep·Φ: 0.333×14.19 = 4.73; 0.710×5.32 = 3.78 | yes |
| D-03: DC limit used for the JV check | RS+Rtr+Rrec∥Rion | RS+Rtr+Rrec = 56.2 | the CPE blocks at DC (paper, S1) | no, corrected |
| D-03: Rtr scaled as 1/current to 1 sun | "about 28 Ω cm² or more" | 6-18 | 30.7×(4.73 to 14.19)/24.1 | no, corrected |
| D-03: FF gap as series resistance | ≈5 Ω cm² | 4.6 | (0.808−0.728)/0.808 × 1.118/0.0241 | yes |
| D-03: JV slope, three-arc cell | ≈7 Ω cm² | ≈7 | read from Fig. 3a | yes |
| E-05: Q′ before and after | 37.4, 36.3 % | 37.4, 36.25 | 0.93×0.784×Rp/(Rp+5.42), Rp = 5.7 and 5.36 | yes |
| E-03: ref. 19 time constants | about 1-100 s | about 0.1-100 s | preprint text and Tables 1, 2 | no, corrected |
| ref_19.md: table values, gap to 0.57 ms | 0.7-5.7 s; 3-4 orders | 0.7-44 s; 3-5 orders | 0.7/0.00057; 44/0.00057 | no, corrected |
| B-03: flux-equivalent current, Voc drop | 5.3, 14.2, 14.0; 38-76, 14-27, 10-21 mV | same | P/2.666; n·25.7 mV·ln(Jsc/Jph), n = 1-2 | yes |
| C-06: fitted peak frequencies | 0.73, 1.28 Hz; 109, 280 kHz | same | circuit from Table S1 evaluated numerically | yes |
| F-01: ηcol, EQE | 71.9, 14.6; 51.0, 4.9 % | same | Table S1 arithmetic | yes |

## 3. Quotations

All 35 claim texts were matched mechanically: 34 exact, 1 as words only (D-02, a page break and number inside the sentence; checked by hand, verbatim), 0 not found. The quotations in E-03 and E-05 and in the Major findings were found on pp. 18, 20, 21 and 22.

## 4. Consistency

claims.json was built from the registry and the blocks; Appendix A was updated to the same values. The validator rejected a lowering of F-05 to Minor (headline claim, Partially Supported); it stays Major.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The sentence only says "consistent with"; JV and spectra were under different light | partly | verdict Unsupported → Partially Supported; severity Major → Minor | p. 17 wording and p. 23 conditions: the direction holds and no DC identity applies across light levels; no headline or §4 conclusion rests on the size. The unexplained RS is kept as a point |
| D-04 | Passivation is known to reduce recombination; the sentence is hedged | yes for the confound | severity Major → Minor (verdict kept) | §4 p. 22 and §3 p. 21 rest only on within-device signs; dropping the sentence leaves every conclusion standing |
| E-03 | p. 21 states that the ion assignment rests on time scales and earlier work | yes, p. 21 added | none: abstract and §4 drop the caveat | — |
| E-05 | p. 20 states the arc is below noise; the fit, and the recombination assignment, require a drop | no | verdict Unsupported → Partially Supported; severity Major → Minor | p. 20 and circuit 4e (p. 20, S1): the §4 statement follows from E-02 with a series resistance and needs only a caveat |
| E-06 | The "associated decrease" is real within the device | partly | severity Major → Minor (verdict kept) | §2.4 p. 20 rests "increases recombination" on IMVS (E-02); §4 makes no cross-device comparison |
| F-05 | §2.1 p. 11 and §3 p. 21 define and limit what is resolved | partly | none: the abstract and "uniquely assigning" (§4 p. 22) go further | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | DC limit given as RS+Rtr+Rrec∥Rion; 1/J scaling said to leave 28 Ω cm² | corrected to RS+Rtr+Rrec and 6-18; unsupported 1.15 V argument removed | group_D, 05_methods, synthesis | D-03 | yes (see §5) |
| 2 | Ref. 19 time constants given too narrowly | about 0.1-100 s | group_E, ref_19, citations, synthesis | E-03 | no |
| 3 | C-001 cited for something its abstract does not say | citation removed there | 05_methods, citations | none | no |
| 4 | Ref. 28 described as using all three techniques | it used IS and IMPS; Pockett's IMPS was at short circuit | group_F, synthesis | F-05 | no |
| 5 | Sources mentioned as unopened or without entries | opened and entered | citations, group_C, group_E, synthesis | C-03, E-03 | no |
| 6 | Garbled phrase in C-02 | "aη·Rrec" | group_C | none | no |
| 7 | Severity and verdict changes of the defence pass | applied everywhere | group_D, group_E, synthesis, claims.json | D-03, D-04, E-05, E-06 | D-03, E-05 |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read as abstracts only (see citations.json).
