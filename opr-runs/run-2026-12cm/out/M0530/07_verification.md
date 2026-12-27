# Verification log

Done in a fresh context: yes
Web access: yes (partly restricted by the network settings; PMC answered with a browser check)

## 1. Sources

Result error or could not open: none in the final table. `citations.json` holds all sources.

Access changes made in this phase: refs. [17], [36] and [43] had been recorded as not read; their abstracts were opened (Europe PMC, Crossref) and they are now C-004, C-005, C-006 (abstract). Ref. [44] was opened at abstract level (C-007) because F-01 stated what it covers. Full text of [36] could not be fetched, although an open copy is listed (PMC13450288).

Valid: C-001 to C-007 (7 sources confirmed; C-001 and C-002 against the full text on disk, their quotations found there). C-008 to C-021: records match (verify_citations.py, 21 of 21), content not relied on, status unverified.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: electrode Hc | NiFe 94 Oe (5 K), 28 (20 K); Co 170 (3 K), ~145 (20 K) | same | read from Figs. S4b, S5d re-rendered at 300 dpi | yes |
| D-02: S5b loop closure | about 500 Oe | about 800 Oe | Fig. S5b at 3 K: branches still differ by ~10 % of the moment range at 500 Oe | no, corrected |
| D-02, D-06: peak fields | Fig. 4: −900/+1700, −600/+900 Oe | same | Fig. 4 at 400 dpi; S7a–c adds −900/+800 (5 K), about −650/+550 (10 K) | yes |
| D-06: cannot collapse below the harder Hc | peaks stay above ~100 Oe | wrong | in a spin valve the maxima lie between the softer and harder Hc, so the lower bound is NiFe's (28 Oe at 20 K) | no, argument replaced |
| D-08: pixel overlap | 0.67, 0.53; others 0.13–0.36 | 0.71, 0.55; 0.13–0.33 | reran scripts/overlap.py on the embedded S9 images; separate marker detection: 52 % (up) and 42 % (down) of detections agree within 0.3 Ω, against under 25 % for field-shifted controls | finding confirmed, numbers corrected |
| E-02: Fig. 4c scatter | 1.2 ± 0.3 kΩ rms | 1.0 (up), 1.7 (down) kΩ | spread of coloured marker pixels, marker size removed; 269.5 px per 10 kΩ | yes |
| E-02: expected signal | 1.5 kΩ | 1.46 kΩ | 0.0014 × 1040 kΩ | yes |
| E-02: detection limit | 0.2–0.3 % | 0.23–0.35 % | 2 to 3 × 1.2 / 1040 | corrected to 0.2–0.35 % |
| B-03: rise at ±1 V | 5–6 fold | about 5–7 fold | Fig. 2b: 0.8/0.15 and 0.95/0.14 | corrected |
| B-03: σ ratios | 36.4; 13.5 | 36.4; 13.5 | 1.32e-6/3.63e-8; 2.94e-7/2.18e-8 | yes |
| C-03: film resistance | 140 kΩ | 138 kΩ | 2.5e-6 cm / (3.63e-8 S/cm × 5e-4 cm²) | yes |
| C-06: R(3 K)/R(300 K), transferred as-cast | 3.4 | 3.5 | 26.5/7.5 | corrected |
| D-03: fractional MR | 0.159 % | 0.159 % | 41 / 25860 | yes |
| A-03: spacing | 16 Å | 16.0 Å | 1.5406 / (2 sin 2.75°) | yes |

## 3. Quotations

All 36 claim texts were matched against the paper and SI text: 33 exact, E-03 as words only, C-03 and D-05 not found. All three were checked by hand and are verbatim (split by hyphenation, a page break or Table 1). Quoted passages used in the defence passes were checked against the text.

## 4. Consistency

claims.json was built from the registry and blocks with build_claims.py. The synthesis table was updated for D-01, D-05, D-06, D-07, F-03 and F-04; the validator checks the rest.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | usual sweep pattern; junction electrodes or spinterface may switch at higher fields; Gr/Co/Au not measured | partly | answered with evidence; stays Critical | — |
| D-06 | only the direction of the trend is claimed | no | kept Contradicted; confidence High to Medium | — |
| D-01 | claim concerns the two devices shown; maxima recur at other temperatures and currents | no | verdict raised to Supported (was Partially Supported, Major), confidence Medium | Fig. S7b,c and S8b–d: recurrence; n = 1 does not alter what is claimed |
| D-05 | hedged "consistent with"; contact dependence stated | no | severity Major to Minor | p. 4, last sentence of the transfer paragraph; Summary p. 8 claims only sharper peaks and larger ΔR |
| D-07 | SI states both limits; conclusions do not use 70 K | partly | severity Major to Minor | SI S7 and S8; Abstract and Summary carry no temperature range |
| D-08 | other current and 3 K still show peaks | yes | none | — |
| E-01 | the text reports the result for both devices | yes | none | — |
| E-02 | a 1.5 kΩ peak might be visible over many points | no | answered: scatter is correlated over hundreds of Oe | — |
| E-04 | Co/Au retention is shown; NiFe is unlikely to be lost | partly | none | — |
| E-07 | hedged "consistent with" | yes | none | — |
| B-03 | paper says effective, zero-bias, device-level | yes; spread and bias dependence remain | none | — |
| B-04 | paper says the value is not intrinsic | yes, later pages treat it as bulk | none | — |
| F-01 | labelled a proposal; interfaces not imaged | yes; conclusions go on to use it | none | — |
| F-02 | "insufficient" is what was observed | yes | none | — |
| F-03 (Critical) | "can become"; body text conditional; EOD and OSV trends oppose | no | verdict Unsupported to Partially Supported, severity Critical to Major, confidence Medium | p. 6 ("consistent with increased contact or interfacial resistance"), p. 8 ("spinterfaces were not imaged directly"), Table 1: something beyond EH conductivity set the device response |
| F-04 | follows F-03 | no | verdict Unsupported to Partially Supported, Major kept | p. 8 and Fig. 3: junctions degraded on annealing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Coercive-window reasoning in D-06 was wrong | replaced by size of shift against size of coercivity change; S7 values added | group_D, synthesis | D-06 | no (confidence) |
| 2 | S5b loop closure field | about 800 Oe | group_D, synthesis, extraction | D-02 | no |
| 3 | "separate films / patterned electrodes may differ" ignored that NiFe was measured patterned | restated; Gr/Co/Au gap noted | group_D, synthesis | D-02 | no |
| 4 | Refs. [17], [36], [43] given as unread; [36] said to be unobtainable with unconfirmed DOI | abstracts read and added | ref_17, ref_36, ref_43, checklist, group_C, group_D, synthesis, citations | C-01, D-02, D-06 | no |
| 5 | Ref. [44] described from recall; its abstract does not mention what the paper cites it for | ref_44 added, F-01 restated | ref_44, group_F, synthesis | F-01 | no |
| 6 | [13]–[15] "long discussed" rested on unopened sources | restated | group_F | F-02 | no |
| 7 | D-08 overlap values; "most" points | corrected, reworded | group_D, synthesis | D-08 | no |
| 8 | B-03, C-06, E-02 numbers (section 2) | corrected | group_B, group_C, group_E, synthesis | B-03, C-06, E-02 | no |
| 9 | Defence pass results (section 5) | verdicts and severities updated; main problems reordered | group_D, group_F, synthesis, claims.json | D-01, D-05, D-07, F-03, F-04 | yes |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 to C-021, background references of the paper and one erratum; only their records were checked or an abstract seen, and no verdict rests on them. Refs. [16], [17], [36], [43], [44] are confirmed at abstract level only. The other references of the paper were not looked up and no statement rests on them.
