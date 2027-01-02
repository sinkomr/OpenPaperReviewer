# Checklist and reference triage

## Part A: Checklist

Core cards (all applied). Dropped: none. C-CONSISTENCY item 4 (separate data) applies to Figs. 2, 4 and 5.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described enough to repeat? | C-AVAILABILITY 2 | Fig. 5 fields, anisotropy index, TN |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | Table 1, Figs. 2-5 |
| P-4 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY 2 | pp. 8-15 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-5 |
| P-6 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 2, 4, 5 |
| P-7 | Is there a control (same-batch pristine crystal)? | C-CONTROLS 1 | all Se trends |
| P-8 | Protection against expectation? | C-CONTROLS 2 | sample selection |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | gap, SOC, WAL |
| P-10 | Evidence in proportion to each claim? | C-EVIDENCE 1 | mechanisms |
| P-11 | More than one independent line of evidence? | C-EVIDENCE 2 | gap, anisotropy |
| P-12 | Conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Any value beyond established limits? | C-EVIDENCE 4 | ρ, M, moments |
| P-14 | Every processing step described? | C-PROCESSING 1 | normalised MR and M |
| P-15 | Unprocessed data shown? | C-PROCESSING 2 | Figs. 3d, 4 |
| P-16 | Features robust to processing choices? | C-PROCESSING 3 | normalised MR anisotropy index |
| P-17 | Number of independent crystals stated? | C-STATISTICS 1 | all |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | TN, fields, anisotropy |
| P-19 | Selection choices disclosed? | C-STATISTICS 3 | which crystals shown |
| P-20 | Scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 2-5 |
| P-21 | Uncertainties stated? | C-UNCERTAINTY 1 | all quantities |
| P-22 | Uncertainties propagated? | C-UNCERTAINTY 2 | derived fields, index |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | M, ρ geometry |

Ad hoc items. Techniques used: CVT growth, EDS, powder and single-crystal XRD, four-probe magnetotransport (low and high field), SQUID magnetometry. Items are written for magnetotransport, magnetometry and XRD.

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-24 | Is a transport gap extracted (activation or hopping fit) before a gap change is claimed? | unverified judgement | Figs. 2a-d |
| P-25 | Is weak (anti-)localization invoked only for a quantum-diffusive conductor? | Lu and Shen, arXiv:1409.1299 | Fig. 2h |
| P-26 | Is shape demagnetization corrected or bounded before magnetic anisotropy is attributed to SOC? | Acharya et al., arXiv:2407.03267 (states Gd3+ anisotropy is mainly shape); Osborn, doi:10.1103/PhysRev.67.351 (demagnetizing factors; not opened) | Figs. 3, 5 |
| P-27 | Is Se occupancy refined and are R factors given for a space-group assignment? | unverified judgement | Table 1 |
| P-28 | Is the magnetometry per mole of Gd consistent between compositions? | unverified judgement (Curie law) | Fig. 3 |

## Part B: Reference triage

Record check of all 64 references was run with `verify_citations.py` on their DOIs. All resolve and agree in first author and year once line-break damage to the extracted DOIs is repaired; for some the title could not be compared automatically. No retraction or correction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [54] | parent-compound data, mechanism, pristine control | throughout | matches | high |
| [60] | mechanism comparison (spin-flop) | p. 10 | matches | medium |
| [61] | same | p. 10 | matches | medium |
| [62] | same | p. 10 | matches | low |
| [64] | gap modulation by distortion | p. 17 | matches | medium |
| [52] | same | p. 17 | matches | medium |
| [57] | Sb dimers precedent | pp. 6, 17 | matches | medium |
| [63] | basis for TN interpretation | p. 10 | matches | medium |
| [58], [59] | weak anti-localization | p. 9 | matches | medium |
| [56] | K-deposition restores Dirac crossing | p. 3 | matches | medium |
| [9], [11], [16] | SOC sensitivity of nodal line | p. 8 | matches | medium |
| [55] | band-structure theory of distortion | p. 3 | matches | low |

Background, low priority, records match: [1]-[8], [10], [12]-[15], [17]-[51], [53].

Incomplete or placeholder citations: none found. Relevant uncited work: none named.
