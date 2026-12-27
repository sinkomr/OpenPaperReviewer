# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques in the paper: variational quantum circuits on superconducting hardware; neural-network regression; Rietveld analysis; XRD-CT; synthetic training data. Ad hoc items were written for the quantum model, the regression benchmark and the Rietveld reference.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | p. 12 |
| P-2 | Is the code available and does it match the text? | C-AVAILABILITY 2 | p. 12, Sec. 2 |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY 1 | Figs. 5-9 |
| P-4 | Are uncertainties of the reference carried into the agreement? | C-UNCERTAINTY 2 | Figs. 7-9 |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY 3 | Sec. 2.6 |
| P-6 | Is there a comparison in which the claimed effect of the circuit or of noise-aware training should be absent? | C-CONTROLS 1 | Secs. 2.3, 3 |
| P-7 | Were analysis choices fixed before the experimental maps were seen? | C-CONTROLS 2 | Sec. 2.5 |
| P-8 | Are ordinary alternatives tested by a measurement? | C-CONTROLS 3 | Secs. 3, 4 |
| P-9 | Is every step from raw prediction to published map described? | C-PROCESSING 1 | Figs. 7-9 |
| P-10 | Are unprocessed predictions shown or available? | C-PROCESSING 2 | Figs. 7-9 |
| P-11 | Do the results survive other windows and binnings? | C-PROCESSING 3 | Sec. 2.7 |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE 1 | Sec. 4 |
| P-13 | Is there more than one line of evidence? | C-EVIDENCE 2 | Secs. 3.2, 3.3 |
| P-14 | Do the conclusions match the results? | C-EVIDENCE 3 | abstract, Sec. 4 |
| P-15 | Are any values beyond an established limit? | C-EVIDENCE 4 | Fig. 5 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | abstract, Table 2 |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Figs. 5, 6; Table 2 |
| P-18 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 5-9 |
| P-19 | Do separate panels hold separate data? | C-CONSISTENCY 4 | Figs. 7-9 |
| P-20 | Unit of replication and number of samples? | C-STATISTICS 1 | both devices |
| P-21 | Effect sizes with uncertainties? | C-STATISTICS 2 | Figs. 7-9 |
| P-22 | Analysis choices and exclusions disclosed? | C-STATISTICS 3 | masks |
| P-23 | Scatter that fits the measurement? | C-STATISTICS 4 | Figs. 7-9 |
| P-24 | Is the quantum model compared with a like-for-like classical model, and with the circuit's quantum features removed? | ad hoc, C-003 | Sec. 3 |
| P-25 | Are hardware features compared with noiseless and noisy simulation of the same circuit? | ad hoc, unverified judgement | Sec. 2.3 |
| P-26 | Does the regression give an uncertainty per prediction, as the group's earlier network did? | ad hoc, C-006 | Figs. 7-9 |
| P-27 | Is the Rietveld reference well determined in the window used? | ad hoc, unverified judgement | Fig. 4 |
| P-28 | Does the simulated gate noise cover the whole executed circuit, including state preparation and routing? | ad hoc, unverified judgement | Sec. 2.3 |

Dropped: none of the core-card items.

## Part B: Reference triage

Records were looked up with the method's script (Crossref and arXiv).

| Ref. | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] PQ-Net | basis of the method; benchmark | pp. 2 | matches | none found | high |
| [10] Gentile 2021 | one of two supports for noise-aware training | p. 2 | matches | none found | high (sole outside support for the premise of B-04) |
| [11] Maciejewski 2020 | the other support for the same | p. 2 | mismatch: the title is "...by classical post-processing based on detector tomography", not "...by classical knowledge-compilation techniques"; the DOI resolves once the lost hyphen is restored | none found | high |
| [9] Abbas 2021 | support for hybrid circuit plus MLP | p. 2 | mismatch: published in Nature Computational Science 1 (2021), doi:10.1038/s43588-021-00084-1; the journal and DOI given do not resolve | none found | medium |
| [17] Li 2019 | the SOFC sample | p. 6 | matches | none found | medium |
| [24] TOPAS | software of the reference analysis | p. 7 | matches | none found | low |
| [25]-[30] | limits of variational models | p. 12 | match | none found | low |

Background, low priority: [1]-[8], [12]-[14], [16], [18]-[23], [31]. All records looked up match, except [3] (a book, not checked). The identifier lookup for [31] timed out, and its arXiv page was opened instead and matches in title and first authors.

Incomplete citations in the text: none. Reference [14], cited for "experimental powder X-ray diffraction data [14]" (p. 2), is the quantum-volume paper and concerns the hardware, not diffraction.

Relevant work not cited:

- F. Adams et al., Quantum Kernel Machine Learning for Autonomous Materials Science, arXiv:2601.11775 (January 2026): quantum kernels evaluated on a trapped-ion processor for measured XRD patterns. A reader would expect it beside the priority statement on p. 2 (C-002).
- J. Bowles et al., Better than classical?, arXiv:2403.07059 (2024): why quantum models need classical baselines and an entanglement-free variant (C-003).
