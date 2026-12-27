# Reference [10]: Gentile et al., "Learning models of quantum systems from experiments", Nat. Phys. 17, 837 (2021)

**Why it is on the reading list.** High priority in Phase 1: one of two sole supports for the training premise (A-12) behind headline F-02.

## 1. Record

Record check: matches (Crossref: Gentile and 8 more; 2021; Nature Physics; doi:10.1038/s41567-021-01201-7)
Notices on the source: none found

## 2. Access

Level reached: full text (arXiv version, arXiv:2002.06169v1; 17,700 words searched). Read at: https://arxiv.org/abs/2002.06169

## 3. What the source reports

- System, material or population: an electron spin of a nitrogen-vacancy centre interacting with its spin bath; numerical test systems.
- Method: the Quantum Model Learning Agent, an agent-based Bayesian approach that proposes and tests Hamiltonian models against measured data, using a quantum or classical simulator as a subroutine.
- Conditions or regime: learning Hamiltonian terms from experimental time-series data.
- Main results: retrieval of meaningful Hamiltonian models; success rates up to 86 % in numerical tests.
- Limitations its authors state: not relevant to the use made of it.

Supporting quotation (within the rubric's limit): "Here, we propose and demonstrate an approach to retrieving a Hamiltonian model from experiments, using unsupervised machine learning." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]" (p. 2) | that noise-aware simulator pre-training plus QPU fine-tuning stabilises QNN inference | A-12, F-02 |

## 5. Alignment

- Same system, material or population? No: Hamiltonian learning of a physical spin system, not a QNN classifier or regressor.
- Same regime? No.
- Same quantity? No: model selection over Hamiltonians, not stability of QNN inference.
- Experiment or theory, and does the paper treat it as the right one? Experiment and numerics; the paper treats it as evidence for a training scheme it does not contain.
- Does the source report the opposite, or a null result? No. A search of the full text for "pre-train", "fine-tun", "neural network", "perceptron", "feature extract" and "hybrid" found only one use of "neural network", in the introduction's survey of methods for learning classical dynamics; none concerns a QNN or its training.

## 6. Citation verdict

Does not support: the source is about learning Hamiltonian models from experiments and contains no QNN pre-training or fine-tuning.

## 7. Consequence

A-12 judged Unsupported (Group A). F-02 is judged on the paper's own evidence.

Citation id in the citations table: C-004
