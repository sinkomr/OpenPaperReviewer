# Verification log

Done in a fresh context: yes
Web access: yes (restricted by network policy; sources already downloaded in this run were re-opened)

## 1. Sources

Record lookup (`verify_citations.py`): C-001 to C-007 match their records; C-008 has no identifier. No source was found to be in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Bergeal et al. 2012 | metadata | could not open | - | no verdict rests on it |
| C-008 | Low Noise Factory datasheet | none | could not open (maker's site refused by network policy, not retried) | - | findings use the paper's own HEMT values |

Valid: C-001 to C-006 (6 sources). Supporting quotations for C-001, C-003, C-005 and C-006 and the idler statements of C-002 and C-004 were found in the downloaded texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 pump heat | 0.99 mW | 0.99 mW | -40 dBm + 20 dB (coupler) = -20 dBm; + 20 dB = 0 dBm = 1 mW in, 0.01 mW out. Fig. 5 checked | yes |
| A-01 bias heat | 0.50 mW per KTWPA | 0.50 mW | two series 1 kOhm at 4.45 K in the current loop (Fig. 5); 2 x 1000 x (0.5e-3)^2 | yes |
| A-01 totals | 3.0 mW; factor 3-5 (5-8 pump only) | same | 2 x 1.49 mW; 10-15 / 2.98; 10-15 / 1.98 | yes |
| A-04 beta | 0.24; 0.021; 0.009; 0.019 | same | 63/263; 0.316/15.3; 4/424; 4/214 | yes |
| A-05 | 0.12 K | 0.12 K | 0.5 x h x 5 GHz / kB | yes |
| D-01 T0 | 4.2 K, rms 0.19 Gquanta | 4.25 K, rms 0.07 | own trace of the Fig. 4(a) curve at 600 dpi (610 points), least squares on Eqs. (18)-(19), 6 and 7 GHz, with and without a constant, small voltage offset free | T0 yes; rms corrected |
| D-01 rms at low T0 | 1.3-1.6 | 1.5-1.7 | same, constant term free, T0 = 0.05 and 0.5 K | corrected |
| D-01 high-bias | zeta V/T0 0.76-1.9; 18.7 against 22.8 | same | zeta = 3.20 K/mV | yes |
| B-02, D-01 N_in span | 10.5-16.1 | 10.44, 16.09 | eta 0.7, T0 4.2 K, 7 GHz; eta 0.8 gives 11.9-18.3 | yes |
| B-02 factors | eta 0.7-0.85, idler about 2 | same; product 1.4-1.7 | y = N_in/eta + N_ex/((1+r) eta) | yes, direction checked |
| C-01 | 0.94 excess; added 1.8-2.1 | about 1.0; 1.9-2.2 | pixel median 6.3-7.5 GHz | corrected |
| C-02 | semi/QARC 1.85/7.5, 1.3/2.7, 2.2/0.9, 1.2/2.4, 0.75/5.9 | 1.9/7.3, 1.35/3.2, 2.2/1.0, 1.3/2.4, 0.8/5.9 | pixel medians, Fig. 3(a) | yes except 5.9 GHz QARC, now "about 3" |
| C-04, C-03 | 4.45-9.35; 5.45-8.35 GHz | 4.47-9.40; 5.48-8.37 | running median below 5 | yes |
| C-05 | 3 % of points below 2; second piece from 7.6 GHz | 3 % of pixel columns (27 % of trace pixels); from 7.3 GHz | same trace | corrected |
| C-05 | below 2.5 over about 4 GHz | 4.6 GHz (4.73-9.31) | running median | corrected |
| D-03 | SNTJ 2.1-2.2, MR 1.1-1.2; minima 0.5, 1.1 | 2.2, 1.15; 0.54, 1.1 | pixel medians, Fig. 4(c) | yes |

## 3. Quotations

All claim texts were matched against the paper's text with `build_claims.py --paper`; see its output in section 7.

## 4. Consistency

No verdict or severity differed between blocks, synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01, E-01 | superconducting bias tee and wiring, on-chip injection (Sec. I.B) would remove most heat | partly | answered in the blocks; like-for-like factor added; Major kept | - |
| A-02 | 10 uW is the power passed to the colder stage | yes | none; Major kept | - |
| A-04 | beta is a device figure shown in [7] | yes | none; Major kept: the tunings used here give 0.01-0.02 | - |
| B-02 | main text fits Eq. (12) with idler and follows [7]; free slope absorbs gain errors | no | answered in the block with [C-001] Eqs. (17)-(18) and the slope; Major kept. Critical considered and not given: the SNTJ sweeps are not shown and their traces behave like noise | - |
| C-01 | plotted values are well below 2 and agree with [7] | partly | answered in the block; Major kept | - |
| C-02 | abstract's next sentence gives 1 GHz; Secs. III.C and V state the narrower band | no | answered in block and synthesis; Major kept: the abstract sentence carries no band | - |
| C-05 | Fig. 3 caption; lower edge of the trace and the MR run are below 2 | no | answered in the block; Major kept | - |
| C-09 | QARC below 2.5 quanta over about 1.9 GHz, so competitive within a factor of two | no | answered with Fig. 2(b) gain band; confidence High to Medium; Major kept | - |
| D-01 | the asymptote is independent of T0 and the full formula is fitted | no | answered in the block; Major kept | - |
| D-02 | 0.99 +/- 0.35 with full error analysis | yes (blocked by B-02, D-01) | none | - |
| D-03 | tunings stated, analysis called preliminary, agreement is in the ultimate noise | partly | answered in the block; Major kept | - |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 said the implemented model must differ from the printed one | Fig. 4 is what the printed model gives (refit and N_in span); what the 1.00 intercept then means restated; SNTJ limit of this finding stated | group_B, 05, 06 | B-02, D-02 | no |
| 2 | B-02 did not answer the reply from [7]'s method | added, with [C-001] Eqs. (17)-(18) | group_B, ref_7 | B-02 | no |
| 3 | refit rms values | 0.07 and 1.5-1.7 Gquanta | group_D, 06 | D-01 | no |
| 4 | C-05 "3 % of points", "7.6-9.25", "about 4 GHz" | 3 % of pixel columns; 7.3-9.25; 4.6 GHz | group_C | C-05 | no |
| 5 | QARC at 5.9 GHz 2.7; central median 0.94 | about 3; about 1.0; added noise 1.9-2.2 | group_C, 00, 06 | C-01, C-02 | no |
| 6 | C-09 edge values did not cover the 3 dB band | tied to the Fig. 2(b) gain band | group_C, 06 | C-09 | confidence High to Medium |
| 7 | D-04 rested on recall at Medium confidence | Low, as the rubric defines it | group_D, 06 | D-04 | confidence Medium to Low |
| 8 | factor of two attributed jointly to C-002 and C-004 | attributed to C-002; C-004 for the idler mode | group_B, 06 | B-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (the hot-electron formula of D-01 was taken as the paper prints it); C-008 (the HEMT's 15 mW and -5 dBm in A-01 and A-04 are the paper's values).

Claim texts (`build_claims.py --paper`): 26 exact, 1 as words only (E-02, "semi-conductor" across a line break), 2 not matched (C-07, C-11: typeset symbols). C-05, C-07, C-11 and E-02 were compared by hand with the text; C-05's "read-out", a line-break hyphen, was set to "readout". `build_claims.py`: 0 problems. `validate_review.py`: passes.
