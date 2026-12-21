# Reference [11]: Maciejewski, Zimborás and Oszmaniec, Quantum 4, 257 (2020)

**Why it is on the reading list.** High priority in Phase 1: with [10], the sole support for claim A-04, the stated rationale for headline claim F-02.

## 1. Record

Record check: mismatch (title). As cited: "Mitigation of readout noise in near-term quantum devices by classical knowledge-compilation techniques". As found for the cited DOI (doi:10.22331/q-2020-04-24-257): "Mitigation of readout noise in near-term quantum devices by classical post-processing based on detector tomography". Authors, journal, volume, article number and year agree.
Notices on the source: none found.

## 2. Access

Level reached: full text, as arXiv:1907.08518v2. Read at: https://arxiv.org/abs/1907.08518

## 3. What the source reports

- System, material or population: measurement (read-out) on IBM and Rigetti superconducting processors.
- Method: quantum detector tomography to reconstruct the noisy measurement, then classical inversion of the inferred noise map applied to later outcome statistics.
- Conditions or regime: read-out errors only; the scheme assumes the measurement noise is classical and invertible.
- Main results: for the devices studied, classical noise is the dominant source of read-out error, and the correction improves several tested tasks.
- Limitations its authors state: the scheme corrects read-out noise of the kind it models; it is not a treatment of gate errors.

Supporting quotation: "We propose a simple scheme to reduce readout errors in experiments on quantum systems with finite number of measurement outcomes." (abstract)

A text search of the full text for "pre-train", "fine-tun", "neural network", "QNN" and "simulated noise" returned no relevant passage.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]" (Introduction, p. 2) | That pre-training on a noisy simulator and fine-tuning on processor observables stabilises QNN inference | A-04, F-02 |

## 5. Alignment

- Same system, material or population? Partly: superconducting processors, but no neural network.
- Same regime? No: read-out error mitigation by detector tomography, not training under simulated gate noise.
- Same quantity? No.
- Experiment or theory, and does the paper treat it as the right one? Experiment and theory on a different technique.
- Does the source report the opposite, or a null result? No.

The source does show that classical post-processing calibrated on a device can correct one kind of hardware error, which is loosely related to recalibrating classical heads on hardware features. It is not the result the sentence attributes to it. The paper itself applies no read-out error mitigation of this kind, as far as its text says.

## 6. Citation verdict

Does not support: the source is about read-out error mitigation by detector tomography and does not study quantum neural networks, simulator pre-training or fine-tuning.

## 7. Consequence

A-04 judged Unsupported in `03_scrutiny/group_A.md`. No verdict changed after Phase 3.

Citation id in the citations table: C-003
