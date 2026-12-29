# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No citation has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

- Record lookup: DOI and arXiv records match for every entry with such an identifier (C-002 after its identifier was changed to the journal DOI; C-011 checked on its own). C-009 has no DOI in the table; its title and authors were confirmed with the Zenodo API.
- Quotations: C-002 to C-008 and C-010 were matched against the downloaded arXiv texts (C-002 after re-extraction, because two columns interleave); C-001 against the abstract in OpenAlex; C-009 against the deposit README; C-011 against arXiv:2209.05606v3.
- C-011 (the paper's Ref. [48]) is new: Phase 4 had recorded it as not obtained. A preprint exists and was read.
- Records of Refs. 25, 26, 39, 47, 51, 54 and 55 are mentioned in Phase 1 only as record checks; no statement rests on them, so they have no table entry.
- No text addressed to a reviewer or AI system was acted on.

## 2. Numbers

Own code, using the deposited works, temperatures and calibration files, and an exact Ornstein–Uhlenbeck simulation (10^6 trajectories, 800 steps).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, quench at r=11.96 | 0.37, 0.10 | 0.366, 0.100 | erf √(ln r/2(r−1)); erfc √(r ln r/2(r−1)) | yes |
| I-1, linear compression at 2 τR | 0.48 | 0.493 simulated, 0.478 measured | simulation; fraction of works below ½ ln r | no: 0.48 is the measured value; corrected |
| I-1, expansion at 2 τR | 0.24–0.29 | 0.237 and 0.291 simulated; 0.158 and 0.178 measured | as above | yes, as simulated values; now labelled |
| I-1, duration effect at r=12 | about 10 points | 9.4 (compression), 11.8 (expansion) | P(2 τR) − P(0.1 τR), linear | yes |
| I-2, excess at r=3.2 | 3.6–3.8 points | 3.4, 3.8 | data − simulation | nearly; corrected |
| I-2, excess at r=5.4–10.9 | 2–3.7 points | 1.9–3.7 | data − simulation | yes; lower end corrected |
| I-2, error bars | 0.5–1.2 points | 0.70–1.24 | binomial and threshold shift in quadrature | no; corrected to 0.7–1.2 |
| I-2, mean work below model | 8–16% | 7.7–15.5% | mean w / variance-equation mean − 1 | yes |
| I-2, with per-run ratios | 0.6–2.2 points | 0.7–2.2 | data and simulation at λf/λi of each run | nearly; corrected |
| I-2, one work-scale factor | removes excess | residual −0.7 to +0.5 point, rms about 0.4 | works scaled to model mean | yes |
| B-01 (Contradicted) | 23.4–23.6 °C, about 296.5 K | 23.4, 23.5, 23.6 °C | 34 temperature files; notebook uses T+273 | yes |
| B-03 | up to 7% | 7.0% | largest ratio mismatch over 136 runs | yes |
| B-04 | 125 of 136 | 125 of 136 | calibration term > binomial term | yes |
| C-03 | 0.561–0.611 | 0.561–0.611 | 18 compression runs at r≈2 | yes |
| C-06 | largest PF+PR 0.887; expansion max 0.33 | 0.887; 0.326 | matched runs | yes |
| D-04 | −1.1 ± 0.3 points | −1.13 ± 0.32 | weighted mean, five longest durations, r≈12 | yes |

## 3. Quotations

The claim check compared all 39 claim texts with the paper's plain-text extraction: 37 match exactly and 2 (A-02, A-03) match as words only because of symbols. Those two are not Major findings and are listed as not matched exactly; their wording agrees with the extracted text on reading.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (I-1), Major | The statement follows a comparison of two protocols "in this system"; a quench-and-hold is just the quench limit, not a useful protocol shape; Sec. V already says large changes need shaping near ΔF. | partly | answered with evidence; severity kept | — (the abstract does not limit "protocol shape" to the two tested, and a step held for τP has the same ends and duration) |
| C-09 (I-2), Major | "Agree" is qualitative; Sec. IV A treats three points as agreement at the larger amplitudes; with per-run ratios the excess is at most 2.2 points; Fig. 4(b) shows the data. | partly | answered in the block; severity kept | — (Sec. IV A speaks of the Fig. 3 runs; the paper uses its own ratios, with which six runs exceed 3 points; Secs. IV C and VI name only expansion) |

Re-rating on the rubric's tests alone: both are headline statements that stand only in a narrower form, so Major. For C-09 this is the weaker of the two: the excess is a few points and no other conclusion depends on it, but the sentence as written needs a further exception.

B-01 (Contradicted, Minor): the authors could call 293 K a nominal room temperature, as Ref. [48] does (T ≈ 293 K). The claim gives it as the value, and the deposited analysis uses 296.4–296.6 K; verdict and severity kept.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [48] recorded as not obtained | Preprint arXiv:2209.05606v3 read and added as C-011 | ref_48, citations.json, 01, 02, C-09 and C-10 blocks, 05, synthesis | C-09, C-10 | no |
| 2 | I-1 mixed a measured compression value with simulated expansion values | Model and measured values labelled | group_D, synthesis | D-03 | no |
| 3 | I-2 ranges and error bars slightly off | 3.4–3.8, 1.9–3.7, 0.7–1.2, 0.7–2.2 points | group_C, group_E, synthesis | C-09, E-02 | no |
| 4 | Compression excess attributed to the radiation-pressure calibration error, although it does not grow with amplitude | Origin stated as open; restricted to the scan-only runs | group_C, 05, synthesis | C-09 | no |
| 5 | C-002 reference year did not match its arXiv record | Journal reference and DOI given | citations.json, ref_50 | — | no |
| 6 | Source table in the synthesis repeated "et al." | Table rebuilt | synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the table. Ref. [37] was read only as an abstract; its quench formulas were re-derived (A-02) and the comparison with it is Cannot Evaluate (F-01).
