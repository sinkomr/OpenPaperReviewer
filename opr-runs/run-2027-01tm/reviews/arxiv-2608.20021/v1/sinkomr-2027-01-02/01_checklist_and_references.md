# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; C-EVIDENCE item 4 applies to the spin Hall angle; no core item dropped except protection against expectation, which has no meaningful form for thin-film process splits).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available and described well enough to redo? | C-AVAILABILITY | Data Availability, Sec. II |
| P-2 | Do reported values carry uncertainties, and are calibrations described? | C-UNCERTAINTY | Figs. 5, 7, 9, 10 |
| P-3 | Are there reference samples or nulls (no YPtBi, no W, known-sign standard)? | C-CONTROLS | Sec. III |
| P-4 | Is every processing and fitting step described and is raw data shown? | C-PROCESSING | Figs. 4, 5, 7, 8 |
| P-5 | Do evidence strength and conclusions match, and do values exceed established ones? | C-EVIDENCE | Abstract, Figs. 5, 10 |
| P-6 | Are samples, values, units and figures consistent across the paper? | C-CONSISTENCY | Figs. 1, 2, 4-10 |
| P-7 | Are sample numbers, exclusions and scatter disclosed? | C-STATISTICS | Figs. 5, 7, 9, 10 |
| P-8 | Harmonic Hall, in-plane magnetised film: are damping-like (∝ 1/(H+Hk)) and field-like plus Oersted (planar Hall, ∝ 1/H) terms separated? Benchmark: Avci et al., PRB 90, 224427 (2014); Hayashi et al., PRB 89, 144425 (2014). | ad hoc | Figs. 1d, 4 |
| P-9 | Are ordinary and anomalous Nernst and spin Seebeck terms separated? Benchmark: Avci 2014; Roschewsky et al., PRB 99, 195103 (2019). | ad hoc | Figs. 4, 5d |
| P-10 | Is the second-harmonic signal shown to scale linearly with current? Benchmark: Avci 2014; Hayashi 2014. | ad hoc | Fig. 4 |
| P-11 | Are Hk and RAHE determined from loops that reach saturation? Benchmark: Hayashi 2014. | ad hoc | Figs. 4, 5c, 5e |
| P-12 | XRR of sub-nm layers: fit curves, uncertainties, parameter correlations, physical densities? (unverified judgement, no benchmark source) | ad hoc | Fig. 7 |
| P-13 | EELS depth profiles: are interface roughness and projection separated from diffusion, and quantification uncertainty given? (unverified judgement) | ad hoc | Figs. 8-10 |

Techniques with ad hoc items: second-harmonic Hall, AHE, XRR, EELS. None written for XRD or TEM (core items suffice).

## Part B: Reference triage

Record checks by DOI lookup (scripts/verify_citations.py) on 22 of 23 references; all that resolved match the paper's entries. Ref 15 carries an Author Correction (doi:10.1038/s41467-024-54127-y). Ref 23 was found by title search as doi:10.35848/1882-0786/abed8f.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 4 | Growth method; prior YPtBi SOT | p. 2, 4, 19 | matches | high |
| 5 | Prior YPtBi SOT, temperature range | p. 2, 19 | matches | high |
| 7 | Basis of Eq. (3) | p. 2, 16, 19 | matches | high |
| 18 | Prior YPtBi on oxidized Si | p. 4 | matches | high |
| 9 | Sole support for "local order remains relevant" | p. 2, 9 | matches | medium |
| 15 | Support for momentum-resolved states in disordered materials | p. 3 | matches; correction | medium |
| 17 | Basis of the harmonic analysis | p. 4 | matches | high |
| 21 | Sign of Pt-W spin Hall angle | p. 17 | matches | high |
| 22 | Sign of Pt-W spin Hall angle | p. 17 | matches | high |
| 23 | Amorphous YPt comparison | p. 19 | matches (DOI found by title) | medium |

Background, low priority: 1, 2, 3, 6, 8, 10, 11, 12, 13, 14, 16, 19, 20 (records match or resolve; no notices).

Incomplete or placeholder citations: none found.

Relevant work not cited: Avci et al. 2014 (separation of thermoelectric and field-like terms in in-plane magnetised bilayers) and Roschewsky et al. 2019 (ordinary Nernst signal mimicking damping-like torque in a Bi-based system). A reader would expect either, since the paper reports a very large angle in a Bi-containing semimetal from second-harmonic data.
