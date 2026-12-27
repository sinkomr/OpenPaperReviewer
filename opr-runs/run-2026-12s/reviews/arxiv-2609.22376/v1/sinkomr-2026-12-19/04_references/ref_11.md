# Reference [11]: Maciejewski et al., readout-noise mitigation

**Why it is on the reading list.** High priority in Phase 1: with [10], the only support for the literature premise of F-01 (F-11); the title as printed does not match its record.

## 1. Record

Record check: **mismatch** (one field). As cited: "Mitigation of readout noise in near-term quantum devices by classical knowledge-compilation techniques", Quantum 4, 257 (2020), doi:10.22331/q-2020-04-24-257. As found (Crossref): "Mitigation of readout noise in near-term quantum devices by classical post-processing based on detector tomography". First author, year, venue and DOI agree.
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv preprint arXiv:1907.08518v2, read; the journal version was not opened). Read at: https://arxiv.org/abs/1907.08518

## 3. What the source reports

- System, material or population: IBM and Rigetti superconducting devices (readout of up to a few qubits).
- Method: quantum detector tomography, then classical post-processing to correct measured outcome statistics.
- Conditions or regime: readout errors that are dominated by classical noise.
- Main results: improved results of single- and two-qubit tasks on IBM's 5-qubit device after correction.
- Limitations its authors state: the scheme assumes the noise is invertible and classical; coherent errors and finite statistics limit it.

Supporting quotation: "We propose a simple scheme to reduce readout errors in experiments on quantum systems with finite number of measurement outcomes." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2 (same sentence as [10]) | pre-training with simulated noise plus fine-tuning on QPU observables stabilises QNN inference | F-11, F-01 |

## 5. Alignment

- Same system? A different task: readout-error mitigation for small circuits.
- Same regime? No.
- Same quantity? No QNN, no pre-training or fine-tuning (searching the text for "neural network", "pre-train" and "fine-tun" finds nothing).
- Experiment or theory? Both.
- Does the source report the opposite or a null result? No; it is on a different topic.

## 6. Citation verdict

Does not support.

## 7. Consequence

F-11 Unsupported, Minor, as in group_F.md.

Citation id in the citations table: C-002
