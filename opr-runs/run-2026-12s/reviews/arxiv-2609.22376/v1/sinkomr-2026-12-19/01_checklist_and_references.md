# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: synchrotron XRD-CT (data acquisition, azimuthal integration, tomographic reconstruction); Rietveld refinement for the reference maps; quantitative phase analysis (QPA) by weight fraction and scale factor; supervised neural-network regression trained on simulated diffraction patterns; a 6-qubit variational circuit with amplitude encoding run on IBM superconducting hardware, with shot pooling and classical readout heads. I wrote ad hoc items for the last three (QPA and Rietveld, training on synthetic patterns, quantum machine learning on hardware). XRD-CT acquisition and reconstruction is the data source rather than the claim, so I wrote none for it. No core-card item was dropped; items that turn out not to apply are answered "not applicable" in Phase 5.

### Core items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 12; Figs. 5–9 |
| P-2 | Is the code available, or the analysis described well enough to repeat? | C-AVAILABILITY 2 | Sec. 2, p. 12 |
| P-3 | Does each headline quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Figs. 5–9, Table 2 |
| P-4 | Are uncertainties carried into derived quantities (weight fractions, scale factors, Rietveld reference)? | C-UNCERTAINTY 2 | Eq. (2), Figs. 7–9 |
| P-5 | Is calibration (detector, backend noise, shots) described? | C-UNCERTAINTY 3 | Sec. 2.4, 2.6, 2.7 |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | Claims about the quantum features |
| P-7 | Were steps taken against expectation (analysis fixed in advance, blinding)? | C-CONTROLS 2 | Sec. 2.2, 2.5 |
| P-8 | For each headline interpretation, are the ordinary alternatives tested by measurement? | C-CONTROLS 3 | Sec. 3.1, 4 |
| P-9 | Is every step from raw data to plotted result described? | C-PROCESSING 1 | Sec. 2.2, 2.6, 2.7 |
| P-10 | Is unprocessed data shown or available next to processed? | C-PROCESSING 2 | Figs. 7–9; data statement |
| P-11 | Do the results survive reasonable changes of the processing choices (binning, window, pooling)? | C-PROCESSING 3 | Sec. 2.7 |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H-2, H-7 |
| P-13 | Does more than one independent line of evidence support each headline claim? | C-EVIDENCE 2 | Abstract |
| P-14 | Is each concluding statement traceable to a specific result, no stronger than it? | C-EVIDENCE 3 | Abstract, Sec. 4 |
| P-15 | Does any value lie beyond a limit set by theory or far beyond best values reported by others? | C-EVIDENCE 4 | Figs. 5, 6; accuracy figures |
| P-16 | Are the same samples and values stated identically everywhere? | C-CONSISTENCY 1 | Abstract, Sec. 2–4, Fig. 2 |
| P-17 | Can quoted statistics and derived numbers be recomputed? | C-CONSISTENCY 2 | Figs. 5–6, Table 2 |
| P-18 | Does each figure show what the text says, with readable axes and labels? | C-CONSISTENCY 3 | Figs. 4–9 |
| P-19 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 5–6, 7–9 |
| P-20 | Is the sample size stated, with the unit of replication? | C-STATISTICS 1 | Sec. 2.4, 2.5; Figs. 5–6 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Sec. 3 |
| P-22 | Are exclusions, representative examples and comparisons disclosed? | C-STATISTICS 3 | Masks; Figs. 7–9 |
| P-23 | Is the scatter what the stated measurement should give? | C-STATISTICS 4 | Figs. 5–6 |

### Ad hoc items

Benchmark sources are in Part B2 below (B-ids) and go through verification in Phase 7.

| Item | Question | Technique | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is the Rietveld reference for the per-pixel maps described (refined parameters, constraints, weight-fraction formula, mask), and does it come with its own uncertainty, given that an average-pattern R_wp of 28.1 % is reported for the battery? | Rietveld QPA | B-1 (round robin: wide variation between laboratories, errors poorly documented; abstract); B-2 (weight-fraction formula; abstract read in Phase 7) | Sec. 3.1, Fig. 4, Figs. 7–9 |
| P-25 | Is the accuracy of the weight fractions stated against what careful QPA delivers, and is "quantitative" justified at the reported errors? | Rietveld QPA | B-1; [15] (the same group's classical network) | Fig. 5, Sec. 3.1 |
| P-26 | Do the synthetic training patterns carry the features of the experimental ones (background, peak profile, texture, spotty single-crystal reflections), and was the model tested on experimental data with an independent reference? | Training on simulated patterns | [15] (adds Poisson noise and a Chebyshev background in training) | Sec. 2.2, 3.2, 3.3 |
| P-27 | Is the contribution of the quantum features separated from the classical heads by strong classical baselines (same inputs compressed to 18 numbers classically, an MLP on the 64 bins) and by a noiseless simulation of the same circuit? | QML on hardware | B-3 (classical baselines outperform; removing entanglement often as good) | Sec. 3.1, 4 |
| P-28 | Is the cost and noise of loading a 64-amplitude state into 6 qubits stated and included in the noise model? | QML on hardware | B-4 (arbitrary n-qubit state preparation needs a number of CNOTs that grows as 2^n) | Sec. 2.1, 2.3, Fig. 1 |

## Part B: Reference triage

### B1. References with a role in the argument

Record check = `verify_citations.py` result (Crossref or arXiv record against the printed reference), run on the 30 references with an identifier. [3] (a book) has no identifier and was not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Abbas et al., The power of quantum neural networks | One of several supports for "parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines" | p. 2 (twice) | **mismatch**: the DOI 10.1038/s42256-021-00367-x has no record. Title and authors exist as Nature Computational Science 1, 403–409 (2021), doi:10.1038/s43588-021-00084-1 (Crossref, opened) | none | high (record mismatch and a use that needs checking) |
| [10] Gentile et al., Learning models of quantum systems from experiments | Sole support (with [11]) for "classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference" | p. 2 | matches | none | high (sole support for the mechanism in H-2, H-11) |
| [11] Maciejewski et al., Mitigation of readout noise … | Same sentence as [10] | p. 2 | **title mismatch**: printed "… by classical knowledge-compilation techniques"; record: "… by classical post-processing based on detector tomography" (author, year, journal agree) | none | high |
| [15] Dong et al., PQ-Net | Basis of the method; named as the classical comparison the paper does not claim to beat | pp. 2, 3 | matches | none | high |
| [14] Cross et al., Validating quantum computers using randomized model circuits | Cited at the end of "a first proof-of-concept demonstration utilising an IBM quantum computer to analyse experimental powder X-ray diffraction data [14]" | p. 2 | matches | none | medium (the title concerns quantum volume; check what it is cited for) |
| [12] Romero et al., Quantum autoencoders | Cited for "execute data compression [12]" | p. 2 | matches | none | medium |
| [7] Farhi and Neven | Cited with [6] for "within reasonable operational timeframes [7, 6]" and for hybrid decomposition | pp. 2, 3 | matches | none | medium |
| [16] Dinnebier and Billinge (eds.) | Source of Eq. (1) and Eq. (2) | pp. 4, 5 | matches (record lists no authors) | none | medium (book; cannot be opened here, marked unverified) |
| [17] Li et al., SOFC | Source of the SOFC sample and, possibly, of the XRD-CT slice | p. 6 | matches | none | medium (is the slice new here?) |
| [23] Docherty et al., Battery Imaging Library | Source of the battery sample and data | pp. 6, 12 | matches | none | medium |
| [24] Coelho, TOPAS | Software of the Rietveld reference | p. 7 | matches | none | low (software citation) |
| [22] Dong et al., parallax-Net | Reconstruction of the SOFC slice | p. 6 | matches | none | low |
| [25]–[31] | Background for the closing paragraph on limits of QML (barren plateaus, concentration, dequantisation, quantum oracle sketching) | p. 12 | all match on first author, year and title, except cosmetic errors in [26] ("p. 49287" is the DOI tail; the record is article 5200) and [27] (record is npj Quantum Information 12, article 12 (2025); printed "11 (2025), p. 11542"). Phase 7 also compared the first two printed authors with the records: [27] prints "Lorenzo Agliardi, Antonio Mastroianni" (record: Gabriele Agliardi, Giorgio Cortiana) and [29] prints Elies Gil-Fuster as second author (record: Yong Siah Teo); the Phase 1 script does not compare second authors | none | low |

### B2. Background references, low priority

[1] [2] [3] [4] [5] [6] [8] [13] [18] [19] [20] [21] are background or software and instrument citations. All match their Crossref records on first author, year and title (listed in B1 if any did not); in Phase 7 the first two printed authors of those with a Crossref record were also compared and agree. [3] is a textbook without identifier, not checked. [6] was opened in Phase 7 (C-012).

### B3. Incomplete or placeholder citations

None. Every [n] in the text has an entry. [10] and [11] are cited together for a claim they do not appear to address; that is a use question, handled in Phase 4.

### B4. Relevant work not cited, with sources

- B-1: I. C. Madsen et al., J. Appl. Cryst. 34, 409 (2001), doi:10.1107/S0021889801007476. The IUCr round robin on QPA; a reader would expect the accuracy of diffraction-based weight fractions to be set against a standard source, since the paper calls its output "quantitative".
- B-2: R. J. Hill and C. J. Howard, J. Appl. Cryst. 20, 467 (1987), doi:10.1107/S0021889887086199. The standard Rietveld weight-fraction formula that Eq. (2) resembles.
- B-3: J. Bowles, S. Ahmed and M. Schuld, arXiv:2403.07059 (2024). Benchmarking QML against classical models; a reader would expect classical baselines for a QML result.
- B-4: M. Plesch and Č. Brukner, Phys. Rev. A 83, 032302 (2011), doi:10.1103/PhysRevA.83.032302. Gate cost of loading an arbitrary state into qubits.

## Reading list for Phase 4 (high priority and any main outside support)

[9], [10], [11], [15], and, at medium priority, [14], [12], [7]. [16], [17] and [23] are not opened (book; datasets) and are marked unverified where used.
