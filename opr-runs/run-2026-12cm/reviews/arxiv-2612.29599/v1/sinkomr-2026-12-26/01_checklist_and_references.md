# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: temperature-dependent transistor transfer measurements; TLM; subthreshold-swing trap extraction; self-consistent compact modelling. Ad hoc items are written for the last two and for TLM. No user concerns.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Fig. 4, 5 |
| P-3 | Do headline quantities carry uncertainties, including model assumptions? | C-UNCERTAINTY | N_T, D_T, SS |
| P-4 | Are calibrations (C_ox/EOT, tail width, V_FB) described? | C-UNCERTAINTY | Fig. 5 |
| P-5 | Is there a control where the features should be absent? | C-CONTROLS | Fig. 5 |
| P-6 | Are ordinary alternatives for the features tested by measurement? | C-CONTROLS, C-EVIDENCE | Fig. 3d, 5 |
| P-7 | Do features survive processing choices (derivative, smoothing)? | C-PROCESSING | Fig. 5c |
| P-8 | Is each headline claim supported by an independent line of evidence? | C-EVIDENCE | N_T, defect origin |
| P-9 | Are values consistent between text, figures and captions, and can derived numbers be recomputed? | C-CONSISTENCY | Fig. 2, 3, 5 |
| P-10 | Do any values pass established limits? | C-EVIDENCE | Fig. 5d energy axis |
| P-11 | Are the number of independent devices and the selection of shown devices stated? | C-STATISTICS | Fig. 2, 3, 5 |
| P-12 | Is the SS-derived trap density checked against a band-tail contribution to SS? Benchmark: Bohuslavskyi et al. 2019, doi:10.1109/LED.2019.2903111. | ad hoc | Fig. 3c, 5 |
| P-13 | Is the extracted D(E) compared with an independent method such as DLTS or C-V? Benchmark: Zhao et al. 2023, doi:10.1038/s41467-022-35651-1; Fang et al., arXiv:2006.10440. | ad hoc | Fig. 5d |
| P-14 | Is the model's exponential tail consistent with tail widths reported for monolayer MoS2? Benchmark: Han et al., arXiv:2610.10953. | ad hoc | Fig. 4, 5 |

Core items dropped: blinding and randomization (not applicable to device physics measurements of this kind); separate-data duplication was checked under P-9 and no duplicated panels were seen.

## Part B: Reference triage

Record checks were made for the references on the reading list. The paper gives no DOIs for most of them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 15 | tail-induced SS saturation | p. 2, 6 | matches | high |
| 16 | nonthermal energy scale | p. 2 | matches | medium |
| 17 | nonthermal energy scale | p. 2 | incomplete (title only); found as arXiv:2610.10953 | medium |
| 30 | statement about prior cryogenic devices | p. 4 | matches (doi:10.1063/5.0152475) | medium |
| 33 | carrier screening and temperature dependence | p. 4 | matches | medium |
| 37, 38 | band tails in monolayer TMDs | p. 6 | matches (37: doi:10.1038/s41467-023-38024-4) | medium |
| 41 | sulfur-vacancy energies; prior electrical spectroscopy | p. 6, 10 | matches | high |
| 42 | origins cannot be uniquely assigned | p. 10 | matches | medium |
| 43, 44 | polaronic states in HfO2 | p. 10 | matches | medium |
| 45 | oxygen-vacancy states | p. 10 | matches (doi:10.1063/5.0185572) | medium |

Background, low priority, not checked (no identifier given): 1-14, 18-29, 31, 32, 34-36, 39, 40.

Incomplete or repeated citations: 46 repeats 45 word for word; 17 has no venue, year or identifier; 32 contains a download banner ("Downloaded from www.annualreviews.org. Guest 45, 53 (2026)").

Relevant work not cited: Fang et al., "Full energy spectra of interface state densities for n- and p-type MoS2 field-effect transistors", arXiv:2006.10440 (energy-resolved D_it of MoS2 FETs); Beckers, Jazaeri and Enz, "Inflection Phenomenon in Cryogenic MOSFET Behavior", arXiv:2309.13667 (localized states at the band edge extracted from cryogenic transfer curves).
