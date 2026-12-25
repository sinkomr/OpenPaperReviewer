# Phase 1: Checklist and reference triage

## Part A: Checklist
No user concerns. Core cards applied; dropped: C-UNCERTAINTY item 3 is kept only for current/voltage (no other calibrations apply); C-CONTROLS item 2 (blinding) dropped as not meaningful here; C-CONSISTENCY item 4 kept.

Techniques with ad hoc items: I-V resistive switching, impedance spectroscopy, DFT point defects. Not written for XRD, SEM, pulse tests (covered by core items).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data and code available for headline results? | C-AVAILABILITY | all |
| P-2 | Methods detailed enough to repeat? | C-AVAILABILITY | all |
| P-3 | Uncertainties stated and carried through? | C-UNCERTAINTY | V_SET, V_RESET, ON/OFF, energies |
| P-4 | Control where the effect should be absent? | C-CONTROLS | PMMA, SnO2, aging, ion source |
| P-5 | Alternatives tested by measurement? | C-CONTROLS | mechanism, EIS, SEM |
| P-6 | Processing steps described; raw data? | C-PROCESSING | histograms, capacitance, fits |
| P-7 | Evidence in proportion; independent lines? | C-EVIDENCE | headline claims |
| P-8 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Same samples and values everywhere? | C-CONSISTENCY | V_SET, thickness |
| P-10 | Figures show what the text says? | C-CONSISTENCY | Figs 2, 5, 6 |
| P-11 | Number of independent devices stated? | C-STATISTICS | all device results |
| P-12 | Distribution choices and scatter disclosed and consistent? | C-STATISTICS | Fig 2c,d,f |
| P-13 | Device-to-device as well as cycle-to-cycle statistics, one point per cycle per state for endurance? | ad hoc: Lanza et al., ACS Nano 15, 17214 (2021), doi:10.1021/acsnano.1c06980 (abstract) | Figs 2, 6 |
| P-14 | Read voltage, compliance, area and methods of display reported as recommended? | ad hoc: Lanza et al., Adv. Electron. Mater. 5, 1800143 (2019), doi:10.1002/aelm.201800143 (abstract only; the specific items are unverified judgement) | Figs 2, 5, 6 |
| P-15 | EIS spectra stationary (state unchanged during sweep) and checked? | ad hoc: Hallemans et al., arXiv:2304.08126 | Fig 5c,d |
| P-16 | DFT formation energies given with stated chemical potentials, corrections and a consistent reference? | ad hoc: Freysoldt et al., Rev. Mod. Phys. 86, 253 (2014), doi:10.1103/RevModPhys.86.253 (abstract); Broberg et al., arXiv:1611.07481 | Fig 1c |
| P-17 | Nanobattery/polarisation effects considered for near-zero features? | ad hoc: Valov et al., Nat. Commun. 4, 1771 (2013), doi:10.1038/ncomms2784 | Fig 4b |

## Part B: Reference triage
Record checks by DOI (verify_citations.py) or Crossref bibliographic search; no retraction or correction notice was returned for any record checked.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [20] | theoretical basis of EIS interpretation | 2.3 | matches | high |
| [35] | support for PMMA role, neuromorphic potential | 2.2, 2.3 | matches | high |
| [38]/[44] | "largely unexplored"; prior AgBiS2 memristor | 1 | matches (duplicate entry) | medium |
| [45] | prior AgBiS2 memristor | 1 | record found by Crossref search | medium |
| [54] | basis of I ~ V^m analysis | 2.3 | matches | medium |
| [39],[40] | AgBiS2 properties | 1 | matches | medium |
| [46],[50] | SQS, NEB | 2.1 | matches | medium |
| [53] | mechanism review | 2.2 | matches | low |

Background (low; Crossref bibliographic search, not field-by-field): [1]-[5], [7]-[17], [19], [21]-[24], [27]-[34], [36], [37], [41]-[43], [47]-[49], [51], [52]. Not checked: [6]; [25], [26] (checked jointly, [26] found); [18] (the search returned a different work, so not confirmed either way).

Incomplete citations: none. Uncited relevant work: Valov et al. 2013 (nanobattery), relevant to the near-zero-voltage feature of Fig. 4.
