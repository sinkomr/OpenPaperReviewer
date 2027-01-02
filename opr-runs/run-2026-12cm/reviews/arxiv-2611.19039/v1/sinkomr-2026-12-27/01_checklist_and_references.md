# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal growth and characterization; Hall and Nernst/Seebeck transport; DFT Berry-curvature transport; ML-assisted screening; device estimate. Ad hoc items are written for transverse transport, DFT αxy, screening and the device estimate. Benchmarks marked "unverified judgement" are from general physics and not from an opened source.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | transport, DFT, screening |
| P-3 | Do measured and derived values carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Are thermometry and geometry calibration described? | C-UNCERTAINTY | Methods p. 11 |
| P-5 | Are raw voltages and the antisymmetrization shown? | C-PROCESSING | Fig. 2 |
| P-6 | Do extrapolations and conversions survive other choices? | C-PROCESSING | Fig. 3 |
| P-7 | Are values and samples the same everywhere? | C-CONSISTENCY | whole paper |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | αxy, device |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4, ED 4–6 |
| P-10 | Is there a control or null comparison? | C-CONTROLS | ANE sign change |
| P-11 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism |
| P-12 | How many independent specimens? | C-STATISTICS | transport |
| P-13 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | headline claims |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-15 | Is any value beyond established or physical limits? | C-EVIDENCE | device estimate |
| P-16 | Is Sxy separated from the σxy·Sxx term before assigning mechanism? (benchmark: Liu et al., arXiv:2303.08715) | ad hoc | Figs. 2, 3 |
| P-17 | Is intrinsic AHC separated from extrinsic by σxx scaling? (benchmark: Nagaosa et al. 2010, arXiv:0904.4154, opened in Phase 7) | ad hoc | Fig. 3 |
| P-18 | Is the Fermi-level placement fixed by an independent probe and consistent with composition? (benchmark: Slater-Pauling rule as used in Barth et al., arXiv:0907.3562) | ad hoc | Fig. 3 |
| P-19 | Does a screening claim about a property compute that property? (unverified judgement) | ad hoc | Fig. 1e, Table S1 |
| P-20 | Does a device estimate use measured inputs and a feasible heat flux? (unverified judgement) | ad hoc | ED Fig. 7 |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

Record checks were run with `verify_citations.py`. DOIs not printed by the paper were supplied by this review; two of my first guesses (refs 11, 15) were wrong and the works were then found on Crossref with matching titles.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 18 Noguchi 2024 | basis of the ≥100 meV statement; prior bipolar ANE | p. 3, p. 10 | matches | none | high |
| 28 Chang 2016 | Weyl nodes in Co2TiX; method of growth citation | pp. 3, 5 | matches | none | high |
| 30 Barth 2011 | basis for Co2TiGe topology/transport | p. 6 | matches | none | high |
| 9 Sakai 2020 | example of screening; Fe3Ga | p. 2 and S6 | matches | author correction (doi:10.1038/s41586-020-2584-2) | medium |
| 17 Pu 2008 | Mott relation | p. 3 | matches | none | medium |
| 26 Regnault 2022 | flat-band database | pp. 4, 35 | matches | correction (doi:10.1038/s41586-022-05065-6) | medium |
| 16, 20, 21 | theory basis | pp. 3, 6 | 16 not checked (book, no DOI); 20, 21 match | none | low |

Background, low priority, records match: 1, 2, 3, 5, 6, 7, 8, 10, 12, 13, 14, 19, 22, 23, 24, 25, 27, 29, 32, 33, 34, 43. Refs 11 and 15 match on Crossref (doi:10.1080/14686996.2025.2554047; doi:10.1038/s41524-020-0342-5). Not checked (no identifier looked up): 4, 16, 31, 35–42, 44.

Incomplete citations: the supplement's "Extended Data Note 7" has no note of that title.

Relevant work not cited:
- Liu et al., arXiv:2303.08715: ANE sign change in Ni-doped Co3Sn2S2 at a small chemical-potential shift.
- Roy et al., arXiv:2008.04837: measured anomalous Hall effect of Co2TiGe.
- Xu et al., arXiv:2605.29297 (preprint): temperature-driven bipolar ANE in YCo3.
- Hu et al., Phys. Rev. Applied 10, 044037 (2018): measured ANE in Co2TiSn films.
