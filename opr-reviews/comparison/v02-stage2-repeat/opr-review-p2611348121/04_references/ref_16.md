# Reference [16]: Kępa, Focke, Cywiński, Krzywda, Appl. Phys. Lett. 123, 034005 (2023)

**Why it is on the reading list.** Basis of the point-charge model (B-03), prior chemical-potential-shift simulation (A-03), and a source that bears directly on the charge-trap exclusion (F-01).

## 1. Record

Record check: matches (doi:10.1063/5.0151029; arXiv:2303.13968v2).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv v2), read in the abstract, model description and results on ground-state energy shifts. Read at: https://arxiv.org/abs/2303.13968.

## 3. What the source reports

- System, material or population: simulated electron in a gated Si/SiGe quantum dot with charges trapped at the semiconductor-oxide interface.
- Method: insert a point charge at positions near the interface, recompute the electrostatics and the dot ground-state energy; two positions r and r + δr model a TLF; displacements δr ≤ 1 nm, isotropic.
- Conditions or regime: charge density about 10^10 cm⁻²; oxide-interface defects.
- Main results: noise spectra in agreement with experiments for suitable (density, δr) pairs; derivatives of the energy shift with the defect position of about 10 µeV/nm in the plane and about 50 µeV/nm in z "related to a decrease of the distance between the defect and metallic layer, i.e. a decrease of a dipole moment of the electron and its mirror charge".
- Limitations its authors state: they checked tunnelling between the insulator and the metal and found it excluded "unless defect is less than 0.2 nm away from the metal".

Supporting quotation: "shifts of energy levels of the QD that are too large to be reconciled with the experimentally observed noise levels, unless defect is less than 0.2 nm away from the metal" (Sec. on the TLF model, about p.2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "treatment adopted in similar prior work [16, 17]" (p.3) | monopole moving between two positions | B-03 |
| "changes in a quantum dot's chemical potential induced by the TLF [3, 16]" (p.2) | earlier simulation of chemical-potential shifts | A-03 |

## 5. Alignment

- Same system, material or population? Similar (Si/SiGe, gates and oxide); different geometry and lever arms.
- Same regime? Related; the paper's displacements of 1 to 10 Å match the δr ≤ 1 nm of [16].
- Same quantity? Ground-state energy shift of a dot due to a point-charge displacement: the same observable.
- Experiment or theory? Theory, used correctly.
- Does the source report the opposite, or a null result? On charge traps, [16] supports a different picture from Appendix A: for a charge exchanging with the metal gate the energy shift is not an order of magnitude larger than observed at 0.1 nm; its dipole-with-mirror-charge picture and the "50 µeV/nm" scaling in z give roughly 5 µeV (about 0.1 mV gate-referred) at 0.1 nm and 50 µeV (about 1 mV) at 1 nm, versus the paper's 2.4 mV at 0.1 nm and 2.6 to 3.1 mV at 1 nm. The devices differ, so this is a strong flag and not a contradiction.

## 6. Citation verdict

Supports (for B-03 and A-03 as cited). The same source gives a reason to doubt the trap-shift values of Appendix A (see F-01).

## 7. Consequence

B-03 Supported; A-03 Supported. F-01 receives the doubt above as part of its basis (Unsupported, Major).

Citation id in the citations table: C-005
