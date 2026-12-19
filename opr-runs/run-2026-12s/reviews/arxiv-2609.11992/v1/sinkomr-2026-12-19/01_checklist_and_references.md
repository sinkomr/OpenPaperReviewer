# Phase 1: Checklist and reference triage

Scope check: the paper reports new measurements (XRD, TEM/SAED/EDS, XPS, STM/STS), so the review proceeds.

## Part A: Checklist

No user concerns (standard, automated run). Techniques the paper uses: XRD, TEM/SAED/HR-TEM, EDS, XPS, STM/STS, CVT-type crystal growth, tape exfoliation. Ad hoc items written for: STS (P-19, P-20), XPS (P-21, P-22), TEM beam damage (P-23), growth/composition (P-24). XRD and EDS get none beyond the core cards; HR-TEM is covered by P-23 and P-12.

Core cards (all seven apply; none dropped).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat (XPS fits, roughness, gap extraction)? | C-AVAILABILITY 2 | pp. 5-6 |
| P-3 | Does each headline quantity carry an uncertainty and a stated way of getting it (roughness, gap, d-spacings, binding energies)? | C-UNCERTAINTY 1 | pp. 4-6 |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | p. 6 |
| P-5 | Is calibration described (TEM magnification and camera length, XPS energy scale/charge reference, STM z and bias)? | C-UNCERTAINTY 3 | pp. 3-6 |
| P-6 | Is there a control in which each claimed effect should be absent (conventional crystal; e-beam without ethanol; XPS before exposure)? | C-CONTROLS 1 | pp. 3-6 |
| P-7 | Expectation protection (ordering, blinding, fixed analysis)? | C-CONTROLS 2 | whole paper |
| P-8 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS 3 | pp. 4-6 |
| P-9 | Is every processing step between raw data and figure described (XPS background and fits, EDS, roughness)? | C-PROCESSING 1 | pp. 5-6 |
| P-10 | Is unprocessed data shown next to processed? | C-PROCESSING 2 | Figs. 5-9 |
| P-11 | Do the features a claim rests on survive reasonable processing choices (XPS component fits)? | C-PROCESSING 3 | Figs. 7-8 |
| P-12 | Does each strong conclusion trace to a figure of strength matching the claim size (tier 3)? | C-EVIDENCE 1 | Abstract; pp. 4, 6 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-14 | Does each conclusion in the abstract and summary match a result, stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 7 |
| P-15 | Does any value lie beyond an established limit (e.g. an 8 meV gap at 298 K)? | C-EVIDENCE 4 | p. 6 |
| P-16 | Same samples and values everywhere; samples carrying the data named; same value for each quantity? Do figures show what the text says? Are separate measurements separate data? | C-CONSISTENCY 1, 3, 4 | whole paper |
| P-17 | Can quoted numbers be recomputed (peak positions → c, Ti:Te charge, ratios)? | C-CONSISTENCY 2 | pp. 2-6 |
| P-18 | Number of independent samples, spectra and cycles stated; analysis choices and the choice of shown examples disclosed? Does scatter fit the measurement? | C-STATISTICS 1-4 | whole paper |

Ad hoc items (benchmarks go through Phase 7).

| Id | Question | Source | Where | Benchmark |
|---|---|---|---|---|
| P-19 | Can the claimed STS energy feature be resolved at the stated sample/tip temperature (298 K)? | ad hoc | Fig. 9; p. 6 | Thermal broadening of the tunnelling spectrum: FWHM 3.5 k_B T, C-001 |
| P-20 | Is the "LDOS" taken from dI/dV (lock-in or numerical) with stated set point and tip-sample distance, and is spatial and sample-to-sample reproducibility shown? | ad hoc | Fig. 9 | standard STS practice; unverified judgement |
| P-21 | Are XPS binding energies charge-referenced (e.g. adventitious C 1s at 284.8 eV or a known core level), and are fits (components, widths, constraints) reported? | ad hoc | Figs. 7-8 | standard XPS practice; unverified judgement |
| P-22 | Does the XPS reference spectrum come from a surface not exposed to the reagent (here air)? | ad hoc | Fig. 8a,b | common sense/logic; unverified judgement |
| P-23 | For TEM structural change under the beam: are dose/dose rate, support film, solvent residue and a no-solvent control reported, and is the new pattern indexed? | ad hoc | Figs. 3-5 | standard TEM practice; unverified judgement |
| P-24 | Is the composition of the grown crystals measured and compared with the intended TiTe2 (the charge was Te/Ti = 1.47)? | ad hoc | Sec. II | arithmetic from the paper's masses; unverified judgement |

Phase 5 closes each of P-1 to P-24 (P-17 and P-18 are separate rows).

## Part B: Reference triage

The record lookup (verify_citations.py on 41 references with a DOI found by a Crossref search) returned 41 "matches" and no mismatch. References [22], [32], [41] and [42] were not checked: no identifier was found in the lookup (the Crossref match was a supplement file or a different paper). No notices were reported on the records checked. The records were checked on 2026-12-19 and confirm only that the works exist as cited, not what they say.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22]-[24] | one of several supports for "TMDs like MoS2, WSe2 and TiTe2 in bulk form grown with conventional methods are inert to ambient air" (baseline for H1) | Intro, p. 1 | [22] not checked; [23] matches; [24] matches | none | high ([23] is a band-structure paper, [22] concerns MoS2) |
| [43] | sole support for "TiTe2 grown at normal pressure also does not show any signs of electronic or structural phase transitions" | p. 6 | matches | none | high |
| [34], [35] | source of numbers (5.4 GPa, 8 GPa); basis of the pressure analogy for the "monoclinic" claim | p. 4 | match | none | high (tier-3 claim H4 leans on the analogy) |
| [5], [23], [42] | source of CDW numbers (TCDW = 92 K, band overlap) in background | p. 6 | [5] matches, [23] matches, [42] not checked | none | medium |
| [41] | basis for XPS assignments (Ti 2p, Te 3d positions) | p. 5 | not checked (handbook, no identifier) | n/a | medium |
| [44], [45] | source of numbers (TiO2 3.2 eV; TeO2 3.5-3.75 eV) | p. 6 | match | none | medium |
| [25], [33] | source of "TiTe3 is predicted to crystallize in a monoclinic structure" | p. 4 | match | none | low |
| [38] | analogy (LEED spots on Pb) for "multiple diffraction spots ... oxide and sulphide" | p. 4 | matches | none | medium |
| [36], [37] | analogies for electron-beam damage | p. 4 | match | none | low |
| [31], [32] | source of lattice parameters | p. 3 | [31] matches, [32] not checked | none | low |
| [1]-[4], [6]-[21], [26]-[30], [39], [40], [46]-[48] | background | Intro; Sec. V | all match except none | none | low (background; records match) |

Reading list for Phase 4 (high priority, plus main outside support for a headline claim): [34], [35] (monoclinic under pressure), [24] (air stability of TMDs), [43] (normal-pressure TiTe2), [23] (cited for stability and CDW). Sources the review itself brings in: the STS thermal-broadening source (C-001). Access limits: publishers' pages returned HTTP 403 in this environment; only arXiv full texts and abstracts were reachable.

Incomplete or placeholder citations: none. Statements in the text with no citation where one is expected: "TiTe2 ... which is grayish-black in appearance" (p. 2); "TiTe2 crystals grown at normal pressures ... stable and non-reactive surfaces without any detectable degradation or contamination for several days" (p. 4); "TiO2 is more thermodynamically stable than TeO2" (p. 5).

Relevant work not cited: none named; the review did not find a specific source that a reader would expect that it could open.
