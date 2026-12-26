# Verification log

Done in a fresh context: yes (a separate agent that had the skill, the phase files, the paper and the work folder, not the reasoning that produced the review)
Web access: yes (several publisher and repository hosts refused or blocked; recorded as not reached, no workaround tried)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 (use in A-04) | Liang et al. 2019, APEX | abstract | error | unsupported: the abstract reports a 5 nm layer after annealing, not thinning | patched in A-04 |
| C-011 (use in F-08) | Qu et al. 2023 | abstract | error | unsupported: "simulations disagree" does not follow; the abstract reports a gain at 0.5 nm and a fall with thickness | patched in F-08; verdict unchanged |
| C-002 (use in Methods Topic 2) | Jiang et al. 2018 | full_text | error | unsupported: independent bonds as the replication unit was attributed to the tutorial; no such statement found | now marked unverified judgement |
| C-014 | Li et al. 2026 | metadata | could not open | — | stays unverified; F-03 is arithmetic on the paper's value |
| C-015 | Liang et al. 2019, DRM | metadata | could not open | — | stays unverified (F-05 Cannot Evaluate) |
| C-018, C-019 | Matsumae et al. | metadata | could not open | — | only titles relied on |
| C-020 to C-025 | ref. 37 erratum; paper refs 38, 39, 40, 53, 57 | metadata | could not open (not opened) | — | cited in phases 1 and 3 without table entries; entries added as unverified; no finding rests on them |

Valid: C-001, C-002 (other uses), C-003 to C-008, C-009 (other uses), C-010, C-011 (other uses), C-012, C-013, C-017.

Checked how: record lookup on all entries (`verify_citations.py`). C-001 abstract re-read on the OSTI record and OpenAlex (quotation verbatim). C-002 passages re-read in the arXiv copy. Other sources: the statement was compared with the abstract text saved in Phase 4; pages not re-fetched. C-003 and C-004 abstracts do not contain the value 1.7 or the 104.8 eV feature, as the review says. A web search for an open copy of C-001 found none.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, E-01 | 14.3, 5.0, drop 9.3 ± 2.7 | 14.31, 4.98, 9.32 ± 2.65 | 1/G; 16.0 % and 26.7 % in quadrature | yes |
| I-2 table | 20, 24, 41 %; 28, 33, 57 % | same | t/κ over 9.32 and 6.67 | yes |
| I-2, E-01 (rows with t = 4.88 nm) | 52 %, 73 % | arithmetic right, input wrong | about 1 nm of the 4.88 nm remains, so it cannot all be removed | no: removed |
| I-4 | ratio shift about 3 % and 1.4 %; 8 m2 K GW−1 | same | Fig. 3a crop; 0.8e-6/100 | yes |
| C-04, C-05, F-03, F-05 | 2.87 ± 0.9; 16.0, 26.7 %; 1.51; 16.3, 5.7 | same | ratios and quadrature | yes |
| F-01, F-02 | >500; 158.7 (127–208) | same | 1/R | yes |
| D-08, I-1 | r 0.60, 0.41; scaled rms 0.17 vs 0.36 | same | rerun of `digit2.py` on the Fig. 4g,h crop | yes |

## 3. Quotations

All 43 claim texts run against the paper's text (`build_claims.py --paper`). Seven warnings: B-05, D-03, E-02, F-01, F-04 differ only by line-break hyphens; B-03 and C-01 by symbol extraction. All read as verbatim in the paper.

## 4. Consistency

`build_claims.py` and `validate_review.py` compare blocks, synthesis table and `claims.json`; `claims.json` was rebuilt after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Fig. S4 shows the feature | yes: not supplied | none | — |
| B-04 | maps and plasmon fit show Si–C mixing | yes | none | — |
| C-01, C-03 | inputs and sensitivities are in Figs. S6, S7 and Methods | yes: not available | none | — |
| D-06, D-11 | signal in Si is delocalized scattering or residual disorder | no | answered in I-1: does not explain the negative band at the Si peak | — |
| D-07, E-03 | simulations support bridging by thin interlayers | yes | none | — |
| D-08 | the sentence concerns α2, β2, γ2, all below 125 meV, where the reviewer's own fit is better | partly | severity lowered (Major to Minor) | p. 11, "these annealed interfacial features"; the identification of SiC-like modes is judged at D-07 and B-04, so no conclusion rests on the whole spectrum |
| E-01 | with the paper's κ range the share stays under half; the whole 4.88 nm is not removed | no | severity lowered (Major to Minor); 52 % and 73 % removed | p. 4, κ 1–2; p. 10, t ≈ 3.8 nm; conclusion "not solely a-Si" survives at central values |
| E-02 | the remainder must come from something, namely bridging | yes: a remainder does not name its cause | none | — |
| E-04 | 59–80 % of the drop is interfacial by the series decomposition, and the claim says only "likely" | no | verdict lowered (Unsupported to Partially Supported) | p. 12 decomposition and p. 4 κ range; holds for a large boundary share, not for its assignment to modes and bonding |
| E-05 | a design statement, not a measured limit | yes: no bound is derived | none | — |
| F-01 | "non-epitaxial" means bonded and transferred (Fig. 3b) | partly | answered in the F-01 block; narrower form already accepted | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 4.88 nm used as removable thickness; "20 % to over 70 %" | range 20–40 % central, up to about 60 % | group_E, synthesis | E-01 | severity Major to Minor |
| 2 | E-04 judged Unsupported although a large boundary share follows from the paper's inputs | Partially Supported | group_E, synthesis, claims.json | E-04 | yes (severity stays Major) |
| 3 | D-08 faulted for features the claim does not mention | qualified | group_D, synthesis, claims.json | D-08 | severity Major to Minor |
| 4 | C-009 cited for thinning | restated | group_A | A-04 | no |
| 5 | C-011 said to show disagreement | restated | group_F | F-08 | no |
| 6 | C-001 described as material grown on an interlayer; abstract does not say how made or whether measured | restated, limit added | group_F, synthesis, ref_Malakoutian, citations.json | F-01 | no |
| 7 | C-012 values called "far higher" than 200 | values given (275–350) | group_E | E-05 | no |
| 8 | C-002 cited for replication unit | marked unverified judgement | 05_methods | C-02, C-05 | no |
| 9 | six cited sources missing from the table | C-020 to C-025 added | citations.json, groups A, D, E, checklist, synthesis | — | no |
| 10 | figure crop showed unreadable axis labels on a black background | re-cropped from the Fig. 4 panel, caption adjusted | figures/fig4f_crop.png, synthesis | D-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the 133 MW m−2 K−1 and 16 nm literature values: F-03, F-05); C-015 (5.6 nm: F-05); C-018, C-019 (which refs are hydrophilic bonding, from titles: F-06); C-020 (existence of an erratum to ref. 37); C-021 to C-025 (background statements in A-01, A-07, D-10, E-06). No Critical finding and no Contradicted verdict exists. The Major finding on F-01 uses C-001 at abstract level.

No text addressed to a reviewer or AI system was seen in the paper text read.
