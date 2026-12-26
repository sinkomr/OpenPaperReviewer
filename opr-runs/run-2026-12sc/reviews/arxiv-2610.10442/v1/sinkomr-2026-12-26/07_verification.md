# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened in a way that changes a finding.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (10 sources). C-010 (ref. 48) stays unverified at metadata level; no verdict or severity rests on it.

Checks made: record lookup on all entries (all match); the recorded quotations of C-004, C-006 and C-008 found in the downloaded copies; C-007 and C-009 checked by hand (column layout breaks the plain match); abstracts of C-001, C-002, C-003 and C-005 re-read through OpenAlex. C-011 (record of ref. 46) was cited in the synthesis without a table entry and was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, single undivided moat | about 0.46 mA at two fluxons | 461.8 µA | two-junction model, 9.1 pH, flux fitted to one fluxon | yes, but only with that fit and inductance |
| D-05, two couplings | state 3 missed by 16 µA or more; no L from 7 to 22 pH removes it | three states within 4.9 µA at 9.1 pH | joint fit, couplings 0.38 and 0.44 Φ0; the old figure fitted states 1 and 2 exactly, and state 2 lies on the flat top of Ic(flux), so it fixes the coupling poorly | **no** |
| D-05, single moat, free fit | not stated | misses by ≥19 µA at 9.1 pH; within 6 µA at 13 pH (0.467 Φ0) | best single flux per fluxon over 0 to 1 Φ0 | new |
| A-02 | 379.0 µA, 27.4% | 378.95 µA | model; (522 − 379)/522 | yes |
| B-03 | 5.4%; model 5.5% | 5.4%; 5.5% | (522 − 494)/522; (522 − 493.4)/522 | yes |
| B-07 | −0.038 to −0.053 Φ0 | same | model inversion of f−e and h−g | yes |
| C-02 | within 7.4 µA | 0.6, 5.1, 3.5, 3.9, 7.4, 0.0 µA | measured minus model, states d to i | yes |
| D-01, D-03 | 18.8%; 2.2% | same | 98.5/525; 11.6/525 | yes |
| B-05 | 0.28 and 0.287 Φ0 differ by about 1 µA | 2.3 µA | 452.9 − 450.6 | **no** |

The model's sign convention was checked: phase difference 2π(Φ_applied + LJ)/Φ0 with a screening circulating current J and β_L = 2LI0/Φ0. It is correct for a symmetric SQUID.

## 3. Quotations

All 35 claim texts were matched by script: 31 exact, 2 as words only (B-01, B-07), 2 not found (E-01, F-04). The four were checked by hand against the layout text and are verbatim; the differences are column, page and hyphenation breaks.

## 4. Consistency

`claims.json` was rebuilt from the blocks after the corrections. No mismatch between blocks, synthesis table and `claims.json` remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Major) | Ic nearly recovers at two fluxons; the measured cut changes shape; Device 2 shows two maxima in the moat; at the design inductance two opposite couplings fit all states | no | verdict raised to Supported, severity none | Fig. 4a and 4c–e; Fig. 5, Device 2; Sec. II, p. 2 (9.1 pH). One undivided moat cannot give both the Ic sequence at that inductance and a changing image shape. A missing Device 2 simulation and matched control are notes |
| E-02 (Major) | Four separate devices trap in the same region under the local coil; the coil is part of the layout; the paper reports the dependence on field source | no | verdict raised to Supported, severity none | Figs. 2, 5, 6; Sec. III, p. 6 ("influences the selection of the preferred trapping site"). Random defects would not repeat across devices |
| E-05 (Major) | The claim is that preferential sites exist across moat geometries, which holds under each field source | no | verdict raised to Supported, severity none | Figs. 2, 5, 6; Sec. III, p. 6. The claim does not say the site is the same for both field sources |
| E-04 (Major) | Every vortex is near an array or edge, three at the same place; the wording is "indicating" | partly | Major kept; reasoning extended | not answered: the caption's criterion is broad and the outer-moat layout is not separated |
| E-07 (Major) | Sites recur near via arrays under a uniform field; the microscopic origin is stated to be unclear | yes | none | not answered: "demonstrates" attributes the landscape to the multilayer structure without a control |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Device 2 model test was an artefact of the fitting order; the claim that two couplings cannot fit the data was false | Joint fit reported; 13 pH single-moat alternative stated | group_D, 05, 06 | D-05, D-07 | D-05 Partially Supported, Major → Supported; D-07 Partially Supported, Minor → Supported |
| 2 | Image evidence for two regions (change of cut shape; two maxima in Fig. 5) was not weighed | Added | group_D | D-04 (note), D-05 | with #1 |
| 3 | E-02 and E-05 treated repetition across separate devices and the paper's own field-source caveat too lightly | Verdicts revised | group_E, 05, 06 | E-02, E-05 | Partially Supported, Major → Supported |
| 4 | B-05 model difference stated as 1 µA | 2 µA | group_B | B-05 | no |
| 5 | E-04 did not state the outer-moat alternative | Added | group_E | E-04 | no |
| 6 | Ref. 46 record had no citations entry; ref. 35 missing from the abstract-only list | Added | citations.json, 06 | none | no |
| 7 | Synthesis followed the old verdicts | Summary, issues, minor points, next steps, headline table and appendices rewritten; one Major issue (E-04, E-07) remains | 06 | as above | — |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. 48), used only as a checklist benchmark for the standard SQUID model.
