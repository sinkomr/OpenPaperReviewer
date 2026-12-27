# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: STM topography, STS (dI/dV spectra and maps), DFT with tight-binding model of a dislocation. Ad hoc items were written for all three. Their benchmarks are either a source opened in this run or are marked as unverified judgement (with the derivation given where used).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted values (spacings, angles, radii, gap) carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Is there a control where the effect should be absent (other defects, trivial boundary)? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Are alternatives (ordinary defect states, strain, charging, setpoint) tested by measurement? | C-CONTROLS | p. 12–13 |
| P-5 | Is processing of images and maps described? | C-PROCESSING | Figs. 2e, 4d–i |
| P-6 | Is the evidence for the tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | Abstract, p. 13 |
| P-7 | Do abstract and conclusions stay within the results? | C-EVIDENCE | p. 1, 13 |
| P-8 | Are values within established limits (FeSe c-axis)? | C-EVIDENCE | p. 6 |
| P-9 | Are the same values given everywhere (gap, hopping, angles, energy window)? | C-CONSISTENCY | whole paper |
| P-10 | Are numbers of boundaries, dislocations and films stated? | C-STATISTICS | p. 9–10 |
| P-11 | STS: does energy resolution (modulation and temperature) support the spectral statements? | ad hoc (derivation: semicircular lock-in kernel; unverified benchmark) | p. 10, 14 |
| P-12 | STS: is map contrast separated from the constant-current setpoint effect? | ad hoc (derivation from the constant-current condition; unverified benchmark) | Fig. 4d–i |
| P-13 | STM: do dislocation spacings and angles satisfy Frank's relation d = b/(2 sin θ/2)? | ad hoc (Burgers 1940 geometry; checked by recomputation) | Fig. 2 |
| P-14 | Theory: does the dislocation satisfy the band-topology criterion b·M = π for protected modes? | ad hoc (benchmarks: Ran et al. 2009; Juričić et al. 2012) | p. 2, 10–13 |
| P-15 | Theory: do the model's symmetry, magnetic order and dimensionality match the samples? | ad hoc (unverified judgement) | p. 10–12 |

No core card was dropped. C-CONTROLS item on randomization and blinding does not apply to this kind of measurement.

## Part B: Reference triage

The list has 58 entries. 57 carry a DOI or arXiv identifier; all 57 matched a record (verify_citations.py; identifiers broken over lines in the PDF were rejoined). Ref. 11 has no identifier. Notices: corrections on refs. 14, 42 and 49; no retraction or expression of concern.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 24 | theoretical basis: dislocation modes | p. 3 | matches | none | high |
| 45 | basis of the cut-and-glue method | p. 10 | matches | none | high |
| 31 | theoretical and experimental basis: monolayer FeSe is a 2D TI | p. 4, 7 | matches | none | high |
| 32 | support: FeSe is a 2D TI | p. 4 | matches | none | medium |
| 33 | Luttinger liquid in multilayer FeSe edges | p. 4, 7 | matches | none | medium |
| 34 | source for nematic gap; spiral growth | p. 4, 6, 7 | matches | none | high (bears on a stated attribution) |
| 41 | weak-TI boundary modes; also cited for Bi2Se3 | p. 7, 13 | matches | none | high |
| 42 | TLL; also cited for MoS2 and angle dependence | p. 7, 13 | matches | correction | high |
| 47, 48 | charging at boundaries | p. 12 | matches | none | medium |
| 44 | nematic domain walls | p. 9 | matches | none | medium |
| 29 | FeSe background values | p. 4 | matches | none | low |
| 52 | Majorana at dislocations | p. 13 | matches | none | medium |

Background, low priority: 1–10, 11 (no identifier, not checked), 12–23, 25–28, 30, 35–40, 43, 46, 49–51, 53–58. Records match; ref. 14 and 49 carry corrections.

**Incomplete citations:** "Figures (a-c)" (p. 6) has no figure number. No missing reference-list entries.

**Relevant work not cited:** V. Juričić, A. Mesaros, R.-J. Slager, J. Zaanen, Phys. Rev. Lett. 108, 106403 (2012), which gives the condition under which a dislocation in a 2D topological insulator binds zero modes.
