# Reference [11]: Maciejewski, Zimborás and Oszmaniec, "Mitigation of readout noise in near-term quantum devices by classical post-processing based on detector tomography", Quantum 4, 257 (2020)

**Why it is on the reading list.** High priority in Phase 1: the second sole support for the training premise (A-12) behind headline F-02.

## 1. Record

Record check: mismatch. Title as cited: "Mitigation of readout noise in near-term quantum devices by classical knowledge-compilation techniques"; title as found: "Mitigation of readout noise in near-term quantum devices by classical post-processing based on detector tomography". Authors, venue, volume, year and DOI (10.22331/q-2020-04-24-257) agree.
Notices on the source: none found

## 2. Access

Level reached: full text (arXiv version, arXiv:1907.08518v2). Read at: https://arxiv.org/abs/1907.08518

## 3. What the source reports

- System, material or population: superconducting transmon devices from IBM and Rigetti.
- Method: quantum detector tomography to reconstruct the measurement POVM, then classical post-processing to correct outcome statistics.
- Conditions or regime: readout (measurement) noise that is predominantly classical.
- Main results: readout noise on these devices is mostly classical; correcting it improves state and process tomography and small algorithms.
- Limitations its authors state: coherent errors and finite statistics limit the correction.

Supporting quotation (within the rubric's limit): "We propose a simple scheme to reduce readout errors in experiments on quantum systems with finite number of measurement outcomes." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference … [10, 11]" (p. 2) | that noise-aware pre-training plus QPU fine-tuning stabilises QNN inference | A-12, F-02 |

## 5. Alignment

- Same system? Same kind of hardware (IBM transmons), but no QNN.
- Same regime? Readout noise only.
- Same quantity? No: corrected measurement statistics, not QNN inference stability.
- Experiment or theory? Experiment and analysis; the paper cites it for a training scheme it does not describe.
- Opposite or null result? No. The full text contains no pre-training, fine-tuning or neural network.

## 6. Citation verdict

Does not support: the source corrects readout errors by detector tomography; it does not pre-train or fine-tune a QNN.

## 7. Consequence

A-12 judged Unsupported (Group A). The source does bear on a gap the paper leaves open: the paper does not say whether readout errors were mitigated (Topic 2).

Citation id in the citations table: C-005
