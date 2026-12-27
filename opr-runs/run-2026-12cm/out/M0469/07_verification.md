# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Chen et al. 2020, ref [4] | full_text (accepted manuscript) | error | unsupported | citation corrected, A-02 re-judged, ref_4 file rewritten |
| C-005 | Efstathiou et al. 2007, ref [12] | metadata | could not open | | A-03 stays Cannot Evaluate |
| C-006 | Pataky et al. 2015, ref [17] | metadata | could not open | | A-04 and E-03 stay Cannot Evaluate |
| C-007 | Frolova et al. 2021, ref [8] | metadata | could not open | | nothing rests on it |
| C-011 | ASTM E3097 | metadata | could not open | | P-14 stays unverified judgement |

Valid: C-001, C-002, C-004, C-008, C-009, C-010, C-012 (7 sources).

Record lookup: 11 matches, 1 entry without a DOI or arXiv identifier (C-011). A first run flagged C-012, whose reference lacked authors; they were added. C-010's title was compared by hand. Quotations of C-001, C-002, C-004, C-008, C-009 and C-010 were matched against abstracts fetched from OpenAlex; C-003 and C-012 against the downloaded full texts.

Refused by the network settings in this phase: hdl.handle.net and re.public.polimi.it (ref [12]). Not retried elsewhere. The publisher's accepted manuscript of ref [17] returned 403 again.

## 2. Numbers

No Critical or Major finding. The numbers behind the Contradicted verdict (D-04) and others sampled:

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | Table 1 values are the Fig. 7 finish values | -90/-73/-37 at the high-strain end, -88/-72/-36 at the low-strain end | read from Fig. 7a-c | yes |
| D-05 | 1.51-1.52 MPa/°C, ±0.11; intervals 1.9 and 1.4 | 1.513, 1.522, ±0.114; 1.875, 1.389 | least squares on the Fig. 7d points; 30/16, 50/36 | yes |
| C-08 | 15.4 ±1.3 % | 15.38 ±1.32 | 6.60/5.72 - 1; quadrature of 0.06/6.60 and 0.04/5.72, times 1.154 | yes |
| C-04 | volume change 2.1 ±2.3 %; aA 5.76 Å | 2.07 ±2.3; 5.760 | 5.38²·6.60/5.72³ - 1; (5.38²·6.60)^(1/3) | yes |
| B-02 | 3 % implies 6 % axial strain; Fig. 2 about 5 % | 6.0 %; 5.6 % | (10.5/10.2)² - 1; edges 178 and 168 px in the embedded images | yes |
| E-08 | about 190 MPa at 22 °C | 188 | 100 + 1.52 × 58 | yes |
| Synthesis, limits | zero-stress Ms about 170 K | 171 K | intercept of T on stress, -102.6 °C | yes |

## 3. Quotations

All 37 claim texts were matched mechanically with the paper: 33 exactly. A-05, B-02, B-03 and C-07 were not found because a page break, table or symbol interrupts them; all four were compared by hand with the layout text and are verbatim and correctly located.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for A-02 and D-08; the validator checks the match.

## 5. Defence pass

There is no Critical or Major finding, so there is nothing to test.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| none | — | — | — | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said ref [4] concerns bulk single crystals and contains no microwire or drawing process. Its Methods describe Taylor-drawn fibres, 30 to 500 µm across. | Statements removed or rewritten; C-003 marked corrected. | group_A, ref_4, citations.json, synthesis | A-02 | yes: Partially Supported (Cosmetic, High) to Supported (none, Medium) |
| 2 | D-08, exchanged figure legends affecting no conclusion, was rated Minor; the rubric defines a labelling error as Cosmetic. | Severity Cosmetic. | group_D, synthesis | D-08 | severity only |
| 3 | "Martensite forms only between -36 and -88 °C": these are start temperatures. | "Starts to form on cooling only at" those temperatures. | group_E, synthesis | E-08 | no |
| 4 | The drawn-fibre strain in ref [4] bears on the small-diameter explanation and was missing. | One sentence and basis added. | group_E, citations.json | E-07 | no |
| 5 | The repository copy of ref [12] listed by OpenAlex had been logged as no open copy. | Search log corrected. | ref_12, citations.json | A-03 | no |
| 6 | C-012 lacked authors; its overlap with this paper's authors was not stated; ref [3] was missing from the abstract-only list. | Added. | citations.json, synthesis | none | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the wrong description of ref [4] outside the notes that record the correction.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the 13,000-cycle value, A-03); C-006 (the 4.05 and 1.42 MPa/°C slopes, A-04, E-03, E-04); C-007 (none; possible source of the 2 % value, A-05); C-011 (checklist item P-14, Methods topic 1, D-01).
