# Checklist and reference triage

## Part A: Checklist

Techniques: setpoint-dependent STS (items written), DCB / boundary sine-Gordon TBA modelling and global fitting (items written), vortex imaging (covered by STS items), MBE growth and topography (no items; no growth data given).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code for the fits available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported values (r, Δ, ω0) carry uncertainties, propagated from model choices? | C-UNCERTAINTY | Table I |
| P-3 | Are energy resolution, lock-in modulation and temperature calibrated? | C-UNCERTAINTY | Sec. IV, App. D |
| P-4 | Is there a control where the DCB flow should be absent or reversed (another vortex, a normal metal, a surface without dissipation)? | C-CONTROLS | Sec. IV–V |
| P-5 | Is each alternative to the interpretation tested by measurement? | C-CONTROLS | Sec. V, VIII |
| P-6 | Is every processing step (normalization, weights, constraints) described? | C-PROCESSING | App. E |
| P-7 | Do results survive other fit weights and model choices; is raw conductance shown? | C-PROCESSING | Figs. 2–4, 6, 7 |
| P-8 | Do independent lines of evidence support the headline claims? | C-EVIDENCE | whole paper |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. VIII |
| P-10 | Are values consistent between text, tables and figures? | C-CONSISTENCY | Table I, App. D |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4, 6 |
| P-12 | How many vortices, tips, films and repeats? | C-STATISTICS | Sec. IV–V |
| P-13 | Do tip-height series include junction stability: conductance against height, forward and reverse order, unchanged position under load? No benchmark opened: unverified judgement. | ad hoc | App. A |
| P-14 | Is the DCB response computed as a convolution of the density of states with P(E), or is a product form justified? Benchmark: Ingold and Nazarov, arXiv:cond-mat/0508728. | ad hoc | Eq. (3), App. D |
| P-15 | Is the dissipation strength fixed independently of the vortex data being interpreted? Benchmark: Zhang et al., arXiv:2209.14006. | ad hoc | Sec. IV–V |
| P-16 | Is the Majorana-filter prediction applied within its conditions (coupling scale against temperature, single channel)? Benchmark: D. E. Liu, arXiv:1310.4883. | ad hoc | Sec. I, V |
| P-17 | Is the two-barrier (near-symmetric) mapping used within its regime? Benchmark: Zhang, Novais, Baranger, arXiv:2108.00064. | ad hoc | Sec. III, App. C |

No core card was dropped. There were no user concerns.

## Part B: Reference triage

All 53 references carry DOIs or arXiv identifiers through the PDF's links; `verify_citations.py` reported 53 matches and no correction or retraction notice.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [39] D. E. Liu 2013 | theoretical basis of the Majorana filter, Eq. (1) | Sec. I, II | matches | none found | high |
| [41] Zhang et al. 2023 | basis of the vortex-STM test and TBA | Sec. I, III, App. C | matches | none found | high |
| [37] Zhang, Novais, Baranger 2021 | basis of the lead–dot–lead TBA mapping | Sec. I, III, App. C | matches | none found | high |
| [48] Song et al. 2025 | SrSn3 two-component superconductivity and topology | Sec. I, V | matches | none found | medium |
| [49] Yang et al. 2025 | same | Sec. I, V | matches | none found | medium |
| [31] Ingold, Nazarov | P(E) theory | Sec. II | matches | none found | medium |
| [45], [46] Fendley et al.; Boulat | TBA solution | Sec. I, App. C | matches | none found | low (not re-derived) |

Background, low priority (records match, no notices): [1]–[30], [32]–[36], [38], [40], [42]–[44], [47], [50]–[53].

No placeholder citations. Relevant uncited work: none named.
