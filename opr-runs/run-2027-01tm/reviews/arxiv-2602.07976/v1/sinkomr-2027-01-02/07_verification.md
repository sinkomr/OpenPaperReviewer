# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open. No citation was misattributed, unsupported or nonexistent.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013 (12 sources; the id C-012 is not used anywhere).

- Record lookup (`verify_citations.py`): 12 of 12 match.
- Quotations compared with the saved copies: C-001 to C-008. C-009 and C-011 were opened in full text in this phase (Garnica et al., publisher PDF; Wang et al., PubMed Central, abstract and the passages on gate dependence). C-010 and C-013 are abstracts.
- Every outside source cited in Phases 1-6 has an entry. Reference numbers listed in the Phase 1 triage but not relied on for any statement have none.

## 2. Numbers

Figure values were re-read from the embedded images by pixel position.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, synthesis | Ryx at -30 V = 0.87±0.02 h/e² | 0.87 | half the end-to-end span 82.75 px / bar 47.5 px = 1.74 h/e²; 1.74/2 | yes |
| C-01 | -20, -10, -38 V: 0.98, 0.94, 0.62 | about 0.97, 0.92, 0.61 | 92.5/48/2; 87.5/48/2; 58/48/2 | yes |
| D-10, figure | device Hc1 0.57 T (5SL), 0.3 T (4SL) | 0.56, 0.32 | Fig. 3c,i jump positions at 83.25 px/T (4× image) | yes |
| D-09, I-1 | 5SL device loop height 0.9 % | 1.0 % | 5 % × (12-13 px)/60.25 px = 1.0-1.08 % | no, corrected |
| D-09, I-1 | 4SL device loop height 0.6 % | 0.64 % | 5 % × mean 32 px/252 px (4× image) | yes |
| D-10, figure | heated 4SL Hc1 0.7-1.2 T; means 1.18, 0.91, 0.89 T at 60, 75, 90 °C | same | (1.24+1.21+1.08)/3; (0.86+0.84+1.02)/3; (1.12+0.83+0.71)/3 | yes |
| D-10, figure | heated 5SL Hc1 at 90 °C 0.30-0.38 T and one 0.8 T | same; mean 0.46 T | (0.81+0.38+0.36+0.30)/4 | yes |
| D-10 | mismatch "a factor of two to four" | 2.2-4.1 | 0.7/0.32; 1.24/0.3 | yes |
| D-04 | odd-even Hc2 difference at 90 °C 0.3-0.9 T | 0.2-0.9 T | 2.29-2.10 = 0.19; 2.87-2.00 = 0.87 | no, corrected |
| D-04 | splitting difference 2-3.9 % to 0.5-1.0 % | 2.1-3.9; 0.5-1.04 | Fig. 4g values | yes |
| D-01 | Hc1 at the noise floor 1.1-1.3 T | 0.9-1.3 T | 4SL at 60 °C 1.08-1.24; 6SL at 75 °C 0.92-1.33 | no, corrected |
| A-01 | 7.0/1.9 = 3.7 | 3.68 | 7.0/1.9 | yes |
| B-05 | BiTe differs five-fold | 5.3 | 0.79/0.15 | yes |

The figure `figures/hc1_compare.png` agrees with the values read from Figs. 3c, 3i and 4e. Its caption now names the blue circles, since both series use circles.

## 3. Quotations

All 40 claim texts were matched against the paper's text by `build_claims.py`: 30 exact, 6 as words only (B-04, C-01, C-06, C-08, D-07, D-14; symbols and reference numbers), 4 not found (A-01, C-11, D-03, E-04). The four were checked by hand and are verbatim; the misses come from words broken across lines ("anti-site", "even-layers", "few-layers"). One synthesis heading put a paraphrase in quotation marks ("Hidden factor behind controversies"), and one phrase did the same ("equivalent 90 °C"); both were reworded.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` before the changes below. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Far fewer antisites go with ideal loops, and the literature supports antisite ferrimagnetism | yes, in B-05 (other batch differences) | none | — |
| B-06 | The topological state follows from the magnetic order by established theory | no | verdict lowered from Unsupported to Partially Supported; confidence Medium; Major kept | p. 3 and Fig. 1b (refs. 16-18) link magnetic order to topology, and Fig. 2 ties even-layer loops to the higher-defect batch; the magnetic part survives in narrowed form and the topological part stays an untested inference |
| C-01 | The voltage label is wrong or quantization is shown elsewhere; the -20 V trace reaches 0.98 h/e²; nothing rests on it | partly | severity lowered Major to Minor; verdict kept | Abstract and Conclusions (p. 9) state nothing about quantization; Fig. 3b at -20 V. A corrected label leaves every conclusion standing |
| C-10 | A stencil excludes polymers and solutions (p. 7), so heating is what remains | yes, in C-10 (other damage routes) | none | — |
| D-08 | Several flakes move the same way and changes are irreversible | partly | answered in D-08 (a shift common to the cycle is not excluded) | — |
| D-09 | "Akin" is qualitative; loops, height and Hc2 agree | yes, that narrower form is what the verdict grants | none | — |
| D-10 | Hc1 scatters by pinning (p. 8), and "magnitude" means order of magnitude | no (pinning) | answered in D-10: the 4SL device lies below every heated 4SL flake | — |
| D-12 | It is an estimate, "about 90 °C", from loop height | yes | none; Major kept, as it is the quantitative support of C-10 | — |
| E-01 | Fig. 4g changes monotonically and consistently, so it can index degradation | yes, in E-01 (no density calibration) | none | — |
| E-02 | Deposition heating in particular had not been examined | yes, in E-02 | none | — |
| E-04 | The paper itself describes the 4SL loop as a departure, and Hc2 keeps the parity contrast | no | severity lowered Major to Minor | p. 6-7 (the loop is "distinct from that in the freshly exfoliated 4SL sample") and Fig. 3c,i (Hc2 about 3 T against 2.0 T). The correspondence stands with a caveat |

Severities of headline claims follow the rubric's headline rule.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 judged Unsupported although part of it holds | Partially Supported, Medium confidence | group_B, synthesis, claims.json | B-06 | yes |
| 2 | C-01 rated Major though no conclusion rests on it | Minor; main problem I-4 moved to the minor list, later ones renumbered | group_C, synthesis, claims.json | C-01 | severity |
| 3 | E-04 rated Major for a caveat the paper states | Minor; main problem I-7 moved to the minor list | group_E, synthesis, claims.json | E-04 | severity |
| 4 | 5SL device loop height 0.9 % | 1.0 % | group_D, synthesis | D-09 | no |
| 5 | Hc2 difference 0.3-0.9 T | 0.2-0.9 T | group_D | D-04 | no |
| 6 | Hc1 at the noise floor 1.1-1.3 T | 0.9-1.3 T | group_D | D-01 | no |
| 7 | Methods said the crystal type of the heated flakes is not stated; p. 3-4 says low defect density | Only the Fig. 1 devices are unstated | methods | E-01, B-06 | no |
| 8 | Guo et al. quantization cited as if general | "one 5SL device"; 6 of 11 devices for zero field | group_C, synthesis | C-01, C-10 | no |
| 9 | Chen et al. called stencil devices without saying they were also lithographed | Added | group_C, methods | C-10 | no |
| 10 | Garnica et al. read as abstract only | Full text read; A-02 wording now says what each source shows | group_A, synthesis | A-01, A-02 | no |
| 11 | Wang et al. read as abstract; method behind gate independence not stated | Full text passages read; transport, not RMCD | group_C, synthesis | C-05, E-02 | no |
| 12 | Paraphrases in quotation marks | Reworded | synthesis | E-02, D-12 | no |
| 13 | Figure caption did not say which circles | "blue circles" | synthesis | D-10 | no |
| 14 | Appendix B lacked versions; note on unchecked background records unclear | Versions added; note reworded | synthesis | — | no |
| 15 | D-08 and D-10 did not answer the authors' likely reply | One sentence added to each | group_D | D-08, D-10 | no |
| 16 | Citation verification "partial" although every source relied on is confirmed | "all" | synthesis, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-010 and C-013 are confirmed from abstracts only. Background references of the paper that the review does not rely on were not opened.
