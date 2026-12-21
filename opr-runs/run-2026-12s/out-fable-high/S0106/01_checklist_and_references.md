# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. A hybrid quantum–classical neural network: amplitude encoding, a six-qubit variational circuit, Pauli-expectation features, classical MLP heads; trained on a noisy simulator and run on IBM superconducting processors. **Ad hoc items written (P-22, P-23).**
2. Machine-learning regression as a substitute for full-profile refinement of powder patterns, trained on synthetic patterns. **Ad hoc item written (P-24).**
3. Rietveld quantitative phase analysis, used to build the synthetic libraries and as the reference the maps are compared with. **Ad hoc items written (P-25, P-26).**
4. XRD-CT acquisition and reconstruction at two synchrotron beamlines. No ad hoc items: the acquisition is described with standard parameters and no headline claim turns on it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Data Availability, p. 12 |
| P-2 | Is the analysis code available, or the analysis described well enough to write it again? | C-AVAILABILITY 2 | Code Availability, p. 12; Sec. 2 |
| P-3 | Does each reported quantity (R², RMSE, relative errors, Rwp, the Rietveld map values) carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | Figs. 5–9; Sec. 3 |
| P-4 | Are uncertainties carried into derived quantities: shot noise into the features and predictions, the uncertainty of the Rietveld reference into the "relative error"? | C-UNCERTAINTY 2 | Sec. 2.4; Figs. 7–9 |
| P-5 | Is the calibration of each instrument described: detector calibration, and the state of the quantum processors (gate and readout errors) when the data were taken? | C-UNCERTAINTY 3 | Sec. 2.4, 2.6, 2.7 |
| P-6 | Is there a comparison in which the claimed contribution should be absent: the same heads on exactly computed features, on a classical 18-feature reduction or on the 64 bins; hardware features without recalibration; training without noise injection? | C-CONTROLS 1 | Sec. 3.1; Conclusions |
| P-7 | Were steps taken to stop expectations shaping the result: a held-out test set, experimental data kept out of training, analysis choices fixed in advance? | C-CONTROLS 2 | Sec. 2.2, 2.5 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued? | C-CONTROLS 3 | Sec. 3.1–3.3; Conclusions |
| P-9 | Is each step between the measured patterns and the plotted maps and metrics described well enough to repeat: cropping, binning, normalisation, masks, the definition of relative error, the normalisation of scale factors? | C-PROCESSING 1 | Sec. 2.2, 2.7; Figs. 5–9 |
| P-10 | Are the unprocessed data (reconstructed patterns, hardware measurement records) shown or available beside the processed results? | C-PROCESSING 2 | Data Availability; Fig. 4 |
| P-11 | Do the results survive reasonable changes to the processing choices: 64 bins, angular window, max-pooling against interpolation, shot count? | C-PROCESSING 3 | Sec. 2.7 |
| P-12 | Does more than one independent kind of evidence support each headline claim? | C-EVIDENCE 2 | Figs. 5–9 |
| P-13 | Does each conclusion in the abstract and final section correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract; Sec. 4 |
| P-14 | Does any quoted or plotted value lie beyond an established limit, and does the paper account for it? | C-EVIDENCE 4 | Figs. 5–6 (R² and RMSE pairs) |
| P-15 | Are the same samples, counts and values given everywhere: pattern counts, shot counts, timings, phase names? | C-CONSISTENCY 1 | Abstract; Sec. 2.3–2.4; Fig. 2; Table 2 |
| P-16 | Can the quoted statistics and derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Sec. 2.4; Table 2; Figs. 5–6 |
| P-17 | Does each figure show what the text says it shows, with axes, scales and labels that allow a check? | C-CONSISTENCY 3 | Figs. 5–9 |
| P-18 | Where panels are presented as separate results (Rietveld against HQNN; weight fractions against scale factors), do they show different data? | C-CONSISTENCY 4 | Figs. 7–9 |
| P-19 | Is the number of independent units behind each result stated: samples, trained networks, hardware runs, test patterns? | C-STATISTICS 1 | Sec. 2.5, 3 |
| P-20 | Are the choices that affect the result disclosed: which metrics and which systems are shown, how the "representative" insets were chosen, exclusions? | C-STATISTICS 3 | Figs. 5–9 |
| P-21 | Is the spread in the data what the stated measurement should give, no larger and no smaller? | C-STATISTICS 4 | Fig. 6; Sec. 2.4 |
| P-22 | Is the quantum model compared with classical models of matched size, and is it shown what the quantum processing contributes? | ad hoc; benchmark C-009, C-011 | Sec. 3; Conclusions |
| P-23 | Are the hardware circuit resources reported, including state preparation for amplitude encoding (two-qubit gate count, depth), the shots per observable, and a comparison of hardware results with noiseless simulation? | ad hoc; benchmark C-010 | Sec. 2.1, 2.4; Fig. 1 |
| P-24 | Is the learned surrogate compared with refinement pattern by pattern with quantitative error statistics, and does it give a measure of its own uncertainty? | ad hoc; benchmark C-004 | Figs. 7–9 |
| P-25 | Is the Rietveld reference documented (refined parameters, background, peak shape, preferred orientation, agreement indices), and is its fit good enough to serve as a reference? | ad hoc; benchmark C-008 | Sec. 3.1; Fig. 4 |
| P-26 | Are weight fractions obtained from scale factors by the standard scale × cell mass × cell volume relation? | ad hoc; benchmark C-007 | Eq. (2) |

Benchmarks for the ad hoc items, all opened in this run:

- C-004: Dong et al., npj Comput. Mater. 7, 74 (2021), the paper's ref. [15] (full text). It compares a network with Rietveld on about 20,000 patterns, reports the difference in Rwp and gives an uncertainty map from a deep ensemble.
- C-007: Hill and Howard, J. Appl. Cryst. 20, 467 (1987) (abstract). W_p = S_p(ZMV)_p / Σ_i S_i(ZMV)_i.
- C-008: McCusker et al., J. Appl. Cryst. 32, 36 (1999) (abstract). IUCr guidelines covering background, peak shape, refinement of profile and structural parameters, and interpretation of R values.
- C-009: Bowles, Ahmed and Schuld, arXiv:2403.07059 (abstract). A benchmark study in which classical models outperformed quantum classifiers and removing entanglement often did no harm.
- C-010: Shende, Bullock and Markov, arXiv:quant-ph/0406176 (full text). An arbitrary n-qubit state can be prepared with at most 2^(n+1) − 2n CNOT gates; restricting to nearest-neighbour gates raises the count by almost an order of magnitude.
- C-011: Shin, Teo and Jeong, arXiv:2307.06937, the paper's ref. [29] (abstract). Whether a classical model can replace a given quantum model is "crucial in assessing the true potential of quantum algorithms".

### Core items dropped

- C-EVIDENCE 1 (strength of evidence for tier-3 claims): the paper makes no tier-3 claim; it states that it does not claim superiority over classical methods.
- C-STATISTICS 2 (effect sizes, not only thresholds): the paper uses no significance tests. Whether errors are reported as distributions is covered by P-3 and P-24.

## Part B: Reference triage

The record of every reference with a DOI or arXiv identifier (30 of 31) was looked up with the method's script (Crossref and the arXiv API); the four that needed it were checked again by hand. No correction, expression of concern or retraction was found on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [10] Gentile et al., Nature Physics 17, 837 (2021) | Sole support, with [11], for the statement that simulator pre-training with noise plus fine-tuning on QPU observables stabilises QNN inference; this is the rationale for headline claim H2 | Introduction, p. 2 | matches | none found | high |
| [11] Maciejewski et al., Quantum 4, 257 (2020) | As [10] | Introduction, p. 2 | mismatch: title. Cited as "…by classical knowledge-compilation techniques"; the record is "…by classical post-processing based on detector tomography". Authors, venue, year and DOI agree | none found | high |
| [9] Abbas et al., "The power of quantum neural networks" | Sole support for the statement that parametrised circuits are effective feature extractors when coupled with MLPs; also cited for the design in Sec. 2.1 | Introduction, p. 2; Sec. 2.1, p. 2 | mismatch: venue, volume, pages, DOI. Cited as Nature Machine Intelligence 3.9 (2021), 786–792, doi:10.1038/s42256-021-00367-x; that DOI does not resolve (404 at doi.org, no Crossref record). The article with this title and these authors is Nature Computational Science 1, 403–409 (2021), doi:10.1038/s43588-021-00084-1 | none found | medium |
| [15] Dong et al., npj Comput. Mater. 7, 74 (2021) (PQ-Net) | Basis of the method ("Inspired by our previous work"); the classical comparator the paper says it does not try to beat | Introduction, p. 2; Sec. 2.1, p. 2 | matches | none found | medium |
| [1] Vamvakeros et al., Nat. Commun. 9, 4751 (2018) | Source of a number: "100,000s to 1,000,000s of diffraction patterns" per beamtime | Introduction, p. 1 | matches | none found | medium |
| [16] Dinnebier and Billinge (eds.), Powder Diffraction: Theory and Practice (2008) | Basis of Eqs. (1) and (2) | Sec. 2.2, pp. 4–5 | matches (book record; no authors listed in the record) | none found | medium; the book could not be opened, so the relation in Eq. (2) is checked against C-007 instead |
| [24] Coelho, J. Appl. Cryst. 51, 210 (2018) (TOPAS) | Software used for the reference refinements | Sec. 3.1, p. 7 | matches | none found | low |
| [17] Li et al., Nat. Commun. 10, 1497 (2019) | Origin of the SOFC sample | Sec. 2.6.1 | matches | none found | low |
| [23] Docherty et al., ChemRxiv (2026) | Origin of the battery dataset | Sec. 2.6.2 | matches | none found | low |
| [22] Dong et al., npj Comput. Mater. 10, 201 (2024) | Reconstruction method for the SOFC data | Sec. 2.6.1 | matches | none found | low |
| [25], [26], [29], [30], [31] | Support for the caveats on quantum advantage in the Conclusions | Conclusions, p. 12 | [25], [30], [31] match. [26]: cited "p. 49287"; the record is Nat. Commun. 15, article 5200 (2024); DOI agrees. [29]: mismatch (authors): cited as "Seongwook Shin, Elies Gil-Fuster, et al."; the arXiv record for this title lists Seongwook Shin, Yong Siah Teo and Hyunseok Jeong, and the Crossref record for the cited DOI has three authors with Shin first | none found | low (abstracts read for claim F-10) |

### Background, low priority

[2], [4], [5], [6], [7], [8], [12], [13], [14], [18], [19], [20], [21], [27], [28]: records match, with one exception. [27] (Agliardi et al.) is cited as npj Quantum Information 11 (2025), p. 11542; the Crossref record for its DOI gives volume 12, article 12, published 13 December 2025. The paper also prints its authors as "Lorenzo Agliardi, Antonio Mastroianni, et al."; the same Crossref record lists Gabriele Agliardi and Giorgio Cortiana first and second, and no author named Mastroianni (found in Phase 7). [3] (Nielsen and Chuang, a textbook) has no identifier and was not checked.

Three of these are attached to sentences their titles do not obviously fit: [14] (a paper on validating quantum computers with randomised model circuits) follows "to analyse experimental powder X-ray diffraction data"; [7, 6] follow "within reasonable operational timeframes"; [12] (compression of quantum data) is cited for compressing classical data streams. These were not opened and are not judged; no claim in the registry depends on them.

### Incomplete or placeholder citations

None found. Every citation number in the text has an entry in the list.

### Relevant work not cited

- C-006: Adams et al., "Quantum Kernel Machine Learning for Autonomous Materials Science", arXiv:2601.11775 (January 2026; full text opened). It computes a quantum kernel for experimental X-ray diffraction patterns from an Fe–Ga–Pd composition-spread library on a trapped-ion quantum computer, with 20 experimental patterns in the hardware study. A reader would expect it beside the statement on p. 2 that this is the first application of quantum hardware to large-scale experimental characterisation data, because it is an earlier, small-scale application of quantum hardware to experimental diffraction data. It is used in claim F-05.
