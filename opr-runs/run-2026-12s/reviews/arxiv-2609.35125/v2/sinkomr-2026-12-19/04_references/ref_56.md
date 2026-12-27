# Reference [56]: K. Maji et al., Superconducting Cavity-Based Sensing of Band Gaps in 2D Materials, Nano Lett. 24, 4369 (2024)

**Why it is on the reading list.** High priority in Phase 1; the only outside support for "gate reflectometry" and the benchmark for the novelty of F-02 and the screening-penetration picture in D-06.

## 1. Record

Record check: matches (arXiv:2403.05867).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv v1). Read at: https://arxiv.org/abs/2403.05867

## 3. What the source reports

- System: dual-gated hBN-encapsulated BLG used as a coupling capacitor of a half-wave superconducting coplanar-waveguide cavity.
- Method: transmission through the cavity against n and D; the resonance shift gives a capacitance C2 that is interpreted with a penetration-field-capacitance formula (their Eq. 2) to extract the inverse density of states.
- Regime: BLG with a gap opening in D, cavity frequency of the order of GHz.
- Main results: the resonance shifts with the gap; extracted C2 rises as the gap opens (screening decreases).
- Limitations stated: not in the passage read; the work is presented as a demonstrator.

Supporting quotation: "The extracted capacitance C2 represents the penetration field capacitance between the top gate and bottom gate, where grounded BLG screens the electric field due to its finite DOS" (Sec. on capacitance, p. 10)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Intro: "In gate reflectometry [56], the microwave signal is coupled to a gate electrode" | gate-coupled readout of a 2D device | F-02 |
| Sec. I, II: "[56] (Fig. 1f)" | screening in the metallic phase, penetration in the insulating phase; resonance shift between phases | B-02, D-06, D-07 |

## 5. Alignment

- Same system? Yes (BLG heterostructure, dual gates).
- Same regime? A GHz cavity with transmission, against the paper's lumped LC reflectometry at 686 MHz.
- Same quantity? Capacitance and gap; the same screening/penetration picture.
- Experiment or theory? Experiment; the paper uses it as precedent.
- Opposite or null result? No. Note the resonance shifts downward when the gap opens in [56] (Fig. 4: "The resonant frequency is shifting downward with the gap opening") and the capacitance C2 rises, because their cavity measures the penetration capacitance as the coupling element; in the present device the top-gate capacitance falls. The paper cites [56] for the frequency shift in the sense of a shift between the two phases, which holds, with the opposite sign set by the circuit topology.

## 6. Citation verdict

Supports in part. The source supports gate-coupled microwave sensing of the BLG band gap with the same screening/penetration picture; its topology and sign of the shift differ.

## 7. Consequence

F-02, D-06, D-07: the novelty is the lumped-element reflectometer and the absolute capacitance extraction, not the physical picture. No verdict change.

Citation id in the citations table: C-002
