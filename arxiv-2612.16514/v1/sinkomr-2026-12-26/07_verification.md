# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 5 of 5 records match. The two titles the script did not find in the reference text (C-002, C-005) were compared by hand with the record: they agree. C-001 was reopened (published open-access version) and its recorded quotation and the statements on relaxation, reset by opposite bias and permanent damage were found there. No Critical, Major or Contradicted finding rests on C-002 to C-005.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Manna et al. 2025 | metadata | could not open (Phase 4 search logged) | — | kept, unverified; only its title is used (B-08) |
| C-003 | Silversmit et al. 2004 | metadata | could not open | — | kept, unverified; not used for a verdict (A-02) |
| C-004 | Biesinger et al. 2010 | metadata | could not open | — | kept, unverified; not used for a verdict |
| C-005 | Mondal et al. 2026 | metadata | could not open | — | kept, unverified; only its title is used (B-08) |

Valid: C-001 (1 source).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08 | shift 4.48 s, r 0.997, rms 0.048 µA | 4.49 s, 0.997, 0.043 µA | new digitisation of the embedded Fig. 6 image, axes calibrated on tick marks, 6.5 to 24 s | yes |
| C-08 | high-pass r 0.66 vs ≤ 0.42 | about 0.5 vs ≤ 0.23 | 15-sample running mean removed; the value depends on the filter, the conclusion does not | yes, in substance |
| D-02 | about three quarters of the rise before pairing | 0.74 | (3.7 − 2.72)/(4.04 − 2.72) | yes |
| C-04 | τ 174 ± 11 ms, y0 102.01%, R² 0.997 | 172 ± 12 ms, 102.01%, 0.997 | least squares on eight re-read points | yes |
| C-05 | Eq. 3: τ 844 ± 130 ms, R² 0.89 | 844 ± 132 ms, 0.886 | same points | yes |
| C-02 | 0.83 at both ends | 0.826, 0.830 | 8.05/9.75; 10.62/12.8 | yes |
| D-04 | about 40-fold; 19 Ω; 0.33 W | 39 to 45; 18.7 Ω; 0.335 W | 116/3, 134/3; 2.5/0.134; 2.5 × 0.134 | yes |
| B-03, C-07 | about 40 µA at 0.1 V | 39 µA | 24 µA × (0.1/0.065)^1.15 | yes |
| D-07 | 9608 of 10000 | 9608 | sum of the confusion-matrix diagonal | yes |
| A-09 | d = 3.19 Å | 3.192 Å | 1.5406/(2 sin 13.965°) | yes |
| A-08 | 8.3 nm | 8.30 nm | 0.94 × 0.15406/(0.01798 × 0.9704) | yes |
| A-03 | 53.6% | 53.59% | 29.19 + 24.40 | yes |
| A-01 | carbon 4 against 3 | same | atom count | yes |

Figure readings looked at again: Figs. 1a, 1c, 2, 3, 4, 5, 6, 7, 9b, 10; Fig. 8 values.

## 3. Quotations

All 39 claim texts were matched by `build_claims.py`: 37 exact. B-05 and C-05 were checked by hand: B-05 differs only by a line-break hyphenation in the extracted text ("spacecharge-limited"); C-05 joins the sentence and Eq. 3 with a marked ellipsis. Both are verbatim.

## 4. Consistency

Verdict, severity and confidence agree between the scrutiny blocks, the synthesis and `claims.json` after the changes below (`claims.json` rebuilt from the registry and blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The −2 V response keeps rising during the paired block and stays high afterwards | yes: most of the rise precedes pairing, −3 V pulses alone raise conductance, no unpaired control | none (Critical) | — |
| C-08 | 6c-d may be the N = 25 experiment, so reusing the record is legitimate | yes: not stated, and 25 pulses of 300 ms exceed the 4.2 s of Fig. 6c | none | — |
| C-09 | Threshold times fall monotonically over three runs | yes: ~0.1 mA drift, no rested control, one sequence | none | — |
| A-06 | No other vanadium oxide reflections are seen | yes: XRD misses amorphous material; V4+ 46% | none | — |
| B-02 | Sec. 3.3 states the fluctuations; the two levels never merge | partly | block answers with the size of the LRS scatter against the gap; confidence High to Medium | — |
| B-03, B-04 | The 2.5 V read is stated openly in Sec. 3.3 and Fig. 3c | yes: conclusions of non-volatility ignore it | none | — |
| B-05 | The slopes match the usual SCLC sequence | yes: no thickness, area or temperature dependence | none | — |
| C-01 | Current rises and falls as potentiation and depression should | yes | none | — |
| C-02 | The DC sweeps (Fig. 2) show reversible modulation | yes: the caption's claim concerns pulses, whose normalisation hides the offset | none | — |
| C-03 | Fig. 5a indicates I1 graphically | not before this phase | block and I-7 now say so; it places the within-pulse rise inside the index | — |
| C-04 | An exponential with a baseline is a single exponential; τ reproduces | no | verdict raised to Supported; severity Major to none | Fig. 5b (curve with its floor, adj. R² 0.99535): the decay and τ stand as written; the missing term in Eq. 3 is C-05 (Minor) |
| C-07 | Residuals at 30 s are ordered with N | yes: one trace each, no baseline, early values unordered | none | — |
| D-03 | The marked point is at 1 V in Fig. 8b | yes: smooth curve, no criterion | none | — |
| D-04 | The response is stronger after stronger injury, as sensitisation is | yes: no recovery; C-001 treats irreversible change as damage | none | — |
| D-06 | Dot and dash currents do not overlap | yes: they follow the applied voltages | none | — |
| D-07 | It is presented as a network using measured conductance | yes: stands as a simulation only | none | — |
| D-08 | "single" is a slip; Sec. 4.4 gives the right figures | yes: the conclusion as written is wrong | none | — |
| D-11 | Worded as potential | yes: the listed capabilities are partly not established | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 rated on caveats that leave the claim standing | Supported, none, Medium; counts and I-7 updated | group_C, synthesis, claims.json | C-04 | yes |
| 2 | "The paper does not define" I1 without noting Fig. 5a's guide | guide described; summary and I-7 updated | group_C, synthesis, claims.json | C-03 | no |
| 3 | C-08 noise wording; second digitisation not recorded | reworded and added | group_C | C-08 | no |
| 4 | Fig. 6g end value 13.40 | 13.43 mA; Fig. 6c guide at 4.4 s added | group_C | C-09 | no |
| 5 | B-02 did not mention the paper's own statement of fluctuations; I-4 range included the outlier | added; range 14.5 to 20.5 mA plus one point | group_B, synthesis, claims.json | B-02 | confidence only |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 and C-005 (what the titles of the paper's refs. [41] and [13] name; B-08, Cannot Evaluate); C-003 and C-004 (V 2p reference energies and XPS fitting practice; noted in A-02, Methods and the checklist, no verdict rests on them).
