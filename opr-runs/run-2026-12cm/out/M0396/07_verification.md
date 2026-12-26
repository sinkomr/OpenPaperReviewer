# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Chung et al. 2012 (ref. 22) | metadata | could not open | | stays unverified; F-07 at Medium |
| C-015 | Tang et al. 2025 (SI ref. 12) | metadata | could not open | | added; F-07 block and synthesis now name it |

Valid: C-001, C-003 to C-010, C-014 (records and recorded quotations). C-001, C-006 to C-009 and C-014 were read in full as arXiv versions in this phase; C-010 in the passages on D-peak activation and strain. The quotations of the seven full-text entries were matched mechanically in the source text. C-003 to C-005 are abstract-level; their quotations are taken as Phase 4 recorded them, apart from C-003, whose abstract was retrieved again.
Record only, used to show a reference mismatch: C-011, C-012, C-013, C-016, C-017 (DOI records of C-012, C-013, C-016, C-017 and the title match of C-011 looked up again in Crossref). The record lookup script was run on the citations table (result in section 6).
Not found for refs. 17, 18 and 21: one further search each for refs. 18 and 21 and a journal-restricted query for ref. 17 found nothing matching.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 charging energy | 2.6 µeV; 26 meV | 2.59 µeV; 25.9 meV | (1.602e-19)²/62e-15 J; k_B × 300 K | yes |
| C-01 Fig. 5c slope | 0.6-0.7 A/V, about 17,000 e²/h | 0.62 A/V, about 16,000 e²/h | 3.7 mA / 6 mV, figure crop viewed; / 38.7 µS | yes, within reading error |
| C-03 | 61.7 fF | 61.7 fF | 1/(2π·2e8·12906) | yes |
| C-06 | 0.80 ns | 0.80 ns | 12906 × 62e-15 | yes |
| C-03 self-capacitance | 0.17 aF | 0.17 aF | 8·8.85e-12·2.45·1e-9 | yes |
| D-02 Fig. 4 period | about 0.75 µs | about 0.7-0.75 µs | about 7 periods per 5 µs inset, crop viewed | yes |
| D-01 envelope 1/e | 35-40 µs | about 37 µs | 48 µs / ln(0.33/0.09) | yes |
| F-02 crossing | 3.5 ppb | 3.5 ppb | 1.6/0.451 | yes; framing corrected (section 6) |
| F-04 fit | law not followed below 20 ppb | exponent 1.2 ± 0.2 over 20-100 ppb | log-log least squares on 5 points | no; verdict changed |
| B-02 ratios | D/G 0.91, 0.97, 1.18; 2D/G 1.00 | same | Table S1 heights | yes |
| F-06 | 250-fold = 2.4 orders | 250, 2.40 | 5 ppm / 20 ppb | yes |
| A-03 | 1.3 µm | 1.29 µm | 2.7 nm / tan 0.12° | yes |

## 3. Quotations

All claim texts are matched against the paper's text by build_claims.py (result in section 6). Quotations in the figure-based findings were checked against the layout text for C-01, D-02, F-02, F-06 and F-07.

## 4. Consistency

claims.json is built from the registry and blocks. The synthesis table was compared with it by validate_review.py and a script comparison of verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Fig. 5c units are mislabelled; Fig. 5a shows periodic oscillations; low-frequency maps are suppressed | yes (C-01 block, microampere case and C = 62 fF) | none | — |
| C-02 | Fig. 3 shows a clear peak at 200 MHz | yes (C-09 Supported; no calibration) | none | — |
| C-03, C-04, D-06 | the 200 MHz peak and C imply Rq | yes, circular | evidence added (Gabelli 4 K result) | — |
| C-05 | steps were resolved by SGM | yes, no capacitance data shown | none | — |
| C-07, C-08 | maps are processed measurements | yes | evidence for graphene conduction now cited | — |
| B-01, B-02 | Table S1 still has the reference with the lowest D/G | yes (B-02 block) | none; 2D/G ordering and the quoted values remain wrong | — |
| B-03 | non-uniform strain can activate intervalley scattering | partly | source statement on strain added, with its limit | — |
| B-05 | strain physics is established and Fig. S1 simulates it | yes, no measurement on these domes | none | — |
| D-01, D-05 | Fig. 4 shows a decaying oscillation over tens of µs; 50 µs is for optimized devices | yes, unshown and untested | none | — |
| D-02 | the trace is at another drive frequency | partly | answered; confidence High to Medium | — |
| D-04 | the values are stated in text | yes, no data | none | — |
| E-02, E-03 | point 6 is nonlinear; two sweeps repeat | yes | none | — |
| F-02 | 20 ppb is, by the paper's definition, the lowest point above 3σ; Fig. S6b agrees | no (review said the threshold did not give it) | wording corrected; verdict and severity stand, since the line, noise and gas controls are absent | — |
| F-04 | points under 3σ are noise and saturated points are excluded; the rest follow the law | no | verdict Contradicted to Partially Supported; severity Major stands (two-decade linearity in Table S2 must be narrowed) | p. 14, Fig. 5f: below-detection and saturation regions |
| F-05 | 20 ppb is comparable to 20-40 ppb | yes, depends on F-02 | none | — |
| F-06 | p. 14 says one to three orders, so three is the upper end | partly | answered; confidence High to Medium. No narrower factor stands while F-02 does not, so Critical | — |
| F-07 | Table S2 gives a hydrogen study (ref. 12) for 5-40 ppm | no | Tang et al. added as unread; verdict and severity stand | — |
| F-11, G-01, G-03 | the observed shifts and residue images show the route | yes, blocked claims | none | — |
| A-01, F-03, G-02 | features and recovery are visible | yes, narrower forms stated | none | — |
| B-06 | Fig. S4 control | yes, C-07 | none | — |

Severity changes: none. Headline rule checked: every headline claim with no standing narrower form is Critical; A-01, F-03 and G-02 keep a narrower form and are Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-04 judged Contradicted using points below the noise line; the 20-100 ppb points do fit | re-judged | group_F, synthesis, claims.json | F-04 | yes |
| 2 | Synthesis said neither fit nor threshold gives 20 ppb | restated | synthesis, group_F, 05_methods | F-02 | no |
| 3 | Supplement's comparator source not mentioned as unread | added C-015 | group_F, citations, synthesis | F-07 | no |
| 4 | Access notes said "relevant passages" for sources searched only | read in full, or note narrowed (C-010) | citations, 04_references, synthesis | — | no |
| 5 | Statements about unopened refs (8, 9, 12, 13, 32, 33) and graphene conductivity given as checked fact | reworded or given an opened source | group_A, B, C | A-04, B-05, C-01, C-07 | no |
| 6 | Outside records used for refs. 20 and 23 missing from the table; ref. 23 title also differs | added C-016, C-017 | citations, synthesis | — | no |
| 7 | Confidence too high where a reading is arguable | D-02 and F-06 to Medium | group_D, group_F, synthesis | D-02, F-06 | no |

Script results: record lookup, 17 of 17 entries match after publication years were added to C-003, C-012 and C-013. build_claims.py: 48 claims, 46 texts found exactly; C-02 (a hyphenated line break, checked by hand, p. 3) and F-12 (a table row of Table S2, checked by hand) not matched; 0 problems. validate_review.py: passes.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 and C-015 (the graphene comparator, F-06 and F-07); C-011 (which work matches ref. 13's title, A-05); C-012, C-013, C-016, C-017 (reference mismatches, synthesis section 6). No Critical severity or Contradicted verdict rests on an unverified source: F-06 rests on the paper's own p. 14 and Table S2.
