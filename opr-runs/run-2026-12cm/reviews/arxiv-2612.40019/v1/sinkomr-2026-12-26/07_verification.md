# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. C-010 could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Mini-Circuits SLP-15+ datasheet | none | could not open | — | kept as unverified; synthesis now argues the filter type from the paper's own stated purpose |

Valid: C-001 to C-009, C-011, C-012 (11 sources). C-011 and C-012 (Kraus, Abraham) were added to the table because Phase 1 lists them.

How checked: recorded quotations or the passages behind them were matched in the downloaded preprint texts (C-001 Table 1 read as an image; C-002, C-003, C-004, C-007, C-008, C-009); C-005 and C-006 abstracts were fetched again from OpenAlex; Crossref records of the published versions match. The script's year mismatches are preprint against publication year. C-006 carries a correction notice that was not opened; no number from it is used.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, D-01 | +31.9 %, +8.4 % | +31.9, +8.4 | 8.26/6.26 − 1; 6.94/6.40 − 1 | yes |
| D-03, D-04 | −3.4, −29.4, +4.8, −9.5 % | same | ratios of Table I | yes |
| D-02 | 30 against 5 dBm is about 316 | 316 | 10^(25/10) | yes |
| D-02 | 1 % power fluctuation reads as 0.26 µT | 0.263 µT | shift 18.0 µT from 25 to 30 dBm; taken proportional to power, shift at 30 dBm = 18.0/(1 − 10^−0.5) = 26.3 µT; times 1 % | yes |
| E-06 | 8.26 / 6.94 and 7.50 / 6.25 %/mT | same | Tables II, III | yes |
| E-07 | full width about 1.1 MHz | 1.06 MHz | 2 × 0.019 mT × 28 MHz/mT | yes |
| E-07 | 10 kHz gives F* about 32 %, R* about 2.5 mT⁻¹, 30 times measured | about 33 %, 2.5, 30 | Fig. 9a,b; 2.5/0.0826 | yes |
| E-05 | 10 V/cm; about 380 V/cm | 10; 377 | 1000/100; 1000/2.65 | yes |
| E-05, synthesis | c-axis d∥ "1.6 to 2.7" | 0.96 to 2.65 | Falk Table 1: PL1, PL2, PL6 are c-axis | no: PL6 omitted; fixed |
| D-05 | f1,2 (D = 33 MHz) at 1.28 and 1.13 mT | 1.286, 1.129 | (2D − 2f)/28 | yes |
| D-06, synthesis | six-photon line near 6 mT | 1.19 or 6.19 mT (3.69 central) | Eq. (40), (6f ∓ 2D)/28 | no: the 1.19 mT branch was missed; fixed |
| D-07 | plotted 2.7 and 2.4 %/mT; widths 22 and 65 µT against table 14 and 24 µT | table parameters give 4.29 %/mT and 14.3 µT (f2,1), 4.90 %/mT and 24.1 µT (B2,0); B2,0 plus the neighbouring f1,2 line peaks at 5.2 %/mT | Voigt derivative; Fig. 12b looked at | yes: the figure disagrees with the table |
| D-09 | plotted spacing about twice the stated step | 5.4 µT at 17.2 MHz | point spacing on Fig. 12b | yes |
| A-03 (random) | drive 5.1 MHz at 30 dBm; 33 µT at 15 dBm | roots 0.707 and 0.689 mT; 32 µT | Eqs. (53), (54) solved numerically; 182 µT × 10^(−15/20) | yes |
| E-03, E-04 (random) | F* ranges at 15 MHz | consistent | Fig. 10b | yes |

## 3. Quotations

All 47 claim texts were matched against the paper's text: 30 exactly and 10 as words only. The 7 not found by the script were checked by hand against other extractions or page images; all are present and correctly located (column order and symbols defeat the match). Three registry texts were not as the paper wrote them: D-05 dropped "the"; D-11 dropped the opening "To our knowledge"; E-08 dropped "our theoretical calculations determined that", which limits the claim to the model. All three were restored.

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis table was updated for every change below. E-06 and F-04 listed blocked-by claims although each fails for reasons of its own; the lines were removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Count rates are similar, so the shot-noise-limited ratio equals the slope ratio | no | answered with evidence; severity kept | — (the reply gives a shot-noise bound, not a measured sensitivity; abstract says "measuring") |
| D-11 | "To our knowledge"; earlier double-slope magnetometry showed no responsivity gain | partly | severity lowered, Major to Minor | Sec. IV A, p. 16 and Sec. V: the statement is hedged; a first DQ-over-SQ slope gain is not contradicted by any source found, and the sensitivity objection is counted in D-02 |
| E-06 | The 30 dBm F* values are only lower bounds | partly | answered with evidence | — |
| E-07 | "Most likely"; noise in an unshielded setup could exceed the modelled range | mostly | answered with evidence (model includes power broadening and still misses) | — |
| E-08 | The sentence says it is a result of the calculations | no | severity lowered, Major to Minor | Sec. V opens the sentence with "our theoretical calculations determined"; Sec. IV C states the tenfold gap; the comparison of the two modelled noise sources (Figs. 9, 10) stands |
| F-04 | Fig. 9 shows the DQ advantage depends on low magnetic noise, which purification provides | no | verdict lowered, Unsupported to Partially Supported; severity kept | Sec. IV B 1, Fig. 9: the expectation survives as a model result; no measured comparison and nothing on anticrossings |
| C-01 | Resonances appear where the theory puts them; a derivation is a characterization | yes, block and I-4 | none; a headline claim that survives only in narrower form is Major | — |
| F-01 | Simulations reproduce the maps; selection rules are stated as theory | yes, block and I-4 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Three claim texts not verbatim or cut | restored | 02, group_D, group_E, claims.json | D-05, D-11, E-08 | no |
| 2 | Six-photon position given as only about 6 mT | 1.19 / 3.69 / 6.19 mT; conclusion unchanged, reason rewritten | group_D, 06 | D-06 | no |
| 3 | Coincidence argument of D-05 rated High without its weak point | D = 32.6 MHz reply added; confidence Medium | group_D, 06 | D-05 | confidence only |
| 4 | Defence pass: D-11, E-08 | severity Minor | group_D, group_E, 06 | D-11, E-08 | severity |
| 5 | Defence pass: F-04 | Partially Supported, confidence Medium | group_F, 06 | F-04 | yes |
| 6 | Replies missing for D-02, E-06, E-07 | added | group_D, group_E, 06 | D-02, E-06, E-07 | no |
| 7 | d∥ range omitted PL6 | 1.0 to 2.7 | group_E, 06 | E-05 | no |
| 8 | Filter type stated in synthesis without marking the unopened datasheet | marked [C-010] unverified | 06 | A-04 | no |
| 9 | Background sources missing from the table | C-011, C-012 added | citations.json, 06 | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (filter datasheet): the search-summary passband and cutoff quoted in the A-04 block. No verdict rests on it.
