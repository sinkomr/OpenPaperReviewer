# Reference [9]: Abbas et al., "The power of quantum neural networks" (2021)

**Why it is on the reading list.** Main outside support for claim A-05; also cited for the design rationale in Sec. 2.1.

## 1. Record

Record check: mismatch (venue, volume, pages, DOI). As cited: Nature Machine Intelligence 3.9 (2021), pp. 786–792, doi:10.1038/s42256-021-00367-x. That DOI does not resolve (HTTP 404 at doi.org; no Crossref record). As found: Amira Abbas, David Sutter, Christa Zoufal, Aurelien Lucchi, Alessio Figalli, Stefan Woerner, "The power of quantum neural networks", Nature Computational Science 1, 403–409 (2021), doi:10.1038/s43588-021-00084-1 (Crossref record). Title, first authors and year agree.
Notices on the source: none found.

## 2. Access

Level reached: full text, as the arXiv version arXiv:2011.00027v1 (the journal version was not opened). Read at: https://arxiv.org/abs/2011.00027

## 3. What the source reports

- System, material or population: quantum neural networks built from a feature map and a variational form, compared with classical feed-forward networks of matched size.
- Method: information geometry; an effective dimension defined from the Fisher information; a generalisation bound; numerical study of Fisher-information spectra; a training run on IBM hardware.
- Conditions or regime: small models, capacity and trainability measures.
- Main results: certain quantum neural networks reach a higher effective dimension and train faster than comparable classical networks.
- Limitations its authors state: the advantage is shown for particular model designs and in terms of these measures.

Supporting quotation: "we use tools from information geometry to define a notion of expressibility for quantum and classical models" (abstract)

A text search of the full text for "multi-layer perceptron", "MLP", "feature extract" and "hybrid" found only two reference-list entries; the body does not couple a circuit to a classical MLP head.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Recent progress in QML has demonstrated that parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]." (Introduction, p. 2) | That circuits are effective feature extractors ahead of classical MLPs | A-05 |
| "Coupling the resulting Pauli measurement observables to classical multi-layer perceptron (MLP) decoding heads allows the network to exploit the expressive representation space of variational circuits … [9]." (Sec. 2.1, p. 2) | That such coupling exploits circuit expressivity | A-05 |

## 5. Alignment

- Same system, material or population? Partly: variational circuits, but as complete models, not as feature extractors feeding an MLP.
- Same regime? No.
- Same quantity? No: effective dimension and training speed, not downstream regression accuracy.
- Experiment or theory, and does the paper treat it as the right one? Mostly theory and numerics.
- Does the source report the opposite, or a null result? No.

## 6. Citation verdict

Does not support: the source does not contain a demonstration of circuits as feature extractors coupled to classical MLPs. It does support a different, narrower statement, that some variational circuits are expressive and trainable.

## 7. Consequence

A-05 judged Unsupported in `03_scrutiny/group_A.md`: the specific demonstration the sentence asserts is not in the source. No verdict changed after Phase 3.

Citation id in the citations table: C-001
