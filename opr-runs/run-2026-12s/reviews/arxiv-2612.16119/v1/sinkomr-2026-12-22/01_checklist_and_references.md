# Checklist and reference triage

## Part A: Checklist
Techniques: wide-field NV ODMR field imaging (items written); NV T1/T2 noise spectroscopy (items written); multi-parameter model fitting (items written); diamond/flake integration and charge-state tests (core cards only).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY 1 | p. 7 |
| P-2 | Is analysis code available or fully described? | C-AVAILABILITY 2 | Methods |
| P-3 | Are uncertainties stated, with their origin? | C-UNCERTAINTY 1 | Figs. 1–4, Table II |
| P-4 | Are uncertainties of fixed inputs carried into fitted values? | C-UNCERTAINTY 2 | Methods VII, X |
| P-5 | Are field, length and temperature scales calibrated? | C-UNCERTAINTY 3 | Methods I–II |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Figs. 2c, 3, 4 |
| P-7 | Protection against expectation (selection of frames and regions)? | C-CONTROLS 2 | Figs. 2, 3b |
| P-8 | Is each alternative explanation tested by measurement? | C-CONTROLS 3 | Table III |
| P-9 | Is each processing step (filtering, background subtraction, model subtraction) described? | C-PROCESSING 1 | Methods II, Fig. 3c, 4c |
| P-10 | Are unprocessed data shown? | C-PROCESSING 2 | Figs. 3, 4 |
| P-11 | Do features survive processing choices? | C-PROCESSING 3 | Figs. 2, 4c |
| P-12 | Is evidence proportionate, and are conclusions matched to results? | C-EVIDENCE 1, 3 | Abstract, conclusions |
| P-13 | More than one independent line of evidence? | C-EVIDENCE 2 | Secs. IV–V |
| P-14 | Values beyond established limits or far from others' values? | C-EVIDENCE 4 | Table II, Fig. 4a |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-16 | Do quoted statistics recompute? | C-CONSISTENCY 2 | Methods X, Table IV |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-18 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs. 2, ED 6 |
| P-19 | Sample size and unit of replication stated? | C-STATISTICS 1 | all |
| P-20 | Effects with uncertainties rather than thresholds? | C-STATISTICS 2 | Fig. 2b, 4 |
| P-21 | Analysis choices disclosed? | C-STATISTICS 3 | Methods X |
| P-22 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 3, 4 |
| P-23 | Is the field along the NV axis converted to Bz for the stated NV orientation? (unverified judgement: standard NV magnetometry geometry) | ad hoc | Methods II |
| P-24 | Is local temperature under laser and microwave load established? (unverified judgement) | ad hoc | Methods I, V |
| P-25 | Is the weighting of the global fit consistent with the chi-squared quoted? Benchmark: JCGM 100:2008, doi:10.59161/JCGM100-2008E (not opened; unverified judgement) | ad hoc | Methods X |
| P-26 | Is a BKT description justified for the flake thickness? Benchmark: Weyeneth et al. 2009, doi:10.1103/physrevb.79.214504 | ad hoc | Methods IX |
| P-27 | Is the vortex density in the maps equal to B/Φ0 for the stated field? | ad hoc (flux quantization; unverified judgement) | Fig. 4a |
None of the core cards was dropped whole; P-7 applies weakly.

## Part B: Reference triage
Records were checked with `verify_citations.py` where an identifier was available (identifiers for DOI entries were found through Crossref/OpenAlex queries in this run).

| Ref. | Role | Where cited | Priority |
|---|---|---|---|
| [8] | theoretical basis and source of numbers (melting line, α, comparison for B0) | p. 3, 5; Methods VIII | high |
| [13] | comparison for U0, U0SC; form of U(T) | p. 4–5; Methods VII | high |
| [7], [34] | basis of hopping model; Γ0 comparison | p. 3, 5; Methods VII | high |
| [35] | prior flux-noise measurement, pinning energies | p. 3 | high |
| [36] | prior flux-noise measurement | p. 3 | medium |
| [29] | prior NV study of BSCCO noise | p. 1, 4 | medium |
| [11] | prior melting observation | p. 3 | medium |
| [37] | motivates viscous term | p. 3 | medium |
| [38], [39], [40] | basis of drag and jitter and supercurrent models | p. 3–4; Methods | medium |
| [47], [48] | basis of BKT term | p. 4 | medium |
| [49], [50], [51] | comparison for T_BKT/Tc | p. 4 | high |
| [52] | prior thermally activated supercurrent decay | p. 4 | medium |
| [53] | comparison for hop distance d | p. 5 | high |
| [31], [32], [44], [45], [41], [42], [43] | alternative models | p. 4; Table III | medium |
| [30], [23] | motivation, outlook | p. 1, 5 | low |

Other references ([1]–[6], [9], [10], [12], [14]–[22], [24]–[28], [46], [54]–[62]): background, low priority, not checked (no identifier in the paper).

- Incomplete citations: [33] is "See supplementary information" (the Methods are in the same file). [29] lacks an arXiv identifier in the list (it is arXiv:2502.04439).
- Uncited work: none that this review can name with a verified source.
