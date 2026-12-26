# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none could not be opened. `citations.json` holds all 18.

Valid: C-001 to C-018 (18 sources).

- Records: looked up with `verify_citations.py` (17 match). C-015 is reported as a first-author mismatch only because the reference repeated the paper's "Xi et al."; the record's first author is Xi Zhang. The reference text now says so.
- Full text re-searched for the passages relied on: C-001, C-002, C-005, C-006, C-007, C-009 (preprints), with the recorded quotations matched mechanically.
- Abstracts re-read through OpenAlex: C-003, C-004, C-008, C-010 to C-015.
- C-016 to C-018 ([42], [40], [41]) were cited in Phase 3 (C-016 used there, the other two marked unread) without entries. Their abstracts were read in this phase and entries added. The content of the 2022 correction to [42] was not read.
- Paper references whose records alone were checked in Phase 1 support no statement of the review and have no entry; [5] was not resolved.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-4 | B0 = 59 +/- 3 and 117 +/- 3 GPa; rms about 0.1 GPa | 59.5 +/- 2.6 and 117.2 +/- 3.4; rms 0.09, 0.10 | second-order Birch-Murnaghan fit to the ten volumes read from Fig. 3c | yes |
| D-04 | 77 and 134 GPa at 4.5 GPa | 77 and 135 | -V dP/dV of each fit | yes |
| D-04, D-05, I-4 | single second-order rms 0.52; third-order rms 0.11, B0 = 24 +/- 11, B0' = 33 +/- 16 | 0.52; 0.11, 23 +/- 12, 34 +/- 17 | same points | yes, within reading error |
| D-02, I-4 | 0.20 A against 0.16 A; a step 0.012 A | same | (12.88-12.50)/3.7 x 1.6 = 0.16; 3.751-3.739 | yes |
| D-03 | b 6.8%, a 1.9%, c 2.4% | 6.8, 1.9, 2.4 | 0.87/12.88; 0.070/3.775; 0.37/15.12 | yes |
| C-04 | 0.774 +/- 0.008 and 0.622 +/- 0.019 T; WHH 0.65 T | same | fit of the printed formula to Fig. 2f points; 0.693 x 1.38 x 0.68 | yes |
| E-02 | DOS 2.6%, R 43% | 2.6%, 43% | 0.25/9.76; 5.6/12.9 | yes |
| F-02, I-2 | Tc (90%) roughly doubles, 0.68 to 1.37 K | ratio 2.0 | 1.37/0.68 | yes |

Figures re-inspected: Fig. 2c,d, Fig. 3a,b,d and Fig. 4. Fig. 3a did not agree with "Bragg peaks to about 15-17 GPa": faint reflections remain to about 18 to 20 GPa (corrected).

## 3. Quotations

All 39 claim texts were compared with the paper's text by `build_claims.py --paper`: 38 exact. D-03 was not matched because of a line break at "inter-chain"; checked by hand, verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for D-12. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | 3.1 GPa is flat and 9.5 GPa drops, so "above 10 GPa" is a fair description | yes (C-02, I-1): the onset may lie well below 10 GPa, which bears on concurrence | none | — |
| D-02 | The claim says c persists around 14.9 A "around 4.5 GPa", and it does; the b drop is worded "relatively" sudden | partly: the objection that c is not constant misread the claim | objection removed; verdict and severity kept (no uncertainties on a 0.3% step that the abstract's XRD transition leans on) | Fig. 3b answers the c objection only |
| D-04 | A single third-order fit needs an unreasonable B0' = 33 (p. 6) | now answered in the block | answered with evidence | — |
| D-07 | The paper says "we propose" and "likely associated" | yes (D-07): the abstract states the transition as observed | none | — |
| D-08 | Both changes lie below 5 GPa; Fig. 2d even has a 3.1 GPa resistance | no: the 3.1 GPa curve was overlooked | answered in D-08 and I-4; wording corrected | — |
| D-09 | A start does not require the Bragg peaks to vanish; they begin to disperse at 10.4 GPa (p. 6) | now answered: weakening is gradual and visible below 10 GPa | answered with evidence | — |
| D-12 | Fig. 3e at 9.9 GPa and Fig. 3d to about 20 GPa show modes below 150 cm-1 dominating | no | verdict lowered in strength of finding: Unsupported to Partially Supported; confidence High to Medium; severity stays Major because the enhancement precedes amorphization, so the p. 3 and p. 7 account must be narrowed | Fig. 3d,e: a qualitative relative enhancement is visible |
| F-01 | Gradual amorphization over 10 to 20 GPa coincides with the onset (p. 7) | yes (I-1) | none | — |
| F-02 | Worded as a suggestion; quantitative link deferred to future work (p. 7) | now answered: the caveat does not address pressure versus disorder, and p. 6 states a correlation | answered with evidence | — |
| F-03 | The enhancement is real by eye | yes: relative heights are still not a density of states | "Blocked by D-12" removed; verdict and severity kept | — |
| G-04 | Pd3P2S8's XRD amorphization is at 21 GPa, above its superconducting onset near 11 GPa | yes, extended: that source puts the beginning of amorphization at the onset, and PdTeI and PdPSe do not match the stated pressures | none | — |
| G-05 | The paper claims rarity, not priority, and names precedents itself (p. 2) | no: the block and I-5 implied that precedents narrow "rare" | basis of the finding changed to F-01; verdict and severity kept (headline rule) | p. 2: rarity is not refuted; the sentence still presupposes concurrence |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-12 said no shown data support a low-frequency enhancement, although Figs 3d,e show it by eye | narrower statement given; I-3 rewritten | group_D, synthesis, claims.json, 05_methods | D-12, F-03 | D-12: Unsupported to Partially Supported |
| 2 | F-03 listed as blocked by D-12 though it fails on its own | line removed | group_F, claims.json | F-03 | no |
| 3 | D-02 and I-4 objected that c is not constant | removed | group_D, synthesis | D-02 | no |
| 4 | D-08 and I-4 said there is no resistance point between 1.7 and 5.1 GPa, overlooking the 3.1 GPa curve of Fig. 2d | restricted to Fig. 2c, with the reason the 3.1 GPa curve cannot be combined | group_D, synthesis | D-08 | no |
| 5 | Bragg peaks said to persist to 15 to 17 GPa | about 18 to 20 GPa | group_D, group_F, synthesis, extraction | D-09, D-13, F-01 | no |
| 6 | G-05 and I-5 treated precedents as narrowing "rare" | reworded; blocked by F-01 only | group_G, synthesis, claims.json | G-05 | no |
| 7 | [40] to [42] had no citation entries | C-016 to C-018 added; F-04 and section 6 updated | citations.json, group_F, synthesis | F-04 | no |
| 8 | Citation verification recorded as partial | all | synthesis, run.json | — | no |
| 9 | Synthesis said the two onsets were measured under "different" media although the XRD medium is unstated | "different or unstated" | synthesis | F-01 | no |
| 10 | C-012 quotation did not show what the source is cited for; C-015 reference repeated the paper's author form | quotation replaced; reference corrected | citations.json, synthesis | G-01, C-02 | no |
| 11 | Replies available to the authors were not stated for D-04, D-09, D-12, F-02, G-04 | added to the blocks | group_D, group_F, group_G | those | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts or preprints only, as listed in the limits of the review.
