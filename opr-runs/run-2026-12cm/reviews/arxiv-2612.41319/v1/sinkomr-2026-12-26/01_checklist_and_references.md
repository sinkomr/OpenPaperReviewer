# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: transient torsional rheometry, flow-birefringence imaging, bright-field particle imaging/tracking, optical design. Ad hoc items written for the first three. Core cards dropped: none; C-CONTROLS 2 (blinding/randomization) is treated as not applicable to an instrument paper.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available or the analysis described enough to repeat it? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given, carried into derived quantities, and calibrations (optical, force) described? | C-UNCERTAINTY | Figs. 3, 6 |
| P-3 | Is there a control in which the effect should be absent (quiescent, index standard, no-flow optics, rotation reversal)? | C-CONTROLS | Figs. 3, 5, 6 |
| P-4 | Are ordinary alternatives tested (buoyancy, secondary flow, stress birefringence of optics, normal-force load on optics, leakage light)? | C-CONTROLS | Figs. 3, 5, 6 |
| P-5 | Is every processing step from image to number stated? | C-PROCESSING | Figs. 3b, 5, 6 |
| P-6 | Do headline claims have independent support and conclusions match results? | C-EVIDENCE | abstract |
| P-7 | Do any values exceed established limits (stress-optic coefficient)? | C-EVIDENCE | Fig. 6 |
| P-8 | Do text, figures, captions and methods agree (samples, geometry, values, labels)? | C-CONSISTENCY | whole paper |
| P-9 | Number of repeats and scatter between runs? | C-STATISTICS | Figs. 3, 5, 6 |
| P-10 | Is the stress-optic rule tested: linear Δn vs Δσ, coefficient compared with literature (C_PIB = (1.48 ± 0.18)e-9 Pa^-1, Genieser et al., arXiv:1102.1955)? | ad hoc (birefringence) | Fig. 6 |
| P-11 | Is the intensity-to-retardance inversion given, with leakage term and sign, and valid over the retardance range? | ad hoc (birefringence), basis: the paper's own Eqs. 3, 30; unverified judgement otherwise | Figs. 5, 6 |
| P-12 | Are start-up data screened for motor/transducer transient and force noise floor? | ad hoc (rheometry), unverified judgement | Figs. 5, 6 |
| P-13 | Is shear-induced migration distinguished from inertia and buoyancy; is the comparison matched in gap and angle? Benchmark: Chow et al. 1994, doi:10.1063/1.868147 | ad hoc (particle migration) | Fig. 3 |

## Part B: Reference triage
Records checked with verify_citations.py (82 references with identifiers): all match except ref. 62, where only the first author's umlaut differs in encoding. No correction or retraction notice was reported. References 33, 57, 61, 72, 86, 87 have no identifier: not checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 68 Chow 1994 | support for particle-migration context | p.8 | matches | high |
| 69 Merhi 2005 | same | p.8 | matches | high |
| 73 Peng 2026 (arXiv:2612.36138) | relaxation time, fluid | p.11 | matches | high |
| 74 Kroo 2025 | exponential-shear kinematics | p.8 | matches | medium |
| 78 Kwan 2001 | exponential shear | p.10 | matches | medium |
| 88 Peng 2026 (PocketCaBER) | fluid composition | p.16 | matches | medium |
| 23 Philippoff 1956 | stress-optic rule in PIB | pp.1, 10 | matches | medium |
| 53/65 Mykhaylyk 2016 (listed twice) | prior full-field imaging | pp.1, 4 | matches | medium |
| 60 Oba & Inoue 2016 | prior cone-and-plate imaging | p.4 | matches | medium |
| 71 Chen 2018 | beam-splitter polarization | p.12 | matches | low |
| 87 Doi & Edwards | N2/N1 = -2/7 | p.10 | not checked | medium |
| 32 Mangesh 2026 | prior art | p.2 | matches | low |
| all other references | background | | match or not checked (33, 57, 61, 72, 86) | low |

Citation defects: refs. 1 and 55 are the same work; 53 and 65 are the same work; 44 and 81 are the same work. Text cites "54 Sec. 2.1" and "53 Eq. (5)". Ref. 30 and others carry stray page numbers.

Relevant work not cited: Genieser et al. (arXiv:1102.1955), which reports a measured PIB stress-optic coefficient a reader needs to judge Fig. 6.
