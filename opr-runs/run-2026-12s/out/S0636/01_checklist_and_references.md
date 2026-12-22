# Phase 1: Checklist and reference triage

## Part A: Checklist

Ad hoc items were written for: low-temperature specific heat, magnetotransport, single-impurity Kondo analysis.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Figs. 3, 4, S3 |
| P-3 | Are values and specimens the same everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY 2 | pp. 5-7 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Do panels presented as the same quantity agree, and separate ones differ? | C-CONSISTENCY 4 | Figs. 2b, 3b, 3c, S5 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | La analogue |
| P-8 | Are ordinary alternatives tested? | C-CONTROLS 3 | interpretations |
| P-9 | Is evidence in proportion to the claim? | C-EVIDENCE 1, 2 | headline claims |
| P-10 | Are conclusions matched to results? | C-EVIDENCE 3 | abstract, summary |
| P-11 | Are any values beyond established limits? | C-EVIDENCE 4 | moments, entropy |
| P-12 | Is every processing step described? | C-PROCESSING 1, 2 | nuclear subtraction, R0 |
| P-13 | Do features survive processing choices? | C-PROCESSING 3 | fits |
| P-14 | Is the number of specimens stated? | C-STATISTICS 1 | all |
| P-15 | Are effect sizes given with uncertainties? | C-STATISTICS 2, C-UNCERTAINTY 1, 2 | gamma, A, fits |
| P-16 | Are analysis choices disclosed? | C-STATISTICS 3 | fit ranges, scaling |
| P-17 | Is the scatter in keeping with the noise? | C-STATISTICS 4 | Figs. 3c, 4 |
| P-18 | Is each instrument calibrated? | C-UNCERTAINTY 3 | R, C |
| P-19 | Is the theory curve compared with each observable the one the model gives for that observable? Benchmark: Hewson, Bauer, Koller, arXiv:cond-mat/0508465, Eqs. 5-6 | ad hoc (Kondo) | Figs. 3, 4 |
| P-20 | Is one Kondo-scale definition used throughout, with conversions? Benchmark: Costi, PRL 85, 1504 (2000) | ad hoc (Kondo) | pp. 5-7 |
| P-21 | Is absolute resistivity reported when its size is argued from? Benchmark: unverified judgement | ad hoc (transport) | pp. 3, 7 |
| P-22 | Are field and current directions given for an anisotropic crystal? Benchmark: unverified judgement | ad hoc (transport) | methods |
| P-23 | Is the nuclear term checked against the expected nuclear Schottky size and H^2 law? Benchmark: unverified judgement (textbook nuclear Zeeman formula) | ad hoc (specific heat) | Fig. S3 |

No core card was dropped.

## Part B: Reference triage

Record check by DOI lookup (scripts/verify_citations.py) unless stated. No notices were reported for the records that matched.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [31] Costi 2000 | theoretical basis of Fig. 3a, 3b | pp. 5-7 | matches | high |
| [32] Rajan 1982 | T_K definition | p5 | matches | high |
| [33] Schlottmann 1983 | theory curve of Fig. 4 | p7 | not checked | high |
| [13], [14]-[16] UBe13 transport | resemblance | p1 | [15] matches; [13] found as arXiv:cond-mat/0307420; [14], [16] not checked | medium |
| [20] Andraka 1994 | UBe13 intersite correlations | p1 | matches | medium |
| [8]/[17] Aronson 1989 | UBe13 coherence | p1 | matches | medium |
| [21] Shimizu 2025 | UBe13 unresolved | p1 | found by search (doi:10.1103/bxq6-tznr) | medium |
| [22], [23] CEF studies | CEF splitting scale | p2 | match | medium |
| [27], [28] | entropy estimate of T_K | p3 | match | medium |
| [29] Tripathi 2018 | power law near quantum critical point | p3 | matches | medium |
| Suppl. [1] Seidel 2020 | only prior report | p11 | matches | medium |

Background, low priority: [1]-[7], [9]-[12], [18], [19], [24]-[26], [30], [34], [35]. Lookups for [5] and [25] failed with HTTP 429; [2], [4], [6], [7], [24], [30], [34], [35] not checked. No mismatch or notice was found among those looked up.

Incomplete citations: none. [8] and [17] are the same paper; [11] and [18] are the same paper.

Relevant work not cited: Hewson, Bauer and Koller, arXiv:cond-mat/0508465, which gives the field dependence of the impurity specific-heat coefficient in the Kondo limit, the quantity the paper says it could not find.
