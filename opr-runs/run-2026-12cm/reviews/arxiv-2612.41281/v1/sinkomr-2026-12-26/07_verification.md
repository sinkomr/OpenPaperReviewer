# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | JCGM 100:2008 | full_text (sec. 7) | error | unsupported | statement narrowed in 05_methods.md; status corrected |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records: all six match the lookup of `verify_citations.py`. The recorded quotations of C-001 to C-005 were found in the preprint texts read in Phase 4; the C-001 passages on zero strain, the 2 K rise and time-reversal parity were re-read. Published versions were not opened. No statement in the review rests on a recalled source; a Phase 1 sentence saying what unopened refs. [20, 21, 41–45] support was reworded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | 0.591 ± 0.023 K, χ² 11 | 0.594 ± 0.023 K, χ² 11.4 | inverse-variance mean of the 12 digitized values | yes |
| C-02 | 0.577 ± 0.024 K, 5σ | 0.578 ± 0.024 K, 5.5σ | (0.594 − 0.34)/√(0.023² + 0.04²) | yes |
| C-01 | slope 0.03 ± 0.02 K/decade | 0.034 ± 0.022 | weighted line in log10 τ | yes |
| C-06, I-3 | 4.5σ, about 3σ | 4.48, 3.16 | 0.19/√(0.03² + 0.03²); 0.19/√(0.052² + 0.03²) | yes |
| C-06 (added) | about 2σ | 2.18 | 0.19/√(0.052² + 0.07²) | yes |
| A-05 | 0.43–0.64 K; 0.38–0.47 K | 0.43–0.64; 0.38–0.47 | two erf steps, a = 0.15–0.25 | yes |
| D-03 | Δedge 0.15–0.61 K, W 0.45–1.01 K for δT 0.3–5 K | Δedge 0.16–0.62, W 0.45–1.01 | Fig. 1(d) fit redigitized from the PDF vectors; derivative edge 107.02 K | yes |
| D-03, I-1 | Δedge below 0.7 K up to 11 K | 0.64–0.79 K at 11 K | three continuations below 102 K | no, corrected |
| D-04 | 30 % loss changes W < 0.02 K for δT ≥ 2 K | < 0.01 K | same reconstruction | yes |
| E-04 | 29 %, 0.07 K, 0.037 K, L0/ξ 16–199 | 29 %, 0.073 K, 0.037 K, 16–199 | Eq. (6), t* = (L0/ξ)² τm/2 | yes |

Figure images checked: the error bars of Fig. 2(e) at 50 ps, 700 ps and 1 ns (about ±0.07, ±0.05, ±0.07 K, so C-03 stands), and the invisible fluence-point bars of Fig. 3(c).

Noted, not judged: the Methods say that normalizing the integral of the −2 ps signal to one at 100.5 K "fixes κ". That integral also scales with the unknown pump-on/off temperature difference, so as written it does not obviously fix the absolute scale behind the 16 % and 4 % values (B-03, A-06, D-04). Supplementary Note 7 may resolve this. No verdict was changed on it.

## 3. Quotations

All 33 claim texts were matched against the paper's text: 31 exact. E-03 (a page number falls inside the sentence) and C-06 (a figure page splits it) were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table agrees with the blocks after the A-05 change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The differential pre-pulse offset is part of δT in Eq. (4), fixed by the measured displacement; the −2 ps edge is narrow | no | verdict lowered (Unsupported to Partially Supported), severity lowered (Major to Minor) | p. 4 ("matching the measured displacement fixes the predicted width without a fit"), Methods Eq. (4) p. 9, Fig. 2(c,e): W = g(Δedge) holds with the offset included, and the estimate at the 1 ns separation (≤ 0.47 K) cannot produce 0.68 K, so no conclusion changes |
| F-01, F-03 | 0.68 K against 0.46 K for heating (p. 4) | partly | answered with evidence; I-2 rewritten around the shift-broadening point | — |
| F-02 | Persistence is measured directly (Fig. 2(e)) | yes (C-01) | none; the preparation dependence still rests on C-06 | — |
| C-05 | "overall", non-monotonicity stated (p. 5) | partly | answered with evidence | — |
| C-06 | 4.5σ on quoted errors, fits differ (Fig. 3(a)) | partly | answered with evidence | — |
| E-01 | Alternatives and unresolved texture are stated (pp. 6–7) | partly | answered: pp. 2 and 4 claim the width separates domains from slowing. A judgement an expert could weigh as Minor | — |
| D-02, D-03, D-04, D-05, D-08, D-09 | The predictions are in the supplement | yes (not posted) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 rated without the paper's displacement matching | Unsupported/Major to Partially Supported/Minor | group_A, 05_methods, 06_synthesis | A-05 | yes |
| 2 | I-2 rested mainly on the pre-pulse component | rewritten; blocks of F-01, F-02, F-03 updated | 06_synthesis, group_F | F-01, F-02, F-03 | no |
| 3 | "below 0.7 K up to 11 K" depended on the continuation | 0.64–0.79 K stated | group_D, 06_synthesis | D-03 | no |
| 4 | C-006 cited for more than it says | statement narrowed | 05_methods, citations.json | — | no |
| 5 | Synthesis reported a web search for prior work that no phase file records | replaced by "not assessed" | 06_synthesis | — | no |
| 6 | Unopened refs. described as supporting an argument | reworded | 01_checklist_and_references | — | no |
| 7 | Replies to the authors' defence missing from blocks | added | group_C, group_E, group_F | C-05, C-06, E-01, F-01 | no |
| 8 | Absolute calibration κ not fixed by the Methods as written (noted during Phase 7); added afterwards by the main review context, not re-checked in a fresh one | caveat added; verdicts unchanged | group_A, group_B, 05_methods, 06_synthesis | A-06, B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The five papers were read as arXiv preprints.
