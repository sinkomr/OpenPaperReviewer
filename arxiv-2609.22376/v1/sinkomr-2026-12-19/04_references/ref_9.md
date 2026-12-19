# Reference [9]: Abbas et al., The power of quantum neural networks

**Why it is on the reading list.** High priority in Phase 1: record mismatch, and it is cited as the support for F-12.

## 1. Record

Record check: **mismatch**. As cited: Nature Machine Intelligence 3(9), 786–792 (2021), doi:10.1038/s42256-021-00367-x. As found: Crossref has no record for that DOI; the work with this title, first author Abbas and second author Sutter is Nature Computational Science 1, 403–409 (2021), doi:10.1038/s43588-021-00084-1 (published 2021-06-24). First author, year and title agree; DOI, journal and pages do not.
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv preprint version arXiv:2011.00027v1, which I read; the journal version was not opened). Read at: https://arxiv.org/abs/2011.00027 and https://doi.org/10.1038/s43588-021-00084-1 (Crossref record).

## 3. What the source reports

- System, material or population: quantum and classical neural networks, theory and numerical experiments on small benchmark tasks.
- Method: an information-geometry measure of expressibility (the effective dimension, from the Fisher information); a generalisation bound; the Fisher information spectrum and barren plateaus.
- Conditions or regime: small models in simulation and on one hardware example.
- Main results: certain quantum neural networks reach a higher effective dimension than comparable classical networks and can train faster.
- Limitations its authors state: "the benefits of quantum machine learning are not so clear" in the near term.

Supporting quotation: "we use tools from information geometry to define a notion of expressibility for quantum and classical models." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2: "parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]" | effectiveness of circuits as feature extractors with MLP heads | F-12 |
| p. 3: "coupling the resulting Pauli measurement observables to classical multi-layer perceptron (MLP) decoding heads … [9]" | the architecture of the paper's own model | F-12 |

## 5. Alignment

- Same system, material or population? The source studies generic models on benchmark tasks; no diffraction or experimental data.
- Same regime? Small simulated models.
- Same quantity? Expressibility and trainability, not feature extraction quality with MLP heads.
- Experiment or theory, and does the paper treat it as the right one? Theory and simulation; used for an empirical statement about hybrid pipelines.
- Does the source report the opposite, or a null result? No.

## 6. Citation verdict

Does not support: the paper contains no result on circuits as feature extractors coupled to MLPs (searching the text for "feature extract" and "perceptron" finds nothing relevant), and the printed DOI and venue are wrong.

## 7. Consequence

F-12 stays Unsupported, Minor (see group_F.md). The corrected record is recorded in the citations table.

Citation id in the citations table: C-003
