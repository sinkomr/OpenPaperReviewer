# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Record lookup on the citations table: 8 of 8 match (two references give no title to compare). C-001, C-003, C-006: the quotation was matched mechanically against the downloaded arXiv text, and the C-001 range and NARMA2 values were read there. C-004, C-005, C-007, C-008: the PMC page was fetched again through a fetch agent, which returned each quoted statement. C-002: abstract only, through OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01: τ1, τ2 change | 6%, 22% | 6.4%, 22% | 0.11/1.715; 2.4/10.7; levels labelled in Fig. 6D | yes |
| F-01: both lifetimes step with the LED | longer when off, shorter when on | same | expanded view of Fig. 6D against the illumination trace | yes |
| F-01: variance shares | τ1 33%, τ2 89%, C 53% | same | Fig. 6E | yes |
| F-02: offset against amplitudes | C about half of the τ2 amplitude | 0.46; 0.13 of total peak | 0.0091/0.02; 0.0091/0.07 (Fig. 6C) | yes; total-peak ratio added |
| C-07: R² against τmax | 0.96 at 10² s, 0.985 at 10³ s | same | Fig. S3A; linear ≈0.79, 0.85, 0.88 at 10, 10², 10³ s | yes; linear gain added |
| C-07: direct decoding | about 0.5 s, six decades at most | 5.7 decades | log10(5 × 100 ms / 1 µs) | yes |
| B-04: memory depth | 3.4 to 4.75 bits | 3.42 to 4.74 | Fig. 2F, 11 points | yes |
| D-02: NARMA2 points | 0.043 to 0.068 from 1 ms to 1 s | same | Fig. 4F | yes |
| D-01: baselines | 0.38, 0.20, 0.15, 0.05 | these are trimmed; untrimmed 0.42, 0.21, 0.17, 0.06 | simulation rerun, also at several lengths and seeds; u on [0, 1] diverges | corrected |
| D-03: ratio to ref 24 | about six times | 5.9 | 0.043/0.0073 | yes |
| G-02, G-03: ranges | 4.7 and about 4.3 decades | 4.70; 4.30 | log10(50 ms/1 µs); 9 − 4.70 | yes (the source words it "four orders") |
| E-01: confusion matrix | 336 of 400 | 336 | diagonal of Fig. 5D | yes |
| E-05: optical time per clip | 16 × ~2.7 ms | 43.7 ms | 16 × (2 × 162 + 10 × (79 + 162)) µs | yes |
| A-03: mirror overshoot | about 0.7% | about 0.7% | Fig. S5C, full drive | yes |

## 3. Quotations

All 35 claim texts were matched mechanically. 33 matched exactly. C-04 matched as words only (a page number falls inside the sentence). B-03 was not found mechanically because of a line-break hyphen ("trap-" / "and"); checked by hand, verbatim, §2.2 p. 6. Both are Minor findings.

## 4. Consistency

Before correction, no verdict, severity or confidence differed between blocks, synthesis and `claims.json`. `claims.json` was rebuilt from the corrected blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The held-out XGBoost points lie on the diagonal; the dark state has no signal and the 2 µs cut is stated | no | verdict lowered to Supported (from Partially Supported, Major) | Fig. 3D and §2.3 p. 8 (chronological split), §4.5 (restriction stated): the description holds for the run tested, and a missing error value leaves the conclusion standing |
| C-02 | Trees beat the quadratic model on held-out data | yes | none | — |
| C-07 | Fig. S3 gains at every decade, also for the linear model; lifetimes keep drifting for minutes after switches | partly | answered with evidence; reasoning on the increments corrected; kept Major (no held-out or direct long-delay test) | — |
| D-02 | Trimming is stated in §4.6 and on the figure | yes: the abstract and conclusions do not carry it | none | — |
| E-04 | Without memory the read windows would be identical, so the margin must come from the reservoir | no | verdict lowered to Supported (from Partially Supported, Major) | §2.5 p. 12, §4.7 and Fig. 5B (constant-on read windows), Fig. S5 (instrument term about 0.7%), Fig. 5E (baseline encoding below the reference): the margin is not an artefact of extra features |
| E-05 | The optical step takes 44 ms per 1 s clip | partly | verdict lowered to Partially Supported (from Unsupported); severity lowered to Minor | §4.7 and Fig. 5B: optical processing keeps pace, so "can be used for real-time computation" stands with a latency caveat |
| F-01 | τ1 moves far less (6%) and is "largely insensitive" | yes | none; the figure shows the step | — |
| F-02 | The offset is small against the overall amplitude, and τ2 keeps evolving | partly | answered with evidence (total-peak ratio added); kept Major | — |
| F-03 | The wording is hedged ("points to") | yes: it rests on F-01 and F-02 | none | — |
| G-01 | The processes are established in the literature cited | yes: not tested in this sample | none | — |
| G-02, G-03 | The cited source itself gives four orders for its range | yes: the definitions differ | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 rated Major for a missing error value and a stated restriction | Supported | group_C, 06 | C-01 | yes |
| 2 | E-04 assumed a memoryless expansion could supply the margin; the read-window design rules this out | Supported; argument removed from issues, summary and methods | group_E, 05, 06 | E-04 | yes |
| 3 | E-05 did not weigh the stated timings | Partially Supported, Minor | group_E, 06 | E-05 | yes |
| 4 | Simulated baselines quoted without saying they were 1%-trimmed | Both values given | group_D, 06 | D-01 | no |
| 5 | C-07 called the Fig. S3 increments weak evidence without weighing the linear-model gain | Reasoning revised | group_C, 06 | C-07 | no |
| 6 | F-02 compared the offset only with the τ2 amplitude | Total-peak ratio added | group_F, 06 | F-02 | no |
| 7 | Literature lines implied what unopened references report | Reworded as what the paper cites them for | group_C, group_F, group_G | C-07, F-03, G-01 | no |
| 8 | "No control without the material" overstated the gap for the benchmarks | Reworded as a recommended addition | 05, 06 | B-04, E-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-002 was read as an abstract only. The paper's references that the review only names (15, 30, 31, 35-37) were not opened, and one remark on trap filling in F-02 is marked as unverified recall; no verdict rests on them.
