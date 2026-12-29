# Checklist and reference triage

## Part A: Checklist

Techniques: three-terminal differential conductance spectroscopy; BTK/heating modelling; in-situ stencil nanofabrication. Ad hoc items were written for the first two.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code deposited and described? | C-AVAILABILITY | p.6 |
| P-2 | Is the analysis (fits, model) reproducible from the text? | C-AVAILABILITY | pp.4-7, 14-15 |
| P-3 | Are samples and values consistent throughout? | C-CONSISTENCY | all |
| P-4 | Do derived numbers and equations recompute? | C-CONSISTENCY | pp.4-7 |
| P-5 | Do figures show what the text says, with units? | C-CONSISTENCY | Figs. 1-4, S1-S8 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. S3, S4 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | NNLC, cross-heating |
| P-8 | Blinding or pre-fixed analysis? | C-CONTROLS | all |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | ellipses, NNLC, nonlocal |
| P-10 | Is processing described and are raw data available? | C-PROCESSING | maps, Fig. 4 |
| P-11 | Do features survive processing and colour-scale choices? | C-PROCESSING | Fig. 4 |
| P-12 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE | long-range CAR/ECT |
| P-13 | Are there independent lines of evidence? | C-EVIDENCE | headline claims |
| P-14 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-15 | Any value beyond established limits? | C-EVIDENCE | coherence length, 10 µm |
| P-16 | How many independent devices? | C-STATISTICS | all |
| P-17 | Are effect sizes given with uncertainty or noise? | C-STATISTICS | NNLC, γ, α |
| P-18 | Is scatter consistent with the measurement? | C-STATISTICS | line cuts, maps |
| P-19 | Do quantities carry uncertainties, propagated? | C-UNCERTAINTY | γ, α, Δ* |
| P-20 | Is instrument calibration described? | C-UNCERTAINTY | p.10 |
| P-21 | Is the conductance-matrix sign convention stated and consistent with the scattering formula? Benchmark: Maiani et al. [30] | ad hoc | Eq. (1), p.5 |
| P-22 | Are finite-bias self-gating and circuit voltage division excluded before CAR/ECT are inferred? Benchmark: Tikhonov and Khrapai [31] | ad hoc | p.5 |
| P-23 | Is long-range CAR argued against a measured coherence length and a length dependence? Benchmark: Feng et al. [16] | ad hoc | p.5-6 |
| P-24 | Is the Joule-heating exponent extracted from measured dissipated power? Benchmark: Ibabe et al. [29] | ad hoc | p.5, Fig. 3 |

No core card was dropped whole.

## Part B: Reference triage

Records of all 35 references were checked with verify_citations.py: all 35 match; no correction or retraction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 16 | main comparison for NNLC and CAR/ECT | pp.1, 5 | matches | high |
| 31 | basis of the self-gating argument | p.5 | matches | high |
| 32 | reply to [31] | p.5 | matches | high |
| 30 | basis of the nonlocal-conductance expression | p.5 | matches | high |
| 29 | basis of the temperature law, comparison for γ | pp.4-5 | matches | high |
| 33 | support for long-range transport by Andreev states | p.6 | matches | high |
| 28 | support for interface quality | p.2, S2 | matches | high |
| 25 | fabrication description | p.2 | matches | medium |
| 24 | fabrication method | p.2 | matches | medium |
| 34 | BTK theory | p.6 | matches | medium |
| 35 | dissipated-power expression | p.7 | matches | medium |
| 7 | picture of ideal nonlocal transport | p.2 | matches | medium |

Background, low priority (records match): 1-6, 8-15, 17-23, 26, 27.

Incomplete citations: none. Uncited relevant work: none is named.
