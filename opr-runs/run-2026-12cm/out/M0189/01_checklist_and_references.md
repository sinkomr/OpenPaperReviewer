# Checklist and reference triage

## Part A: Checklist

Techniques: spherical neutron polarimetry (SNP); half-polarized neutron diffraction (HPND); domain preparation by pressure and field cooling; symmetry analysis; DFT. Ad hoc items are written for SNP, HPND, domain preparation and symmetry analysis; none for DFT, which carries only a symmetry illustration.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and reflection list available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (geometry, constants, scale)? | C-AVAILABILITY, C-PROCESSING | Methods, Fig. 3 |
| P-3 | Do quoted values carry uncertainties that include systematics? | C-UNCERTAINTY | Table 1, Fig. 2c |
| P-4 | Are calibrations (flipping ratios, beam polarization) stated? | C-UNCERTAINTY | Methods |
| P-5 | Is there a null where interference should vanish, and is it shown? | C-CONTROLS | even-l, nodal planes |
| P-6 | Are alternative explanations of polarization dependence tested? | C-CONTROLS | SNP, HPND |
| P-7 | Are cut-offs and selections disclosed? | C-PROCESSING, C-STATISTICS | Fig. 3d |
| P-8 | Is each headline claim supported in proportion to its scope? | C-EVIDENCE | Abstract, Discussion |
| P-9 | Do text, table and figures agree, and can numbers be recomputed? | C-CONSISTENCY | Table 1, Fig. 3 |
| P-10 | Does scatter match error bars? | C-STATISTICS | Fig. 3c |
| P-11 | Does the measured matrix satisfy the identities of the stated model (equal diagonals, Pyy = 1)? | ad hoc (unverified judgement, follows from Eq. 8) | Table 1 |
| P-12 | Is HPND compared with calculation using a stated orientation and polarization efficiency? | ad hoc (benchmark: Faure et al., arXiv:2509.07087; unverified judgement) | Fig. 3 |
| P-13 | Is the domain population measured on the state used for each measurement? | ad hoc (benchmark: Faure et al., arXiv:2509.07087; unverified judgement) | HPND |
| P-14 | Are all domain types (orientational and time-reversed) considered in the population fit? | ad hoc (benchmark: Z. Liu et al., arXiv:2605.21616) | SNP |
| P-15 | Are the premises of the symmetry classification complete (all kinds of compensated collinear order)? | ad hoc (benchmark: Y. Liu et al., arXiv:2502.15308) | p. 3 |

No core card was dropped. Items on randomization and blinding do not apply to this kind of measurement.

## Part B: Reference triage

Record checks were run with verify_citations.py on 22 references with identifiers (refs. 4 and 5 added in Phase 7): all matched and no correction or retraction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 1-3, 6, 7 | definition of altermagnetism; basis of "lacks both symmetries is altermagnetic" | pp. 2-3 | matches (4, 5 checked in Phase 7) | medium |
| 38 | sample provenance; pressure detwinning; magnetic space group | pp. 3, 6 | matches | high |
| 49 | theory linking Re(NM*) to altermagnetism | pp. 2-4 | matches | high |
| 50 | prior HPND on MnTe | pp. 2-4 | matches | high |
| 48 | 1962 observation in MnF2 | p. 2 | matches | medium |
| 31 | polarized neutrons on MnF2 | pp. 2, 4 | matches | medium |
| 59 | field selection of domains | p. 3 | matches | low |
| 17, 19, 22, 32, 34, 36, 39-41, 51, 54 | background, method basis | various | matches | low |

The remaining references are background or software and method citations of low priority; their records were not checked.

- Incomplete or placeholder citations: none found. Ref. 55 lacks page numbers and an identifier.
- Relevant work not cited: literature on fully compensated ferrimagnets, whose sublattices no symmetry relates (Y. Liu et al., arXiv:2502.15308), which bears directly on the classification on p. 3.
