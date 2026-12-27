# Reference [11]: Maciejewski et al., Quantum 4, 257 (2020)

**Why it is on the reading list.** High priority in Phase 1; the other support for the premise of B-04.

## 1. Record

Record check: mismatch: title as cited "...by classical knowledge-compilation techniques"; as found "...by classical post-processing based on detector tomography"
Notices on the source: none found

## 2. Access

Level reached: full text of the arXiv version. Read at: https://arxiv.org/abs/1907.08518

## 3. What the source reports

- System, material or population: IBM and Rigetti superconducting processors
- Method: detector tomography followed by classical correction of outcome statistics
- Conditions or regime: readout errors, up to five qubits
- Main results: significant improvement on several one- and two-qubit tasks and on five-qubit distributions
- Limitations its authors state: coherent errors and finite statistics limit the correction

Supporting quotation: "We propose a simple scheme to reduce readout errors in experiments on quantum systems with finite number of measurement outcomes." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. 1, p. 2 | noise-aware pre-training plus fine-tuning on hardware observables stabilises QNN inference | F-01 |

## 5. Alignment

- Same kind of hardware, different method: correction of readout statistics, not training.
- Gate infidelity and shot noise, named in the citing sentence, are not what the scheme corrects.

## 6. Citation verdict

Does not support: it shows readout-error mitigation by post-processing, without neural networks.

## 7. Consequence

F-01 is Unsupported.

Citation id in the citations table: C-005
