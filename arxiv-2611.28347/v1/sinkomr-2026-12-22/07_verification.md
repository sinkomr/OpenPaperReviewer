# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | JCGM 100:2008, named in 05_methods.md Topic 1, not in the citations table, not opened (host refused) | none | could not open | other (cited without opening) | citation dropped; status removed |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). C-001, C-002, C-003 and C-005 were reopened as arXiv versions and their quotations or supported statements found. C-004 was unverified (record only) and is now confirmed from its abstract via OpenAlex. The script record lookup is reported in the outcome below. References listed in the Phase 1 triage table are record checks of the paper's list, not sources the review relies on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | about 7 ns near resonance | 6.9 ns (single ring-like, J = 27, bare detuning); 7-10 ns for J = 27-59; 14 ns at J = 108 | eigenvalues of the three-mode matrix; lifetime 1/(4π × HWHM) | partly; range now stated |
| D-03 | about 10 dB at one frequency | 10.2 dB near 6.236 GHz; map extrema +7.3/−9.5 dB | Fig. 4(c) pixels mapped to the colour bar | yes |
| A-03 | model offset 36 MHz; observed 57 | 36 MHz; Fig. S7(q),(t) dips 6.231 and 6.177 GHz | Eqs. (4)-(6), Δ = 20.2, J = 27 | yes |
| D-02 | +1.6/−7.5 and +1.7/−8.7 dB | +1.6/−7.4 and +1.7/−8.7; in-situ rings +1.6/−7.8 and +1.7/−9.0 | Eq. (6), magnon-free reference | yes (−7.5 corrected to −7.4) |
| A-01 | 277 MHz, J = 138 MHz | 277.6 MHz, 138 MHz | √(277² − 20.2²)/2 | yes |
| B-03 | g < 29 MHz gives no splitting | 29.1 MHz | (62.1 − 3.9)/2 | yes |
| C-03 | 16.1→17.8, 14.7→12.6 MHz | same | g0 × √((1 ± Δ/Ω)/2), Δ = 20.2, J = 108 and 28.7 | yes |
| C-03 | sum of squares 475-486 MHz² | 471-486 | 17² + 13.5², 18.5² + 12² | no; corrected |
| D-06 | 300 and 530 | 297 and 532 | 17.8/0.06, 31.9/0.06 | yes |

## 3. Quotations

build_claims.py matched all 33 claim texts against the pdftotext output: 32 exact, A-01 on words only (its numbers checked by eye on page 3). The p.4 and p.8 sentences that the lowered findings rest on were read in the text.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The synthesis appendix rows for the changed claims were updated with them. build_claims.py reports no problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Other ports were used where S11 fails; COMSOL follows J(d) | yes | none | — |
| B-03 | Rates and C ≈ 2 are given; exchange is said to be dissipation-limited; g(θ) and C do not depend on the name | partly | severity lowered Major → Minor | p.4 and p.8 ("faster than the magnon can exchange energy with either hybridised mode"): the trend and C stand; the wording needs correction only |
| F-01 | Induced transparency is coherent coupling, and "magnon-polariton" is used for it (ref. 15) | no | verdict Partially Supported → Supported | p.4 and p.8 give the regime; ref. 15 usage checked [C-002]; remote readout is measured (Figs. 3, S7). Also removes a conflict with F-02, rated Supported with the same wording |
| C-02 | Ring 2 is lower in the assembled pair, as the sentence says | noted, not credited | verdict Partially Supported → Supported; confidence High → Medium | Fig. S7(q),(t) and Fig. 1(b) at 18 mm: 6.231 (ring 1) and 6.177 GHz (ring 2). The clash with p.2-3 bare values stays under A-06 |
| C-03 | Values match the model | yes | none: a headline claim with no shown fit still needs that evidence | — |
| C-05 | The trend is also seen directly in modulation depth | no | severity lowered Major → Minor | p.7, Fig. 4(a),(c): modulation grows from 6 to 18 mm, so the conclusion stands without the two values |
| D-02 | The model predicts growth in the same direction | partly | none: size is not reproduced; wording of the finding now says the direction agrees | — |
| D-03 | "Peak-to-peak" means the range of the modulation given just before | yes | none: the text ties the range to field tuning, which gives about 10 dB | — |
| D-04 | 20 ns is the magnon's own lifetime, and it still outlasts the rings | no | verdict Contradicted → Partially Supported; severity Major → Minor | p.8: the comparison with 1.3 ns survives at 7-14 ns; abstract and summary do not use the figure |
| E-01 | The supplement states the discrepancies and calls the model a toy | partly | severity lowered Major → Minor | p.25-26 and Supplementary Note C ("lies beyond the scope of this paper"); headline results are direct measurements (Figs. 3, 4, S7) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Regime naming rated Major; F-01 judged differently from F-02 | See defence pass | group_B, group_F, synthesis | B-03, F-01 | F-01 yes |
| 2 | In-situ ordering in Fig. S7 not credited | C-02 rewritten; inconsistency kept at A-06 | group_C, synthesis | C-02 | yes |
| 3 | 7 ns held only for some separations; 20 ns is right for the bare magnon | D-04 rewritten; D-08 text updated | group_D, synthesis | D-04, D-08 | yes (D-04) |
| 4 | Severity of C-05 and E-01 above the rubric test | Lowered | group_C, group_E, synthesis | C-05, E-01 | no |
| 5 | Fig. S5 says measured spectra are field-averaged (sphere apparently present) | Added | group_A | A-06 | no |
| 6 | 4 mm spectrum has a second dip not mentioned | Added | group_A | A-01 | no |
| 7 | Arithmetic 475-486; D-02 −7.5 | 471-486; −7.4 | group_C, group_D, synthesis | C-03, D-02 | no |
| 8 | JCGM guide cited without an entry or access | Dropped | 05_methods, citations.json | methods | no |
| 9 | Kurs unverified | Abstract read | ref_25, group_F, citations.json, synthesis | F-03 | no |
| 10 | D-03 colour estimate ±2 dB | Re-measured, ±1 dB | group_D, synthesis | D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006 was removed. C-004 and C-005 were read in abstract or introduction only.
