# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: CVD lateral heterostructure growth and STEM; current-sourced DC I-V (two- and three-terminal); pulsed gate triggering; temperature-dependent transport; laser-illuminated transport and photocurrent mapping; Miller multiplication fit. Ad hoc items are written for the I-V, fitting and optical techniques.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Are there controls (single junction, homogeneous channel, contacts only)? | C-CONTROLS | switching claims |
| P-4 | Are ordinary alternatives (heating, traps, capacitance, contacts) tested? | C-CONTROLS | mechanism |
| P-5 | Are processing and fitting steps described and robust? | C-PROCESSING | Fig. 1f |
| P-6 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE | abstract |
| P-7 | Are values and devices consistent across sections and figures? | C-CONSISTENCY | all |
| P-8 | Do recomputed numbers agree? | C-CONSISTENCY | field, n, steps |
| P-9 | Are device numbers and selection stated? | C-STATISTICS | Figs. 2-4 |
| P-10 | Is bistability or latching shown by two stable states at one bias (load line or voltage sweep, V(t) after trigger removal)? | ad hoc (I-V); benchmark: logic | Figs. 2c, 2i |
| P-11 | Is a Miller exponent extracted from a stated multiplication factor over a stated voltage range of the same device? | ad hoc (fit); benchmark: ref. 36, Miller 1955 | Fig. 1f |
| P-12 | Is heating separated from photogeneration (power density, pulsed light or bias)? | ad hoc (optical); benchmark: unverified judgement | Fig. 4 |
| P-13 | Is self-heating or capacitive charging excluded as a source of current-controlled snapback? | ad hoc (I-V); benchmark: unverified judgement | Figs. 1-3 |

No core card was dropped.

## Part B: Reference triage
Record check by Crossref or arXiv lookup.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 22 | support for conventional Si/GaAs/SiC thyristors | p.2 | matches (organic thyristor) | none | high |
| 33 | basis of growth method | p.2 | matches | none | high |
| 34 | built-in potential enables gate control | p.3 | arXiv:2509.24465; v1 title matches, current version retitled | none | medium |
| 35 | J2 as controlling junction | p.3 | matches (book chapter) | none | low |
| 36 | basis of the ionization model and confinement argument | p.5 | matches | none found | high |
| 37 | confinement at 1D interface | p.5 | matches | none | medium |
| 38 | space-charge-limited conduction | p.8 | matches | none | high |
| 45 | listed, not cited in the main text | - | matches | none | low |

Background, low priority, record matches: 1-11, 14-16, 18, 20, 21, 23-32, 39-44. Reference 12 (doi:10.1038/s41928-023-01064-1) and 13 (doi:10.1038/s41565-018-0082-6) each carry a publisher correction; both are background only. References 17 and 19 are books (17 matched by title; 19 matched at book level only).

Incomplete citations: ref. 17 has no publisher or year; refs. 39-45 are not cited in the main text.

Relevant work not cited: G. Wang et al., Appl. Phys. Lett. 117, 053102 (2020), a TMD device its authors call a thyristor (bears on the novelty sentence).
