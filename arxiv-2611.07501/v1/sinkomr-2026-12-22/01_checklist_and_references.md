# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: magnetotransport (Hall), ARPES, HAADF-STEM, PLD. Ad hoc items written for Hall/AHE, ARPES and interface charge transfer.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | p.13 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do quantities carry uncertainties, propagated? | C-UNCERTAINTY | Figs. 2-4 |
| P-4 | Are calibration and geometry (thickness) described? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 2, 4 |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS | mechanism |
| P-7 | Is each processing step (antisymmetrization, OHE subtraction, fits) described? | C-PROCESSING | Figs. 2-4 |
| P-8 | Do features survive reasonable processing choices? | C-PROCESSING | OHE, ARPES fits |
| P-9 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE | doping/AHE |
| P-10 | Do independent lines of evidence support each headline claim? | C-EVIDENCE | headline |
| P-11 | Are conclusions matched to results? | C-EVIDENCE | abstract, Sec. 3 |
| P-12 | Are samples and values consistent everywhere? | C-CONSISTENCY | all |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | sigma, e/Ir |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-15 | Is the number of independent samples stated? | C-STATISTICS | all |
| P-16 | Does scaling analysis span a wide enough sigma_xx range and test competing exponents? (benchmark: Nagaosa et al. 2010, C-001) | ad hoc, AHE | Figs. 2d, 4g |
| P-17 | Is the carrier sign/density change verified on the transport samples themselves? (benchmark: Jaiswal et al. 2022, C-002) | ad hoc, charge transfer | Sec. 2 |
| P-18 | Is magnetism of the proximity layer measured? (benchmark: unverified judgement) | ad hoc, AHE | p.9 |
| P-19 | Are kF and band filling extracted with pocket counting, layer number and fit uncertainty stated? (unverified judgement) | ad hoc, ARPES | Fig. 3 |

Card items dropped: separate-data check (checked visually, no duplication seen); protection against expectation (not applicable to this design).

## Part B: Reference triage

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 22 Jaiswal 2022 | prior AHE in SIO heterostructures (includes this LS stack) | p.3 | matches | high |
| 28 Rom 2023 | theory support for mechanism | p.3, p.9 | matches | high |
| 29 Rom 2025 | theory on charge transfer | p.3 | matches (10.1103/PhysRevMaterials.9.035003, confirmed by title) | high |
| 30 Nagaosa 2010 | basis of intrinsic/extrinsic argument | p.7 | matches | high |
| 24 Jaiswal 2024 | gating evidence | p.3 | DOI 10.1002/adfm.202308346 | medium |
| 31-33 | SrO termination of SRO | p.7 | 31, 32 match; 33 has an erratum (10.1103/lf4k-zt7n), not read | medium |
| 36 Sohn 2021 | monolayer SRO | p.9 | matches | medium |
| 34, 35 | ARPES band assignment and doping sensitivity | p.8 | 35 matches; 34 found, lookup rate-limited in one pass | medium |

Background, low priority (references 1-21, 23, 25-27): records that resolved show no mismatch; 6 carries an erratum and 13 a correction (background only); several lookups were rate-limited and are not checked (2, 3, 7, 8, 15, 19, 20, 21, 24, 26).

Incomplete citations: none found. Relevant uncited work: arXiv:2603.25514 (Jaiswal et al. 2026, charge transfer in SIO/LaCoO3 superlattices), which bears directly on the transfer direction (C-005).
