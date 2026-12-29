# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-009 (9 sources). Records were looked up with `verify_citations.py`; 7 matched. C-005 and C-009 were flagged on year only: the C-005 reference lacked a year (added), and C-009 gives the journal year 2026 from the paper's reference list against the 2025 preprint (noted in the entry; the journal record was not looked up). All nine quotations were matched mechanically against the copies the review read. The statements attached to C-001 (up to about 90% with one phase from a pure s-band start), C-002 (100 µs quench; no passage on quasimomentum spread found), C-003 (0.87 rescaling of a theory time axis) and C-004 (curvature) were checked in those copies. No Critical or Major finding rests on an outside source.

## 2. Numbers

Recomputed with code written for this phase (plane waves, Eqs. 1, 2, B1, C1–C7), compared with the curve coordinates extracted from the vector graphics of Figs. 3(c), 4(c) and 6.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-04 | Fig. 4(c) curves match 1.33 × τhold, about 1 point rms; 12 points at τhold | 1.33; 0.5 point; 11.9 | scan of the time factor, 1.00–1.60, five curves over 0–22.5 µs | yes |
| 05 Topic 1 | Fig. 3(c) curves are the unscaled sequence | within 0.5 point; ×0.9 gives 8 points rms | (s,p,d) = (0.825, 0.128, 0.047) | yes |
| I-1, C-04 | Fpop 1.00, 0.96, 0.90, 0.73, 0.91 | 0.99, 0.95, 0.90, 0.72, 0.90 | Eq. 5, stated model against Fig. 4(c) points | rounded values corrected |
| C-03 | at 16 µs d 46%; at 20 µs d 47, f 32, g 12% | 46.9; 46.7, 32.1, 12.5 | stated model | yes |
| C-04 | 1/0.9 gives 0.84 at 16 µs; delay of 1–3 µs gives 0.79–0.90 | 0.83; 0.78–0.89 | time factor or offset | corrected |
| C-03 | s ≈ 115 or 1.4 × time fits data, rms about 5; stated 14 | s = 116: 5.4; 1.43: 5.6; stated 13.7 | scan against the Fig. 4(c) points | yes |
| C-02 | periods 67–110 µs; 20 µs well under one period | beat periods 19–94 µs; s returns near 50 µs | all pairs of the five levels, s = 80 | no: these were adjacent levels only; corrected |
| B-07 | ×0.9 model: rms about 4 points, Fpop ≥ 0.97 | 3.8; 0.979 | 13 data times | yes |
| B-03, B-06 | 51.3% p; ×1.11 and ×0.89 give 49.5 and 45.5% | 51.3; 49.5; 45.5 | Eq. B3 | yes |
| B-02 | [30,15,8.8,5,7.8] µs gives 57.6% p | 57.6 | Eq. B3 | yes |
| A-08 | Fig. 6 theory starts at 11.5 ER; Eq. B3 gives 11.6 | 11.5; 11.6 (three-band mixture: 12.4) | vector path; band means | yes |
| A-06 | zones about 73 µm wide, Δ ≈ 145 µm; free flight 97 µm | s zone 146 µm; 97.4 µm | Fig. 2 at 300 dpi; h t/(2md) | yes |

## 3. Quotations

All 36 claim texts were compared mechanically: 30 exact, 2 matching as words only (A-02, B-12), 4 not found (A-01, B-02, B-03, D-02). The four were checked by hand and differ only by line-break hyphenation, ligatures or superscripts. The claims behind the Major findings match exactly.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; `build_claims.py` reports no problems. C-02 confidence was changed from High to Medium in the block, synthesis table and `claims.json` together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (I-2) | p, d and f rise and fall as interference predicts, and level differences give periods down to 19 µs, so "oscillate" is fair over 4–20 µs | partly; the period argument was wrong | argument corrected and answered with evidence; confidence lowered; verdict and severity kept: s falls, g mostly rises, no band turns twice in the data, and a headline claim that stands only in narrower form is Major | — |
| C-03 (I-1) | the model reproduces p, then d, then f, which is what "consistent with" means | yes; the block gives this as the narrower form | none; Major, not Critical | — |
| C-04 (I-1) | the overlap panel follows from the plotted points and curves; the curves use a convention the text does not spell out | partly | answered with evidence: other readings tried, none reproduces the curves; Major kept, since the sentence claims agreement with the stated model | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 argued from periods of 67–110 µs, ignoring non-adjacent levels | rewritten: 19–94 µs beats, at most one turn per band in the data; suggested hold about 100 µs | group_C.md, 06_synthesis.md, claims.json | C-02 | no (confidence High to Medium) |
| 2 | Fpop and alternative-timing values slightly off | 0.99, 0.95, 0.90, 0.72, 0.90; 0.83; 0.78–0.89 | group_C.md, 06_synthesis.md | C-04 | no |
| 3 | `fig3c_overlay.png` was drawn from the Eq. B3 state, so its dashed lines did not follow the published curves as the caption said | redrawn from (0.825, 0.128, 0.047) for both curves; caption states it | figures/fig3c_overlay.png, 06_synthesis.md | B-08 | no |
| 4 | Readings of the parameters not recorded | added | 05_methods.md, group_C.md, 06_synthesis.md | C-04 | no |
| 5 | Verification line read partial although all nine sources are confirmed | set to all; year and journal notes added | 06_synthesis.md, run.json, citations.json | A-01, A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as preprints; the published versions were not opened.
