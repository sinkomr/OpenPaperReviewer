# Reference [17]: Wakabayashi 2019, BO-MBE of SrRuO3

**Why it is on the reading list.** High priority: basis of run-count comparison.

## 1. Record

Record check: matches
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/1908.00739v1.
Version read: arXiv:1908.00739v1, preprint; published version not opened
Open copies searched for (when the published full text was not opened): Read as arXiv:1908.00739v1 (relevant passages); published version not opened.

## 3. What the source reports

- System, material or population: SrRuO3 thin films
- Method: GP-based Bayesian optimisation, one parameter at a time
- Conditions or regime: Ru flux, temperature, nozzle distance
- Main results: RRR over 50 in 24 MBE runs
- Limitations its authors state: not noted in the passages read

Supporting quotation: "developed in only 24 MBE growth runs in which the Ru flux rate, growth temperature, and O3-nozzle-to-substrate distance were optimized." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. IV | 24–44 iterations, BO "outside an active learning framework" | F-03, F-04, F-05 |

## 5. Alignment

Different material and target. The loop updates the model with each new growth, which is active learning. Experiment.

## 6. Citation verdict

Supports in part: the run count. The study updates its model after each growth, so "outside an active learning framework" holds only if that means a loop with no human in it.

## 7. Consequence

F-03, F-04 as given.

Citation id in the citations table: C-001
