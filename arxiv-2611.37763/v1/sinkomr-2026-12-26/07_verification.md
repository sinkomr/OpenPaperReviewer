# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Fiusa et al., arXiv:2605.20166 | full_text | error | other (recorded quotation not verbatim) | quotation replaced in `citations.json` and `ref_51.md`; status corrected; statement unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources). Read from the copies made in Phase 4. Record lookup: 9 match; C-005 differs only in year (arXiv 2016, journal 2018).

Quotation repairs that leave the source valid: C-002 (line-break hyphen removed), C-010 (replaced by a passage that bears on the heterostructure), `ref_18.md` (a three-word fragment replaced by the C-003 quotation), `ref_19.md` ("this provides" corrected to "which provides").

## 2. Numbers

Recomputed with scripts written in this phase, from the printed generators and counts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 first network | Amax(+1) 0.528; continuous −0.80; sampled 0.663 | 0.528; −0.800; 0.663 | cycle affinities; absorbing-chain sum with exp(W·0.0172) | yes; the network is outside the SM ranges |
| C-04, I-2 | no violation in 20000 data-like networks | 13, 13, 8 violations per 20000 (3 seeds), q = +1 as sampled majority, log-ratio ≤ 0.49 | SM App. 6 D ranges, exact sampled chain | **no**; corrected |
| C-04 new example | — | 0.131; −0.63; 0.292 | same, rounded matrix; π = (0.18, 0.47, 0.34, 0.012), escape (17.4, 7.2, 3.0, 76) s⁻¹ | — |
| B-06 | σ 2.242 against 1.862 | 2.2417; 1.8625 | three-state generator | yes |
| D-04, D-05 | 1.526, [1.43, 1.62]; 1.406 s⁻¹ | 1.526, [1.43, 1.62]; 1.406 | ln(2254/490); (1764/1915)×1.526 | yes |
| D-06 | σΔt 1.4715; Amax 1.568; ring 1.455 (98.9 %) | 1.4715; 1.568; 1.454 (98.8 %) | Eq. (S32) | ring share corrected |
| A-03 | about 1994 (++), 230 (−−) | 1988, 224 | visible-transition chain of Eq. (S32) | within rounding of the printed rates; unchanged |
| E-01 | p ≈ 4×10⁻⁹; 1→4 about 8, 4→1 about 6; visits about 28 ms | 4.1×10⁻⁹; 7.8, 6.0; 27.8 ms | binomial; Eq. (S36); 1/35.9 s⁻¹ | yes |
| D-03 | 12.5 s is 0.65 %; at least 17 of 19 | 0.65 %; p(17/19) = 7×10⁻⁴, p(16/19) = 4×10⁻³ | binomial | yes |
| C-01, Topic 5 | 0.33; 5.5×10⁴ kT | 0.33; 5.5×10⁴ | 1−exp(−11.6×0.034); 0.855 eV / 15.5 µeV | yes |

## 3. Quotations

All 27 claim texts were matched against the paper's text: 24 exact, 3 (B-02, B-06, D-01) as words only and checked by hand, 0 not found. Quoted strings in the synthesis, methods and scrutiny files were matched mechanically; the one not found ("in A or not", C-06 block) was a paraphrase and is no longer in quotation marks.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json` (rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06, D-08 (I-1) | The paper says the observer is emulated, needs the right barrier resolved, and Q̂ is taken from the reconstructed trajectory (p. 4; SM App. 6 B) | partly; App. 6 B was not mentioned | answered with evidence; Major kept, because the conclusions drop the caveat | — |
| C-02, C-03 (I-2) | A single-state region makes every return a renewal point (p. 5; SM App. 6 B), so excursions are i.i.d.; emulations lie below exact σ | yes | none; the argument holds for exact state samples only | — |
| C-04 (I-2) | Ten emulations lie below the exact values; counterexample is unlike the data | no: the stated null result in data-like ranges was wrong, and the network-wide Amax was not mentioned | answered with evidence: example inside the ranges; scope limited to Amax(q) and small log-ratios; Major kept | — |
| C-05 (I-3) | Frequency asymmetry is too large for processing to remove; App. 6 D compares a second method (Baum-Welch) | partly | answered: that comparison is on emulations only; Major kept, since the robustness statement, which covers the headline near-saturation, has no evidence | — |
| A-01 (I-4) | The paper says "complementary", cites [19], [38], [44], [45] and states how Eq. (7) differs from [17, 18] | no: the review said [19] and [38] appear only under "Markovian events", which is not so for [38] | statement corrected; Major kept, since relation to the snippet bound of [19] is not stated | — |
| E-01 (I-5) | Level 4 is confirmed at 0.705 V (App. 8) and the imbalances form one circulation (App. 7) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No violation in 20000 data-like networks" did not reproduce | violation rates and an in-range counterexample given; App. 6 D "any network" sentence added | group_C, synthesis I-2 | C-04 | no |
| 2 | Counterexample did not say that the network-wide largest affinity is not exceeded | stated | group_C, synthesis I-2 | C-04 | no |
| 3 | Said [19], [38] are listed only as "Markovian events" | rewritten | group_A, synthesis §1 and I-4, checklist file, ref_19, ref_38 | A-01 | no |
| 4 | Emulation disclosure of SM App. 6 B not mentioned; resolution asked for what the paper partly does | added; resolution reworded | group_C, group_D, synthesis I-1 | C-06, D-08 | no |
| 5 | "The SM varies none" without the scope | "on the measured traces"; Baum-Welch comparison noted | group_C, synthesis I-3 | C-05 | no |
| 6 | Ring share 98.9 % | 98.8 % | group_D | D-06 | no |
| 7 | Source quotations (section 1) | repaired | citations.json, ref_18, ref_19, ref_51, ref_58, synthesis Appendix B | — | no |

| 8 | The in-range counterexample of correction 1 has its true net current against q = +1, which the text did not say (checked after this phase by the main agent: net 1→3 flux −0.081 s⁻¹) | stated, with the null result for the true-current orientation | group_C, synthesis I-2 | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not checked in this phase: the Kolmogorov-Smirnov values and other quantities that need the raw traces.
