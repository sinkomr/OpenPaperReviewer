# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: four-terminal R(T, H) transport; V–I and dV/dI critical-current measurement; FIB-induced deposition; phenomenological fits. Ad hoc items written for critical-current/diode measurement and fits.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported values carry uncertainties with stated origin? | C-UNCERTAINTY | Figs. 4, 5 |
| P-3 | Are there controls in which the effect should be absent (zero field, Pt-free, field parallel to current)? | C-CONTROLS | SRE, mechanism |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | SRE, reentrance, two Ic |
| P-5 | Are processing steps (peak picking, criteria, fit ranges) described and robust? | C-PROCESSING | Figs. 4d, 5d |
| P-6 | Is the evidence in proportion to the claim, and do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are samples and values consistent everywhere, and recomputable? | C-CONSISTENCY | samples, fits |
| P-8 | Are the number of devices and repeats stated? | C-STATISTICS | SRE |
| P-9 | Is out-of-plane field leakage excluded for the in-plane diode effect? Benchmark: Hou et al., arXiv:2205.09276 | ad hoc | Fig. 4 |
| P-10 | Is Joule heating excluded as the cause of voltage jumps at large bias? Benchmark: Courtois et al., doi:10.1103/PhysRevLett.101.067002 | ad hoc | Fig. 5 |
| P-11 | Is rectification shown for both polarities of current and field at each critical current claimed about? Benchmark: unverified judgement | ad hoc | Fig. 4 |
| P-12 | Is a model applied within its conditions (AB: zero-voltage Josephson current)? Benchmark: Ambegaokar–Baratoff, doi:10.1103/PhysRevLett.10.486 | ad hoc | Eq. (2) |

No core card was dropped.

## Part B: Reference triage

Records were looked up with scripts/verify_citations.py on DOIs chosen by the reviewer (the paper prints none). All 35 references matched a record after three DOIs supplied by the reviewer were corrected ([20], [22], [26]). No correction or retraction was reported by the script in Phase 1; in Phase 7 it reported one Author Correction on [15] (doi:10.1038/s41563-022-01340-z).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [13] | theoretical basis for interfacial Rashba origin | pp. 2, 11 | matches | medium |
| [15] | precedent for Pt-mediated nonreciprocity | pp. 2, 11 | matches | high |
| [18] | Tc comparison; FIB-W phenomenology | pp. 2, 6 | matches | medium |
| [19] | basis of the reentrance picture | pp. 2, 8 | matches | high |
| [20] | FIB-W resistive steps | pp. 2, 8 | matches | medium |
| [21] | cited for Pt/BiSb superconductivity | p. 2 | matches | high |
| [22] | island morphology in this device type | p. 4 | matches | high |
| [23] | attribution of transition to W | p. 4 | matches | high |
| [27], [28] | field-induced reduction of phase slips | p. 8 | matches | medium |
| [29], [33] | basis of the IcHigh analysis | p. 13 | matches | high |
| [34] | basis of the IcLow fit | p. 14 | matches | medium |
| [17], [25], [26], [35] | mechanism and material background | pp. 2, 6, 8, 14 | matches | medium |

Background, low priority (all match): [1]–[12], [14], [16], [24], [30]–[32].

Incomplete or placeholder citations: none found.

Relevant work not cited: Y. Hou et al., "Ubiquitous superconducting diode effect in superconductor thin films" (arXiv:2205.09276), which reports that vortex edge barriers and screening currents give a diode effect in ordinary films and that small out-of-plane field components mimic an in-plane effect.
