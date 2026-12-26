# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Covi et al. 2015 | metadata | could not open | — | kept as unverified; no verdict rests on its content |

Valid: C-001, C-002, C-003, C-005, C-006, C-007 (6 sources).

Record lookup (`verify_citations.py`): six match; C-004 lookup returned HTTP 429 in this pass (its record was recorded as matching in Phase 4). For C-006 the script reports the title as not found in the reference text; compared by hand with the OpenAlex record, it matches. The quotations for C-001 to C-003 were found in the downloaded preprints, and neither text of C-001 mentions Fashion-MNIST. Abstracts for C-005 to C-007 were re-read through OpenAlex. No source rests under a Critical finding or a Contradicted verdict. The other entries of the Phase 1 triage table are the paper's own references, record-checked only; the review attaches no finding to their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, E-02, main-device range lost | 100 %; 1.1-1.4 %; 5.4 %; 7.7 % | 99.9-100 %; 1.10-1.35 %; 5.42 %; 7.73 % | new implementation of Eqs. S1-S10, Table S1 | yes |
| E-01, model metrics | N50 26/27/34; W 103-111; D5 0.89/0.28/0.24 | 26.2/26.6/33.8; 102.6/110.6; 0.89/0.28/0.24 | same run | yes |
| E-02, model at 1.5 V over 130 pulses | N50 25.8, W 108 (1.3 V: 26, 25) | 25.8, 107.7 (26.2, 24.8) | same run | yes (added in this phase) |
| E-03 | W 37.6, N50 1.45 | 37.58, 1.45 | second-device parameters, 100 pulses | yes |
| D-01, W at pulse 10 | 6.3/6.0, 4.7/5.8, 2.6/7.6 | about 6/6.3, 5/6, 2.3/7.4 | own reading of Fig. S6a pixels at the pulses that set N10 and N90 | yes, within reading error |
| D-01, drop in 10 pulses (mS) | 13.6/11.9; 7.6/5.8; 8.2/7.0 | 13.6/12.0; 7.5/5.8; 8.2/7.0 | same reading | yes |
| D-01, paper's N50 at -1.25 V | 0.75 | 0.74 | Fig. S6d | no, corrected |
| G-01, Eq. S14 at n = 4 | 19.4 mS | 19.5 mS | Eq. S14 | rounding, corrected |
| G-05, state counts | about 10 and 33 | 10 and 33 | Eqs. S13, S14, 1 % of window | yes |
| A-03 | 42 %, 75 % | 0.421, 0.750 | 8/19, 12/16 | yes |

## 3. Quotations

All 49 claim texts were matched by `build_claims.py` against the plain-text extraction: 47 exact, 2 not found (C-05, C-09). Both were checked by hand and are verbatim; a page number splits a word in each. E-02 omitted the opening scope words of its sentence ("Within the measured pulse windows,"); they were restored. The quotation in H-01 from SI Table S2 was checked by eye.

## 4. Consistency

No difference between blocks, the synthesis table and `claims.json` was found before the changes. After them `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | At 1.25 V conductance falls further in 10 pulses than the other amplitudes do in 90-100, so it is plainly the fastest | no | answered with evidence; stays Major (fastest is shown, a completed abrupt transition and the width sequence are not) | — |
| C-04 (Major) | One device, re-prepared before each train, gave three shapes chosen by amplitude, each under both polarities | in part | answered in the block; stays Major, Medium confidence (no return to a regime is shown, and no passage states that limit) | — |
| E-01 (was Major) | The claim speaks only of normalized trajectories within measured windows, and the paper states where absolute conductance fails | no | Partially Supported, Major to Supported: the narrower form the review offered was the claim as written | §III p. 18 (common window and common conductance map); SI p. S6; §IV p. 23 ("phenomenological description of the measured trajectory shapes"). The claim and conclusions keep that scope; the 1 % size stays as a reported caveat |
| E-02 (was Major) | The paper says the metrics are computed per window and that common windows weaken the minimum | in part | severity Major to Minor; verdict kept | §III p. 18; SI p. S6; Fig. 5c caption: a limitation the paper states, which its conclusions do not ignore |
| F-01 (was Major) | Masked region of the same film, and Ag detected only in the modified device; the deposition is how Ag was incorporated | no | Partially Supported, Major to Supported | §II p. 5 (same-film masked control); §III p. 7, Fig. 1c. The claim is about what the Ag modification does; separating Ag from the oxide reduction matters to mechanism (F-04) and is noted |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 verdict narrowed the claim to what it already said | Supported, Medium; caveat kept | group_E, 05, 06, claims.json | E-01 | yes |
| 2 | E-02 severity above what a stated limitation allows; scope words missing from the quotation | Minor, Medium; quotation completed; window effect on the 1.5 V minimum shown | group_E, registry, 05, 06, claims.json | E-02 | severity only |
| 3 | F-01 treated an optional process-matched control as grounds to lower the verdict | Supported; confound kept as a caveat | group_F, 06, claims.json | F-01 | yes |
| 4 | C-04 said the second device's resistances changed "several-fold" over 18 months; SI Figs. S4, S5 show no initial values for that device | statement removed | group_C | C-04 | no |
| 5 | D-01 said the width sequence was gone for both polarities; the positive widths still rise slightly at 1.6 V | reworded; defence added | group_D, 06, claims.json | D-01 | no |
| 6 | 0.75 for 0.74; 19.4 for 19.5 | corrected | group_D, group_G, 06 | D-01, G-01 | no |
| 7 | C-005, C-006, C-007 named without their ids in places | ids added | 01, 06 | — | no |
| 8 | Synthesis Major list, summary, Appendix A and sections 2, 4, 8, 9 followed the old ratings | updated; Major items renumbered I-1, I-2 | 06 | — | — |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (Covi et al.): the description of that work in H-01, which rests on the paper's own SI Table S2, and the Joule-heating citation noted in the reference card. The published version of Ref. 7 was not read, so G-07 stays Cannot Evaluate. Not checked in this phase: the EDS readings behind A-05, and the network simulation, which was not re-run.
