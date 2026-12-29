# Verification log

Done in a fresh context: yes
Web access: yes

Scope: record lookup on all seven citations (`verify_citations.py`); claim texts matched against the paper (`build_claims.py`); source quotations matched against the copies held in the run; numbers behind the Major findings re-read from page renders at 350 to 600 dpi.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | JCGM 100:2008 | metadata | could not open (not opened) | none | kept as unverified; general benchmark, no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All seven records match. The recorded quotation of each valid source was found in its copy. For E-07, the preprint supplement of C-002 was re-read: the jump ratio is formed from superconducting and normal amplitudes at one strain, using κn ≈ κs, as the review says. The published PNAS supplement remains unread.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1: kelvin of Ts/ε to ds/dε | 4.9 (2 K), 5.8 (4 K) J/(mol K) | 4.92, 5.81 | k/(2π·10·T·0.76 µmol), k = 0.47, 1.11 mW/K | yes |
| B-01, I-1: change 0 to -0.44 % from Fig. 4 | 41 (2 K), 54 (4 K) mJ/(mol K) | 43.9, 56.6 | 10 Hz markers extracted by colour, integrated, times the factor above | yes, within reading spread |
| same, from Fig. 9 | 22, 30.5 | 21.6, 30 | curve positions at 0 and -0.44 % | yes |
| B-01, I-1: ratios | 1.88, 1.76 | 2.0, 1.86 | 43.9/21.6; 56.6/30 | restated as 1.8 to 2.0 |
| B-01: n that would reconcile | about 1.4 µmol | 1.4 to 1.5 | 0.76 × (1.8 to 2.0) | yes |
| B-03: strain unit of Figs. 6/8 | per 0.1 % | per 0.1 % | Fig. 8 colours inverted and integrated, -0.44 to 0 %: 21.5, -6.1, -29 at 2, 3, 3.9 K (per 0.1 %), against about 22, -6, -30 from Fig. 9 | yes |
| B-01: scale of Ref. [12] near -0.4 % | agrees with Fig. 8 | about 25 mJ/(mol K) per 0.1 % | Γ ≈ -125 read from its Fig. 4d, times c ≈ 0.2 J/(mol K) at 4.5 K | yes (rough) |
| E-05, I-2: ce/cn guide peaks | 1.70, 1.66, 1.69, 1.79 | 1.70, 1.67, 1.69, 1.79 | Fig. 10b | yes |
| E-05: points near the -0.44 % peak | 1.74 to 1.85 | 1.72 to 1.86 | Fig. 10b | corrected |
| E-06: Ref. [21] peaks, Fig. 10c | 1.63, 1.78, 2.2 (Δ 0.63 to 1.2) | 1.63, 1.78, about 2.2 | Fig. 10c | yes |
| D-04: entropy extrema | -0.454, -0.457 %; minima -0.436 to -0.445 % | -0.454, -0.457; -0.436 to -0.446 | Fig. 9 curve extrema | yes |
| B-02: gap between the two n | 27 % / 37 % | 26.9 % / 36.8 % | 0.28/1.04; 0.28/0.76 | yes |
| A-02: corner frequency | about 190 Hz | 194 Hz | A = 0.054 in Eq. 1 | yes |

## 3. Quotations

All 30 claim texts were matched mechanically: 26 exact, 3 as words only (D-01, D-03, E-07: subscripts and symbols), 1 not found (C-03, because of the symbol T̂). The four were compared with the page text and are verbatim in substance. In the synthesis, one quoted phrase began with a capital and dropped "currently" from the abstract's wording (corrected). D-09 is quoted with an ellipsis over Eq. 14.

## 4. Consistency

No claim differed in verdict, severity or confidence between block, synthesis table and `claims.json`. `claims.json` was rebuilt after the edits.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Sec. II D states openly that the zero-strain entropy comes from separate calorimetry | yes; the Major rating also rests on unstated constants and the scale mismatch | none | — |
| B-01 | Figs. 4 and 5 may simply use another amplitude convention, leaving Figs. 8 to 10 right | yes, offered as an explanation; the paper states none | none | — |
| B-02 | 0.76 is within 30 % of 1.04, and the volume is named as the main uncertainty (Sec. III A) | yes (27 % / 37 %, one sample) | none | — |
| D-04 | The offset is worded "approximately" and matches the model of Ref. [12] | yes: no uncertainty; model offset not found in the preprint text | none | — |
| D-06 | Sec. IV B argues any entropy difference would show, and Ref. [21] saw no second anomaly | yes; wording made precise (no step, possible change of slope) | answered with evidence | — |
| D-07 | The claim is limited to "our experimental resolution" | yes: resolution not quantified, no extrapolation below 3 K | none | — |
| E-01 | The Fig. 10 caption says the 0 % curve is a measured reference | yes; the Abstract does not carry that limit and no errors are given | none | — |
| E-05 | Ref. [21] independently finds an increase (Sec. IV C) | yes, direction agrees | none | — |
| E-06 | 1.2 against 0.8 is far outside the scatter | yes: the difference is accepted, its cause is not settled | none | — |
| E-07 | The wording is hedged ("most likely", "may be incorrect") and a study is promised | yes: the hedge does not show how a fixed-strain ratio is biased | none | — |

No verdict or severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4 to Fig. 9 ratios given as 1.76 and 1.88, more precise than the digitization supports | ratios 1.8 to 2.0, ranges from two digitizations | 03 group_B, 05, 06, claims.json | B-01 | no |
| 2 | The jump match at -0.19 % was called entropy balance; it assumes the jump barely changes from 0 to -0.19 % | assumption stated, with C-002 | 03 groups A, B, D; 05; 06; claims.json | A-01, B-01, D-01 | no |
| 3 | A strain-independent second transition was said to leave the elastocaloric data with nothing to see | no step at T*; a change of slope is possible if Δc varies with strain | 03 group_D, 05, 06, claims.json | D-06 | no |
| 4 | Point range near the -0.44 % peak | 1.72 to 1.86 | 00, 03 group_E | E-05 | no |
| 5 | Misquoted phrase from the abstract; unclear referent in I-6 | fixed | 06 | E-02, D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (JCGM 100:2008), cited as the general benchmark for uncertainty and processing practice in 05_methods (Topics 2, 4, 5); no verdict rests on it.
