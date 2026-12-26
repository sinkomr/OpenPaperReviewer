# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | - | - | - | - | - |

Valid: C-001 to C-009 (9 sources). All nine records match by identifier lookup. The recorded quotations of C-001, C-002, C-004 and C-005 were found in the opened texts. Those of C-003, C-006, C-007, C-008 and C-009 were found in abstracts fetched again from OpenAlex.

The statement attached to C-002 lacked a limit: its devices are vertical and 20-40 nm thick. This was added where a Major finding uses it (C-06, G-01, I-4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | axis of Fig. 1f is 17-24 V | 17.2-24.0 V | exp(2.845), exp(3.18) | yes |
| C-01 | slope 32, fitted 17.2-18.8 V | 32; 17.2-18.8 V | (3.30 - 0.42)/(2.935 - 2.845) | yes |
| C-01 | Fig. 1d starts near 30 V, breakover 183 V | 31 V; 183 V at 15 µA | read on an enlarged crop; ln 183 = 5.21 | yes |
| C-02 | gain 1.04 (n = 32), 2.9 (n = 4) at 0.9 VB | 1.036; 2.91 | 1/(1 - 0.9^n) | yes |
| D-02, D-03, E-04 | on-state branches agree to 0.21 V | 0.11 V at most | eight levels, five branches; pixel centroids in Figs 2a and 2f, vector paths in Fig. 3a | corrected; coincidence confirmed |
| E-04 | not in the draft | fixed offsets of 3.30, 3.30, 2.00, 1.10, 1.90, 1.30 V, range under 0.04 V | vector paths of Fig. 3a at 100 levels; 40 to 60 °C varies by 0.69 V | added |
| D-06 | breakover 19, 18.5, 17.5 V; traces coincide | 18.8, 18.3, 17.5 V; on-state within about 0.2 V | enlarged Fig. 2c | yes; wording made exact |
| D-07 | two states from 1 to 10 nA | about 3 to 10 nA | log inset of Fig. 2i | corrected |
| D-08 | inset repeats the main curve | same points up to 3.5 nA, peak 4.9 V at 2.5 nA | enlarged Fig. 2h | yes |
| B-02 | 1.83 MV/cm; 0.45-0.86 | same | 183 V/1 µm; 45-86 V/1 µm | yes |
| B-04 | 2.1 times the largest device; 600-6000 times the current | 2.13; 600-6000 | 183/86; 15 µA/25 nA and /2.5 nA | yes |
| B-03 | holding voltage 17-28 V, median 23 V | same | Fig. 2d | yes |
| C-03 | 29 to 71 V, factor 2.4; on-state 1.5 to 12.5 V | same | Fig. 1g | yes |
| C-04 | 0.04 MV/cm, 46 times lower | 0.04; 46 | 4 V/1 µm; 183/4 | yes |
| C-06 | 3 K, 56 K, below 0.03 K | 2.7 K, 55 K, 0.03 K | P·t/(k·A), 285 nm, 1.4 W/m/K | yes |
| C-06 | 1.4 × 10^13 per cm² | 1.4 × 10^13 | 3.9·ε0·183 V/(285 nm·e) | yes |
| D-03 | 0.5 nC, 23 pF | 0.5 nC, 23 pF | ½·0.1 µA/s·(0.1 s)²; Q/22 V | yes |
| E-05 | 80% loss | 81% | 1 - 11/57 | yes |
| F-01 | 75% | 75% | 1 - 17.5/70 | yes |

## 3. Quotations

All 41 claim texts were compared with the paper by program: 37 exact, 2 matched as words only (C-06, D-07) and 2 not found (A-03, C-05). The four were read by hand and are verbatim: subscripts, quotation marks and line breaks defeat the match. Other short quotations behind Critical and Major findings were compared by eye and are correct.

## 4. Consistency

No differences were found before the corrections. `claims.json` was built from the blocks, and rebuilt after the last change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The caption names the wrong curve; n = 32 is right for another device. | yes: no curve or reference current is named, so what remains is a slope, not an index | none; Critical kept | — |
| D-06 | Fig. 2c is read after the gate is off, and the device is on. Fig. 2i shows it stays on below breakover. | yes: it is equally on with no pulse, and Fig. 2i is at constant gate voltage | answered with evidence; Critical kept, the closest call in this pass | — |
| C-02 | Reference 36 reads n in the same way. | yes, in C-02 | none | — |
| D-02 | A holding voltage set by the junctions could recur in one device. | yes: the labels differ in gate, ramp and temperature, and each is said to change this voltage | none | — |
| D-03, E-04 | Figs 2g, 3d and 3e give statistics. | yes: breakover is accepted; Fig. 3d does not contain the curves of Fig. 3a | answered with evidence | — |
| D-08 | The inset is a downward sweep that retraces. | yes: Fig. 2i shows that it should not retrace | none | — |
| C-03 | The reversal at gate +2 V is explained by leakage (p. 8). | no | the explanation was added; the verdict was already partial | — |
| C-04 | Localization at J2 supports the site of avalanche. | yes: the localization is accepted in C-05 | none | — |
| C-06 | Snapback, gate control and hysteresis together define a thyristor. | yes, in the strongest reading | the linear blocking current is now limited to gate +2 V | — |
| C-07 | J1 and J3 can be forward biased while series elements drop the rest. | no | verdict lowered from Contradicted to Unsupported; Major kept | p. 7, "reduces the series resistance in the ON state", and Figs 1g and 2h (about 1.5 V): the claim is not excluded, but the drop in typical devices is unexplained |
| B-02, A-05 | "~ 1" is an order of magnitude, and the text says gate 0 V. | yes, in B-02 | none | — |
| B-03, B-04 | The text calls 183 V the "(maximum)" (p. 4). | yes, in B-04: the abstract and Conclusion give it without that limit | none | — |
| E-05 | The fall in breakover is reported. | yes: no stability test supports "stably" | none | — |
| F-02 | Light lowers breakover, so a device biased between the two values would switch. | yes: this is likely but not shown, and no gain is given | none | — |
| G-01, G-03, G-04, G-05 | These are outlook. | yes: the abstract, p. 2 and the Conclusion state them in the present tense | none | — |

No severity was changed. C-01 and D-06 are headline claims with no narrower form supported by the evidence offered. The other Major findings each narrow a conclusion that survives.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Coincidence given as 0.21 V | 0.11 V after a new measurement | group_D, group_E, 05, 06 | D-02, D-03, E-04 | no |
| 2 | Fixed offsets within Fig. 3a not noticed | added | group_E, 05, 06 | E-04 | no |
| 3 | C-07 called Contradicted | Unsupported, with the paper's series resistance noted | group_C, 06, claims.json | C-07 | yes |
| 4 | Limits of C-002 missing | vertical, 20-40 nm devices | group_C, group_G, 06 | C-06, G-01 | no |
| 5 | Linear blocking current given without its gate voltage | "at gate +2 V" | group_C, 06 | C-06 | no |
| 6 | The paper's reason for the reversed trend missing | added | group_C, 06 | C-03 | no |
| 7 | Traces of Fig. 2c said to coincide | "nearly", with the shift | group_D, 06 | D-06 | no |
| 8 | Range of the two states in Fig. 2i | about 3 to 10 nA | group_D | D-07 | no |
| 9 | Breakover at 140 and 160 °C in Fig. 3a read as 17 and 15 V | 16 and 17 V | 00 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five sources were read as abstracts only. References 37 and 38 could not be judged against the paper's use of them for that reason.
