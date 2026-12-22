# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Vegesna et al. 2022 | abstract | could not open (full text) | none | stays unverified; E-05 stays Cannot Evaluate; C-11 rests on Fig. 6 |
| C-008 | Meilikhov 1993 | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All 8 records match in `scripts/verify_citations.py` (for C-006 the script did not find the title in the reference text; the record title was compared by eye and agrees). C-006 confirms only that the earlier paper introduced such an analysis; its equations were not read. For C-003 the statement that the signal falls with current was checked against the abstract and noted in the table. Sources for Major findings (C-001, C-003, C-004, C-005) were checked against the files or quotations recorded in this run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1 | Si 7.5 K, 6 T: 0.27, 0.23 predicted; 0.36, 0.31 plotted | same | 1 − 841×0.4/463 = 0.27; 1 − 897×0.4/463 = 0.23; Fig. 4a 0.37, 0.31 | yes |
| C-03, I-1 | sapphire 7.5 K: 0.21 predicted; 0.19, 0.31 plotted | same | 1 − 832×0.4/423 = 0.21; Fig. 4c 0.20, 0.31 | yes |
| C-03 | Si 5 K 1 mA: 0.78 predicted, 0.85 plotted | 0.77–0.78; 0.80 (−6 T), 0.85 (+6 T) | Rxx 268/256 Ω; Fig. 4a is asymmetric | corrected |
| C-03 | Fig. 6 reproduces with Fig. 4 values | yes | 0.255/(1 − 0.37) = 0.40 Ω; 0.265/(1 − 0.31) = 0.38 Ω, as in Fig. 6a,d | yes |
| B-05, I-2 | 50% at 579 and 529 Ω; crossings about 4.0, 3.6, 3.6 T | same | 463e-6/2/4e-7 = 579; 423e-6/2/4e-7 = 529; interpolation of Fig. 7a,c | yes |
| B-07 | about 6 Ω at 1.5 T; three orders | same | 2.5e-6/4e-7 = 6 Ω; 2.5e-6/1.5e-9 ≈ 1700 | yes |
| C-09 | n = 1.3e20, 8e19 without offset | same | 3/(1.6e-19×0.14) = 1.34e20; 6/(1.6e-19×0.47) = 8.0e19 | yes |
| C-10, C-12, I-3 | µ = Rodd/(Rxx·H); 0.51 cm²/Vs; 1.0 and 0.57 from densities | same | Eq. (3) gives f·ρref/t = Rxx; Ω/(Ω·T) = m²/(V·s); 0.255/(841×6) = 5.05e-5; 1/(1157.5×5.3e19×1.6e-19) = 1.02e-4; with 9.4e19, 5.7e-5 | yes (H − Hon at 5 K added to I-3) |
| C-10 | Fig. 6c,f 0.5 to 1.1 cm²/Vs at 6 T | about 0.45–1.1 | image; 7.5 K points faded there | yes, caveat added |
| D-03, I-5 | Si Rxx changes 25 and 52 Ω at 6 T; up to 50 Ω | 17–29 and 55 Ω at 6 T; up to 75 Ω at 4 T | Fig. 7a | corrected |
| D-04 | Si 7.5 K ordering; Si 5 K 1 mA even trace zero at ≥1 T | same | Fig. 5c at full resolution | yes |
| D-08, I-6 | δ 2e-6 to 6e-5 | same | 0.002/870 = 2.3e-6; 0.02/325 = 6e-5 | yes |
| F-04 | −0.12 to −0.14 Ω at ±6 T | −0.10, −0.14 Ω (8 K end points) | Fig. S4b | corrected |
| B-02 (random) | two to three orders | about two (Si) to 3.5 (sapphire) | 3.4e-4/4e-6 = 85; 3.4e-4/9e-8 = 3800 | corrected |
| C-05 (random) | in-plane ρ at most about 1% of ρref | same | 4e-6/4.63e-4 = 0.9% | yes |
| B-04 (random) | 73–80% and 22–31% | same | 336/463, 333/423; 102/463, 130/423 | yes |
| C-08 (random) | about half the reference | 0.43–0.6 | about 1e20 against 2.15e20 and 1.90e20 | yes |
| Methods, Topic 1 (random) | even part under 1% of odd | about 1% to 12% at 6 T | 0.002/0.25; 0.0155/0.133 | corrected |

## 3. Quotations

All 47 claim texts were matched with `scripts/build_claims.py` against the reading-order text: 25 exact, 10 as words only, 12 not found (B-06, B-07, C-02, C-06, C-09, D-03, D-04, D-06, D-08, D-09, E-07, F-04). All 12 and the Major claims among the words-only matches (B-08, C-01, C-03, C-10) were compared by eye with the text and are verbatim up to symbols and line breaks.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before this phase. After the changes below, `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Transport-defined values with grid uncertainty | yes; differences exceed the grid guide and Table II must change | none | — |
| B-07 | A transport onset, not thermodynamic Hc1 | yes | none | — |
| B-08 | The window is operational | yes | none | — |
| C-01 | Stated as phenomenological, not a spatial separation | partly; the conclusions still treat IS as a current estimate | none | — |
| C-03 | Trend is unaffected | yes (C-04); the values feed Fig. 6 | numbers corrected | — |
| C-06 | "Effective" quantity | yes; density is still read as recovery of the normal channel | none | — |
| C-09 | Offset marks the onset of stable response | yes; no sensitivity shown | none | — |
| C-10 | "Around 0.3" refers to the same scale as normal state | yes; the cited panels do not show it | caveat on faded points | — |
| C-12 | Paper says effective, not vortex mobility | yes | none | — |
| E-06 | Framework is offered only for comparison | yes; outputs disagree with inputs | none | — |
| D-03 | Sapphire Rxx and odd Rxy unchanged while the even part changes | no | answered with evidence | — |
| D-04 | Higher at 2 mA on both films at 5 K | yes; the sentence covers all data and fails at 7.5 K on Si | none | — |
| D-05 | Si 5 K also shows a strong difference | no | answered with evidence | — |
| D-07 | The origin is left open anyway | no | severity lowered | Abstract and Sec. IV: the data do not distinguish the origins. No conclusion rests on this sentence. |
| D-08 | Fixed-δ mixing cannot give the sapphire current dependence | partly | answered with evidence; no δ is given, so the size stays unbounded | — |
| E-02 | Same sapphire argument; wording is hedged | no | answered with evidence; verdict kept (one pair of sweeps) | — |
| F-04 | Residuals may be the intrinsic even signal; limits are stated | no | severity lowered | Supplement Sec. III, p. 16, last paragraph (unquantified systematic effects); Sec. III C (device-dependent mixing not excluded). The conclusions claim no intrinsic value from the correction. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 rated Major though no conclusion rests on it | Minor; moved from I-2 to Section 4 | group_D, synthesis | D-07 | severity only |
| 2 | F-04 rated Major although the supplement states the limit | Minor; moved from I-6 heading to Section 4; residuals restated | group_F, synthesis | F-04 | severity only |
| 3 | Si 5 K plotted value given for one field sign | both signs given | group_C | C-03 | no |
| 4 | Rxx differences between currents misstated; Si argument applied to all films | numbers corrected, restricted to Si, sapphire reply added | group_D, synthesis | D-03 | no |
| 5 | Sapphire counter-argument missing | added | group_D, group_E | D-05, D-08, E-02 | no |
| 6 | Anisotropy orders of magnitude | restated | group_B | B-02 | no |
| 7 | Even part "under 1%" of odd | 1% to 12% at 6 T | 05_methods | — | no |
| 8 | 5 K offset omitted in the I-3 identity; faded points not noted | added | synthesis, group_C | C-10, C-12 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (the normal-state mobility 0.26–0.28 cm²/Vs and the stray-field remark, C-11 and E-05); C-008 (the paper's citation of an even Hall effect, mentioned under E-01). No Critical finding and no Contradicted verdict rests on either; C-11 compares Fig. 6 with the value as the paper quotes it.
