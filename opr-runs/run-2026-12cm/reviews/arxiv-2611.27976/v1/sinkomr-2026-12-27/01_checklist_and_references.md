# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: in-situ high-intensity absorption imaging; ensemble density profiles in an optical box trap; structure factor from in-situ fluctuations; extended Gross–Pitaevskii simulation. Ad hoc items were written for the first four (P-16 to P-20). No core card was dropped. There are no user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available and is the place stated? | C-AVAILABILITY | p. 11 |
| P-2 | Is the analysis code available or described well enough to rewrite? | C-AVAILABILITY | Methods |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Figs. 2–4, T, N |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Δ, χ, GP curves |
| P-5 | Is each instrument calibration described? | C-UNCERTAINTY | atom number, imaging, trap |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 2–4 |
| P-7 | Is there protection against expectation (selection of cuts, shots)? | C-CONTROLS | Methods |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | edge peak, fluctuations |
| P-9 | Is every processing step described? | C-PROCESSING | imaging, S(k), contrast |
| P-10 | Are unprocessed data shown, and do features survive processing choices? | C-PROCESSING | n0, cut, windows, fit ranges |
| P-11 | Is the evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE | rotonic attribution |
| P-12 | Do conclusions match results, and are values within established limits? | C-EVIDENCE | abstract, S(k) |
| P-13 | Are samples and values the same everywhere, and can numbers be recomputed? | C-CONSISTENCY | η, μ, Δ |
| P-14 | Do figures show what the text says, with separate data for separate measurements? | C-CONSISTENCY | Figs. 1–4 |
| P-15 | Are sample sizes, exclusions and effect sizes stated, and is scatter plausible? | C-STATISTICS | Figs. 2–4 |
| P-16 | Is the imaging noise (photon shot noise) measured and subtracted from S(k), and the transfer function calibrated? Benchmark: Hung et al. 2011 | ad hoc | Fig. 3, Fig. S1 |
| P-17 | Are imaging resolution and the conversion of high-intensity optical density to density stated? No verified benchmark: unverified judgement | ad hoc | Methods |
| P-18 | Is the wall shape at the atoms measured, since edge accumulation depends on wall steepness? Benchmark: Juhász et al. 2022 | ad hoc | Fig. 2 |
| P-19 | Is rotonic edge structure separated from the mean-field dipolar edge accumulation? Benchmark: Juhász et al. 2022 | ad hoc | Figs. 1, 2 |
| P-20 | Are simulation settings and sensitivity to atom number and wall shown? No verified benchmark: unverified judgement | ad hoc | Fig. 4, Fig. S2 |

## Part B: Reference triage

The 58 references with a DOI or arXiv identifier were checked in one run of `verify_citations.py`: all 58 records match, and no correction or retraction was reported. References [3], [12], [58], [59] have no identifier and were not checked; [49] is "See Methods".

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [9] Regge 1972 | theoretical basis; linear-response method | pp. 1, 4 | matches | high |
| [45] Juhász et al. 2022 | wall-width cut-off for the rotonic response | p. 1, Fig. 2 | matches | high |
| [46] Roccuzzo et al. 2022 | edge roton and droplet prediction | pp. 1, 4, 11 | matches | high |
| [44] Lu et al. 2010 | prior theory of box-trap density oscillations | p. 1 | matches | medium |
| [16] Wilson et al. 2008 | roton-related density oscillations | p. 1 | matches | medium |
| [13] Bisset et al. 2019 | static response and FDT | pp. 1, 2 | matches | medium |
| [48] Baillie and Blakie 2015 | 2D compressibility used in far field | pp. 1, 9 | matches | medium |
| [38] Hertkorn et al. 2021 | S(k) from fluctuations | pp. 1, 4 | matches | medium |
| [11] Dalfovo et al. 1995 | density-functional boundary theory | pp. 1, 2 | matches | low |
| [51] Patscheider et al. 2022 | scattering length | p. 1 | matches | low |
| [55]–[57] | critical-number shifts | p. 8 | matches | low |

Background, low priority, records match or not checked: [1]–[8], [10], [12], [14], [15], [17]–[37], [39]–[43], [47], [50], [52]–[54], [58]–[63].

**Placeholder citations:** none found.

**Relevant work not cited:** C.-L. Hung et al., New J. Phys. 13, 075019 (2011), on noise and imaging-response calibration for in-situ structure factors; a reader would expect it for the analysis of Fig. 3.
