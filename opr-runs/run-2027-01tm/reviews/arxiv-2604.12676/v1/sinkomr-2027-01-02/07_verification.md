# Verification log

Done in a fresh context: yes
Web access: yes

The checker ran as a separate agent on the same model. It re-read the paper text and page images of Figs. 1, 3, 4 and 5 and the figure crop of Fig. 2, and searched the copies of the sources already downloaded in this run.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Moya et al. 2022 | full_text | error | other (wrong number attributed: wave vector given as about 0.19; source gives about 0.2) | patched in E-02; status corrected; verdict unchanged |

Valid: C-001, C-003 to C-012 (11 sources). "full_text" means the full text was opened and searched; passages were read, not every page. C-001, C-010, C-011 and C-012 had no quotation on file and were opened for it. C-011 is the arXiv copy of the paper's ref. [30], published as Nat. Commun. 17, 3162 (2026). Records: all 12 identifiers match (titles containing mathematical markup compared by hand). C-001's journal reference is correct.

Wording repaired without an error in the source: statements on protection outside the π region and on surface reconstructions that were tagged C-001 are now marked as reviewer inference (C-03, D-01, D-02); C-009 was noted to treat bound states only.

Paper references [28], [33], [35], [44]-[46] are mentioned as unopened and no verdict rests on their content, so they have no entry. The correction and erratum notices for [35] and [5] come from the Phase 1 record lookup and were not rechecked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | node at 0.65 eV; DNL1 at 0.52 eV | 0.65; 0.52 | Fig. 1(h): (1148−901)/190 px × 0.5 eV; Fig. 2(a): (407−239)/161 × 0.5 | yes; difference 0.13 eV |
| C-02, C-03 | θ steps at ±0.14, ±0.33, ±0.80 π/a | same | dashed lines at 323, 483, 549, 648, 714, 874 px; 342.5 px per π/a | yes |
| C-03 | S2 traced from about 0.4 | about 0.5 | innermost peak in Fig. 1(h): (265−165)/192 | no; corrected |
| E-02 | Q 0.40 ± 0.04 against 0.38 π/a | 0.39 (Fig. 4d), 0.41 (Fig. 4e) | 58/150 px; 74/179.5 px; 0.19 × 2 = 0.38 | yes |
| B-04 | S1 offset about 0.2 eV | 0.17 to 0.22 | measured bottom 0.14–0.18 eV, calculated about 0.03 eV above E_F | yes |
| D-08 | calculated S1 minimum about 0.1 eV shallower (EuAl4) | 0.09 | 0.40 − 0.31 eV, Fig. 5(b),(c) | yes |

## 3. Quotations

All 32 claim texts were compared with the paper by program: 29 exact, 1 as words only (F-04), 2 not found (D-03, E-01). The three were checked by hand and are verbatim; the differences are line-break hyphenation and symbols. A-01 was located at "p.3; abstract"; the sentence is on p.3 only, corrected. Source quotations in `citations.json` were matched against the source text.

## 4. Consistency

Verdicts, severities and confidences agreed between blocks and synthesis table before the changes below. `claims.json` was built from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The sentence reports literature; a topological Hall effect implies real-space topology | yes: the source allows non-coplanar textures | confidence lowered to Medium (ref. [28] unopened); severity kept | — |
| C-02 | The text itself says θ also jumps at 0.15 and 0.85 π/a because of DNL2 and DNL3 | no | verdict Contradicted → Partially Supported; severity Major → Minor; confidence Medium | p.5 bracketed note: the rule describes the step at DNL1, and Fig. 2(b) shows 0 → π there |
| C-03 | S2 adjoins DNL1 where θ = π; the change beyond 0.8 is due to DNL3 | partly | severity Major → Minor; confidence Medium | p.5 note and Fig. 2(b) (π for 0.33–0.80, which holds the S2 portion next to DNL1): S2's assignment rests on that portion; surface states may continue into θ = 0 |
| C-04 | Figs. 1(h),(i) and 3(e),(h) agree on the node; Fig. 2(a) is a bulk cut | partly | kept Major; reply added. Neither caption nor p.5 explains 0.52 against 0.65 eV, and only one line is shown | — |
| C-05 | Berry phase, slab calculation and ARPES together are the usual evidence | yes | kept | — |
| D-01 | p.6: surface states on two terminations show a bulk origin | yes: different bands are compared | kept | — |
| D-04 | Fig. 3(f) shows S3 without a marked enhancement and Fig. 3(h) calculates it; the caption discloses the enhancement | partly | severity Major → Minor | Fig. 3(f),(h) and caption (p.15): the state's presence stands; only its flatness needs a caveat |
| D-05 | Same dispersion and terminating point as S2 in calculation | yes: connecting part not observed (p.6) | kept Major; confidence High → Medium | — |
| D-08 | Data and slab calculation for both end members agree | yes: two compositions, weak S2, no EuAl4 invariant | kept | — |
| E-04 | p.7 refers to Supplemental Section 10 | yes | kept | — |
| E-05 | The comparison is in Supplemental Section 10 | yes | kept | — |
| F-01 | Each half has independent support | yes | kept | — |
| F-02 | "Tunable" refers to the termination dependence | yes: that comparison is not supplied and no strength is measured | kept Major; confidence High → Medium | — |
| F-04 | The sentences are outlook ("is predicted", "could") citing real predictions | partly | verdict Unsupported → Partially Supported; severity Major → Minor | p.7 hedged wording; p.8 conclusions do not rest on it, and the prediction exists for insulating-magnet/TI interfaces |

E-04 and E-05 are Cannot Evaluate because their evidence was not supplied; that is not a finding that they are wrong.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Paper's note on DNL2/DNL3 not weighed | C-02 re-judged; I-1 rewritten | group_C, 05_methods, 06_synthesis | C-02 | yes: Contradicted → Partially Supported (Major → Minor) |
| 2 | C-03 severity above the rubric test | lowered | group_C, 06_synthesis | C-03 | no (severity) |
| 3 | S2 range given as 0.4–1.0 | 0.5–1.0 | group_C | C-03 | no |
| 4 | D-04 severity above the rubric test | lowered; I-2 rewritten around D-05 | group_D, 06_synthesis | D-04 | no (severity) |
| 5 | F-04 verdict did not match its own narrower statement; outlook rated Major | re-judged; I-6 moved to minor points | group_F, ref_20, ref_21, 06_synthesis | F-04 | yes: Unsupported → Partially Supported (Major → Minor) |
| 6 | Confidence too high where a judgement or an unopened source enters | A-01, D-05, F-02 to Medium | group_A, group_D, group_F, 06_synthesis | A-01, D-05, F-02 | no |
| 7 | Moya 2022 wave vector | "about 0.2" | group_E | E-02 | no |
| 8 | Inferences tagged to C-001 | marked as inference | group_C, group_D | C-03, D-01, D-02 | no |
| 9 | B-04 omitted the paper's stated reason (2×1 not modelled) | added | group_B | B-04 | no |
| 10 | A-01 location | p.3 | 02_claims_registry, group_A | A-01 | no |
| 11 | Appendix B access notes; citation line | updated | 06_synthesis, citations.json, run.json | — | no |

Figure check: `figures/fig2_zak.png` shows Fig. 2(a),(b) complete with axes and labels; its synthesis caption was updated.

Final sweep: no source is marked removed, and the corrected statement of C-002 no longer appears.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
