# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. Linear-network theory: the resistance of infinite and finite periodic resistor networks by Fourier decomposition (lattice Green's function), and continued-fraction ladders. Ad hoc items written: P-21.
2. Quantum Hall transport on a GaAs-type two-dimensional electron gas: two-terminal quantum Hall segments joined at ohmic contacts into a 14-element ladder, with a Hall bar as control. Ad hoc items written: P-22, P-23, P-24, P-25.
3. Comparison of a measured resistance with a predicted value at the 10⁻³ level. Covered by the core cards on uncertainty and statistics; no further ad hoc item.

There were no user concerns (standard review), so no item is tagged `user`.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; Fig. 4, Fig. S1 |
| P-2 | Is the analysis (how plateau values and their uncertainty were extracted; how the network formulas were derived) described well enough to repeat? | C-AVAILABILITY 2 | p. 7; SM B |
| P-3 | Does each reported quantity carry an uncertainty, with a statement of how it was obtained? | C-UNCERTAINTY 1 | 1.735 ± 0.001 (abstract, p. 7); points of Fig. 4b |
| P-4 | Are systematic contributions (contact resistance, calibration) carried into the uncertainty of the quoted value? | C-UNCERTAINTY 2 | p. 7, p. 9 |
| P-5 | Is the calibration of the resistance measurement described? | C-UNCERTAINTY 3 | p. 7 (Hall-bar control) |
| P-6 | Is there a control measurement, and does it show what it is said to show? | C-CONTROLS 1 | p. 7; Fig. 4b (R_H) |
| P-7 | Is each ordinary alternative to the headline interpretation tested by a measurement, not only argued against? | C-CONTROLS 3 | contact-resistance attribution (p. 7, p. 9); "irrational" reading of the plateau |
| P-8 | Is each step from raw data to the plotted or quoted value described (normalisation to h/e², the factor 2 in Fig. 4a, averaging over the plateau)? | C-PROCESSING 1 | Fig. 4a, Fig. 4b |
| P-9 | Are the unprocessed data behind the headline number shown? | C-PROCESSING 2 | ν = 1 plateau; ν = 3, 4; Hall-bar integer plateaus |
| P-10 | Would the quoted value survive a reasonable change of the field window used to define the plateau? | C-PROCESSING 3 | Fig. 4a, Fig. S1 |
| P-11 | For the tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | abstract's last sentence; Fig. 4 caption title |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Fig. 4 |
| P-13 | Does each conclusion in the abstract and final section correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract; p. 8–9 |
| P-14 | Are the same states, values and units given wherever they appear? | C-CONSISTENCY 1 | abstract, p. 7, Fig. 4, Fig. S1 |
| P-15 | Can the derived numbers be recomputed from the values given (Table S1, the 4 × 10⁻⁶, the closed forms S11–S15)? | C-CONSISTENCY 2 | p. 5–7; SM B |
| P-16 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Fig. 4b against p. 7; Fig. 2 against captions |
| P-17 | Where panels or traces are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | three temperature traces of Fig. 4a |
| P-18 | Is the number of independent devices and cool-downs stated? | C-STATISTICS 1 | whole experiment |
| P-19 | Are the choices that affect the result (which plateau, which field range, which device) disclosed? | C-STATISTICS 3 | p. 7 |
| P-20 | Is the scatter of the data in keeping with the stated uncertainty? | C-STATISTICS 4 | Fig. 4a traces against ±0.001; Fig. 4b points |
| P-21 | Do the network formulas reproduce established results for infinite lattices (adjacent nodes R/2 and diagonal nodes 2R/π on the square lattice; the Brillouin-zone integral of the lattice Green's function)? | ad hoc; benchmarks [C-002], [C-003] | Fig. 1 caption; Eq. 1; Eq. S6 |
| P-22 | Are the contact resistances of the device characterised by measurement (for example a three-terminal measurement in the plateau)? | ad hoc; benchmark [C-004] | p. 7, p. 9 |
| P-23 | Are the quantum Hall elements connected so that contact and wiring resistances are rejected (multi-terminal multiple-series or multiple-parallel links, four-terminal definition), or as two-terminal elements that include them? | ad hoc; benchmark [C-001] | Fig. 3a; Fig. 4b inset |
| P-24 | Is the rational value p/q of the finite network stated, and is its distance from the target compared with what the measurement can resolve? | ad hoc; benchmark [C-001] | p. 6–7; Table S1 |
| P-25 | Is the quantisation of the elements checked at each filling used (flat plateau, vanishing longitudinal resistance)? | ad hoc; benchmark for the longitudinal resistance [C-004] | Fig. 4a, Fig. 4b, Fig. S1 |

Core-card items dropped as plainly not applying: C-CONTROLS 2 (randomisation and blinding: a single-device transport measurement with no allocation or scoring step); C-STATISTICS 2 (effect sizes against significance thresholds: the paper runs no significance test); C-EVIDENCE 4 (values beyond established limits: no quoted value lies beyond a limit set by established theory).

### Benchmark sources for the ad hoc items

| Id | Source | Used for | Access in this run |
|---|---|---|---|
| C-001 | M. Ortolano, M. Abrate, L. Callegaro, On the synthesis of quantum Hall array resistance standards, Metrologia 52, 31–39 (2015), doi:10.1088/0026-1394/52/1/31; arXiv:1311.0756 | P-23, P-24 | full text (arXiv v1) |
| C-002 | J. Cserti, G. Széchenyi, G. Dávid, Uniform tiling with electrical resistors, J. Phys. A: Math. Theor. 44, 215201 (2011), doi:10.1088/1751-8113/44/21/215201; arXiv:1102.4537 (the paper's reference 20) | P-21 | full text (arXiv v2) |
| C-003 | J. Cserti, Application of the lattice Green's function for calculating the resistance of an infinite network of resistors, Am. J. Phys. 68, 896–906 (2000), doi:10.1119/1.1285881; arXiv:cond-mat/9909120 | P-21 | full text (arXiv v4) |
| C-004 | F. J. Ahlers, B. Jeanneret, F. Overney, J. Schurr, B. M. Wood, Compendium for precise ac measurements of the quantum Hall resistance, Metrologia 46, R1–R11 (2009), doi:10.1088/0026-1394/46/5/R01; arXiv:0903.4389 | P-22, P-25 | full text (arXiv v2) |

C-004 describes metrology-grade practice at parts in 10⁸; it is used here only for what characterising a contact involves, not as the accuracy the paper should reach.

## Part B: Reference triage

The paper's 21 references carry no DOIs. Identifiers were found for 19 of them (all but [8] and [14]) and the records looked up with `verify_citations.py` (Crossref) in this run; 19 records match.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] Cserti, Széchenyi, Dávid, J. Phys. A 44, 215201 (2011) | theoretical basis: decomposition of a periodic network's response into Fourier modes, from which Eq. 1 follows | p. 3 | matches (doi:10.1088/1751-8113/44/21/215201) | none found | high |
| [21] Yan et al., Nat. Commun. 14, 1758 (2023) | sole support for the outlook that "artificial contacts based on density-mismatch junctions" could remove contact resistance | p. 9 | matches (doi:10.1038/s41467-023-37495-9) | none found | medium |
| [9] Landauer, IBM J. Res. Dev. 1, 223 (1957); [10] Büttiker et al., Phys. Rev. B 31, 6207 (1985) | basis of a method: Landauer formula, Eq. 2, and the picture of each ballistic segment as a quantised conductor | p. 1, p. 3 | both match | none found | medium |
| [1] von Klitzing et al., Phys. Rev. Lett. 45, 494 (1980); [4] Tsui et al., Phys. Rev. Lett. 48, 1559 (1982) | one of several supports: quantum Hall plateaus as circuit elements "with precisely defined rational values" | p. 1, p. 3 | both match | none found | medium |
| [2] Halperin 1982; [3] Thouless et al. 1982 | one of several supports: integer quantisation from edge channels and from the Chern number | p. 1 | both match | none found | low |
| [11]–[17] | one of several supports: fractional quantisation through many-body correlations and composite fermions | p. 2 | [11], [12], [13], [15], [16], [17] match; [14] (book, no identifier) not checked | none found | low |

### Background, low priority

[5], [6], [7], [8], [18], [19]: records match for [5], [6], [7], [18], [19]. [8] (Jiang and Wan, AAPPS Bull. 29, 58 (2019)): not checked, no record was found in Crossref and no identifier is given. No notice on any record found.

### Incomplete or placeholder citations

None found. Every numbered citation in the text has an entry in the list. The entries give no DOI or arXiv identifier.

### Relevant work the paper does not cite

- **Quantum Hall array resistance standards** [C-001]. Networks of interconnected quantum Hall elements whose total resistance is (p/q)·R_H, designed to approximate a chosen real target ratio by a rational one found from continued fractions or the Stern–Brocot tree, are an established subject in resistance metrology. A reader would expect this literature because the paper's device is such a network (its ideal value is the continued-fraction convergent 362/209 of √3), and because the paper presents the question of whether "the geometric organization of quantized elements" can give a new quantised value as open (p. 2).
- **Exact resistances of the infinite square lattice** [C-003]. The Fig. 1 caption states the (a + b/π)R0 form without a source; reference 20 is cited two paragraphs later for the Fourier decomposition and may be meant to cover it.

### Reading list entering Phase 2

[20] (high). Also read in this run because claims turn on them: [21], and the outside sources C-001, C-003 and C-004.
