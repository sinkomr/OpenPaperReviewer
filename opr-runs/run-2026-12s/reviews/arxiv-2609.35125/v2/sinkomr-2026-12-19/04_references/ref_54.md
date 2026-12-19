# Reference [54]: A. F. Young and L. S. Levitov, Capacitance of graphene bilayer as a probe of layer-specific properties, Phys. Rev. B 84, 085441 (2011)

**Why it is on the reading list.** High priority in Phase 1; theoretical basis of the network in Fig. 4c and of Π; a Major verdict on D-06 leans on what it does and does not test.

## 1. Record

Record check: matches (arXiv:1105.1801; the arXiv title is "Capacitance of Graphene Bilayer as a Which-Layer Probe", the journal title is the one cited).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv v2). Read at: https://arxiv.org/abs/1105.1801

## 3. What the source reports

- System: clean and disordered Bernal bilayer graphene between top and bottom gates, theory.
- Method: Hartree-type electrostatic model; compressibility matrix νij = -∂ni/∂vj with Eqs. 21-28 for the top-gate, back-gate and penetration-field capacitances, including short-range disorder (Sec. V).
- Conditions: layer-resolved capacitance in a gap and at finite density.
- Main results: the penetration-field capacitance probes the two layers equally, the top-gate capacitance preferentially samples the near layer; the penetration capacitance Cp contains (C0BLG - ν21).
- Limitations stated: "taking into account the effect of disorder is crucial for developing a sensible model of the experimental data" for low-mobility devices.

Supporting quotation: "the penetration field capacitance probes the two layers equally, whereas the top gate capacitance preferentially samples the near layer" (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. V, Fig. 4c, Eq. 4; SM S15-S35 | the capacitance network and compressibility matrix of BLG | D-06, D-08 |
| Sec. VI, Eq. 6 ("analogous to ... [55]") | polarizability built from top- and bottom-gate capacitances | E-01, E-02 |

## 5. Alignment

- Same system? Yes, dual-gated BLG.
- Same regime? Theory for clean and disordered BLG at dc/low frequency, static compressibility; the paper's readout is at 686 MHz, where the static response needs ωRC ≪ 1 (not discussed in [54], which treats thermodynamic capacitance).
- Same quantity? The paper's CdT is the top-gate charge response with the back gate grounded. I checked this numerically: solving the linear response of YL Eq. 23 for δvb = 0 and CdT = CT0 (1 - δv1/δvt) reproduces the paper's Eq. 4 to four digits for five random compressibility values (with "∥" read as the reciprocal sum, as in SM Eq. S35) and gives Cpen = 4.836 fF at ν = 0 (scratch calculation).
- Experiment or theory? Theory. The paper treats it as the right model.
- Opposite or null result? No.

## 6. Citation verdict

Supports. (Eq. 4 as printed uses "∥" for the reciprocal sum; for capacitors this is a series combination, which SM Eq. S35 makes explicit. Read as a plain parallel sum it would give about 3000 fF.)

## 7. Consequence

D-06: the network is correctly taken from [54], but [54] stresses that disorder is crucial and its compressibility-dependent predictions (transition width, near-layer enhancement) are not compared with the data. No change of verdict.

Citation id in the citations table: C-001
