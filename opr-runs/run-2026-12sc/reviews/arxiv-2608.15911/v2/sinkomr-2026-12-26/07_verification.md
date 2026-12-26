# Verification log

Done in a fresh context: yes
Web access: yes (several hosts blocked by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Avasthi et al. 2022, [10] | none | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (10 sources). Record lookup (`verify_citations.py`): 10 match, 1 has no identifier (C-010). No Critical, Major or Contradicted finding rests on an outside source, so the recorded quotations were checked against the statements they are attached to and the sources were not reopened, except C-008, whose abstract was read again from OpenAlex. It matches the recorded quotation and also mentions "conventional PCS". `repository.cam.ac.uk` and `api.repository.cam.ac.uk` are blocked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-02 | 0.0619 / 0.0718 / 0.0731 / 0.0718 V | same | n/(n−1)·(R_path(n−1)/k)^(1/n), R_path = 4.802 mΩ; unified law k = C^0.25 = 0.649 | yes |
| I-1 | V_p,eff 0.067 V; 7-9% | 0.0671 V; 7.2%, 9.1% | 0.025 + 0.004802 × 8.76; 0.0718/0.067, 0.0731/0.067 | yes |
| I-1, C-03 | gap 0.045-0.094 V | 0.044-0.095 V | read from Fig. 9b (log axis) | yes |
| I-2, D-01 | 7.2, 3.25, 9.7 Ω; 690-fold | 7.17, 3.25, 9.74 Ω; 686 | numerical solution of R = C(P_h h + V²/R)^a; 1.99/0.0029 | yes |
| E-05 | 10% gap, 0.12 V; 18 mV | 0.119 V; 17.5 mV | 0.254 mΩ × 467 A; 5 mA × 3.5 Ω | yes |
| D-02 | factor 9.4 | 9.41 | 1.449/0.154 | yes |
| A-05 | about 90% at 0.025 V | 0.90 with the observed R = 2.85 mΩ (1.0 with the fitted law) | 2.56/2.85 | yes |
| E-07 | 5-46×, residual median 0.711 A | 5-46×, 0.711 A | from the 18 rows of the App. A table | yes |
| E-03 | 13.2 s, 0.037 A | 13.2 s, 0.0367 A | 26.39/2; 0.263·exp(−26/13.2) | yes |

The figure value behind I-1 was looked at again. The crop `figures/fig9b_crop.png` had cut off the axis label and part of a row label; it was redrawn from the PDF.

## 3. Quotations

All 36 claim texts were matched by `build_claims.py` against `paper_raw.txt`: 32 exact, 1 as words only (D-01, formula layout), 3 not found (B-02, B-03, E-07). The three were checked by hand: the extraction joins hyphenated words ("lowvoltage", "powerlaw", "powersupply"); the wording is verbatim and the locations are right.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the corrections, and the synthesis rows changed with it. No other difference in verdict, severity or confidence was reported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | §5.4 itself prints 0.0718 V and prefers the cross-session 0.0619 V | partly | answered with evidence: the 0.655 law is also cross-session and gives 0.073 V; abstract and §9 omit the spread. Major kept, confidence High → Medium | — |
| C-03 | The sentence is a classification result, and it is true | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | Fig. 9b and §5.4 "Retrospective validation" (p.19) show all 24 outcomes on the predicted side and mark 7 as internal. The claim holds as written; the weak discrimination bears on 0.062 V and is carried by C-02 |
| D-01 | §5.5, §7.1 and §8 state the relation is phenomenological, in-sample and not interpolated | partly | answered: the abstract and §9 ignore these limits, and §9 says "the measured steady resistances". Major kept, confidence High → Medium | — |
| E-01 | All 11 sessions that could be compared agree | yes, I-3 | none: the headline count must still be narrowed from 17 to 11 | — |
| E-05 | R_lead is per session from the same tail; its drift is about ±0.5 mA; §8 says the budget is incomplete | no: the block and I-4 left out the §3.5 estimate | severity lowered Major → Minor | §3.5 "Uncertainties" (p.8-9) and §8: the main lead-resistance drift is about a tenth of the 5 mA median, so 10.7 ppm stands as an estimate and only the words "upper bound" need a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Major finding on the 10.7 ppm residual omitted the paper's ±0.5 mA drift estimate; "no uncertainty budget" overstated §8 ("no complete") | I-4 removed from Major, listed as Minor; wording fixed | group_E, 05_methods, 06_synthesis | E-05 | severity Major → Minor |
| 2 | A true classification statement was judged Partially Supported, Major | Supported; caveat kept in the block and in I-1 | group_C, 06_synthesis | C-03 | yes |
| 3 | "Three of the four" laws counted two fits of one session as independent | Reworded to two of three sessions; added the cross-session 0.655 point and the §5.4 defence | group_C, 06_synthesis | C-02 | no |
| 4 | I-2 said the relation is valid below about 0.35 V and left out the paper's stated limits | Limits added; the range restricted to the heater-on branch; "one low-voltage window" heading reworded | group_D, 06_synthesis | D-01 | no |
| 5 | [8] judged "does not support" from an abstract alone, unlike [7] | Cannot Evaluate, Cosmetic | group_F, ref_8, citations.json, 06_synthesis | F-03 | Unsupported Minor → Cannot Evaluate Cosmetic |
| 6 | Figure crop truncated | Redrawn from page 19 | figures | C-02, C-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([10], INIS record), listed only as the second source for the switch values in §2 of the paper; F-04 rests on C-009.
