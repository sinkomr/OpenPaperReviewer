# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: magnetotransport with Hall decomposition (ad hoc items P-8 to P-12), current-dependent transport (P-13), magnetometry (covered by core cards). All seven core cards apply.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data, code and the supplementary material available? | C-AVAILABILITY | [49], all "SM" pointers |
| P-2 | Do measured and derived quantities carry uncertainties and calibration (geometry factors)? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Are there controls and nulls that separate the claimed cause from ordinary ones? | C-CONTROLS | MSTS30, current series |
| P-4 | Are processing steps (symmetrization, background subtraction, interpolation of maps) stated and shown? | C-PROCESSING | p.2-5 |
| P-5 | Is the evidence in proportion to the claim? | C-EVIDENCE | COC origin, dissipationless transport |
| P-6 | Do numbers and statements agree across text, figures and captions? | C-CONSISTENCY | Figs. 1-4 |
| P-7 | How many samples and devices, and how reproducible? | C-STATISTICS | bulk, D1 |
| P-8 | Is the AHE background modelled with its dependence on rho_xx(B) and M(B), and does the excess survive every reasonable model? Benchmark: Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), doi:10.1103/RevModPhys.82.1539 (text opened later as arXiv:0904.4154, C-012) | ad hoc | Eq. (1), Fig. 2c,d |
| P-9 | Is multiband or field-dependent carrier density excluded, including below the field where rho_xx saturates? Benchmark: Ran et al., Phys. Rev. B 108, 125103, arXiv:2302.13735 (two-hole-band description of this material above TC) | ad hoc | p.2 |
| P-10 | Is the magnetization of the measured piece used for its AHE term? Benchmark: Nagaosa et al. (as P-8) | ad hoc | device fit |
| P-11 | Is a spin-chirality or canting mechanism excluded using the known magnetic structure? Benchmark: Ye et al., Phys. Rev. B 106, L180402, arXiv:2209.13664 | ad hoc | p.5-6 |
| P-12 | Are the sweep protocol and hysteresis shown before antisymmetrization? Benchmark: Zhang et al., Nat. Commun. 15, 3579 (2024), arXiv:2309.06610 (Methods, hysteresis and four-branch antisymmetrization) | ad hoc | p.2 |
| P-13 | Is self-heating measured or excluded at each current (thermometry or pulsed current)? Benchmark: arXiv:2412.01518 (DC against pulsed current in this material) | ad hoc | Figs. 3, 4c,d |

No user concerns. No core item dropped.

## Part B: Reference triage

Record check: `verify_citations.py` on DOIs supplied by the reviewer. "matches" means first author, year and (where given) title agree with the registry. No retraction or correction notice was reported for any record looked up.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [15] Denisov 2018 | basis of rho = rho_c + rho_a decomposition | p.6 | matches | high |
| [16] Grytsiuk 2020 | theoretical basis (CCI, SCI) | p.1, 5 | matches | high |
| [39] Zhang 2022 | basis of COC and its current sensitivity | p.1-4 | matches | high |
| [41] Zhang 2024 | prior Hall peak, attribution to COC, current dependence | p.1-4 | matches | high |
| [43] Das 2025 | powder XRD, Se substitution | p.2, 4 | matches | high |
| [49] supplementary material | evidence for fits and controls | throughout | not found: URL is "www.xyz.com" | high |
| [54] Ye 2022 | magnetic structure, canting | p.6 | matches | medium |
| [48] Ran 2023 | prior Hall data | p.2 | matches | medium |
| [51] May 2017 | TC, structure | p.2 | matches | medium |
| [52] Bera 2025 | step-function AHE method | p.3 | registry had no record for the DOI tried; an arXiv preprint with matching authors and subject (2502.00170) opened | medium |
| [45] Ni 2021 | CMR | p.1 | matches | low |

Background, low priority: [1], [2], [40] (DOI tried had no record; a search gives 10.1103/r22l-y2rr and arXiv:2509.05492), [42], [44], [47], [50], [53] match; [3]-[14], [17]-[38], [46] not checked (no DOI given in the paper).

### Incomplete or placeholder citations

- [49]: "See supplemental material at [www.xyz.com] ... (2025)".
- [32]: author field reads "H. Murayama and other collaborators".

### Relevant work not cited

- Joule-heating studies of current-induced effects in this material: arXiv:2412.01518 (continuous against pulsed current) and arXiv:2502.11048 (time-resolved transport and local magnetometry). A reader would expect them because the paper attributes current-induced suppression to the COC state. Both are disputed by the proponents of the COC picture (arXiv:2509.05492).
