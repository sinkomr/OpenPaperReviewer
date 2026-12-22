# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Cerezo et al., barren plateaus and classical simulability | abstract | error | unsupported | Dropped from F-02 (it says nothing about 6-qubit circuits); F-04 wording narrowed; no verdict rested on it alone |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). The record lookup matched all 11 entries with an identifier; C-004 has none. C-002, C-003, C-005, C-007, C-008, C-010, C-011 and C-001 were checked against their recorded quotations. C-004, C-006, C-009 and C-012 were reopened.

C-004 was checked directly: data.py builds `split` from a permutation of the finished mixtures and draws library rows from all valid rows, so the A-04 verdict holds.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | LSM SD 51.5 wt% (>= 50.9) | 51.47; 50.87 | 9.9/sqrt(1-0.963); 9.85/sqrt(1-0.9625) | yes |
| B-01 | NiO 22.8, YSZ 34.7; simulated 34.9 | 22.84, 34.66, 34.9 | same formula; sim of sampling rules | yes |
| B-03 | pixel rms 0.10, 0.21, 0.16, 0.07 | 0.104, 0.206, 0.157, 0.066 | scatter.py, Fig. 6 image also inspected | yes |
| D-02 | 44-45 % above 0.05 | 46-49 % (all), 41 % (interior) | own colour-scale inversion of Fig. 8 | yes within selection |
| D-03 | Al median 0.24-0.36; Cu 0.16-0.20 | Al 0.28 (all), 0.18 (interior); Cu 0.17, 0.10 | same | partly; ranges widened |
| D-04 | Al 0.18 vs 0.57 | 0.18 vs 0.57 | Fig. 9 maps | yes |
| D-05 | medians 0.67, 0.19, 0.15, 0.07 | 0.67, 0.20, 0.15, 0.07 | Fig. 9 error panels | yes |
| D-05 | Al wrong everywhere, not at edges | interior median 0.35 vs 0.68 overall | eroded mask | no; text corrected |
| C-02 | medians 0.06, 0.04-0.05; +2, -2.5 wt% | 0.063, 0.043-0.047; +1.9, -2.5 | Fig. 7 | yes |
| E-03, F-04 | simulation 7 s | 8.2 s | sim.py rerun | close; now "7-8 s" |
| E-03 | 0.10 s per pattern | 0.100 s | 64 x 60 / 38343 | yes |

The original extraction script maps.py inverts colour scales soundly: relative errors from its value maps agree with those read from the error panels. Its interior and threshold selections are choices, and the paper states no mask.

## 3. Quotations

All 32 claim texts were matched against plain.txt: 29 exact. C-03, D-03 and D-04 were checked by hand and are verbatim; they are split by a symbol or a page break with figure captions.

## 4. Consistency

No claim differed between block, synthesis table and claims.json before the changes below; claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-04 | Wording is hedged; no superiority is claimed; feasibility at scale is the point | in part; the narrower feasibility form was stated but the rubric's headline rule was not applied to it, and F-02 (a stronger utility claim) was Major | verdict now Partially Supported, severity lowered Critical to Major | Sec. 1 ("does not aim to present ... as superior") and Sec. 4 ("highlights the feasibility"); the feasibility conclusion survives, the utility wording does not |
| B-01 | Fig. 5 shows the correlation directly | yes, in the block | severity lowered to Minor (verdict unchanged) | Fig. 5, Sec. 3.1: correlation for all three phases is visible, so the conclusion stands once numbers are corrected |
| B-04 | The weight-fraction head sees only the 18 observables and works | no | verdict lowered from Unsupported to Partially Supported; severity Major kept; confidence Medium | Sec. 2.1 and Figs. 5, 7, 8: observables carry phase information; the circuit's own role stays unshown |
| B-02 | Major phases are recovered on hardware | yes | none | — |
| B-03 | Scatter correlates for all four phases | yes | none; uniform accuracy across phases does not survive | — |
| D-02 | Median errors are below 5 % | partly | answered with evidence: about 40 % of interior pixels exceed 0.05 | — |
| D-03 | The largest errors are on the foils, as said | yes | answered: graphite errors also occur inside layers | — |
| D-04 | Geometry follows | yes | none | — |
| D-05 | Al errors are an edge effect | no | answered: interior median is still 0.35 | — |
| E-01 | Retrained heads give usable hardware outputs | yes | none | — |
| F-02 | Usable maps from real data | yes | none | — |
| F-03 | Major phases agree | yes | none | — |
| F-09 | The MLP does recover the quantities | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-04 severity inconsistent with the rubric's headline rule and with F-02 | Partially Supported, Major; Critical section now empty | group_F, 06 | F-04 | yes (from Unsupported, Critical) |
| 2 | B-04 ignored that the weight-fraction head sees only observables | Partially Supported, Medium confidence | group_B, 06 | B-04 | yes (from Unsupported) |
| 3 | B-01 severity | Minor | group_B, 06 | B-01 | severity only (from Major) |
| 4 | evaluate() presented as the source of the test metrics; it is in the pre-training script | wording corrected | group_B, group_F, 06 | B-01, B-03, F-07 | no |
| 5 | Missed: released scripts take hardware calibration and test rows from the pre-training split | added | group_A, 05, 06 | A-04 | no |
| 6 | D-05 said Al errors are not an edge effect | interior and overall medians given | group_D | D-05 | no |
| 7 | D-02, D-03 ranges depend on pixel selection | recomputed values added | group_D | D-02, D-03 | no |
| 8 | C-012 cited for something it does not say | citation dropped or narrowed | group_F, 06, citations | F-02, F-04 | no |
| 9 | Earlier XRD kernel study's size given vaguely | 20 experimental patterns | group_F, 06, citations | F-08 | no |
| 10 | State-preparation cost "not discussed" although Sec. 4 names data loading | wording corrected | group_F, 05, 06 | F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not checked: the released HDF5 data files and the Zenodo records.
