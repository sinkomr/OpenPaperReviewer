# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source is in error or could not be opened. All seven records match (`verify_citations.py`). Quotations of C-001, C-002, C-003, C-005, C-006 and C-007 were matched against the downloaded texts; C-004 against the OpenAlex abstract, fetched again. C-005 was also checked for the units of its 0.14 photons (referred to the input by the quadrature gain, limit 0.25).

Valid: C-001 to C-007 (7 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | 72 mK | 72 mK | h × 6.045 GHz / k = 290 mK; /4 = 72.5 | yes |
| D-04 | 94 mK | 94 mK | 351 mK × 10^0.48 = 1.06 K; / 10^1.05 = 94.5 | yes |
| D-03 | 17 mK; loss model 16 mK | 17; 16 | 94.5 − 72 − 916/158 = 16.7; 0.22 × 0.25 × 288 = 15.8 | yes |
| first draft, D-04, D-06 | 188 mK, 34 mK against 200 mK | arithmetic right, comparison wrong | 2 × 94; 2 × 17. This is noise-gain referencing; the same applied to PP gives about 34 mK added, not 200 | no |
| D-06 | 0.71 quanta | 0.69 | 200/290; within ±54 mK | noted |
| B-03 | 202 and 250 mK | 198-202, 244 | T_S(1/ΔSNR − 1/G) − T_Q(1 − 1/ΔSNR); algebra rederived | yes |
| B-02 | Y = 1.048 | 1.048 | 11/10.5 | yes |
| B-08 | 5.7 and 32 MHz | 5.6, 32 | gain 15.1 dB, width 1.0 MHz | yes |
| B-09 | 490 and 720 mK | 487, 718 | Eq. 12 with 10 K, 11.5 dB, 20.6 dB | yes |
| D-02 | 207 mK | 207 | 0.36 × 576 | yes |
| D-05 (revised) | 4.9 dB | 4.9 | 10 log10(288/94) | yes |

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`: 36 exact, E-11 up to a page break, and B-08 (a Table 1 cell) checked by hand against the image of p. 7.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Synthesis table updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Major) | ħω/4 is the vacuum of the one measured quadrature; Eqs. 9-10 define the referencing; refs 8 and 28 use it | no | verdict raised to Supported; Major removed | p. 4, Eqs. 9-10 and the sentence after them; Fig. 3c. The claim is correct physics |
| D-03 (Major) | 17 mK is per Eq. 10 and matches the loss model | no | verdict raised to Supported; Major removed | p. 4, Eq. 10; p. 8. The value stands under the stated convention |
| D-04 (Major) | 94 mK is amplifier-off noise over the measured SNR improvement; T_Q of Eq. 11 is the two-quadrature case | no | verdict raised to Supported; Major removed; tier 3 to 2 | p. 4; p. 8; Figs. 3a, 3c. The missing restatement of Eq. 11 is a clarification (Minor, under B-03) |
| D-06 (Major) | Both numbers are noise over coherent-tone gain | no | verdict raised to Supported; Major removed | Eqs. 6 and 10; p. 8. No mixing of references |
| E-03 (Major) | p. 4 states that the information must be in one quadrature; "opens the door" is an outlook | partly | kept Partially Supported, Major | p. 4 states the limit, but the abstract and conclusion ignore it and no device is probed |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Main finding held that phase-sensitive values use a wrong source reference and should be doubled; it compared noise-gain-referred PS values with tone-referred PP and literature values | Finding withdrawn; presentation gap moved to B-03 (Minor) | group_A, group_B, group_D, group_E, synthesis, methods, extraction, registry, citations | A-04, B-03, D-03, D-04, D-05, D-06, E-02 | A-04, D-03, D-04, D-06: Partially Supported to Supported |
| 2 | "0.12 quanta" set against Zhong's 0.14, which is tone-referred | 0.06 | group_D, group_E, synthesis | D-03, E-02, E-03 | no |
| 3 | Parker: "not 0.1 including it" overstated; 0.32 at 35 dB includes chain noise | Reworded | group_E, synthesis, ref_8 | E-06 | no |
| 4 | Citation verification line said partial with all sources confirmed | all | synthesis, run.json | none | no |

Final sweep: no source is marked as an error; no remaining use of the withdrawn 188 mK / 34 mK comparison outside this log and the Minor note on hot-load calibration.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Published versions of refs 4, 7, 8, 13 and 27 were not opened (arXiv versions read); ref 11 was read as abstract only.
