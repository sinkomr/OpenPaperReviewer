# Checklist and reference triage

## Part A: Checklist

Techniques: AFM/MFM, lateral IV and gate transport, dI/dV, monochromated STEM-EELS. Ad hoc items were written for MFM, dI/dV spectroscopy and EELS.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 6–14 |
| P-3 | Is there a control where each effect should be absent (flat plate, non-magnetic tip, bare grid)? | C-CONTROLS | Figs. 3, 6–14 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline claims |
| P-5 | Is every processing step (dI/dV, ZLP removal) described and robust, with raw data shown? | C-PROCESSING | Figs. 10, 12–15 |
| P-6 | Is evidence in proportion to tier-3 claims, and do independent methods agree? | C-EVIDENCE | abstract, Sec. 3 |
| P-7 | Do values, units, figures and text agree? | C-CONSISTENCY | whole paper |
| P-8 | Are numbers of crystals and devices stated and results replicated? | C-STATISTICS | Figs. 3–15 |
| P-9 | MFM: are electrostatic and topographic contributions excluded (lift-height series, tip reversal, non-magnetic tip)? Benchmark: C-005 | ad hoc | Fig. 3 |
| P-10 | dI/dV: is the probe spectroscopic (e.g. tunneling) and is energy resolution consistent with temperature? Benchmark: C-001 (low-temperature STS); thermal width 3.5 kT is unverified textbook judgement | ad hoc | Fig. 10 |
| P-11 | EELS: are ZLP tail, resolution and substrate signal controlled? Benchmark: C-012 | ad hoc | Figs. 12–15 |

No core card was dropped. The run is standard, so there are no `user` items.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references that have identifiers; all found records agree with first author and title where comparable. Year differences: ref. 2 (Breunig and Ando, record 2021, cited 2022). No retraction or correction notice was reported.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| 3, 22 | basis of MFM method and phase model | pp. 1, 5, 7 | matches | high |
| 7 | synthesis and twinned structure | pp. 3, 4 | matches | high |
| 12 | sole support for edge states in flat 2D Sb2Te3 | p. 2 | book; arXiv version exists | high |
| 14 | 0.155 eV IR feature | pp. 2, 21 | matches | high |
| 18–20 | dislocation states | p. 5 | matches | high |
| 27 | thickness-dependent gap | p. 9 | matches | medium |
| 44, 45 | plasmon assignments | pp. 17–18 | matches | medium |
| 33, 34 | Pd/Pt do not form compounds | p. 13 | matches | medium |
| 43 | ZLP subtraction | p. 16 | matches | medium |

Background, low priority (records match or not checked for lack of identifier): 1, 2, 4–6, 8–11, 13, 15–17, 21, 23–26, 28–32, 35–42, 46–59.

Incomplete or odd citations: ref. 22 cited for the BHZ model (p. 22); ref. 59 "A. Michetti" repeats ref. 4 (P. Michetti); refs. 15, 16, 17 and 41 are general pointers.

Relevant work not cited: Jiang et al., Phys. Rev. Lett. 108, 016401 (2012), which measured the thickness limit of Sb2Te3 films as a 3D topological insulator (C-001); it bears directly on whether these crystals are 2D.
