# Verification log

Done in a fresh context: yes
Web access: yes

Record lookup: 9 of 11 matched; C-005 and C-006 differ only in year (arXiv posting against journal citation).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Wang et al. 2024 | metadata | could not open | none | stays unverified; C-08 stays Cannot Evaluate |
| C-007 | Bag et al. 2021 | full_text | error | unsupported | as benchmark for checklist P-19 only; benchmark changed to C-004 |
| C-009 | Tong et al. 2026 | abstract | could not open (full text) | none | stays unverified; no verdict rests on it |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-010, C-011 (8 sources). C-010, not reached in Phase 4, was opened here as an accepted manuscript at OSTI. C-007's other uses hold.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09 Yb | 5.73, 5.70 | 5.73, 5.70 | R ln 2 minus two-level entropy at 2 K (15.43 K gap; g = 3.48, 6 T) | yes |
| C-09 Gd | 16.5 | 16.48 (ideal), 15.93 (with data above 2 K) | R ln 8 - 0.81; 17.29 - 0.55 - 0.81 | in part; now "about 16" |
| C-09 powder average | about 4.8 | 4.99 | Table IV g = (7.15, 0.81, 0.29) | no; corrected to 5.0 |
| B-05 Msat | 1.83 | 1.828 | powder average of g/2 | yes |
| B-07 | chi diverges at 1.8 K; theta about -0.1 K | C = 7.49; theta = -0.11 | 1.8 - 7.49/3.93 | yes |
| C-11 ratios | 2.7, 1.4 | 2.72, 1.42 | 81/29.8; 193/135.5 | yes |
| E-01 | 18.0, 248 mK | 17.99, 247.9 | mu0 (M mu_B)^2/(4 pi r^3 kB) | yes |
| E-01, Ref. [40] prescription | factor of several | 0.22 K, 0.69 K | 2 mu_eff^2, 4.5 and 7.94 mu_B | made specific |
| C-02 (sample) | prefactor 0.44 | 0.438 | 1.6/3.65 | yes |
| E-05 (sample) | 49.6, 146 | 49.6, 145.9 | 2/V times kB ln(2J+1) | yes |
| D-06 (sample) | about 30 nW | 28 nW | 6.46 mmol x 5 x 5 mK / 95 min | yes |
| B-03 (sample) | +0.2 K, 3.3 mu_B | +0.19 K, 3.29 | two-point refit less 0.035 emu/mol | yes |
| A-05 (sample) | 181.06 deg | 181.06 | 70.0 + 2 x 55.53 | yes |

## 3. Quotations

All 41 claim texts were matched against the pdftotext output: 41 exact before edits. B-04 carried the extraction artifact "wellisolated"; it now reads "well-isolated" as printed across a line break, which a plain match may miss. E-06 was re-quoted (see 6). Figures 2-4 were re-read for the values behind Major findings.

## 4. Consistency

Scrutiny blocks, synthesis appendix and claims.json agreed before the changes. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | Positive theta is small on a 300 K fit and no order is claimed from it | yes: Fig. 2(d) excludes it | none | — |
| B-08 | The 0.4 K peak shows a scale above dipolar | in part | answered with evidence: Ref. [40] prescription gives 0.69 K | — |
| C-01 | Sec. III C says "about 0.1 K"; Gd demagnetization is smooth to 135 mK | yes: the abstract names C and M; Gd C stops at 0.17 K with an upturn | none | — |
| C-09 | S(0) = 0 is stated and incomplete recovery acknowledged | yes | answered with evidence (C-004 practice) | — |
| C-10 | The sentence is hedged and nothing rests on it | no | severity Major to Minor | Sec. III C, p. 7 ("likely reflects"); the contrast drawn next and in Sec. IV rests on Figs. 3(a,c) and 4, so conclusions stand once C-09 is fixed |
| C-11 | The paper itself says the measured values are substantially lower | yes: abstract and conclusion still rely on the analysis | none | — |
| D-01 | Field-calibrated sensor on the pellet; values order with field and match the literature | yes: no range, method or uncertainty for the sensor near 30 mK | none | — |
| D-04 | The claim is about Gd alone, and Fig. 4(c) shows more than 1.5 h | yes: "whereas" and Sec. III D make it comparative | answered with evidence | — |
| E-03 | The qualitative contrast holds and overestimation is acknowledged | yes: the abstract claims the analysis accounts for performance | none | — |
| E-04 | A qualitative trade-off is all that is meant | yes: "establish a clear correlation" is stronger | none | — |
| E-07 | Anhydrous, fired in air, contrasted with hydrated salts | yes: this does not test moisture uptake | answered with evidence (C-010) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [31] taken as unreachable | opened; cell parameters compared | group_A, ref_31, citations, synthesis | A-02, A-03 | A-03 Cannot Evaluate (Minor) to Supported |
| 2 | E-07 lacked the family's reported hygroscopicity | added from C-010 | group_E, synthesis | E-07 | no |
| 3 | E-06 quoted "chemically robust and anhydrous" but judged only "anhydrous" | claim re-quoted to the anhydrous part; robustness stays in E-07 | registry, group_E | E-06 | no |
| 4 | C-10 rated Major | rated Minor | group_C, synthesis | C-10 | severity only |
| 5 | P-19 benchmark misattributed to C-007 | changed to C-004 and cited in C-09 | checklist, group_C, ref_30, citations, synthesis | C-09 | no |
| 6 | Gd entropy change given as 16.5 from "own data"; powder average 4.8 | about 16; 5.0 | group_C, synthesis | C-09 | no |
| 7 | Ref. [40] difference left vague | 0.22 and 0.69 K stated | group_E, group_B, synthesis | E-01, B-08 | no |
| 8 | A-05 did not say which angle is off; D-04 comparison not spelled out | added | group_A, group_D | A-05, D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (Wang et al. 2024): C-08 (Cannot Evaluate) and the literature note in C-01, whose verdict rests on the paper's Fig. 3. C-009 (Tong et al.): only the note in C-04 that its abstract is silent on entropy; C-04 rests on C-007 and C-008. Background references and the data deposit were not checked.
