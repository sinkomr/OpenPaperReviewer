# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: wafer-level I-V measurement of memristive devices; self-organizing-map clustering with manual aggregation; kernel-density yield estimation and sensitivity analysis; 1D cloud-in-a-cell device simulation used for "inverse modeling"; 2D PIC-MCC simulation of a reactive RF magnetron discharge with a surface-coverage model; reactive molecular dynamics (ReaxFF) of Ar impacts on SiOx; a continuum heat model for electron impact.

Ad hoc items were written for: device measurement and statistics (P-23, P-24), clustering (P-25), inverse device modelling (P-26), plasma simulation and reactive sputtering (P-27, P-28), and molecular dynamics (P-29). No ad hoc item was written for the heat model, which carries no headline claim.

Dropped core-card item: C-EVIDENCE item 1 (strength of evidence for tier-3 claims), because no claim in this paper was assigned tier 3.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Data availability statement, p. 30 |
| P-2 | Is the analysis code available, or is the analysis described well enough to write it again? | C-AVAILABILITY 2 | Sec. V B (clustering, aggregation, KDE), Ref. [32] for the device model |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | Yields (Fig. 5), n_VO map (Fig. 6b), Eq. (1), deviations 16.5 %/17.1 %, MD maps (Fig. 8) |
| P-4 | Are uncertainties carried into derived quantities, including those of model assumptions? | C-UNCERTAINTY 2 | n_VO expectation value; plasma outputs used as MD inputs; factor-ten deposition-rate mismatch |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | Electrical measurement (noise floor, current range), film thickness and stoichiometry |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS 1 | Radial dependence without re-centring; held-out wafers; devices without Cu |
| P-7 | Were steps taken to stop expectations shaping the result (analysis fixed in advance, blinding)? | C-CONTROLS 2 | Choice of clustering method, aggregation "guided by feature engineering", choice of device-model parameter sets |
| P-8 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS 3 | Film thickness, Cu dose, chamber drift over three years, against stoichiometry and defect density |
| P-9 | Is each step between raw data and plotted result described well enough to repeat? | C-PROCESSING 1 | Normalization, SOM, aggregation, KDE, re-centring, MD smoothing |
| P-10 | Are unprocessed data shown or available for the results that carry the headline? | C-PROCESSING 2 | I-V curves in absolute units; yields before KDE smoothing; unsmoothed MD maps |
| P-11 | Do the features a claim rests on survive reasonable changes of processing parameters? | C-PROCESSING 3 | Number of classes, normalization, KDE bandwidths, Gaussian smoothing, defect cutoffs |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Stoichiometry gradient, vacancy density, Cu redistribution: any direct measurement? |
| P-13 | Does each conclusion in the abstract and conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract and Sec. IV against Sec. II |
| P-14 | Does any quoted or plotted value lie beyond an established limit without comment? | C-EVIDENCE 4 | Defect densities relative to atomic densities; density of SiO; bond ratio |
| P-15 | Are the same samples, conditions and values given everywhere they appear? | C-CONSISTENCY 1 | Device counts; MD ion energy against Fig. 7c; stoichiometry ranges in captions; Fig. 6a values against Ref. [32] |
| P-16 | Can quoted statistics and derived numbers be reproduced from the values given? | C-CONSISTENCY 2 | Eq. (1) coefficients and error; SOM size heuristic; Fig. 6b from Fig. 5 and Fig. 6a |
| P-17 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Fig. 5, 6b, 7, 8 against Sec. II B and II C |
| P-18 | Where panels are presented as separate results, do they show different data? | C-CONSISTENCY 4 | Fig. 6b against Fig. 5; Fig. S3 against Fig. 6b |
| P-19 | Is the number of independent samples stated, with what counts as one sample? | C-STATISTICS 1 | Devices against wafers as the unit for power and time effects |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Power and time trends in Fig. 5; "power induced inversion" |
| P-21 | Are analysis choices (exclusions, representative examples, comparisons made) disclosed? | C-STATISTICS 3 | Curve exclusion, choice of the six conditions shown, choice of example wafers |
| P-22 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Smoothness of KDE yields and of the MD maps; exactly equal n_Cu for four regimes |
| P-23 | Are device-to-device and cycle-to-cycle variability reported, with I-V curves in absolute units? | ad hoc; benchmark C-012 (Lanza et al. 2019) | Fig. 4c, Sec. V B |
| P-24 | Is the dependence of current on device area used to separate area-distributed from localized conduction? | ad hoc; benchmark C-012 | Sec. III, Fig. 9 |
| P-25 | Is the cluster solution validated (quantization or topographic error, occupancy of map nodes, stability under resampling)? | ad hoc; benchmark C-017 (Kohonen 2013), record only: unverified judgement | Sec. II A, V B |
| P-26 | Are the device-model parameters identified from data with uncertainties and a uniqueness test, or chosen by hand? | ad hoc; benchmark C-012 | Sec. II B, V B, Ref. [32] |
| P-27 | Is the plasma simulation benchmarked, with error estimates, and validated against a measured quantity? | ad hoc; benchmark C-013 (Turner et al. 2013) | Sec. II C, V C |
| P-28 | Is the reactive-sputtering working point (metal or poisoned mode) established and the film stoichiometry measured? | ad hoc; benchmark C-016 (Berg and Nyberg 2005), record only: unverified judgement | Sec. II C, V B p. 25 |
| P-29 | Are the MD structures validated against experimental structure or density, with statistics from independent realizations? | ad hoc; benchmark C-018 (Fogarty et al. 2010) | Sec. II C, V C, SI p. 9-10 |

## Part B: Reference triage

Record checks were made with the method's record-lookup script (Crossref and arXiv) on the 24 references below for which an identifier was printed or could be found; all 24 records match. No correction, retraction or expression of concern is attached to any record found.

Publisher sites (Wiley, Elsevier, AIP, APS, Springer) could not be reached from the environment this review ran in, so access to most sources stopped at the Crossref record or the abstract deposited there. Ref. [32] was read in full from arXiv.

| Ref. | Role in the paper | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] Yarragolla et al., arXiv:2609.10799 | Basis of a method and source of numbers: the device model and the seven parameter sets behind Fig. 4c and Fig. 6a | p. 4-5, 17, 25 | matches | none | high |
| [31] Lamprecht et al., Adv. Funct. Mater. 36, e77024 (2026) | Fabrication and measurement details; Cu "pancake" evidence; sole support for the defect-correlation-scale statement | p. 4, 17, 18, 20, 21 | matches | none | high |
| [30] Lamprecht et al., Adv. Eng. Mater. 27, 2401824 (2025) | Introduces the device stack | p. 4 | matches | none | medium |
| [60] Yarragolla et al., J. Appl. Phys. 131, 134304 (2022) | Basis of the cloud-in-a-cell method | p. 25 | matches | none | medium |
| [33] Wu et al., Adv. Electron. Mater. 12, e00644 (2026) | One of two supports for "oxygen-vacancy density is known to strongly influence the transition between regimes" | p. 11 | matches | none | medium |
| [34] Gul and Efeoglu, Ceram. Int. 43, 10770 (2017) | Second support for the same statement | p. 11 | matches | none | medium |
| [58] van Hattum et al., Thin Solid Films 494, 13 (2006) | Support for stoichiometry tuning at 0-1.25 % O2 | p. 25 | matches | none | medium |
| [59] Tomozeiu et al., J. Optoelectron. Adv. Mater. 4, 513 (2002) | Same | p. 25 | not checked (no identifier found) | not checked | medium |
| [40] Brusa et al., J. Appl. Phys. 94, 7483 (2003) | Comparison: density and open volume against oxygen deficiency | p. 15 | matches | none | medium |
| [38] Šimurka et al., Chem. Pap. 72, 2143 (2018) | Benchmark ranges for density and stress | p. 15 | matches | none | medium |
| [39] Bhatt and Chandra, J. Micromech. Microeng. 17, 1066 (2007) | Benchmark range for stress | p. 15 | matches | none | medium |
| [41] Strand and Shluger, Adv. Sci. 11, 2306243 (2024) | Support for reading the vacancy coordinate as more than an isolated vacancy | p. 15, 17 | matches | none | medium |
| [43] Bell and Ley, Phys. Rev. B 37, 8383 (1988) | Comparison: composition-driven transition near x ≈ 1.5 | p. 16 | matches | none | medium |
| [44] Lefèvre et al., Phys. Rev. B 64, 115429 (2001) | Comparison: densification in ion-assisted SiO2 growth | p. 16 | matches | none | low |
| [45] Guzman et al., J. Appl. Phys. 117, 195702 (2015) | Support for structure-dependent Cu transport and clustering | p. 17 | matches | none | low |
| [37] Ugwumadu et al., J. Non-Cryst. Solids X 18, 100179 (2023) | Support for absence of Si-Si bonds in O-rich networks | p. 14 | matches | none | low |

Background, low priority, records match where checked: [12], [16], [22], [24], [27], [29], [36], [51], [88]. Not checked (no identifier printed and none looked up): the remaining references, including [1]-[11], [13]-[15], [17]-[21], [23], [25], [26], [28], [35], [42], [46]-[50], [52]-[57], [61]-[87], [89]-[91] and SI references [1]-[7].

Observations from the record check, for later phases:

- [33] is titled "Reversible and Controllable Transition Between Filamentary and Interfacial Resistive Switching in HfO2-Based Memristors" and its abstract describes voltage-driven transitions in one device.
- [34] is titled "ZnO and ZnO1−x based thin film memristors: The effects of oxygen deficiency and thickness in resistive switching behavior".
- [30] is titled "Thickness-Related Analog Switching in SiOx/Cu/SiOx Memristive Devices for Neuromorphic Applications".
- [12] concerns DC-sputtered niobium nitride films.
- Ref. [32] cites the paper under review as its own Ref. [34]; the two manuscripts refer to each other.

**Incomplete or placeholder citations.** None found. Ref. [50] has a typesetting fault in the last author's name ("\. Duchesnay"). Refs. [69], [70] are database citations with retrieval dates.

**Relevant work not cited.** None that could be named with a source opened in this run.

## Sources introduced in this phase

| Citation id | Source | Access reached |
|---|---|---|
| C-012 | M. Lanza et al., Recommended Methods to Study Resistive Switching Devices, Adv. Electron. Mater. 5, 1800143 (2019), doi:10.1002/aelm.201800143 | abstract (Crossref record) |
| C-013 | M. M. Turner et al., Simulation benchmarks for low-pressure plasmas: Capacitive discharges, Phys. Plasmas 20, 013507 (2013), doi:10.1063/1.4775084 | abstract (Crossref record) |
| C-016 | S. Berg and T. Nyberg, Fundamental understanding and modeling of reactive sputtering processes, Thin Solid Films 476, 215 (2005), doi:10.1016/j.tsf.2004.10.051 (the paper's Ref. [14]) | metadata |
| C-017 | T. Kohonen, Essentials of the self-organizing map, Neural Networks 37, 52 (2013), doi:10.1016/j.neunet.2012.09.018 | metadata |
| C-018 | J. C. Fogarty et al., A reactive molecular dynamics simulation of the silica-water interface, J. Chem. Phys. 132, 174704 (2010), doi:10.1063/1.3407433 (the paper's Ref. [87]) | abstract (Crossref record) |
