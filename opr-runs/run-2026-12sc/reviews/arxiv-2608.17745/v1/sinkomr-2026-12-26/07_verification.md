# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Nakamae et al., cond-mat/0212283 | full_text | error | misattributed (year 2003 against arXiv 2002; title paraphrased) | record corrected; argument unchanged; quotation replaced by the abstract sentence |
| C-007 | Hwang et al., PRL 72, 2636 | abstract | could not open | — | stays unverified; no verdict rests on it |
| C-010 | JCGM 100:2008 | full_text | error | unsupported (cited for fit-window stability and numbers of samples) | cited for stated uncertainties only; the rest marked as judgement |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-011 (8 sources). C-002 to C-006, C-008 and C-009 quotations were matched mechanically against the saved copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03 rank correlation | -0.86 Nd, -0.45 Sm | -0.857, -0.450 | Spearman, seven pressures, ED Fig. 7c against Fig. 4a onset/Tc_high | yes |
| D-01 coherence lengths | 24.9 Å, 15.4 Å | 24.93, 15.37 | sqrt(Φ0/2π·53 T); Φ0/(2π ξ 86 T) | yes |
| D-02 implied Tc | 38 K | 38.05, 38.13 | 86/2.26; 53/1.39 | yes |
| D-03 thin-film field | 114 T | 114.1 | sqrt(12)Φ0/(2π·2.5 nm·4 nm) | yes |
| F-02 compressions | 3.4 %, 4.9 % | 3.39, 4.88 | 0.13/3.83; 1.0/20.5 | yes |
| C-01 A·T² at 40 K | 8.6 µΩ·cm | 8.64 | 5.4e-3 × 1600 | yes |
| E-02 ratio at 100 K | about 2 | about 1.7 | 0.071/0.043, ED Fig. 7b | no, corrected |
| E-06 offset from derivative peaks | 6-9 K | 6-11 K | Fig. 4a minus ED Fig. 6 triangles | no, corrected |

Figure values behind Major findings (ED Fig. 6 peaks, ED Fig. 7c exponents, Fig. 4a) were looked at again on rendered pages and agree within the stated reading errors.

## 3. Quotations

All 33 claim texts were matched against the paper's text by `build_claims.py`: 32 exact, 1 (A-02) as words only, none missing. A-02 is Supported, not Major; its difference is in symbols.

## 4. Consistency

No difference found before the defence pass. After it, `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The Methods argue from oxidation free energies, and the main text already lists oxygen as a confounder. | yes, in the block and I-3 | none; the abstract still states compression as the cause | — |
| B-03 | pp. 5-6 name disorder, oxygen and carriers. | yes, I-3 | none; the abstract and final paragraph do not carry the caveat | — |
| C-03 | It is one side sentence. | partly | severity Major to Minor; verdict kept | p. 6 is the only use; abstract (p. 2) and final paragraph (p. 10) do not rest on weak correlation, and p. 6 ends by allowing that correlations matter. |
| E-01 | Onsets and two steps are defined, resistance reaches near zero, and field is impossible in this cell (p. 8). | partly | wording on zero resistance corrected; Major kept, since the abstract states Tc without qualification | — |
| E-04 | p. 9 warns that α depends on the window; both films fall from 4 to 16 GPa. | partly | severity Major to Minor; strongest reading now includes Sm | p. 9 (fit-range caveat) and p. 10 (only "smaller α accompanies higher Tc", which does not need unity). |
| E-07 | One interpretive clause; the Tc conclusion does not use pairing strength. | no | severity Major to Minor | Abstract (p. 2) and p. 10 state Tc and lattice compression only; the Tc question is judged under E-01. |
| E-08 | "Coincides" refers to the pressure range: the upper transition appears from 8 GPa, as bulk superconductivity does; values agree near 12-15 GPa. | no | verdict Contradicted to Partially Supported; severity Major to Minor | p. 7 ("Above 8 GPa ... other transitions newly appear"), Fig. 4a; the conclusion drawn on p. 8 is hedged and no later conclusion needs equal values. |
| E-09 | p. 8 says "may provide", p. 9 leaves a, c and c/a to future work. | no | severity Major to Minor; verdict kept | p. 9 ("disentangling the roles of a, c, and c/a ... future research"); abstract and final paragraph do not use c/a. |
| F-01 | The closing Note (p. 20) acknowledges the high-pressure studies. | partly | severity Major to Minor; verdict kept | Note, p. 20; abstract and final paragraph make no priority claim. |
| F-03 | From 4 to 20 GPa both films follow the relation; p. 9 states the window caveat. | no (review limited it to Nd above 4 GPa) | strongest reading widened to both films; Major kept for the 0-4 GPa exception in an abstract claim | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Relation said to hold under pressure only for Nd above 4 GPa | holds for both from 4 to 20 GPa | group_E, group_F, 06 | E-04, F-03 | no |
| 2 | "Zero resistance not shown" under pressure overstated | no zero-resistance temperature given; near zero only far below onset | group_E, 06 | E-01 | no |
| 3 | "Much of the fall happens at the same or lower temperature" not true of Nd | limited to one film | 06 | E-01 | no |
| 4 | E-08 read only as agreement in value; bulk La3Ni2O7 points omitted | block rewritten | group_E, 06, ref_4 | E-08 | yes |
| 5 | Severities above the rubric's tests | six lowered (section 5) | group_C, group_E, group_F, 06 | C-03, E-04, E-07, E-08, E-09, F-01 | E-08 only |
| 6 | C-001 year and title | corrected | citations.json, 06 | C-03 | no |
| 7 | C-010 attribution | narrowed | 05, 06, citations.json | — | no |
| 8 | C-010 and C-011 unopened | opened | citations.json, 06 | — | no |
| 9 | E-02 ratio, E-06 offset, C-02 wording on which fit is at 59 T | corrected | group_C, group_E, 00, 05 | C-02, E-02, E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the sense for which it was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Hwang et al., ref. 26). Only the statement that its abstract concerns the Hall coefficient and that the cited A values could not be checked (C-03). No verdict rests on it.
