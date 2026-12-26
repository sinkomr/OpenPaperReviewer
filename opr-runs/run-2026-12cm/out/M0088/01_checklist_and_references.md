# Checklist and reference triage

Techniques that matter to the headline: chemical vapor transport (CVT) growth; product mass and size as outcomes; XRD; TEM/EDS; XPS. Ad hoc items written for CVT growth, XRD, EDS and XPS.

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | whole |
| P-2 | Do size, mass, yield carry uncertainties and a stated measurement method? | C-UNCERTAINTY | Tables 1–2 |
| P-3 | Are instruments calibrated or resolution-referenced (XRD width, XPS energy)? | C-UNCERTAINTY | Fig. 2 |
| P-4 | Is there a control in which the signal should be absent (vacuum region, reference spectrum)? | C-CONTROLS | Figs. 1–2 |
| P-5 | Are processing steps (XPS fitting, maps) described? | C-PROCESSING | Figs. 1d, 2e–f |
| P-6 | Do headline claims have independent lines of evidence, matched in strength? | C-EVIDENCE | Abstract, conclusion |
| P-7 | Do text, tables, figures and abstract agree; can derived numbers be recomputed? | C-CONSISTENCY | whole |
| P-8 | Is the number of independent tubes per condition stated and enough for trends and success rate? | C-STATISTICS | Tables 1–2 |
| P-9 | Is single-crystallinity shown by single-crystal diffraction, Laue or rocking curve on the as-grown crystal? Benchmark: Niyikiza et al., arXiv:2505.14434 [C-001] | ad hoc (CVT) | Fig. 2a |
| P-10 | Is size and growth time compared with published CVT results? Benchmark: Gamage et al., arXiv:1910.02149 [C-003] | ad hoc (CVT) | conclusion |
| P-11 | Is crystal quality measured by a transport property or impurity content? Benchmark: C-001 | ad hoc (CVT) | abstract |
| P-12 | Does a light-element map show contrast between sample and vacuum? Benchmark: unverified judgement | ad hoc (EDS) | Fig. 1d |
| P-13 | Are XPS survey lines consistent with the energy levels of the element named, and is B bonding state separable from elemental B? Benchmark: Delmont et al., arXiv:2610.27460 [C-010] | ad hoc (XPS) | Fig. 2d–e |

No core card was dropped. Blinding (part of C-CONTROLS) does not apply.

## Part B: Reference triage

Record check by identifier lookup (scripts/verify_citations.py on 41 entries plus 2, all "matches"; identifiers found through OpenAlex by title). No retraction or correction notice reported for any of the 43.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] | sole source, highest thermal conductivity | p. 2 | matches | none found | high |
| [21] | mobility; also cited for 2018 thermal conductivity | p. 3 | matches | none found | high |
| [23] | mechanical and expansion numbers | p. 3 | matches | none found | medium |
| [25] | interface conductance number | p. 3 | matches | none found | medium |
| [28] | 2018 growth; Raman assignment; lattice spacing | p. 3, 5, 6 | matches | none found | high |
| [29], [30] | 2018 growth | p. 3 | matches | none found | medium |
| [31], [32] | prior crystal sizes | p. 3 | matches | none found | high |
| [33] | flux growth | p. 3 | matches | none found | medium |
| [34], [41] | band-edge PL | p. 6 | matches | none found | high |
| [38] | XRD peak positions | p. 5 | matches | none found | medium |
| [39] | second-order Raman | p. 6 | matches | none found | medium |
| [40] | band gaps 1.835 and 4.24 eV | p. 1, 6 | matches | none found | high |
| [42] | B 1s assignment | p. 6 | matches | none found | medium |
| [43] | As 3d assignment | p. 6 | matches | none found | medium |
| [13]–[15], [20] | theory values | p. 2–3 | matches | none found | medium |

Background, low priority (records match, no notices): [1]–[12], [16]–[18], [22], [24], [26], [27], [35]–[37].

Incomplete or placeholder citations: none. Ref [19] is called "Bao et al." in the text while the first author in the list is Zhong. Ref [27] (1958) is cited for a synthesis "traced back to the 1960s".

Relevant work not cited:
- Niyikiza et al., Materials Today (2025), read as arXiv:2505.14434: > 2100 W/m·K from CVT crystals grown 10–14 days [C-001]. A reader expects it beside the "highest value" statement.
- Shin et al., Science 377, 437 (2022): ambipolar mobility 1600 cm^2/V·s, the figure the abstract quotes [C-020].
