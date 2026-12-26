# 01 Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Does each headline quantity carry an uncertainty, with its origin? | C-UNCERTAINTY | alpha, ncluster, <s> |
| P-3 | Are uncertainties carried into fitted exponents, including fit assumptions? | C-UNCERTAINTY | Figs. 1, 2, 5 |
| P-4 | Are image scale and particle size calibrated and stated? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | disks vs crosses; mu_r 0 vs 1 |
| P-6 | Is each headline interpretation tested against ordinary alternatives by measurement? | C-CONTROLS | p. 4-6 |
| P-7 | Are processing steps (tracking, fits, cluster removal, binning) repeatable? | C-PROCESSING | Methods |
| P-8 | Do the results survive other processing choices (fit form, data split)? | C-PROCESSING | Figs. 2, 4 |
| P-9 | Is evidence proportional to "show" and "organizing principle"? | C-EVIDENCE | abstract |
| P-10 | Is each headline supported by independent lines of evidence? | C-EVIDENCE | abstract |
| P-11 | Do conclusions match results without going further? | C-EVIDENCE | conclusion |
| P-12 | Are samples and values the same everywhere? | C-CONSISTENCY | Methods, videos, figures |
| P-13 | Can quoted numbers be recomputed? | C-CONSISTENCY | alpha, error bars |
| P-14 | Do figures show what text says? | C-CONSISTENCY | all |
| P-15 | Are sample sizes and the unit of replication stated? | C-STATISTICS | experiments, bins |
| P-16 | Are selection and exclusion rules disclosed? | C-STATISTICS | Fig. 4b, disk omission |
| P-17 | Is the scatter what the measurement should give? | C-STATISTICS | Figs. 1, 4 |
| P-18 | Is <s> from a steady, constant-probability process with no start-up transient? | ad hoc (avalanche statistics; benchmark C-001) | experiments, MD |
| P-19 | Is an exponent in exp[b(w/d)^alpha] fitted with its prefactor free and over a wide enough range? | ad hoc (avalanche statistics; benchmark C-001) | Figs. 1, 2 |
| P-20 | Is the rigidity algorithm used within its range of validity (dimension, constraint type, genericity)? | ad hoc (rigidity analysis; benchmark C-002) | Methods |
| P-21 | Are contact mobilization states used in constraint counting those of the simulated contacts? | ad hoc (rigidity analysis; benchmark C-003) | pebble game |

C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY and C-STATISTICS all apply; no card was dropped. Randomisation and blinding (C-CONTROLS 2) do not plainly apply. Ad hoc items were written for avalanche-statistics analysis and combinatorial rigidity analysis; microfluidic fabrication and the two simulation schemes got none.

## Part B: Reference triage

DOIs were taken from the PDF's links and checked with verify_citations.py: 48 records, 46 match, 2 flagged. [9] is flagged on year (cited 2016, record 2017) and [23] on first author (accent spelling); neither is a wrong work. No correction or retraction notice was reported. [11] (a book, no DOI) was not checked.

| Ref | Role | Cited for | Record | Priority |
|---|---|---|---|---|
| [26] Thomas & Durian | theoretical basis; comparison | microstate model, 3D n^3 | matches | high |
| [28] Goldberg et al. | data in Fig. 1e; support | breakdown for polygons | matches | high |
| [30] Gella et al. | data in Fig. 1e | circular baseline | matches | medium |
| [29] Ashour et al. | support | breakdown for rods | matches | medium |
| [49] Chubynsky & Thorpe | sole support | pebble game restricted to 2D | matches | high (outside claim) |
| [42] Shundyak et al. | theoretical basis | generalized isostaticity | matches | high |
| [21] Hoggarth et al. | support | stabilizing region | matches | medium |
| [17] Janda et al. | support | exponential law | matches | medium |
| [27] Montero et al. | support | 3D scaling | matches | medium |
| [39] To et al. | support | arch cutoff | matches | low |
| [43], [44], [45]-[48] | method basis | pebble game | match | medium |

Background, low priority, records matching apart from the two flags above: [1]-[10], [12]-[16], [18]-[20], [22]-[25], [31]-[38], [40], [41]; [11] not checked.

**Incomplete citations:** Methods has its own numbered list, so the same number means different works in main text and Methods.

**Uncited relevant work:** none named; two searches found no earlier rigidity-based account of the clogging law.
