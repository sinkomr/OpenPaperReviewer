# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. C-012 was not opened beyond its record; the review attaches no statement about its content to it, and it stays unverified.

The record lookup (`verify_citations.py`) matched all 13 records; for C-003, C-004 and C-013 the titles, broken by markup in the registry record, were not matched mechanically and first author and year agree. Full texts of the preprints downloaded in Phase 4 were searched for the recorded quotations. C-002, C-003, C-004, C-007, C-009 and C-011 matched mechanically. C-001, C-005, C-006, C-008 and C-010 were read at the passage (line breaks and symbols defeated the match). C-013: the preprint was searched for "stiffness", "superfluid", "kinetic" and "penetration", with no hit, as E-09 says. The C-006 film thickness (40 nm) and the C-002 µ/Js values (0.54-2.25) were checked in the text.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013 (12 sources).

The paper's own reference numbers that the blocks mention as not reopened ([3], [4]-[6], [11], [29], [30], [52], [55]) are not sources the review takes a statement from.

## 2. Numbers

Fig. 3e was rendered at 500 dpi and marker centres located by colour.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-2: Js(0) sample positions | none between 5.2 and 12 kΩ | 0.67, 0.82, 3.11, 3.62, 3.79, 4.10, 4.54, 5.25, 11.97, 12.33, 13.03, 13.93, 15.52 kΩ | marker centres | yes |
| D-01: Eg points | 21, 13, 17, 10.5, 19, 21 K | same | read from Fig. 3e | yes |
| C-05: data over Eq. 4 | 0.81, 0.68, 0.61, 0.60, 0.45 | 0.80, 0.70, 0.62, 0.60, 0.43-0.45 | 5679 Ω × Tc0/RN | yes, within reading error |
| C-04: agreement up to 5.2 kΩ | about 5 % at all points | 0.91-1.12 from 3.1 to 5.25 kΩ; 0.74 and 0.83 at 0.67 and 0.82 kΩ | as above | no; corrected |
| C-08: exponents | 0.55, 0.78, 0.98, 1.36 (Rc = 16, 16.5, 17, 18 kΩ) | 0.54, 0.77, 0.98, 1.36 | log-log least squares | yes; wording "one choice of Rc only" narrowed to the lower end of the range |
| A-07: FδTLS implied by Fig. S5 | 0.009, 0.013 after 1.4 | about 0.012-0.014, 0.017-0.020 after 1.4 | dashed fit: π × slope in ln T / f0 | no; corrected ("twenty times" is ten times) |
| Methods Topic 1: TLS offset | about 5 % | 5-6 % | 2 × (0.06 to 0.07)/2.35 | yes |
| C-02: curve not reproducible by any variant | no variant reproduces ED Fig. 4 | reproduced to 0.08 K with the S.11 γc = −1/5.312, Gi = 0.27 RNe²/h, tD = 0.47 e²R/h | bracket of the ED Fig. 4 legend against curve pixels, T00 = 14.3 K | no; corrected |
| C-02: p. 10 γc and printed tD | no suppression; undefined above 2.3 kΩ | same | expansion t/(12γ³); √t/(2 × 0.188) = 1 at 2.33 kΩ | yes |
| C-01: largest miss of the fit | about 0.7 K; curve 2.2 K at 3.0 kΩ | 1.1 K; curve 2.7 K at 3.0 kΩ, data 1.6 K | curve pixels | no; corrected |
| C-09 | πTBKT/2 = 0.41 K at 15.5 kΩ, twice Js(0) | 0.40 K against 0.186 K | π × 0.254/2 | yes |
| D-04: E*/TBKT | 3.4-3.8 at all disorders | 3.1-3.8 from 3.1 kΩ up; about 2 at the two lowest | marker values | no; corrected |
| A-08 | about ±17 % | ±18 % | (1.99 − 0.95)/4/1.47, Fig. S7b | yes |
| B-06: µ/Js | 3.3 to 6.7 | 3.4 to 6.7 | marker values | yes |

## 3. Quotations

`build_claims.py --paper` compared all 38 claim texts with the plain-text extraction: 34 exact, 1 as words only (E-09, the legend entry "Js (0), [15]", seen in Fig. 3e), 3 not found (C-03, C-04, E-05). The three were checked by hand: each is verbatim and correctly located; the match fails on a typeset equation (C-03) and on words hyphenated across lines (C-04, E-05). Quotations in the block bodies were not all matched one by one.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was compared with it after the edits (verdict, severity, confidence); no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (I-2), Major | The black line passes through the data on both sides of the gap, and Tc0 is measured inside it (Fig. 3f) | partly | answered with evidence: the baseline misses the lowest-disorder points by as much as the 12 kΩ point, so the onset is open | — |
| D-01, Major | The minimum is a side observation from tunnelling work to be published; no conclusion on the SIT uses it | yes (Unsupported) | severity lowered to Minor | Summary and Discussion, p. 6, and Fig. 4: the conclusions rest on Js(0), TBKT and Tc0; that the order parameter stays finite is argued from Tc0, not from the Eg minimum. These stand without the minimum |
| D-02, Major | Same; the four regimes do not rest on the coincidence (E* leaving Eg is shown separately, D-04) | yes (Unsupported) | severity lowered to Minor | as for D-01; p. 5, Fig. 3g: the change in activation is read from E* |
| E-01 (I-1), Major | The paper says "possibly resulting from emergent granularity" (p. 5), and its BdG stiffness lies above the data, so static disorder does not explain the loss | yes | none: abstract and p. 1 state the mechanism without the hedge | — |
| E-02 (I-1), Major | Tc0 and Js(0) separate clearly in one series, which is new for films of this thickness | yes | none | — |
| E-03 (I-3), Major | The text says "strongly suggest"; Js(0) falls continuously over a factor of four, unlike the InOx jump | yes (C-006) | none: a fall to 0.19 K does not exclude a jump below it | — |
| E-04 (I-1), Major | The scope is set by the NbN data and the InOx difference is discussed (p. 6) | yes | none: the abstract's "2D films" is general | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | FδTLS implied by Fig. S5 stated as about 0.01, "twenty times" smaller than 0.191 | about 0.02, ten times; a decimal slip for 0.0191 is likely | group_A, 05, 06 | A-07 | no |
| 2 | Printed Finkel'stein law said to be unrecoverable by any variant | it is reproduced with the S.11 γc and tD ≈ 0.47 e²R/h | group_C, 05, 06 | C-02 | no |
| 3 | Light-blue curve not checked against either Gi | noted in the block | group_C | C-03 | no |
| 4 | Largest miss of the Tc0 fit 0.7 K | 1.1 K | group_C, 06 | C-01 | no |
| 5 | "About 5 %" agreement up to 5.2 kΩ; the two lowest-disorder films (17-26 % below Eq. 4) omitted | about 10 % from 3.1 to 5.2 kΩ; shortfall at low disorder stated as a limit on the baseline | group_C, 05, 06 | C-04, C-05 | no |
| 6 | Exponent 0.67 "for one choice of Rc only" | only near the bottom of the Rc range | group_C, 06 | C-08, E-03 | no |
| 7 | E*/TBKT 3.4-3.8 "at all disorders" | 3.1-3.8 from 3 kΩ upward | group_D, 06 | D-04, D-05 | no |
| 8 | Eg difference "as much as the whole claimed dip" | comparable to the dip (about 8 K) | group_D | D-01 | no |
| 9 | "Tc0 stays near 1 K" from 12 to 15.5 kΩ | falls from about 2.0 to 1.15 K | 06 | C-07 | no |
| 10 | D-01, D-02 rated Major | Minor; finding I-4 moved to the minor points; D-01 confidence High to Medium | group_D, 06 | D-01, D-02 | severity yes, verdict no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Haviland, Liu and Goldman), confirmed as a record only; the review says only that the paper names these authors and lists no such reference.
