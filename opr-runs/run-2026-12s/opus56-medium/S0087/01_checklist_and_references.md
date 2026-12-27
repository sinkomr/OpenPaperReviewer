# Checklist and reference triage

## Part A: Checklist

Techniques in the paper: crystal growth, EDX, EPMA, XPS, XRD, resistivity, Hall effect and MR, heat capacity, dc and ac magnetometry, MOKE, high-pressure transport and diffraction, DFT, DFT+U, topological classification. Ad hoc items are written for heat capacity (P-8, P-9, P-16), Kondo transport and the Hall density (P-10, P-11), magnetometry of weak signals (P-8, P-17), topology (P-18), and superconductivity under pressure (P-19, P-20). EDX, XPS and ambient XRD are routine and have none.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the calculations described well enough to repeat, with their assumptions? | C-AVAILABILITY | DFT, Z2, DFT+U |
| P-2 | Does each reported quantity carry an uncertainty that is explained? | C-UNCERTAINTY | γ, m*, Tc, Tf, Hc2, x |
| P-3 | Is the calibration of each instrument described? | C-UNCERTAINTY | EPMA, MOKE, pressure |
| P-4 | Is the unprocessed form of each headline result shown, and what does it say? | C-PROCESSING | Figs. 2g, 3f, S14g |
| P-5 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS | weak ferromagnetism |
| P-6 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | all headline interpretations |
| P-7 | Does the evidence match a tier-3 claim, with more than one independent line? | C-EVIDENCE | C-02, B-02, E-01, E-02 |
| P-8 | Are normalisation and background subtraction described, and does the result survive without them? | C-PROCESSING | Fig. 3f; heat-capacity fits |
| P-9 | Is the electronic term separated from magnetic and lattice terms, with data to well below the magnetic transition? | ad hoc; benchmark C-007 | B-02, B-04, E-02 |
| P-10 | Are competing laws for a resistivity upturn compared on the same data, and RKKY effects considered for a maximum? | ad hoc; benchmark C-006 | B-06, B-07, B-09 |
| P-11 | Are one-band formulas used only where one band dominates? | ad hoc; benchmark C-012 | B-05, B-10, B-11 |
| P-12 | Is the number of crystals stated and are results repeated? | C-STATISTICS | doping trends, pressure runs |
| P-13 | Is the scatter of the data shown and plausible? | C-STATISTICS | EPMA, all plots |
| P-14 | Can the quoted numbers be recomputed? | C-CONSISTENCY | γ, m*, TF, λ, Hc2 |
| P-15 | Do the figures show what the text says, for the same samples and values? | C-CONSISTENCY | all figures |
| P-16 | Are values compared with benchmarks on a common basis? | C-EVIDENCE | B-03 |
| P-17 | Is trace ferromagnetic contamination excluded at the level of the signal? | ad hoc; benchmark C-008 | C-02 to C-06 |
| P-18 | Are the Z2 indices compatible with the crystal symmetry and with a gap? | ad hoc; benchmark C-005 | A-05 |
| P-19 | Is superconductivity under pressure backed by a bulk probe and by diffraction on the same material? | ad hoc; unverified judgement | D-02 to D-06 |
| P-20 | Is an extrapolated upper critical field given with the spread between models? | ad hoc; benchmark C-017 (record only), so unverified judgement | D-05 |
| P-21 | Are the data and analysis available? | C-AVAILABILITY | whole paper |
| P-22 | Do the abstract's statements match the results in the body? | C-EVIDENCE | abstract |
| P-23 | Do separate panels show separate data? | C-CONSISTENCY | all figures |
| P-24 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | m*, TF, λ, Hc2(0) |
| P-25 | Are the choices that affect results, such as fit windows and representative samples, disclosed? | C-STATISTICS | heat-capacity fits |

Dropped: randomisation and blinding (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2), which do not apply to single-crystal measurements of this kind.

## Part B: Reference triage

Record check: 61 of the 64 references have a DOI and were looked up in Crossref. The records of 59 agree. References 43 and 56 resolve to the right papers but the first author is printed wrongly (given names or "I., A. V." in place of the surname). References 6, 32 and 60 are books without a DOI and were not checked. No correction, expression of concern or retraction was seen on any record found.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 19 | Sole source for the parent's ferromagnetism, 300 K persistence and second dome | pp. 3, 8, 9, 10 | matches | none | high |
| 46 | Source of γ = 420 for LiV2O4 | pp. 8, 11 | matches | none | high |
| 8 | Comparison d-electron heavy fermion | pp. 2, 8 | matches | none | high |
| 9 | Comparison d-electron heavy fermion | pp. 2, 8 | matches | none | high |
| 45 | Support for γ and m*; gap structure of the compound | p. 8 | matches | none | high |
| 17 | Background on the mineral; its nodal gap bears on E-01 | p. 3 | matches | none | high |
| 22 | Normal and superconducting state of the parent | p. 3 | matches | none | medium |
| 18, 24 | Earlier γ, Hall sign change, mass | pp. 3, 8 | matches | none | medium |
| 29 | Basis of the topological classification | p. 5 | matches | none | medium |
| 30, 31, 33, 34, 35, 36, 37, 38 | Kondo upturn and magnetoresistance | p. 7 | matches | none | medium |
| 43, 44 | Resistivity of CeCoIn5 and CeCu6 | p. 7 | 43 mismatch (first author); 44 matches | none | medium |
| 47, 48, 49 | McMillan formula, Uemura plot | p. 8 | matches | none | medium |
| 50 | Spin-glass signatures | p. 9 | matches | none | medium |
| 61, 62, 63 | DFT+U | p. 12 | matches | none | medium |
| 64 | Theory of doped Hund metals | p. 13 | matches | none | medium |

Background, low priority: 1 to 7, 10 to 16, 20, 21, 23, 25 to 28, 32, 39 to 42, 51 to 60. Of these only 56 has a record that does not match in form (first author Anisimov).

Incomplete citations: 12, 25, 31 and 64 lack a page or article number. No placeholders were found. There are no citations without an entry.

Relevant work not cited:

- H. R. Naren, A. Thamizhavel, S. Ramakrishnan, effect of chemical substitution in Rh17S15, J. Phys.: Condens. Matter 23, 055601 (2011) [C-002]. It reports a spin glass, loss of superconductivity and a raised fitted γ in Fe-doped Rh17S15. A reader would expect it because the introduction says that the effect of magnetic doping is not evident from previous studies.
