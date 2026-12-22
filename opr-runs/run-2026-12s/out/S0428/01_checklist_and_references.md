# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (dropped: C-CONSISTENCY item 4 "separate measurements" kept; C-CONTROLS "protection against expectation" dropped, deterministic simulation; C-UNCERTAINTY "calibration" dropped, no instruments; C-STATISTICS "sample size" dropped).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given on fitted and derived values? | C-UNCERTAINTY | Figs. 4, 5, 7 |
| P-3 | Are there comparisons in which an effect should be absent, and alternatives tested? | C-CONTROLS | B, G |
| P-4 | Are processing steps (fits, blur, clustering) described and robust? | C-PROCESSING | Secs. II D-G |
| P-5 | Is evidence in proportion, and are conclusions matched to results? | C-EVIDENCE | abstract, Sec. IV |
| P-6 | Are values consistent across text, figures and models? | C-CONSISTENCY | Secs. III B-F |
| P-7 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-8 | Are analysis choices (representative cases, ranges shown) disclosed? | C-STATISTICS | Figs. 5, 6 |

Ad hoc items. Techniques: finite-difference micromagnetics, virtual magnetic imaging, unsupervised classification.

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-9 | Do states containing magnetization singularities survive mesh refinement? | Thiaville et al. 2003 [C-006] | type 2 |
| P-10 | Is local stability tested (perturbed restart, barrier, tight stopping criterion)? | unverified judgement | B |
| P-11 | Is a reduced (one-cell) model validated against the full model where they overlap? | unverified judgement | Sec. III D-F |
| P-12 | Are virtual images made at the resolution, noise and texture of the experiment they address? | Chen et al. 2020 resolution [C-001] | Sec. III G |
| P-13 | Do imaging signatures hold for other orientations of a degenerate state? | unverified judgement | Fig. 8 |
| P-14 | Does the number of clusters fall inside the range tested, and do labels match physical parameters? | unverified judgement | Fig. 6 |

## Part B: Reference triage

Record check by DOI (links embedded in the PDF) with verify_citations.py. Some lookups hit HTTP 429 (rate limit); those are background references and count as not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] Chen et al. 2020, Nanoscale | source of Ms, field, experimental radius; comparison | Secs. I, II, III F | matches | none found | high |
| [52] Wang et al. 2018 | ansatz; support for D trends | Secs. II D, III C | matches | none found | high |
| [20] Büttner et al. 2018 | ansatz; support for D trends | Secs. II D, III C | matches | none found | high |
| [27] Luo et al. 2023 | experimental Néel walls | Sec. I | matches | none found | medium |
| [58] Komineas et al. 2023 | depth-dependent Néel component | Sec. III B | matches | none found | medium |
| [30]-[33] | depth-twisted walls | Sec. I | matches | none found | low-medium |
| [43] Holt et al. 2025 | mag2exp method | Secs. II G, III G | matches | none found | medium |
| [53] Pathak et al. 2024 | classification method | Sec. II F | matches | none found | medium |
| [37] Heigl et al. 2021 | type 1/type 2 context | Sec. I | matches | none found | low |

Other references: background, low priority. Records with notices: [11] erratum (doi:10.1038/nnano.2017.165), [35] erratum (doi:10.1016/j.jmmm.2020.167526); both background. [40] (Hubert and Schäfer book) has no DOI: not checked. [57] is a footnote, not a source.

Incomplete or placeholder citations: none found.

Relevant work not cited: none that the review relies on.
