# Reference [15]: Dong et al., npj Computational Materials 7, 74 (2021)

**Why it is on the reading list.** High priority in Phase 1; basis of the method and the natural benchmark.

## 1. Record

Record check: matches
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://www.nature.com/articles/s41524-021-00542-4

## 3. What the source reports

- System, material or population: simulated patterns and an XRD-CT set of about 20,000 patterns from a Ni-Pd/CeO2-ZrO2/Al2O3 catalyst
- Method: convolutional network trained on synthetic patterns; ensembles for uncertainty
- Conditions or regime: full-resolution patterns on classical hardware
- Main results: scale factors, lattice parameters and crystallite sizes comparable with Rietveld, orders of magnitude faster
- Limitations its authors state: crystallite size and lattice parameter are hard to predict when a scale factor approaches zero

Supporting quotation: "the network predicts accurate scale factor, lattice parameter and crystallite size maps for all phases, which are comparable to those obtained through full profile analysis using the Rietveld method, also providing a reliable uncertainty measure on the results" (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. 2.1, p. 2 | neural networks can replace iterative refinement for full-profile analysis | F-02 |
| Sec. 1, p. 2 | an established classical framework, not to be surpassed here | E-03 |

## 5. Alignment

- Same technique and a similar data volume; different samples.
- The network predicts more quantities, and gives uncertainties, which the present one does not.

## 6. Citation verdict

Supports: it reports what it is cited for.

## 7. Consequence

F-02 is Supported. The source also shows which comparison is missing (E-03, P-26).

Citation id in the citations table: C-006
