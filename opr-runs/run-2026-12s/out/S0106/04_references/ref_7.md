# Reference [7]: Farhi and Neven, Classification with quantum neural networks on near-term processors

**Why it is on the reading list.** Medium priority: cited with [6] for "within reasonable operational timeframes" (E-04) and for the hybrid decomposition.

## 1. Record

Record check: matches (arXiv:1802.06002, 2018).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv v2, read). Read at: https://arxiv.org/abs/1802.06002

## 3. What the source reports

- System, material or population: binary classification of bit strings and MNIST digits with a quantum neural network.
- Method: a parametrised circuit with a single readout qubit, trained by gradient methods; numerical simulation.
- Conditions or regime: simulation for near-term processors.
- Main results: a QNN design that can represent any Boolean label function and be trained.
- Limitations its authors state: not relevant here.

Supporting quotation: "We introduce a quantum neural network, QNN, that can represent labeled data, classical or quantum, and be trained by supervised learning." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2: "within reasonable operational timeframes [7, 6]" | operational timeframes for hardware processing | E-04 |

## 5. Alignment

- Same system? No: a QNN design paper in simulation.
- Same quantity? No timing of any hardware run on experimental data.
- Opposite or null result? No.

## 6. Citation verdict

Does not support (for the timing statement; the source is a general reference for the QNN idea). [6] was not opened in Phase 4; in Phase 7 it was opened (C-012, abstract and arXiv text): an overview of variational algorithms with no timing of hardware runs on experimental data, so the verdict is unchanged.

## 7. Consequence

E-04 stays Partially Supported, Minor: the timing rests on the paper's own measurements, not on [7].

Citation id in the citations table: C-007
