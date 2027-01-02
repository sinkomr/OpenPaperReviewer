# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: STM topography (ad hoc items P-14 to P-17), DFT structural relaxation and charge analysis (P-18 to P-21). Core items dropped: C-CONTROLS 2 blinding as a requirement (kept as part of P-6).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available and identified? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis code or procedure sufficient? | C-AVAILABILITY | SI S1 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | heights, fractions |
| P-4 | Are instrument calibrations described? | C-UNCERTAINTY | STM z, lateral |
| P-5 | Is there a control where disorder should be absent? | C-CONTROLS | ZrTe5 on other support |
| P-6 | Are examples chosen by a stated rule, and alternatives tested by measurement? | C-CONTROLS | oxidation, damage |
| P-7 | Is processing (levelling, FFT) described? | C-PROCESSING | Figs. 1, 2, S6 |
| P-8 | Does evidence match claim size; independent methods? | C-EVIDENCE | headline claims |
| P-9 | Do abstract and conclusions match results? | C-EVIDENCE | abstract |
| P-10 | Same samples and values everywhere? | C-CONSISTENCY | text, SI, data |
| P-11 | Can numbers be recomputed? | C-CONSISTENCY | energies, charges |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Fig. 3b |
| P-13 | Sample size and unit of replication stated? | C-STATISTICS | "tens of samples" |
| P-14 | Is layer number fixed independently of one STM height? | ad hoc; benchmark unverified judgement | SI S3 |
| P-15 | Are apparent heights compared with tunnelling-matrix-element expectations (current depends on local density of states)? | ad hoc; C-027 | SI S3 |
| P-16 | Are FFT peaks shown above the noise? | ad hoc; unverified judgement | Fig. 2c |
| P-17 | Are tip-induced changes excluded (bias, current dependence)? | ad hoc; unverified judgement | Figs. 1, 2 |
| P-18 | Is the reference (gold-free) structure the same for figures and numbers, and stable? | ad hoc; unverified judgement | Fig. 3b, SI S1 |
| P-19 | Are several registries or starting geometries tested? | ad hoc; unverified judgement | Methods |
| P-20 | Is the adhesion compared with published values at a comparable level of theory? | ad hoc; C-001 | p. 8 |
| P-21 | Is an electronic-structure claim backed by a band-structure calculation or spectroscopy? | ad hoc; C-004 | p. 8 |

## B. Reference triage

Record lookups were run with `verify_citations.py` on all references with identifiers.

| Ref | Role | Record | Notices | Priority |
|---|---|---|---|---|
| 11 Huang 2020 | main support: gold exfoliation, tellurides, MoS2 ratio | matches | author correction (affiliations only, C-026) | high |
| 10 Velický 2018 | support: same | matches | none found | high |
| 3 Tajkov 2022 | sole support: thick flakes crystalline | not checked by script (no identifier); found by search | none found | high |
| 1 Weng 2014 | basis: QSH prediction, Te sites | matches | none found | high |
| 21 Andon 1971, 32 Johnson 1985 | numbers for thermochemistry argument | matches | none found | medium |
| 7 Zhuo 2022, 8 Xu 2024 | support: alternative monolayer routes | 8 matches; 7 no identifier | none found | medium |
| 15–19 | support: S < Se < Te on gold | match | none found | medium |
| 22–25 | support: Te–Au hybridisation, interaction beyond vdW | match | none found | medium |
| 2, 4, 28 | numbers and method background | match | none found | low |
| 38 Martin 2020 | method habit | DOI as printed (…555562) not found; the book is doi:10.1017/9781108555586 | none found | low |

Background, low priority, record matching where an identifier was given: 5, 6, 12, 13, 14, 20, 27, 29–31, 33–37. Refs 9 and 26 have no identifier (not checked).

Incomplete citations in the text: none found. Relevant work not cited: an earlier arXiv preprint by overlapping authors, arXiv:2311.04721v1, which reports the same disorder observation and calculation (C-022); Ref. 11 is cited but its ZrTe5-on-Au(111) entry is not mentioned (C-001).
