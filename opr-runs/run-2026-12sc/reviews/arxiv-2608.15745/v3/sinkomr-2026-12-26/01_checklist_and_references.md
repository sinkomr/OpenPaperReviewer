# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: high-pressure XRD with refinement/EoS; DAC electrical transport; Raman spectroscopy. Ad hoc items for all three. No core card dropped entirely; control/blinding item (C-CONTROLS 2) and statistical-threshold item (C-STATISTICS 2) do not apply and are dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | refinements, onsets |
| P-3 | Do quantities carry uncertainties, and are they meaningful? | C-UNCERTAINTY | EoS, lattice, Tc, pressure |
| P-4 | Are calibrations described (pressure, temperature)? | C-UNCERTAINTY | methods |
| P-5 | Is there a control in which the effect is absent? | C-CONTROLS | Mg2RhH5 transport |
| P-6 | Are ordinary alternatives tested (other phases, other H content, other superconductors)? | C-CONTROLS | XRD, transport |
| P-7 | Are processing steps stated and results robust? | C-PROCESSING | XRD fits, dR/dT |
| P-8 | Is evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE | synthesis, priority |
| P-9 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, conclusion |
| P-10 | Are samples and values the same everywhere? | C-CONSISTENCY | Samples 1-10 |
| P-11 | Do derived numbers recompute, and figures match text? | C-CONSISTENCY | ξ, Hc2, lattice |
| P-12 | Are independent units and selection rules stated? | C-STATISTICS | samples, heating cycles |
| P-13 | Is the H content constrained by a measurement or a volume argument with a tested baseline? | ad hoc (benchmark: Sinha et al. 2026, arXiv:2602.23675, which finds an expanded cubic lattice with H7, not H6, in the Ir analogue) | p. 13 |
| P-14 | Do the XRD intensities and positions agree with the assigned cell, including every strong predicted reflection? | ad hoc (unverified judgement) | Fig. 1 |
| P-15 | Is superconductivity shown by zero resistance and field suppression on the state whose Tc is quoted? | ad hoc (unverified judgement) | Figs. 3-4 |
| P-16 | Is the superconducting phase identified in the same sample (XRD/Raman on transport samples)? | ad hoc (unverified judgement) | methods |
| P-17 | Are Raman assignments compared with a mode the cited work actually reports? | ad hoc (benchmark: arXiv:2602.23675) | p. 13 |

## Part B: Reference triage

Record checks by DOI/arXiv lookup (scripts/verify_citations.py, Crossref search). No retraction or correction notice was reported for any record looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 32 Sinha et al. | Raman assignment (sole support); Ir analogue | pp. 5, 13, 17 | matches | high |
| 31 Hansen et al. | structural analogue Mg2IrH5 | pp. 5-6, 12-14 | matches | medium |
| 24 Zheng et al. | DOS character; predicted Tc | pp. 5, 16, 19 | matches | high |
| 25 Sanna et al. | H-mode share of λ; predicted Tc, stability | pp. 5, 16, 19 | matches | high |
| 26 Cerqueira et al. | ~30 meV above hull; V of predicted H6 | pp. 16, 17 | matches | medium |
| 27 Dolui et al. | synthesis route via H7 | pp. 5-6 | matches | medium |
| 19 Zhang et al. | LaBeH8 number | p. 4 | matches | medium |
| 18 Liang et al. | LaBH8 number | p. 4 | matches | low |
| 17 Chen et al. | La-Ce-H number | p. 4 | matches | low |
| 36 Zolliker et al. | structural model Mg2CoH5 | pp. 8-12 | matches (doi:10.1021/ic00218a039) | low (not opened) |
| 37 Fukai | 2-3 Å3 per H | p. 13 | book, not checked | medium (not opened) |
| 38 Bouamrane et al. | hydride-ion radius | p. 18 | matches (doi:10.1016/s0025-5408(00)00249-x) | low |

Other references (1-16, 20-23, 28-30, 33-35, 39): background, low priority. Records matched or were found by title search where looked up (23, 29, 30 under corrected identifiers); 21 (a web periodic table), 33-35 and 39 not checked.

- Incomplete citations: none; Ref. 32's author list is abbreviated with "etc.".
- Uncited work a reader would expect: the 39 K superconductivity of MgB2 at ambient pressure and its pressure dependence (e.g. Tissen et al., arXiv:cond-mat/0105475), relevant to the priority claim and because boron is present from NH3BH3.
