# Verification log

Done in a fresh context: no (the run used a single agent with no sub-agent tool, so Phase 7 was done by the same agent that wrote the review; SKILL.md allows this, and the checks below were made mechanically against the files and the paper text where possible).
Web access: yes

## 1. Sources

List only sources whose result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Anders, corrigendum, Thin Solid Films 808, 140574 (2024) | metadata | could not open beyond the record | | kept as unverified; used only as a notice on ref. 23 in A-11 and the synthesis, not as a basis for a negative verdict |
| C-006 | Clogston, Phys. Rev. Lett. 9, 266 (1962) | metadata | could not open beyond the record | | kept as unverified; the Pauli-limit estimate is labelled a recalled value; no Critical or Contradicted verdict rests on it |
| C-007 | Werthamer, Helfand and Hohenberg, Phys. Rev. 147, 295 (1966) | metadata | could not open beyond the record | | kept as unverified; used only for the title (spin and spin-orbit effects) |

Valid: C-001, C-002, C-003, C-004 (4 sources). C-003 and C-004 were read to abstract level; C-001 and C-002 to full text.

Record corrections made while checking: the Phase 1 triage first used DOIs recalled from memory for refs. 4, 8, 18, 23, 28, 29, 32, 33; `verify_citations.py` showed that several belonged to unrelated works (for example the first guess for ref. 8 resolved to a physics-of-fluids paper), so all identifiers were replaced by DOIs found by title search in Crossref and OpenAlex, and the script was re-run (10 matches). No review statement rests on the discarded identifiers.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07 | xi 7.2 nm at 6.4 T | 7.17 nm | sqrt(2.0678e-15 / (2 pi 6.4)) | yes |
| D-07 | xi 5.5 nm at 10.9 T | 5.49 nm | same formula | yes |
| D-07 | xi 5.0 nm at 13.0 T | 5.03 nm | same formula | yes |
| D-05 | WHH slope about 5.2 T/K gives 10.9 T | 10.94 T; slope needed 5.18 T/K | 0.69 x 3.05 K x 5.2 | yes |
| D-05 | extrapolation about 28% in field | 1.28 | 6.4 T / 5 T | yes |
| D-03, D-05 | Pauli estimate about 5.6 T | 5.61 T | 1.84 x 3.05 | yes (recalled coefficient; unverified) |
| B-04 | T0 about 0.05 K from Fig. 5 | 0.054 K | ((6.485 - 6.345)/(0.67 - 0.38))^4 | yes |
| B-04 | (T0/T)^(1/4) from 0.18 to 0.24 over 15-50 K | 0.178 to 0.240 | (0.05/50)^(1/4), (0.05/15)^(1/4) | yes |
| B-04 | about 0.06 in ln R over 15-50 K, about 6% | 0.063; 6.4% | 0.48 x (15^-1/4 - 50^-1/4) | yes |
| B-04, B-02 | about 0.14 over the plotted range, about 15% | 0.14; 15.0% | exp(0.14) - 1 | yes |
| B-04 | plotted range 5-53 K | T^-1/4 of 0.67 is 4.96 K; 0.37 is 53.4 K | 0.67^-4, 0.37^-4 | yes |
| B-04 | T0 about 1 to 6 orders below fit T | 15/0.7 = 21; 50/6e-5 = 8e5 | ratios | yes |
| A-10 | width ratio 1.6, R ratio about 25 | 34/21 = 1.62; 1300/52.8 = 24.6 | ratios | yes |
| A-08, B-10 | R from about 15 to 800 Ohm/sq on Fig. 7 | 15, 26, 750 | 10^((x - 470)/266) with the 10^2 tick at x = 470 and 7.5 as the calibrating point | approximate (single labelled tick) |
| B-09 | Fig. 7 T0 from 6e-5 to 0.7 K | 6.5e-5; 0.70 | 10^((y0 - y)/79) per decade | yes |
| D-09 | xi/column width 3-6 | 25/7 = 3.6; 25/5 = 5.0 | ratios | yes |
| B-02, E-01 | h/4e^2 about 6.45 kOhm | 6.45 kOhm | 25.81 kOhm / 4 | yes (a first draft said h/e^2 about 6.5 kOhm; corrected) |
| C-02 | T0 span 1.8 decades | 0.12 / 1.8e-3 = 67 = 1.8 decades | ratio | yes |

## 3. Quotations

All 41 claim texts were compared by script with `paper.txt` after removing whitespace and hyphens: all matched; none exceeds 60 words. Locations were checked against the page images. Quotations from the paper inside scrutiny blocks (A-07, C-04, D-03, D-05, B-08, A-11) were checked by eye against the text. Quotations from sources (C-001 to C-004) are copied from the pages that were opened.

## 4. Consistency

Verdict, severity and confidence in `claims.json`, the scrutiny blocks and the synthesis table were generated from one data file, so they agree by construction; the headline severities follow the rubric (Unsupported gives Critical, Partially Supported gives Major). A mid-run change: the Phase 0 headline list first included the XRD sentence; it was moved to supporting claims (A-07) because no conclusion depends on it alone, and the extraction was edited to say so.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-04 | Fig. 5 shows a straight line in ln R versus T^-1/4 and Arrhenius clearly fails; Fig. 6 shows the VRH range shrinking with temperature | yes, B-04 and B-05 grant the Arrhenius result and show that a 6% variation over a factor of 3.3 in T does not discriminate, with T0 far below T | none |
| B-04 | A very small T0 only means a large localisation length or density of states; the fit is still a valid description | partly: the review states the Mott-regime requirement from C-001 and the paper's numbers, and keeps confidence Medium because the source gives no numerical criterion | none; verdict stays Unsupported (not Contradicted) |
| B-12 | The correlation spans four decades of T0 | yes, B-10 and B-12: both quantities come from the same curves and R spans under two decades | none |
| C-01, C-03 | Fig. 8 spans nearly two decades in T0 with Tc between 2 and 4 K and no visible trend | yes, in C-01 (series grouping by power density, within-series fall, restriction to superconducting films, Fig. 7 versus Fig. 8 mismatch); wording lowered to Partially Supported for the observation, Unsupported for the interpretation | none |
| D-03 to D-07 | The paper states that none of the fits is anchored near T = 0 and reports all three extrapolations | yes, credited in D-05 and the synthesis; the objection is to the abstract's single values and to ignoring spin-orbit terms | none |
| B-02, E-01 | Fig. 1 shows the full range from superconductor to insulator; platform claims are normally qualitative | yes, B-02 (R of analysed films far below h/4e^2; one weakly insulating curve; no repeats) | none |
| B-08, B-10 | R is a standard disorder measure in this field | yes, B-08 notes R is a reasonable label but not independently confirmed as primary | none |
| A-10, C-04, D-09 | The picture is a plausible interpretation, labelled as consistent with | partly: the paper writes 'indicating' and 'can be explained'; the review rates them Unsupported because the paper's own phase-coherence sentence points the other way (C-04) | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | First figure readings: R range 50-1300, T0 up to 0.5 K, two-decade scatter, Fig. 5 range to 66 K, 16 points in Fig. 8 | Re-read at 200 dpi: R about 15-1300 Ohm/sq, T0 6e-5 to 0.7 K, one-decade scatter, Fig. 5 5-53 K, 17 points; added the Fig. 7 versus Fig. 8 triangle mismatch | data for 02, 03, 06 | A-08, B-03, B-04, B-09, B-10, C-01 | B-03 confidence High to Medium; no verdict changed |
| 2 | B-03 first said no figure shows data above 66 K | Fig. 6 reaches T^-1/4 of 0.25 (about 250 K) as unlabelled VRH traces; text revised | 03_scrutiny/group_B.md | B-03 | confidence only |
| 3 | h/e^2 quoted as 6.5 kOhm | h/4e^2 = 6.45 kOhm | 03, 06 | B-02, E-01 | no |
| 4 | Recalled DOIs gave wrong records | Replaced by DOIs found by title search; re-verified | 01 | none | no |
| 5 | A first draft sentence in the Phase 1 file said ref. 24's record was checked | changed to "not checked" | 01 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error; the discarded recalled DOIs appear nowhere in the review files except the note above).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the existence of a 2024 corrigendum for ref. 23, shown only by its Crossref record; used in A-11 as a notice, not as a basis for the verdict); C-006 (the Pauli-limit estimate of about 5.6 T, a recalled value, used in D-03 and D-05 as an alternative explanation, not as a basis for the verdicts); C-007 (that ref. 26 contains spin and spin-orbit terms, known from its title only; used in D-03). C-003 and C-004 were read to abstract level only.
