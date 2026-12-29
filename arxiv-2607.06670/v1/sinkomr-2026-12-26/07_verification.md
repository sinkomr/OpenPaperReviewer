# Verification log

Done in a fresh context: yes (separate agent with the phase files and the review folder, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Jin et al. 2015 | full_text (arXiv v3) | error in the review's description | unsupported | D-04 gave a "0.025 % error" for the protocol; the source states error bars of about 0.04 %. Patched; status corrected. D-02 wording about saturation also tightened |
| C-006 | Bardeen 1962 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-008 | Lachman et al. 2015 | full_text (preprint only) | could not open (published version) | — | stays unverified; B-01 rests on the paper's raw curves |

Valid: C-002, C-003, C-004, C-005, C-007 (5 sources).

Record lookup: all eight identifiers resolve. The only mismatches were C-002 and C-003, whose reference text lacked the year; "(2023)" was added. C-002, C-003, C-004 and C-007 were compared with the text copies downloaded in this run; C-005 was confirmed on its record and recorded abstract quotation, not reopened. Every outside source the review relies on has a table entry; the paper's other references appear only as record checks in Phase 1.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: qubit minus bridge, 75–100 mK | 18–22, 16–22, 4–8 mK | 18.2–22.4, 15.5–21.5, 4.0–8.0 | marker coordinates re-read from the page-5 vector graphics; all bridge values of the Fig. 4 table match, including no Thermometer 1 point at 120 mK. Qubit medians compared by eye | yes |
| figures/fig4_offsets.png | differences, 45–120 mK | same | plotted arrays against the values above | yes |
| D-03, I-1: MXC minus Th. 1, 2, 75–100 mK | 14–17 mK | 11.5–17.1 | 100 − 88.5 = 11.5 | no, corrected to 11–17 |
| D-02: offset over reading | about 20 % | 18–31 % of reading; 17–24 % of qubit value | 18.4/58.7 = 0.31 | no, corrected |
| C-03: Th. 1, 2 below MXC, 60–100 mK | 9–17 mK | 7.7–17.1 | 60 − 52.3 = 7.7 | no, corrected to 8–17 |
| C-03: Ic above curve | up to about 2.7 µA | up to 3.1 µA | Eq. 1 at reading minus at MXC, 90 mK | no, corrected to about 3 |
| C-03: residuals of Fig. 2b | 0.8, 1.0, 0.6 µA | 0.78, 0.98, 0.61 | data minus Eq. 1 | yes |
| C-01: Eq. 1 at 15 and 30 mK | about 23.0–23.2 µA | 23.05, 22.21 µA | 23.34(1 − (T/166)²)^1.5 | no, corrected |
| D-06: resistance effect | about 0.1 mK; 15 % in Ic for 13 mK | 0.10 mK; 15 % | 0.0012 × 15.3 µA / 0.181 µA/mK | yes |
| D-06: 0.7 Ω in 170 Ω | about 0.5 mK | 0.35 mK | 0.0041 × 15.3 / 0.181 | wording changed to "under 0.5" |
| D-04: population and floor | < 1 count in 10,000; 25–55 mK | 7×10⁻⁵ to 5×10⁻⁹; 27–54 mK | exp(−hf/kT); hf/(k ln 200) | yes |
| E-05: detectable change | 1.35 µs, about a third | 1.35 µs, 34 % | 2.8 × 1.1 × √(1/15 + 1/8) | yes |
| C-09: range and slope | 91–158 mK; 57 % at 0.3 Tc | 91.3–157.7; 0.86/1.50 | 0.55 and 0.95 × 166 | yes |
| E-03, I-4: T2 between 15 and 45 mK | 11 to about 6.5 µs | 11 to about 8 µs | median pixel rows of Fig. 3; 6.5 is the 60 mK value | no, corrected |
| E-02, extraction: T2 at 150 mK | plots as 1.9 µs | 1.8 µs | same | no, corrected |
| A-04: resistive transition | 115–225 mK; about 20 Ω at 120 mK | about 115–220 mK; about 20 Ω | read from the inset | yes |
| C-07: outlier temperatures | 74.45, 72.95 mK | 74.45, 72.95 | Eq. 1 inverted | yes |

## 3. Quotations

All 40 claim texts were matched mechanically against the paper's text: 39 exact. D-07 was not matched because a page break splits it (p. 5–6); checked by hand, verbatim. The quotations from the paper in the blocks behind Major findings and Contradicted verdicts were checked against the text. One was mislocated: in D-03, "variation between the thermometers" is on p. 4, not p. 5.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks, synthesis table and claims.json before the changes below; claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Eq. 1 is used as a conversion curve, is not fitted to Fig. 2b and yet follows it | no | severity lowered, Major to Minor | p. 3 and Fig. 2b (p. 4): the bridge shown follows the unfitted curve from about 50 to 120 mK, so correcting "short" leaves conclusions as they stand; calibration gaps stay under A-04, B-03 |
| A-04 | Tc comes from a stated independent measurement | yes | none | — |
| B-03 | p. 3 states the similar-device origin and that Fig. 2b is not a fit | yes; the abstract's validation still relies on it | none | — |
| C-02 | The causes are offered as probable, to be explored | no | severity lowered, Major to Minor | p. 4 ("two probable causes") and p. 6 ("we intend to explore"): no headline claim depends on the cause; only the conclusion's word "observed" needs correcting |
| C-03 | The bridge shown follows the curve | yes (one of three) | none | — |
| C-08 | Response is monotonic and microwave-free | yes | none | — |
| C-09 | 50–100 mK is sub-100 mK sensitivity | yes; headline claim holds only in narrower form | none | — |
| D-02 | Thermometer 3 agrees; spread is a stated limitation | yes | none | — |
| D-03 | The spread is acknowledged in the next sentence | yes; the conclusion still asserts tracking | none | — |
| D-04 | The bridge comparison starts where the bridges respond | partly | severity lowered, Major to Minor | p. 4 and Sec. V: comparison is above about 45 mK, where qubits follow the MXC; the 15–30 mK package statement needs a caveat and is not repeated in the conclusion |
| D-06 | The spread's cause is only called likely, with another remedy offered | no | severity lowered, Major to Minor | Discussion p. 5–6: states the limitation and offers fabrication repeatability; no conclusion rests on the caption's explanation |
| E-03 | The claim is of utility, shown by co-variation | yes | none | — |
| E-05 | Called preliminary, further study merited | yes; the abstract says non-invasive without that limit | none | — |
| F-01 | Footprint is small and chips "conceptually" host arrays | yes; the abstract states scalability | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Source error figure misstated | error bars about 0.04 % | group_D, citations.json, synthesis | D-04 | no |
| 2 | Qubit saturation described as a limit of thermometry | reworded | group_D | D-02 | no |
| 3 | Offset percentage and MXC offset ranges wrong | recomputed | group_D, group_C, synthesis | D-02, D-03, C-03 | no |
| 4 | Ic excess over curve understated | about 3 µA | group_C | C-03 | no |
| 5 | Eq. 1 prediction at 30 mK wrong | 22.2 µA | group_C | C-01 | no |
| 6 | T2 values misread from Fig. 3 | corrected | group_E, extraction, methods, synthesis | E-02, E-03 | no |
| 7 | Resistance effect bound and a page location | reworded | group_D | D-06, D-03 | no |
| 8 | Four severities too high on the rubric's tests | Major to Minor, moved to Section 4; main problems renumbered | group_A, C, D, synthesis | A-01, C-02, D-04, D-06 | severity only |
| 9 | Year missing from two references | added | citations.json, synthesis | A-01 | no |

Final sweep: no source is marked as removed; after corrections, a search of the phase files found no remaining use of the misstated figure or the superseded values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Bardeen 1962): only the remark that the review did not open it; A-01 rests on C-002 and C-003. C-008 (Lachman et al. 2015): the remark that the readout precedent of B-01 could not be confirmed.
