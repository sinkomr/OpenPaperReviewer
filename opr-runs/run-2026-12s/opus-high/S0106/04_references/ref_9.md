# Reference [9]: Abbas, Sutter, Zoufal, Lucchi, Figalli and Woerner, "The power of quantum neural networks"

**Why it is on the reading list.** Medium priority in Phase 1 with a record mismatch; cited support for A-13 and for the hybrid architecture (Sec. 2.1).

## 1. Record

Record check: mismatch. As cited: Nature Machine Intelligence 3.9 (2021), pp. 786–792, doi:10.1038/s42256-021-00367-x (the DOI is not found in Crossref). As found: Nature Computational Science 1, 403–409 (2021), doi:10.1038/s43588-021-00084-1 (title, first author and year agree).
Notices on the source: none found

## 2. Access

Level reached: full text (arXiv version, arXiv:2011.00027v1). Read at: https://arxiv.org/abs/2011.00027

## 3. What the source reports

- System, material or population: binary classification on standard datasets; simulation and the ibmq_montreal 27-qubit device.
- Method: QNN = data feature map, variational circuit, measurement in the σz basis and classical computation of the parity of the output bit strings; effective dimension from the Fisher information.
- Conditions or regime: small qubit numbers; classification.
- Main results: the QNN studied has a higher effective dimension and trains faster than comparable classical networks; hardware training reproduces the trend.
- Limitations its authors state: results are for specific models and small sizes.

Supporting quotation (within the rubric's limit): "The post-processing step measures all qubits in the σz basis and classically computes the parity of the output bit strings." (Sec. 2, model description)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]" (p. 2) | PQC features feeding classical MLPs work as hybrid pipelines | A-13 |
| "leaving continuous parameter regression to dedicated classical towers [9]" (p. 2) | the same | A-13 |

## 5. Alignment

- Same system? QNNs, but with a fixed parity post-processing, not an MLP.
- Same regime? Classification, not regression.
- Same quantity? Expressibility and trainability, not feature-extraction quality.
- Experiment or theory? Both; appropriate as background on QNN power.
- Opposite or null result? No.

## 6. Citation verdict

Supports in part: it supports QNNs with classical post-processing, not circuits used as feature extractors for multi-layer perceptrons.

## 7. Consequence

A-13 judged Partially Supported (Group A).

Citation id in the citations table: C-006
