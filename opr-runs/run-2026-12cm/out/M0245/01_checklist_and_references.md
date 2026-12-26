# Checklist and reference triage

## Part A: Checklist

Techniques: KPFM, Raman mapping and spectroscopy, gold-assisted exfoliation with Au removal and transfer. Ad hoc items were written for all three. All core cards are kept.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | SI S6 |
| P-3 | Do values carry uncertainties? | C-UNCERTAINTY | Figs. 4f, S3-S6 |
| P-4 | Is calibration described (KPFM reference, Raman)? | C-UNCERTAINTY | SI S6 |
| P-5 | Are derived values (Raman ratio, strain) propagated? | C-UNCERTAINTY | Figs. 4f, 5d |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 4, 5 |
| P-7 | Randomization or blinding of sample grouping? | C-CONTROLS | Fig. 4 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Discussion |
| P-9 | Are processing steps (flattening, mosaics, fits) described? | C-PROCESSING | Figs. 1d, 2, S2, S7 |
| P-10 | Are raw data shown for headline results? | C-PROCESSING | Fig. 3b |
| P-11 | Is evidence proportionate to each claim? | C-EVIDENCE | abstract, conclusions |
| P-12 | Are there independent lines of evidence? | C-EVIDENCE | KPFM, Raman, LFM |
| P-13 | Do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-14 | Are values beyond established limits? | C-EVIDENCE | Figs. S3, S4 |
| P-15 | Are samples and values consistent throughout? | C-CONSISTENCY | text, SI |
| P-16 | Can quoted numbers be recomputed? | C-CONSISTENCY | Figs. S3, S4 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, S2 |
| P-18 | Do separately presented panels show different data? | C-CONSISTENCY | all images |
| P-19 | Are sample numbers and units of replication stated? | C-STATISTICS | Figs. 4, 5 |
| P-20 | Are effect sizes reported? | C-STATISTICS | Fig. 4f |
| P-21 | Are selection rules (representative images, pattern-free samples) stated? | C-STATISTICS | Figs. 1-4 |
| P-22 | Is the scatter in keeping with the measurement? | C-STATISTICS | Fig. 4f |
| P-23 | Is the domain contrast compared against 3R flakes exfoliated without Au? (benchmark: Liang et al. 2023, C-001) | ad hoc | Fig. 1, F-01 |
| P-24 | Are the KPFM steps consistent with per-interface polarization steps? (benchmark: Deb et al. 2022, C-006) | ad hoc | Figs. S3-S6 |
| P-25 | Are strain and doping separated using both A1 and E positions? (benchmark: Michail et al. 2016, C-010) | ad hoc | Figs. 3, 5d |
| P-26 | Is a doping origin excluded given A1 doping sensitivity? (benchmark: Chakraborty et al. 2012, C-002) | ad hoc | Fig. 3 |
| P-27 | Is Au surface condition (roughness, air exposure) controlled, as it sets MoS2-Au coupling? (benchmark: Velický et al. 2020, C-003) | ad hoc | Fig. 4, S9 |

## Part B: Reference triage

Record lookup by `verify_citations.py` on the 51 entries: 48 match, 2 differ in year, 1 has no identifier.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 39 (Liang 2023) | support for exfoliation-induced slip | Intro, Discussion | matches | high |
| 43 (Velický 2020) | sole support for A1 splitting assignment and monolayer probe | Raman section | matches | high |
| 47 (Ziewer 2025) | support for bottom-layer strain and decoupling | Intro, Discussion | matches | high |
| 49 (Michail 2024) | strain-release reading of peak shifts | Au-removal section | matches | high |
| 48 (Rodriguez 2022) | symmetry-forbidden modes on Au | Raman section | matches; a correction notice is on the record (notice not opened) | medium |
| 19 (Weston 2020) | triangular networks in twisted bilayers | Discussion | matches | medium |
| 37 (Hong 2025) | strain and domains in 3R bilayers | Intro | matches | medium |
| 40 (Yang 2024) | pinned domain walls | Intro | matches | medium |

Background, low priority (all others). Records that differ: [4] and [32] give Science Advances year 2026, the record says 2025. [16] has no identifier and was not checked. SI reference list: not checked.

Incomplete citations: [16] has no venue or identifier.

Relevant uncited work: none that is needed beyond what the paper cites; ref 39 itself reports domains in 3R-MoS2 exfoliated without Au, which the paper does not mention (C-001). Deb et al. 2022 on per-interface potential steps (C-006) would be a natural comparison for the KPFM values.
