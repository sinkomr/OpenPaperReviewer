# Phase 1: Checklist and reference triage

## Part A: Checklist

The paper is a computational re-analysis of previously published measurements [15]: electrostatic simulation of a device, a grid search over point-dipole configurations, and acceptance by interval overlap with six experimental numbers. There are no new measurements, no human or animal subjects, and one real fluctuator in one device.

Cards dropped: C-CONTROLS item 2 (blinding and randomisation do not apply to a deterministic search on existing data). C-PROCESSING items are kept, because the experimental lever arms and shift come from processed time traces in [15], but they are answered from [15] where the paper defers to it.

Techniques the paper uses: electrostatic (Schrodinger-Poisson) device simulation; point-dipole model of a two-level fluctuator; detailed-balance inference of detuning lever arms (from [15]); RF reflectometry charge sensing (from [15]); grid-search inversion with interval-overlap acceptance; validation on synthetic fluctuators. Ad hoc items written for: simulation validation, inversion and coverage, dipole magnitude against measured distributions, the effective temperature behind the lever arms, and the completeness of the search space.

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Data statement (none); Figs. 2 to 8 |
| P-2 | Is the analysis described in enough detail to write it again (simulation settings, search, acceptance rule, code)? | C-AVAILABILITY 2 | Simulation Framework p. 2 to 3; Apps. B, C |
| P-3 | Does each headline quantity (region extents, dipole 3 to 4 eÅ, alpha_P, 200 uV) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Abstract; p. 3 to 4; App. A |
| P-4 | Are uncertainties of the inputs (lever arms, shift, alpha_P, model parameters) propagated into the reported region? | C-UNCERTAINTY 2 | p. 3; App. B |
| P-5 | Is the calibration of the sensor conversion (alpha_P) and of the lever arms described? | C-UNCERTAINTY 3 | p. 3; [15] SI |
| P-6 | Is there a comparison where the method should give no localisation or a known answer (a control)? | C-CONTROLS 1 | Figs. 3, 7; App. D |
| P-7 | For the interpretation (oxide, vertical, 3 to 4 eÅ), is every ordinary alternative tested, not only argued? | C-CONTROLS 3 | pp. 4, 7; App. A |
| P-8 | Is each processing step between raw data and the six experimental inputs described? | C-PROCESSING 1 | p. 3; [15] |
| P-9 | Are the raw data for the six inputs available or shown? | C-PROCESSING 2 | [15] data statement |
| P-10 | Do the features the result rests on survive reasonable changes of the processing (interpolation, grid, thresholds)? | C-PROCESSING 3 | App. C; Fig. 4 threshold |
| P-11 | Is evidence proportionate to the claim: is the localization to 1 x 31 x 4 nm backed by evidence that excludes ordinary explanations (model error, gate geometry)? | C-EVIDENCE 1 | Abstract; pp. 4 to 5 |
| P-12 | Is there more than one independent line of evidence for the TLF location? | C-EVIDENCE 2 | pp. 3 to 4 |
| P-13 | Does each conclusion in the abstract and conclusion match a result in the body, with equal scope? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-14 | Does any value lie beyond established limits (dipole 3 to 4 eÅ against measured TLS dipoles)? | C-EVIDENCE 4 | p. 2, p. 4; [18] |
| P-15 | Does each quantity have the same value everywhere (region, dipoles, lever arms, counts)? | C-CONSISTENCY 1 | Abstract; pp. 2 to 5; Figs. 2, 8 |
| P-16 | Can derived numbers be recomputed (conversions, ratios)? | C-CONSISTENCY 2 | p. 3; App. A |
| P-17 | Do figures show what the text says (labels, units, marked truth positions)? | C-CONSISTENCY 3 | Figs. 2 to 8 |
| P-18 | Are separate figures separate data? | C-CONSISTENCY 4 | Figs. 3, 7 |
| P-19 | Is the number of independent units (TLFs, devices, synthetic trials) stated and sufficient for the generality claimed? | C-STATISTICS 1 | pp. 3 to 5 |
| P-20 | Are conclusions based on effect sizes with uncertainties, not threshold passes? | C-STATISTICS 2 | p. 3 to 4 |
| P-21 | Are the choices that affect the result (grid, window, dipole range, acceptance rule, chosen synthetic cases) fixed in advance or disclosed? | C-STATISTICS 3 | p. 2 to 3; Fig. 3 |
| P-22 | Is the spread in results what the stated uncertainties should give? | C-STATISTICS 4 | Figs. 3, 7 |
| P-23 | Is the simulated device model checked against an independent measured device quantity (for example the plunger lever arm), and is the geometry (gate layers, thickness, overlaps) specified? Benchmark: [14] Asaad et al., Nature 579, 205 (2020), triangulation validated against measured capacitances. | ad hoc | p. 2; Fig. 1 |
| P-24 | Does the localization state a confidence level for the region and test coverage on synthetic data that includes noise and a mismatched model, not only the generating model? Benchmark: [14], Extended Data Fig. 4 (probability density and 95% regions). | ad hoc | p. 3 to 4; Figs. 3, 7 |
| P-25 | Are fitted dipole magnitudes compared with measured TLS dipole distributions in comparable dielectrics? Benchmark: [18] Hung et al., Phys. Rev. Applied 17, 034025 (2022); [17] Sarabi et al., PRL 116, 167002 (2016). | ad hoc | p. 2; p. 4 |
| P-26 | Is the effective TLF temperature behind the lever arms measured or modelled, and does the uncertainty of it enter the lever arms? Benchmark: [15] (heating by the sensor current; poor goodness of fit of the rate model). | ad hoc | p. 3 |
| P-27 | Does the search cover the alternatives (interfaces, other orientations, positions outside the window, other dipole magnitudes)? Benchmark: none needed, a matter of logic. | ad hoc | p. 2 |

Benchmarks for P-23 to P-26 were opened in this run ([14], [15], [18] full text; [17] abstract).

## Part B: Reference triage

Records were checked with `verify_citations.py` on the 14 references that have a DOI or arXiv identifier that I resolved (DOIs found by Crossref query), plus Crossref lookups for [10], [11], [13].

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Ye et al., PRB 110, 235305 (2024) | source of all six experimental inputs; device; basis of the method | pp. 1 to 3, 7 | matches (doi:10.1103/PhysRevB.110.235305; arXiv:2401.14541) | none found | high |
| [18] Hung et al., PRApplied 17, 034025 (2022) | comparison: said to show the dipole range 1 to 10 eÅ is measured | p. 2 | matches (doi:10.1103/PhysRevApplied.17.034025) | none found | high |
| [3] Rojas-Arias et al., PRL 136, 027001 (2026) | support for statements about noise-correlation localization | pp. 1, 2 | matches arXiv:2505.05875 journal reference (no DOI looked up) | none found | medium |
| [16] Kepa et al., APL 123, 034005 (2023) | prior simulation work; monopole treatment | pp. 2 | matches (doi:10.1063/5.0151029) | none found | medium |
| [14] Asaad et al., Nature 579, 205 (2020) | prior triangulation method (donors) | p. 1 | matches (doi:10.1038/s41586-020-2057-7) | none found | medium |
| [17] Sarabi et al., PRL 116, 167002 (2016) | prior work "monopole moving" treatment | p. 2 | matches (doi:10.1103/PhysRevLett.116.167002) | none found | low |
| [2] Connors et al., PRB 100, 165305 (2019) | background (dielectric thickness; sensor sensitivity) | pp. 1, 3 | matches (doi:10.1103/PhysRevB.100.165305) | none found | low |
| [9] Paquelet Wuetz et al., Nat. Commun. 14, 1385 (2023) | background (thin wells) | p. 1 | matches (doi:10.1038/s41467-023-36951-w) | correction on the record: doi:10.1038/s41467-023-37548-z (not opened) | low |
| [8] Ye et al., PRApplied 23, 044063 (2025) | background (stabilization) | pp. 1, 3 | matches (doi:10.1103/PhysRevApplied.23.044063) | none found | low |
| [1], [4], [5], [7] | background | pp. 1 | match | none found | low |
| [6] Russ and Burkard, PRB 91, 235411 (2015) | background (sweet spots) | p. 1 | matches | an erratum exists on Crossref: doi:10.1103/physrevb.92.239905 (Phys. Rev. B 92, 239905) | low |
| [10] Varley et al., ACS AMI 15, 43111 (2023); [11] Hua et al., IEEE EDL 26, 667 (2005); [13] Simoen et al., IEEE TED 53, 1039 (2006) | background: candidate defect locations | p. 1 | match (Crossref: doi:10.1021/acsami.3c06725; 10.1109/led.2005.853672; 10.1109/ted.2006.871859) | none seen | low |
| [12] Lee et al., IEDM 2003 | background | p. 1 | not checked (no identifier) | not checked | low |
| [19] to [36] | not cited in the main text | reference list only | [22] arXiv:2311.00084 matches (NoMoPy); others not checked | not checked | low |

The Crossref lookups for [10], [11], [13] matched on first author, year, journal, volume and page from the reference text. The correction on [9] and the erratum on [6] affect no claim in this review.

Incomplete or placeholder citations: references [19] to [36] appear in the list but no sentence of the main text, captions or appendices cites them (the extracted text has citations [1] to [18] only; "Appendix" mentions of Ref. [15] are the only others). This suggests removed text. The JCGM guides [35], [36] and a noise-modelling package [22] in the list suggest an uncertainty or noise-modelling passage that is absent.

Relevant work not cited that I can name and that I opened: none beyond those above. Measured dipole moments in [17] and [18] are cited in part ([18]); [17] is used only for the monopole treatment.
