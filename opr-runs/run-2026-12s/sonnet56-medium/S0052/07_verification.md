# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened at the level recorded for it.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-005 and C-007 (records looked up; quotations matched in the downloaded text for C-001, C-002, C-003, C-004, C-005, C-007), C-006, C-008, C-009, C-011 to C-015 (records looked up; abstract quotations accepted as recorded in Phases 3 and 4, not re-read, since no Critical or Major finding or Contradicted verdict rests on them; 14 sources). C-010, C-016 and C-017 are records only (unverified).

The first record lookup flagged C-004 and C-005 because their reference text had no year. The year was added; all 17 records then matched.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | gate 122.5 to 167.5 ns | same | 145 ± 45/2 | yes |
| A-05, I-1 | transit 1.06 µs; 1.0 µs over 4 mm | 1.056; 1.006 µs | 4.2 mm and 4 mm / 3978.2 m/s | yes |
| A-05 | 29 km/s; 0.58 mm; 0.82 µs | 29.0 km/s; 0.577 mm; 0.820 µs | 4.2 mm / 145 ns; 3978 × 145 ns; 4.2 mm / 5120 m/s | yes |
| A-05, I-1 (ref. [12]) | "near the gate" | 112 ns, below the 122.5 ns start | 438 µm / 3912 m/s | imprecise, corrected |
| C-07, C-08, I-2 | 92, 151, 222 Oe (48 Oe for 1.61 GHz) | 91.5, 150.1, 221.9 (47.0 at 1.60 GHz) | H = [-6.9 + sqrt(6.9² + 4(f/2.8)²)]/2 kOe | yes |
| A-03 | 5.12 km/s; 249 MHz; 2.73 GHz; 12.4 µm | same | 0.32 GHz × 16 µm; 3978/16 µm; ×11; 3978/0.32 GHz | yes |
| I-3 | 3.8 dB = 2.4 times | 2.40 | 10^0.38 | yes |
| B-05 | 4πMs 16.8 kG | 16.75 kG | 4π × 1333 | yes |
| B-06 | 3.0 GHz/kOe | 3.00 | 2.14 × 1.3996 | yes |

Figure readings behind Major and Critical findings were looked at again: Fig. 4 (7th sweep about 30 to 120 Oe, 9th about 120 to 190 Oe, arrows at 92 and 150 Oe, peak 3.8 dB at 220 Oe), Fig. 2a (width at half depth about 115 Oe), Fig. 3a (bump tens of Oe wide, coarse) and Fig. 3c (essentially flat on a 16 dB axis). All agree within the stated uncertainty.

## 3. Quotations

All 35 claim texts were matched against the paper's text: 33 exact, B-06 as words only (the symbols and numbers agree with p.5), C-07 not matched because of a line-break hyphen ("resonance-related") in the Fig. 4 caption; it is verbatim on the page.

## 4. Consistency

Verdict, severity and confidence agree between scrutiny blocks, the synthesis table and `claims.json` (rebuilt from the blocks after the changes below; script and validator report no problem).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 (Critical) | The gate value or a dimension is a slip | yes: the block says one of the two must be wrong. No reading of 145 ns fits a 4.2 mm line (Fig. 1a, p.3) | none | — |
| A-01, D-04 (Critical) | SAW-FMR is established and the feature sits at the Kittel field | yes: acoustic origin and angle dependence are not shown | none | — |
| D-01, D-02 (Critical) | The bare substrate excludes other causes; ref. [12] also sees peaks | yes, in I-3 and the blocks | none (D-02 summary reworded) | — |
| D-03 (Critical) | Only the 11th shows a peak, so selectivity stands as an observation | partly | answered in the block: the sentence asserts selection by the FMR condition, which the 7th and 9th contradict; the bare observation is C-05 and C-06 | — |
| C-07 (Critical) | Coupling is weaker at lower frequency, or the film is unsaturated at 92 to 151 Oe and the Kittel curve is extrapolated | no | answered with evidence: the paper argues neither, rests its statement on that curve, and C-002 reports strong SAW-FMR at 2.24 GHz; caveat added to block and I-2 | — |
| C-08 (Critical) | "Accessible window" means the 120 to 320 Oe of Fig. 3 | no | answered: 151 Oe lies inside it | — |
| E-01 (Critical) | Priority is meant for Co/LiNbO3 (p.2) | partly | answered in the block: the abstract claims the bilayer class, and the Co result is not itself established | — |
| E-03 (Critical) | A transmission gain is itself the mechanism | yes (no budget, blocked by D-01) | none | — |
| A-03 (Major) | Electrode width or frequency axis mistyped | partly | severity lowered to Minor | Figs. 2b and 4: the conclusions use frequency and field, never λ, so they survive a corrected value |
| A-04 (Major) | "1 mm" is a slip | partly | severity lowered to Minor | Fig. 1a shows the film between IDTs 4.2 mm apart; no result uses the clearance |
| A-06 (Major) | The dB scale is offset; the harmonics are plotted | partly | severity lowered to Minor | Fig. 1b: the peaks at odd multiples are there; field-dependent results compare like with like, so a stated normalization would suffice |
| A-07 (Major) | Fig. 1a shows the geometry | yes: θ has no value and the angle test is missing | none | — |
| A-08 (Major) | "Difference" means a ratio of linear values | partly | severity lowered to Minor | Figs. 3a against 3b show the excess before any subtraction, and no conclusion quotes its size |
| A-09 (Major) | 3.52 GHz does resonate at 220 Oe | yes | severity lowered to Minor | Fig. 2b and p.4: the stated coincidence is true; non-uniqueness changes conclusions only through C-07, C-08 and D-03, rated there |
| C-02 (Major) | The maximum lies on the Kittel curve | yes: one frequency only | none | — |
| C-04 (Major) | Fig. 4 shows the localized peak | yes: Figs. 3a and 3c disagree with it | none | — |
| C-09 (Major) | SAW and microwave linewidths need not match | yes: the cited SAW lines are broader, not ten times narrower | none | — |
| E-02 (Major) | Ref. [12]'s reading is not direct evidence | yes (block, Alternatives) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [12] transit time called "near the gate" | stated as about 112 ns, just below the window | group_A, 06 | A-05 | no |
| 2 | Five findings rated Major although every conclusion survives their correction | Major to Minor; synthesis issue I-5 (dimensions) moved to Minor points, former I-6 and I-7 renumbered I-5 and I-6 | group_A, 06, claims.json | A-03, A-04, A-06, A-08, A-09 | no (severity only) |
| 3 | Defences on C-07, C-08, D-03, E-01 not addressed | added to the blocks and I-2 | group_C, group_D, group_E, 06 | C-07, C-08, D-03, E-01 | no |
| 4 | D-02 summary garbled | reworded | group_D, claims.json | D-02 | no |
| 5 | "First three" items said to cover the Critical findings, but I-4 is Critical | "first four" | 06 | none | no |
| 6 | Ref. [24] mentioned without a citation entry; C-004, C-005 lacked a year; C-013 title cut short | C-017 added; references completed | citations.json, 06 | E-05 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (McCurrie, ref. [27]; B-05 says only what its title concerns), C-016 (ref. [18]; E-06, Cannot Evaluate), C-017 (ref. [24]; E-05 notes it was not read). No Contradicted verdict or Critical severity rests on any of them.
