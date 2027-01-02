# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 12 sources were looked up with `verify_citations.py`: 12 matched (the titles of C-006 and C-010 carry markup and were compared by hand).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Engel et al. 2015 | abstract | could not open (full text) | — | stays unverified; no finding rests on it |
| C-006 | Tinkham et al. 2003 | abstract | error | unsupported | A-09 reworded; verdict unchanged |
| C-011 | Flötotto et al. 2018 | abstract | could not open (full text) | — | stays unverified; removed from D-05 basis |
| C-012 | Bardeen 1962 | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009, C-010 (8 sources). C-001, C-003, C-007, C-008, C-009 and C-010 were checked against the downloaded full text; C-002 and C-004 against the abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, printed law relative to 2 K at 4, 6 K | 0.58, 0.25 | 0.582, 0.247 | ((1 − T/8.6)/(1 − 2/8.6))^1.5 | yes |
| D-02, measured Ic− ratios | 0.82, 0.43 | 0.815, 0.428 | 181/222, 95/222 (Fig. 4(b)) | yes |
| D-02, rms of printed law, Ic(0) free | 28 µA | 27 µA | least squares on 222, 203, 181, 135, 95, 56, 26 µA | corrected |
| D-02, identity of drawn curve | "some other function" | 1 − (T/Tc)^(3/2) | gives 0.89, 0.68, 0.42 of Ic(0) at 2, 4, 6 K, as drawn; rms 7 µA with Ic(0) = 251 µA | sharpened |
| D-06, ns curve at 6, 7, 8 K | 0.62, 0.41, 0.15 | 0.620, 0.410, 0.150 | (Δ/Δ0)tanh(Δ/2kT), Δ0 = 1.76 kTc, Tc = 8.5 K | yes |
| D-06, shortfall of data below ns | 25–40 % | 23–40 % | 0.48/0.62, 0.29/0.41, 0.09/0.15 | yes, within reading error |
| A-01, dimensions from Fig. 1(a) | 400, 600, 100 nm | 395, 600, 103 nm | 7.5 nm per pixel (300 nm = 40 px); 52.7, 80, 13.7 px | yes |
| A-01, hole if 118 nm sets the scale | 470 nm | about 445–455 nm | 52.7 px × 118/13.7 px | corrected to 450 |
| E-02, screening current at 500 G | 48 µA | 69 µA | B W² d/(2µ0λ²), W = 118 nm, d = 10 nm, λ = 200 nm | corrected |
| A-07, Bs | 951 G; 2.66 kG; 1.78 kG | 951; 2662; 1778 G | Eq. (1) with α = 0.1043, 2/π, 1/4 | yes |
| E-01, power | 0.52 µW | 0.52 µW | (20 µA)² × 1.3 kΩ | yes |
| B-06, η at 760 G | 28.4 % | 28.4 % | 93/327 | yes |

## 3. Quotations

All 39 claim texts were compared with the paper text by `build_claims.py`: 34 exact, 2 matching as words only (B-01, B-07), 3 not found (A-05, D-04, F-01). All five were checked by hand against the extracted text; the differences are line-break hyphenation, page breaks and symbol layout. Eq. (3) was checked on a rendering of p. 6 and is printed as (1 − T/Tc)^(3/2).

## 4. Consistency

`claims.json` was built from the blocks after the changes. No claim differed between its scrutiny block and the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Major) | "Solely" means no magnets, multilayers or gates, and the control shows about 2 % | partly | answered with evidence in the block; kept | — |
| F-03 (Major) | A platform needs one working example; further optimization is acknowledged | partly | answered in the block; kept | — |
| D-02 (Major) | The text calls the form empirical and hedges the inference; no conclusion uses it | no | severity lowered to Minor | p. 6, "as an empirical form", "plausible", "cannot be ruled out"; the Abstract and Conclusion do not use Eq. (3), and D-06 compares with the gap and ns curves, so correcting it leaves every conclusion standing |
| D-06 (Major) | The claim is comparative and p. 6 calls it phenomenological | partly | answered in the block; severity kept; confidence High to Medium, as experts may weigh it differently | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 rated above what it does to the conclusions | Major to Minor; issue moved from section 3 to section 4; I-3 renumbered I-2 | group_D.md, 06_synthesis.md | D-02, E-05 | no |
| 2 | Drawn curve left unidentified; rms value | Identified as 1 − (T/Tc)^(3/2); 28 to 27 µA | group_D.md, group_E.md, 05_methods.md, 06_synthesis.md | D-02, E-05 | no |
| 3 | Screening-current arithmetic | 48 to about 70 µA | group_E.md | E-02 | no |
| 4 | Alternative hole diameter | 470 to 450 nm | group_A.md | A-01 | no |
| 5 | Statement attributed to C-006 too strong | Reworded to the abstract's content | group_A.md | A-09 | no |
| 6 | Unverified source listed as basis | C-011 removed from D-05 basis | group_D.md | D-05 | no |
| 7 | D-06 confidence | High to Medium | group_D.md, 06_synthesis.md | D-06 | no |
| 8 | NbTiN device and preprint status of C-009 not said in section 3 | Added | 06_synthesis.md | F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-006 is used only for what its abstract states.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (values the paper attributes to ref. [38], A-04 and E-01; neither confirmed nor excluded); C-011 (whether ref. [45] gives the gap formula, D-05); C-012 (what ref. [43] gives, D-02). No verdict or severity rests on any of them.
