# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open. Valid: C-001 to C-010 (10 sources). Records: 9 matched by verify_citations.py; C-009 (lookup rate-limited) matched in OpenAlex. Quotations of C-001, C-002, C-004, C-005, C-008 matched the fetched text mechanically; C-007 matched the published abstract (OpenAlex). C-003, C-006 and C-009 rest on the recorded abstract quotations; none carries a Major finding. The review's use of C-002 is correct; the paper's use of ref. [22] is not supported. C-010 was re-read: the recorded quotation omitted that the abstract reports in-plane films (correction 3). Full text of [23] was not available, so C-010 stays at abstract level.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-2: polar ρxy at ±90°, 280 K | +0.09, −0.12 | +0.03, −0.03 | marker centres in the embedded 241 dpi figure, 67.8 px per µΩcm | no |
| E-02: polar ρxy at ±90°, 190 K | +0.16, −0.12 | +0.16, −0.13 | same method | yes |
| E-02: in-plane ρxy at ±x | 190 K +0.55, −0.53 | 280 K ±0.09; 190 K ±0.55 | interpolated between markers, ±0.03 | yes |
| E-03: slopes near 90° | 0.02, 0.1 per degree | 0.022, 0.095 | differences of neighbouring markers | yes |
| E-03: equivalent field elevation | 4°, 6° | 4.0°, 6.0° | 0.089/0.022; 0.57/0.095 | yes |
| D-02 AMR | 0.13–0.17% | 0.135%, 0.173% | 0.21/155.94; 0.27/155.69 | yes |
| E-06 ratios | 6.4, 6, 5.6 | same | 0.57/0.089; 0.3/0.05; sin17°/sin3° | yes |
| C-04 exponents | about −1.45 | −1.46, −1.43, −1.45 | ln a / ln n | yes |
| E-07 peak, peak-to-peak | 0.190/0.204, 0.36/0.33; 0.66/0.71, 1.24/1.14 | same | A cos(φ−φK) + P sin 2φ on a grid | yes |
| E-04 deflection at MS = 600 | 2.4° | 2.45° | 0.45·sin10°·cos10°/(2·0.9) | yes |

The ref. [10] values (about 200 kA/m for 0.91 nm Tb, Figs. 4 and 6b) were re-read from the figures and agree.

## 3. Quotations

All 36 claim texts were matched against the paper text by build_claims.py: 34 exact, 2 not found (D-05 and F-03). Both were checked by hand and are verbatim: D-05 differs only by a hyphen lost at a line break ("square-wave-like"); F-03 runs across a page break with the Fig. 3 caption between. Neither is Major.

## 4. Consistency

claims.json was built from the registry and the blocks. Appendix A was edited together with the blocks; no difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The film is from an off-axis series with known tilt [10, 11] | yes, I-4 | none | — |
| D-07 | The data show the sign reversal whatever its cause | yes: the claim ties it to the tilt and in-plane field | confidence Medium | — |
| E-01 | [23] has in-plane films; this film may differ from the sister film | not for [23] | verdict Contradicted → Cannot Evaluate; severity kept, since the input is unmeasured | — |
| E-02 | The in-plane sweeps fit well; the mismatch may be a labelling slip | yes, I-2 | evidence restated | — |
| E-03 | One tilt angle fits both temperatures, ratio as predicted | yes, I-1 | confidence Medium | — |
| F-03 | The claim is hedged and speaks of Tb/Co devices; the Hall bar azimuth can be chosen | no | severity lowered Major → Minor | pp. 4–5, "could provide … potentially"; p. 5, φK set "through device design and lithographic patterning": switching remains possible in a suitably oriented device |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 280 K polar ρxy at ±90° misread; review said the geometries agreed there and counted this in favour of a tilt | Values are ±0.03, a third of in-plane ±x; argument removed | 00, group D, E, 05, 06 | D-07, E-02, E-03 | no |
| 2 | "Explains ρxx, not ρxy" for a y–z polar plane; polar ρxx said to equal ±y values | In-plane ±y values tabulated; polar data are closer to ±y in both quantities | group E, 05, 06 | E-02 | no |
| 3 | [23] described only as more Co-rich; it reports in-plane films | Stated; E-01 re-judged | group E, ref_22, citations.json, 06 | E-01 | yes |
| 4 | Temperature ratio of signals presented as support without the misalignment prediction | Compared with slope ratio; marked weak | group E, 06 | E-03 | no |
| 5 | F-03 severity | Minor; moved from Major findings | group F, ref_You, 06 | F-03 | severity |
| 6 | Confidence on judgement calls | D-07, E-03, F-02 to Medium | groups D, E, F, 06 | D-07, E-03, F-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: preprints were read for several sources; C-003, C-006, C-009 and C-010 at abstract level. Paper references not cited by the review were not read.
