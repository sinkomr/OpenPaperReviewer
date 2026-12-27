# Checklist and reference triage

## Part A: checklist
Techniques: neutron total scattering with real-space bundle modelling (items written), 2D molecular dynamics / Monte Carlo (items written), 3D atomistic MD (no separate items). The C-AVAILABILITY, controls, processing, statistics, uncertainty, evidence and consistency cards all apply; C-CONTROLS 2 (blinding) is dropped as not applicable to instrument data of this kind.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Uncertainties stated and carried through, including model systematics? | C-UNCERTAINTY | Table 1, Fig. 4 |
| P-3 | Calibration of pressure, Q resolution described? | C-UNCERTAINTY | §2 |
| P-4 | Is there a control where no expansion is expected (non-adsorbing or isotope-contrast gas)? | C-CONTROLS | §3.2 |
| P-5 | Are alternatives to expansion and to each mechanism tested? | C-CONTROLS | §3.2, §3.4 |
| P-6 | Every processing step described; raw data shown; robust to choices? | C-PROCESSING | Fig. 2–4 |
| P-7 | Evidence proportional to claims; conclusions matched to results? | C-EVIDENCE | abstract, §4 |
| P-8 | Values consistent between text, table, figures; derived numbers recomputable? | C-CONSISTENCY | whole paper |
| P-9 | Number of samples, repeats, selection of shown data? | C-STATISTICS | §2, Fig. 3, 6 |
| P-10 | Does the diffraction model include the coherent scattering of the adsorbate? (benchmark: Bienfait et al., Phys. Rev. Lett. 91, 035503 (2003), doi:10.1103/PhysRevLett.91.035503) | ad hoc | Eq. 12 |
| P-11 | Is the inelasticity correction for hydrogen validated? (benchmark: Soper, Mol. Phys. 107, 1667 (2009), doi:10.1080/00268970903025667; abstract read in Phase 7; the item itself is the review's judgement) | ad hoc | §2.2 |
| P-12 | Are simulated barriers compared with the experimental timescale through an activation-rate estimate? (unverified judgement: standard transition-state estimate) | ad hoc | §3.4 |
| P-13 | Is the interaction size parameter tied to the real molecule, and is convergence with run time shown? (unverified judgement) | ad hoc | §2.5.2, Fig. 6 |

## Part B: reference triage
| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 14 | sole support for the hysteresis and uptake; comparison for model parameters | abstract, §1, §2, §3 | matches | none seen | high |
| 47 | source of g and h comparison | §3.1 | matches | none seen | high |
| 27 | theoretical basis (restricted diffusion) | §1, §3.4 | matches | none seen | medium |
| 23 | theoretical basis (loading-dependent gate) | §1, §3.4 | matches | none seen | medium |
| 28 | contrast with earlier carbon hysteresis | §1 | matches | none seen | medium |
| 12 | DWCNT uptake comparison, simulation radius | §1, §2.5.1 | matches | none seen | medium |
| 46 | Debye–Waller comparison | §3.1 | matches | none seen | medium |

Background, low priority: [1]–[11], [13], [16]–[22], [24]–[26], [30], [32]–[34], [36]–[38], [40]–[45], [48], [49] — records checked with `verify_citations.py`, all match; [15], [29], [31], [35], [39], [50] carry no DOI and were not checked.

Placeholder citations: none. [50] points to a journal supplement for a paper with no journal publication found.

Relevant work not cited: Bienfait et al., Phys. Rev. Lett. 91, 035503 (2003) (adsorbate position can mimic lattice dilation in neutron diffraction of nanotube bundles); Bienfait et al., Phys. Rev. B 70, 035410 (2004) (no overall bundle dilation on H2 and other gas uptake in SWCNT bundles); Calbi, Toigo and Cole, arXiv:cond-mat/0011509 (predicted dilation on H2 uptake).
