# Reference [10]: Gentile et al., Learning models of quantum systems from experiments

**Why it is on the reading list.** High priority in Phase 1: with [11], the only support for the literature premise of F-01 (F-11).

## 1. Record

Record check: matches (Nature Physics 17, 837–843 (2021); first author, year, title agree).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv preprint arXiv:2002.06169v1, read; the journal version was not opened). Read at: https://arxiv.org/abs/2002.06169

## 3. What the source reports

- System, material or population: a nitrogen-vacancy electron spin interacting with its spin bath (experiment) and numerical models.
- Method: unsupervised machine learning (an automated agent) to retrieve a Hamiltonian model from experimental data.
- Conditions or regime: single NV centre; success rates up to 86 % in numerical tests.
- Main results: a Hamiltonian model of the system can be recovered from data.
- Limitations its authors state: none relevant here.

Supporting quotation: "we propose and demonstrate an approach to retrieving a Hamiltonian model from experiments, using unsupervised machine learning." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2: "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]" | pre-training with simulated noise plus fine-tuning on QPU data stabilises QNN inference | F-11, F-01 |

## 5. Alignment

- Same system? No: a spin-bath Hamiltonian-learning study, not a QNN.
- Same regime? No.
- Same quantity? No: no QNN stability, no pre-training or fine-tuning (searching the text for "neural network", "pre-train", "fine-tun" and "variational" finds nothing).
- Experiment or theory? Experiment on an NV centre.
- Does the source report the opposite or a null result? No; it is on a different topic.

## 6. Citation verdict

Does not support.

## 7. Consequence

F-11 Unsupported, Minor, as in group_F.md. F-01 is judged on its own evidence and does not rely on [10].

Citation id in the citations table: C-001
