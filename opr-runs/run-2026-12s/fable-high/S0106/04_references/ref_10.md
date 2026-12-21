# Reference [10]: Gentile et al., Nature Physics 17, 837 (2021)

**Why it is on the reading list.** High priority in Phase 1: with [11], the sole support for claim A-04, the stated rationale for headline claim F-02.

## 1. Record

Record check: matches (A. A. Gentile, B. Flynn, et al., "Learning models of quantum systems from experiments", Nature Physics 17, 837–843 (2021), doi:10.1038/s41567-021-01201-7).
Notices on the source: none found.

## 2. Access

Level reached: full text, as the arXiv version arXiv:2002.06169v1 (the journal version was not opened). Read at: https://arxiv.org/abs/2002.06169

## 3. What the source reports

- System, material or population: an electron spin in a nitrogen-vacancy centre interacting with its spin bath; also numerical tests.
- Method: an unsupervised machine-learning agent that proposes and tests candidate Hamiltonian models against experimental data.
- Conditions or regime: characterisation of a quantum system, not computation on a quantum processor.
- Main results: the agent retrieves a Hamiltonian model, "finding success rates up to 86%".
- Limitations its authors state: not relevant to the use made of it here.

Supporting quotation: "Here, we propose and demonstrate an approach to retrieving a Hamiltonian model from experiments, using unsupervised machine learning." (abstract)

A text search of the full text for "pre-train", "fine-tun", "variational", "neural network", "shot noise" and "gate infidel" returned no passage about training or stabilising a quantum neural network.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]" (Introduction, p. 2) | That pre-training on a noisy simulator and fine-tuning on processor observables stabilises QNN inference | A-04, F-02 |

## 5. Alignment

- Same system, material or population? No: a spin system being characterised, not a quantum neural network.
- Same regime? No.
- Same quantity? No: the source learns Hamiltonian models; the paper's sentence is about inference accuracy of a QNN under noise.
- Experiment or theory, and does the paper treat it as the right one? Experiment and numerics, on a different question.
- Does the source report the opposite, or a null result? No. It does not address the question.

## 6. Citation verdict

Does not support: the source concerns learning Hamiltonian models of a spin system and contains nothing on noise-aware pre-training or fine-tuning of quantum neural networks.

## 7. Consequence

A-04 judged Unsupported in `03_scrutiny/group_A.md` on the basis of this file and `ref_11.md`. No verdict changed after Phase 3.

Citation id in the citations table: C-002
