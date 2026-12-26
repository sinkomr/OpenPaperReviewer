# Checklist and reference triage

## Part A: Checklist

Techniques: synchrotron XRD, DC magnetometry, heat capacity, 133Cs NMR, ESR, NPD, ZF-µSR, THz, EDS. Ad hoc items written for heat capacity, NMR, ESR, NPD and µSR.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties with their origin? | C-UNCERTAINTY | θCW, moment, TN, Ts, entropy |
| P-3 | Are uncertainties of lattice model, constraints and calibration carried into derived values? | C-UNCERTAINTY | entropy, moment, Ahf |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | field dependence, background subtraction |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | 8 K scale, reordering, FM mechanism |
| P-6 | Are processing steps and fit ranges stated and robust? | C-PROCESSING | Cm, fits, µSR |
| P-7 | Does more than one measurement support each headline claim, and do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Are values and sample lists consistent across text, figures and supplement, and recomputable? | C-CONSISTENCY | all |
| P-9 | Is the number of samples and the scatter stated and adequate? | C-STATISTICS | all |
| P-10 | Is the lattice heat capacity tested against alternative models or a non-magnetic analogue before entropy is quoted? | ad hoc (unverified judgement) | Sec. III C |
| P-11 | Is K compared with the magnetization at the NMR field when M(H) is nonlinear? | ad hoc; benchmark C-006 (K-χ analysis of 133Cs shifts) | Supp. VI |
| P-12 | Are ESR g-factors and bond lengths checked against the claimed orbital ground state? | ad hoc; benchmark C-004 | Supp. VII |
| P-13 | Are all symmetry-allowed irreducible representations and moment directions compared, with refinement statistics? | ad hoc; benchmark C-005 | Sec. III E |
| P-14 | Are µSR volume fraction and fit parameters reported for the ordered phases? | ad hoc; benchmark C-007 | Sec. III F |

No core card was dropped. Items on randomization and blinding within C-CONTROLS do not apply to this kind of measurement.

## Part B: Reference triage

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Lebernegg 2013 | theoretical basis for FM in Cu halides | Intro | matches | none | high |
| [11] Han 2022 | comparison compound | Intro | matches | none | medium |
| [12] Queen 2008 | prior synthesis and RT XRD | Intro | matches | none | medium |
| [13] Golubev 2020 | precursor preparation | Sec. II | matches | none | medium |
| [15] ILL data 2025 | the neutron data | Sec. II | not found in Crossref (DataCite DOI; not checked further) | not checked | low |
| [16] Rodríguez-Carvajal 1993 | refinement method | Sec. II | matches | none | medium |
| [21]-[24] | comparison: multi-step ordering | Discussion | [21], [22], [24] match; [23] first-author mismatch is a compound surname | [22] has two corrections (10.1038/s41535-020-0249-x, 10.1038/s41535-020-0230-8) | low |
| [25] Kim 2001 | cited for need of further spin-dynamics study | Discussion | matches | none | low |

Background, low priority (records match; [17] is software documentation, [19] a placeholder for the supplement, [20] a book not checked): [1]-[9], [14], [18], supplementary [1]-[4].

Incomplete citations: [19] "URL will be inserted by the production group"; supplement refers to "Figure Sx(b)".

Relevant work not cited: the antiferrodistortive orbital arrangement known for the square-lattice ferromagnet K2CuF4 (reviewed in arXiv:2308.00433, C-004), which a reader would expect beside a ferromagnetic Cu2+ square net with two short and two long halide bonds.
