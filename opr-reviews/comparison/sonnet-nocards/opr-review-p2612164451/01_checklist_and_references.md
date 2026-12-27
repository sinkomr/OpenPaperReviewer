# Phase 1: Checklist and reference triage

Concerns from intake: none (standard review).
Technique cards: no technique cards installed (ablation). Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS (all seven). Items dropped as not applicable: none; items that fit the paper poorly are answered "not applicable" in Phase 5.

Techniques used in the paper (all count as techniques with no card): pulsed laser deposition; X-ray diffraction, reflectometry and reciprocal space mapping; X-ray photoelectron spectroscopy; AFM; four-terminal resistivity; magnetoresistance; Hall effect with multi-carrier fitting; weak antilocalization (HLN) analysis; Fermi-liquid fitting of rho(T).

## Part A: Checklist

### From core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis code available or the analysis precise enough to repeat (HLN fit, Hall fit)? | C-AVAILABILITY 2 | Eq. 2-4, Figs. 5-6 |
| P-3 | Does each headline quantity (alpha_R, mu_2DEG, MR, 10.7%, rho, RRR) carry an uncertainty and a stated method? | C-UNCERTAINTY 1 | Abstract; Figs. 2-6 |
| P-4 | Are uncertainties carried into derived quantities (l_so, alpha_R, n, mu, fitted channel parameters)? | C-UNCERTAINTY 2 | Sec. III.B |
| P-5 | Is calibration (thickness, temperature, field, geometry factors, binding-energy scale) described? | C-UNCERTAINTY 3 | Sec. II, III.A |
| P-6 | Is there a control in which the claimed effect should be absent (bare treated STO; STA on a non-STO insulator; film-free reference)? | C-CONTROLS 1 | Interface 2DEG, WAL, MR |
| P-7 | Were steps taken against expectation (analysis choices fixed beforehand, blinded fitting)? | C-CONTROLS 2 | Fits in Figs. 5-6 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS 3 | Sec. III.B |
| P-9 | Is each processing step described (symmetrization, sigma_xx conversion, fit ranges, background)? | C-PROCESSING 1 | Sec. III.B |
| P-10 | Are raw and processed data both visible for the key results? | C-PROCESSING 2 | Figs. 4-6 |
| P-11 | Do the WAL and Hall results survive reasonable changes to fit range and fixed parameters? | C-PROCESSING 3 | Figs. 5-6 |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | alpha_R, 2DEG hole-like mobility |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract |
| P-14 | Does each conclusion match a specific result, no more strongly worded? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-15 | Does any quoted value lie beyond established limits or far beyond other reports, and is it discussed? | C-EVIDENCE 4 | rho 1e-8 ohm cm; mean free path; MR |
| P-16 | Is each quantity the same wherever it appears? | C-CONSISTENCY 1 | Text, captions, Table S1 |
| P-17 | Can quoted numbers be recomputed from the paper's values? | C-CONSISTENCY 2 | Strain, n, alpha_R, l_phi, l_so |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 3-6, S4, S9 |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 4, 5a, S8, 6 |
| P-20 | Is the number of independent samples per result stated? | C-STATISTICS 1 | All transport figures |
| P-21 | Are effect sizes given with uncertainties rather than thresholds only? | C-STATISTICS 2 | Fit parameters |
| P-22 | Are analysis choices (representative sample, exclusions, fit windows, fixed parameters) disclosed? | C-STATISTICS 3 | Figs. 4-6 |
| P-23 | Does the scatter match the measurement (fits, error bars, temperature trends)? | C-STATISTICS 4 | Figs. 5b-f, 6c-d |

### Ad hoc (technique with no card): weak antilocalization analysis (benchmarks C-002, C-003)

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-24 | Is the fitted amplitude consistent with theory (alpha of order 1 per 2D channel, correction of order e2/(pi h))? Benchmark: the STA and SNO films analysed in C-002 and C-003 use the amplitude e2/(pi h) in Delta sigma/sigma0. | ad hoc | Eq. 2; alpha ~ 10^6 |
| P-25 | Is the diffusive condition checked (mean free path much smaller than l_phi and l_so; field range below the transport field)? Benchmark: C-003 compares the fitted length with hbar k_F mu / e and rejects a fit that disagrees by two orders. | ad hoc | Fig. 5a, S8 |
| P-26 | Is the spin-relaxation mechanism (D'yakonov-Perel versus Elliott-Yafet) tested before l_so is converted to a Rashba parameter? Benchmark: C-003 tests tau_so^-1 against tau_p. | ad hoc | alpha_R relation |
| P-27 | Are effective mass, formula, temperature and thickness stated for alpha_R, with an uncertainty? Benchmark: C-002 states m = 2.8 m0 and the formula. | ad hoc | alpha_R = 1.2e-12 eV m |
| P-28 | Is the interfacial origin tested (thickness series, or the same film on a non-STO insulator)? Benchmark: C-002 uses an insulating LSAT substrate to exclude interface conduction. | ad hoc | "interfacial" Rashba |

### Ad hoc: multi-carrier Hall analysis and parallel conduction (benchmark C-001)

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-29 | Is the substrate's own contribution measured (bare STO under growth conditions) or the same film on a non-STO insulator, as in C-001 (STA on GdScO3)? | ad hoc | rho, RRR, Hall |
| P-30 | Do the fitted channels reproduce sigma_xx(0) and the MR as well as Rxy, with fixed parameters consistent with the paper's own temperature-dependent data? | ad hoc | Eq. 3-4, Fig. 6 |
| P-31 | Is the sign of each channel determined by the data rather than imposed (alternative all-electron fit shown)? C-001 states that its hole-like channel was chosen. | ad hoc | s_2DEG = +1 |
| P-32 | Are sheet and volume densities converted consistently (film and substrate layer thickness)? | ad hoc | n_STA, n_STO, n_2DEG |
| P-33 | Is the MR magnitude compared with earlier STA/STO and SNO/STO values (C-001 about 40,000%; C-005 up to 150,000%)? | ad hoc | Fig. 4 |

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on 44 references with a DOI (37 + 7; all `matches`) and by Crossref/OpenAlex lookup for [29], [30], [31]. One notice was found: [61] carries an erratum (doi:10.1063/5.0329983, C-008); it concerns the original GaN two-carrier paper and no claim here leans on its details.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] = [37] (duplicate entries) | theoretical basis for the STA/STO interface 2DEG; source of rho, RRR, MR benchmarks; basis of the three-carrier fit and of mu_STO, n_STO; sole support for "ohmic junction" | Sec. I, III.B | matches | none | high |
| [30] | comparison: alpha_R of STA, critical thickness, FWHM benchmark, "limited number of studies" | Sec. I, III.A, III.B | matches | none | high |
| [59] | comparison and method precedent (SNO alpha_R 1.0e-12) | Sec. III.B | matches | none | high |
| [31] | source of the LAO/STO mobility comparison | Sec. III.B, IV | matches | none | high |
| [43] | MR benchmark "consistent with ... SrNbO3" | Sec. III.B | matches | none | high |
| [29] | STA/KTO: oxygen-rich growth, mobility benchmark | Sec. III.B | matches | none | medium |
| [55]-[57] | benchmark ranges for B_so, B_phi in LAO/STO | Sec. III.B | matches | none | medium |
| [45] | HLN theory | Eq. 2 | not checked (no DOI printed) | none known | medium |
| [33] | theoretical STA lattice parameter 4.007 A used for strain | Sec. III.A | not checked | none known | medium |
| [60], [61] | basis for the multi-carrier fit | Eq. 3-4 | [61] matches | erratum (C-008) | medium |
| [62]-[64] | mu_STO, n_STO benchmarks | Sec. III.B | [63], [64] match; [62] not checked | none | medium |
| [46]-[54] | Fig. 5d benchmark values | Fig. 5d | [46]-[49], [51]-[54] match; [50] not checked | none | medium (collectively) |
| [58] | e-e dephasing exponent | Sec. III.B | not checked | none known | low |
| [1]-[27], [32], [34]-[36], [38]-[42], [44], [65] | background, resistivity comparators, SNO and SIO background | Intro, III.B | all with DOI match; [1], [2], [4]-[6], [8], [9], [18], [21], [27], [34], [39], [40], [44] not checked | none | low |

Incomplete or placeholder citations: none. Entries [28] and [37] are the same article listed twice. In the text [37] is cited for "STA thin films" resistivity/RRR and for the ohmic band-alignment model, which the same article provides.

Relevant uncited work: none named (no source that this review can specify and open that is not already on the reading list).

Reading list for Phase 4: [28]/[37], [30], [59], [31], [43], [29].
