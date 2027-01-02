# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: Ir L3 RIXS with multi-component line-shape fitting; Sn-substituted epitaxial films; resistivity. Ad hoc items were written for RIXS fitting and for the films.

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are the spectra and fit parameters available? | whole paper |
| P-2 | C-AVAILABILITY | Is the analysis described well enough to repeat? | fits |
| P-3 | C-UNCERTAINTY | Do reported energies, widths, weights carry explained uncertainties? | Figs. 3, 4, S8 |
| P-4 | C-UNCERTAINTY | Is the energy resolution and intensity normalisation calibrated and described? | Figs. 3, S8 |
| P-5 | C-CONTROLS | Is there a comparison where the claimed topological effect is absent? | E claims |
| P-6 | C-CONTROLS | Are ordinary alternatives to the Dirac-fermion explanation tested? | E claims |
| P-7 | C-PROCESSING | Are all processing steps (background, elastic subtraction, fit) described? | Figs. 2-4 |
| P-8 | C-PROCESSING | Do width and weight survive other fit models? | Figs. 2, 3 |
| P-9 | C-EVIDENCE | Is the tier-3 mechanism supported by evidence that excludes ordinary explanations? | E claims |
| P-10 | C-EVIDENCE | Does each conclusion match a result? | conclusion |
| P-11 | C-CONSISTENCY | Are samples and values consistent across text, figures, supplement? | whole paper |
| P-12 | C-CONSISTENCY | Do figures show what the text says? | Figs. 1-4 |
| P-13 | C-STATISTICS | Number of films and spectra behind each result? | whole paper |
| P-14 | C-STATISTICS | Is scatter consistent with error bars, and are trend fits assessed? | Fig. 4c |
| P-15 | ad hoc | Is the fitted width compared with the resolution by convolution, not by eye? Benchmark: C-002, which convolves a Gaussian resolution function with its line shapes. | Fig. 2b, 3c |
| P-16 | ad hoc | Are damped-oscillator frequency, damping and pole energy distinguished when damping is comparable to energy? Benchmark: C-002 (defines bare frequency and damping). | Figs. 3, S8 |
| P-17 | ad hoc | Are film strain, thickness and structure reported, since strain changes the electronic structure? Benchmark: C-003. | films |
| P-18 | ad hoc | Is magnetic order, or its absence, measured on the films themselves? Benchmark: C-010, resonant magnetic scattering on an x = 0.2 film. | films |

No core-card item was dropped; blinding is not relevant to P-5 and P-6 and was not added.

## Part B: Reference triage

Record checks by scripts/verify_citations.py on the DOIs of the eleven deep-dive candidates with DOIs: all matched; no notices reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] Nie 2015 | ARPES semimetal, mass, velocity | pp.1, 4 | matches | none | high |
| [27] Liu 2016 | confirmation of Dirac semimetal | p.1 | matches | none | high |
| [31] Cui 2016 | Sn-driven AFM, TN, phase diagram | pp.1, 3 | matches | none | high |
| [28] Chaurasia 2021 | Hall evidence for itinerant Dirac electrons | p.1 | matches | none | high |
| [29] Sen 2020 | Raman evidence | p.1 | matches | none | medium |
| [30] Fujioka 2019 | same | p.1 | matches | none | medium |
| [7] Nagaoka 1966 | theoretical basis of mechanism | pp.1, 4 | matches | none | high |
| [40] Li 2025 (prior work) | long-range order at x = 0.2, TN ~180 K | p.3 | not checked | not checked | medium |
| [12] Gretarsson 2016 | "general expectation" on magnons | p.2 | matches | none | medium |
| [41] Tucker 2014 | same | p.2 | matches | none | medium |
| [45] Calder 2016 | weight decrease from spin fluctuations | p.3 | matches | none | medium |
| [46] Ellis 2010 | same | p.3 | matches | none | medium |
| [48]-[52] | Dirac node survives correlation | p.4 | DOI abstracts retrieved | none seen | low |

Background, low priority, record not checked: [1]-[6], [8]-[11], [13]-[25], [32]-[38], [42]-[44], [47], [53]-[55], and the supplement's [1]-[7].

Placeholder citations: none. [39] is the supplement itself.

Relevant work not cited: Paris et al., RIXS on SrIrO3/SrTiO3 superlattices, arXiv:2412.07662 (C-002), which measures the same paramagnon in metallic SrIrO3 and reports very broad line widths. Yang et al., magnetic structure of an SrIr0.8Sn0.2O3 film on SrTiO3, arXiv:1912.06735 (C-010).
