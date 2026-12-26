# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review files and the paper, not the reasoning behind them)
Web access: yes (registry lookups by script; sources re-read from the copies saved earlier in this run)

## 1. Sources

No source was found in error. Not opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wilkinson et al. 2016 (FAIR) | metadata | could not open (not attempted: checklist benchmark) | - | stays unverified |
| C-006 | JCGM 100:2008 | metadata | could not open (not attempted: checklist benchmark) | - | stays unverified |
| C-007 | Moore 1993, reference [3] | metadata | could not open | - | added to the table; no statement rests on it |

Valid: C-001, C-002, C-003, C-004 (4 sources). Their recorded quotations support the statements attached to them. C-003 was read as an abstract only and C-004 as arXiv:2506.21207v2.

Record lookup: C-003 to C-007 match. C-001 has no DOI; its identity was checked against the proceedings PDF. The DOI of C-002 has no registry record; authors, title, venue and pages were already checked against the PDF.

## 2. Numbers

The Contradicted verdict (A-04) was checked by a second route: the Fig. 1 traces were read from the vector paths of the PDF (axes from the tick marks), not from the rendered crop used earlier.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | plotted Δf starts at 180 Hz and follows Eqs. (1)-(2) | 180.0 Hz; largest departure from the model 0.04 Hz | vertices against 180 - 0.8 V(t)², V = 2a(1 - exp(-2π 32 t)) | yes |
| A-04 | 2a = 17.32 MV; -k(2a)² = 240 Hz | 17.319 MV; 239.96 Hz | 15 / (1 - exp(-2π × 0.32)); 0.8 × 17.319² | yes |
| A-04 | detuning integrates to 317° | 317.4° | 360 ∫ Δf dt, 0-10 ms | yes |
| A-04 | phase changes by about 535° | 533.3° (240 Hz model: 533.4°) | unwrapped vector trace, 0-10 ms | yes within reading error; text changed to 533° |
| A-04 | slope exceeds 360 Δf by 60 Hz everywhere | 59.5 to 60.3 Hz on all 30 segments | segment slope / 360 minus model Δf | yes; rms to the 240 Hz model 0.06°, to the 180 Hz model 116° |
| D-01 | mean f1/2 39.6 Hz | 39.57 Hz | mean of 1.3 GHz / (2 Q_L), C2-C8 | yes |
| D-02 | mean flattop 10.0 MV | 10.01 MV | 70.05 / 7 | yes |
| A-08 | 3 to 14 times narrower | 2.8 to 14.1 | 141 / 50, 141 / 10 | yes |
| A-09 | time constant 4.0 ms | 3.98 ms | 1 / (2π × 40) | yes |
| B-01 | +90 Hz = -k V² | 90 Hz | 0.9 × 10² | yes |

## 3. Quotations

All 27 claim texts were matched mechanically against the paper's text: 26 exact. D-03 was not matched because figure captions and a column break split the sentence; checked by hand, it is verbatim and correctly located (Detuning ILC results). No Critical or Major finding exists.

## 4. Consistency

`claims.json` was rebuilt from the registry and the verdict blocks. No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. Counts: 21 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate; 6 Minor.

## 5. Defence pass

No Critical or Major finding, so none is required. For the Contradicted verdict, the replies open to the authors were tested:

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | the non-smooth shape comes from the amplitude step (Fig. 1 caption) | yes, in the A-04 block: a step in drive amplitude leaves Δf continuous, so it cannot put a 60 Hz jump in the slope of its integral | none | — |
| A-04 | Φref is a drive phase with its own offset Φ0 | yes: a constant offset does not change the slope | none | — |
| A-04 | Fig. 1 is only an illustration and Eq. (4) is right | yes: severity is Minor and A-03 is Supported | none | — |

Severity re-rated on the rubric's tests: Minor (a figure correction after which every conclusion stands).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 check said [2] found that piezo feed-forward and integral control "were needed", and named only filling as the excitation | now as [2] reports it: outside disturbances and non-optimal filling; integral control, noise cancellation and custom feed-forward tables were used | 03_scrutiny/group_A.md | A-05 | no |
| 2 | A-01 did not say that the value of k in [5] is a simulation parameter | said so | 03_scrutiny/group_A.md | A-01 | no |
| 3 | phase change given as about 535° | about 533° (vector reading) | 03_scrutiny/group_A.md, 06_synthesis.md | A-04 | no |
| 4 | reference [3] had no entry in the citations table | added as C-007, unverified | citations.json, 06_synthesis.md | A-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 and C-006 (benchmarks behind the methods remarks on data availability and uncertainties); C-007 (none). [4] was read only as an abstract, so its ILC content stays unchecked (A-07, Cannot Evaluate).
