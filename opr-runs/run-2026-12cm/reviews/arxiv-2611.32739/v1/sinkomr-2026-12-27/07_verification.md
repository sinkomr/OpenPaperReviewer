# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error. Valid: C-001 to C-009 (9 sources). `verify_citations.py` reported 9 of 9 records matching (first author, year, title). C-001 quotation checked in Europe PMC full-text XML; C-002, C-003, C-004, C-008 against the downloaded copies; C-006 against the Europe PMC abstract. C-005, C-007 and C-009 rest on the Phase 4 abstract quotations (no Major verdict depends on them). C-006: the recorded quotation did not support the E-11 statement; it was replaced with one from the same abstract and the sentence reworded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | 6.4 N2, dose 5 | 6.4 | (155 − 7.8) mbar × 0.568 L / (8.314 × 295) / 0.532 mmol | yes |
| D-05 | SD 0.028 ≈ 0.07 in f | 0.069 | 0.028 / 0.408 | yes |
| D-07 | f = 0.13, share 0.143 | 0.127 | (0.143 − 0.091) / 0.408 | yes |
| D-05 (Fig. S5) | unturned spread 0.06–0.14 | 0.06–0.14 | read from the figure; highest points are the low loadings | yes |
| E-02 (Fig. S9b) | 4–5 windows at 6 turned | 5, 5, 4 | read from the figure | yes |
| E-08 | +12, −40 meV | +11.6, −39.7 | −18 + 77 × 0.385; −72 + 84 × 0.385 | yes |
| E-10 | 0.4 ms, 50 ms, 0.3 s−1, 0.24 eV | 0.38 ms, 54 ms, 0.27 s−1, 0.238 eV | ν exp(−ΔF/6.635 meV), ν = 10^12 s−1 | yes |
| E-11 | 1.7 rings, 13 N2 | 1.74, 12.9 | (0.60 − 0.31) × 6; 49.5 − 36.6 | yes |
| E-12 | steps 0.18, 0.07, 0.22 | same | differences of S4.3 fractions | yes |
| B-03 (Table S2) | 3.3–5.2 h | 3.33–5.19 h | min and max of Total | yes |
| B-01 (Fig. 2d) | single peak in three models, 575/600 in the fourth; 270 weaker than 250 | same | read from a 250 dpi render | yes |
| C-06 (Table S4) | 3.0 vs 10.3; +0.3, −0.7 vs −3.3 | same | table | yes |

## 3. Quotations

All 43 claim texts were matched against the plain text: 41 exact. B-01 (broken by a page turn) and F-05 (broken by a hyphenated line) were checked by hand and are verbatim; F-05 stops before the sentence's last clause. Short quotations in the synthesis were checked by hand.

## 4. Consistency

No mismatch between blocks, synthesis table and `claims.json` before changes. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Positions agree without scaling; all models show intensity at 265–275 | yes | none (splitting and loaded intensities still fail Fig. 2d) | — |
| B-03 | The text says the hour covers relaxation and force constants; full times are in the SI; calculations ran in the beamtime | no | verdict raised to Supported, severity removed | p. 4; S2.2, Table S2: the narrower timing is stated and the full one disclosed |
| B-05 | The 283 sign discriminates between potentials; low-energy weakness is stated | yes | none | — |
| C-04 | "Direction", not size: the framework term has the measured sign everywhere and contact stiffens all bands | in part | severity lowered | p. 4 and Table S4: the text states contact stiffens every band, so only the framework term separates stiffening from softening |
| C-06 | Signs are right for most bands and potentials; the values bracket experiment for some bands | yes, magnitudes | none: the principal potential is 3× low for 566 cm−1 and the headline sentence is unqualified | — |
| D-05 | r = 0.98, proportional, deletion removes the band | yes | none (one potential) | — |
| D-06 | 395/395 occupancy, deletion, unbiased events | yes | onset argument removed; Major kept | — |
| D-07 | SI gives ±0.1 and calls the values illustrative; the simulated onset depends on packing and is not a prediction | no: the review treated the onset as a contradiction | verdict Unsupported → Partially Supported; Major kept (main text omits the caveats) | p. 4; S5.3, S5.4: rings stay turned at 30 N2 with window molecules, and onset follows packing |
| E-02 | Turned rings always occupied below 55 N2; experimental loadings stay below 50 | in part | answered with evidence (700 mbar maps to all turned) | — |
| E-08 | "Balance tips" refers to the crowded case; +12 meV is within error; SI calls it a trend | no | Contradicted/Major → Partially Supported/Minor | p. 9 and S6.6: 52 N2 gives −40 meV, the limit of accuracy is stated; the unwarranted use of the trend is carried by E-09 |
| E-09 | Band growth shows threading in the powder | yes (circular) | none | — |
| E-10 | Crowd is frozen at 77 K; turned rings never change identity in MD | yes: picosecond runs cannot show hours | none | — |
| E-11 | Turning is slow, window by window | yes (no kinetic model) | none; literature sentence reworded | — |
| E-12 | Doses 5 and 6 grow faster on average | no | Contradicted/Major → Partially Supported/Minor | S4.3: dose 6 has the largest dose step; the causal conclusion is judged separately in E-11 |
| F-01 | Deuteration plus MLIPs resolves a feature hydrogenous work could not | yes | none | — |
| F-02 | First report of the band, assigned to threaded state | yes (signature of linker angle) | none | — |
| F-05 | "No fitting" means no frequency scaling or fitted potential | yes: counts use fits and a calibration | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said simulated onset (none up to 41 N2) conflicts with inverted fractions; onset depends on packing (S5.3, S5.4) | argument removed | group_D, synthesis | D-06, D-07 | D-07 yes |
| 2 | E-08 Contradicted although +12 meV is within error and 52 N2 favours threading | re-judged | group_E, synthesis | E-08 | yes |
| 3 | E-12 Contradicted/Major although it holds on average | re-judged | group_E, synthesis | E-12 | yes |
| 4 | B-03 treated a disclosed, correctly labelled timing as a failure | re-judged | group_B, synthesis | B-03 | yes |
| 5 | C-04 severity Major although no conclusion changes | Minor | group_C, synthesis | C-04 | severity only |
| 6 | D-05 compared the unturned spread wrongly with slope × 0.1 ("comparable") | "more than", loading dependence noted | group_D | D-05 | no |
| 7 | C-06 said Casco noted "stiffening"; the source says shifts | reworded | group_C | C-06 | no |
| 8 | C-006 quotation did not support the E-11 sentence | quotation and sentence replaced | citations, ref_20, group_E | E-11 | no |
| 9 | Methods note said text and SI disagree on B-03 | corrected | 05_methods | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the sources the review relies on. Several were read as abstracts only (C-005 to C-009, C-003); what the paper attributes to [20], [24] and [25] beyond their abstracts remains unchecked, as the synthesis says. Claude Sonnet 5.6 did this phase from the phase files, without the earlier reasoning.
