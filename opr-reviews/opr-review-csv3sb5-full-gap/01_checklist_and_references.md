# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core cards (always): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- `physics/condensed-matter/stm-sts.md` (T-STM-STS): the paper's main technique.
- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper characterizes a superconducting state and quotes Tc from resistivity; only items 1 and 4 are used.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): RRR from resistivity underlies the "clean" vs "lower-RRR" comparison.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): two flux-growth recipes; the argument rests on batches differing in disorder.
- `physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): Fourier and real-space fits of STM maps; defect densities by thresholding.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): 5 mK base temperature and energy-resolution claim.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): representative spectra, two batches, two vs three samples.

Considered and not selected: `physics/methods/low-noise-electronics.md` (lock-in used, but the PDW null is judged against an empirically measured noise floor in the maps, which the image-analysis items cover); `physics/condensed-matter/exotic-ground-states.md` (the paper reports a null result for a PDW and claims no new ground state); `physics/methods/model-fitting.md` (no model is fitted to the spectra; the absence of a fit is covered by T-STM-STS item 7).

Techniques with no card: none of consequence. No `ad hoc` items were needed.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (spectra, maps, resistivity) available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available or described in enough detail to reimplement (shoulder extraction, noise and threshold estimation)? | C-AVAILABILITY 2 | End Matter |
| P-3 | Does each reported quantity (ZBC 4.5% and 17%, peak 0.29 meV, shoulder 3%, defect densities, RRR, thresholds) carry an uncertainty? | C-UNCERTAINTY 1 | abstract; pp. 2–4 |
| P-4 | Are uncertainties carried into derived quantities (normalized amplitudes, thresholds relative to CDW amplitude)? | C-UNCERTAINTY 2 | Fig. 4(d); End Matter |
| P-5 | Is calibration described: bias/energy scale, energy resolution, piezo calibration for wave vectors? | C-UNCERTAINTY 3 | STM methods |
| P-6 | Is there a control comparison where the effect should be absent (e.g. normal-state spectrum; regions without vacancies; map at a bias with no expected signal)? | C-CONTROLS 1 | Figs. 2, 4 |
| P-7 | Were steps taken against expectation bias (choice of representative spectra, analysis fixed in advance)? | C-CONTROLS 2 | Figs. 2–4 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by measurement (tip/matrix-element dependence, surface vs bulk, growth-recipe differences other than vacancies)? | C-CONTROLS 3 | Discussion |
| P-9 | Is each processing step described (smoothing, background subtraction, normalization, flattening, windowing)? | C-PROCESSING 1 | End Matter |
| P-10 | Are unprocessed data shown alongside processed for headline results? | C-PROCESSING 2 | Figs. 2–4 |
| P-11 | Do the features survive reasonable changes of processing parameters (smoothing, 99th-percentile noise level, exclusion radii)? | C-PROCESSING 3 | End Matter |
| P-12 | Is the evidence proportionate to the claims (tier 2 here)? | C-EVIDENCE 1 | headline claims |
| P-13 | Is there more than one independent kind of measurement behind each headline claim? | C-EVIDENCE 2 | nodeless claim; PDW null |
| P-14 | Does each conclusion in abstract and discussion match a specific result with the same scope? | C-EVIDENCE 3 | abstract; Discussion; Significance |
| P-15 | Does any value lie beyond established limits or previous best values without comment (e.g. resolution, RRR, Tc)? | C-EVIDENCE 4 | pp. 1, 7 |
| P-16 | Does each quantity have the same value everywhere (abstract, text, captions, End Matter)? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can derived numbers be recomputed (RRR from Fig. 5, ZBC from Fig. 2, wave-vector magnitudes, vacancy-density ratio)? | C-CONSISTENCY 2 | Figs. 2, 5; End Matter |
| P-18 | Does each figure show what the text says, with readable axes and labels? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2(d,e), Fig. 3(b) vs 4(a) |
| P-20 | Is the number of independent samples/regions behind each result stated? | C-STATISTICS 1 | pp. 1–3 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 4(d) |
| P-22 | Are choices (representative spectra, which map regions, which directions) disclosed? | C-STATISTICS 3 | Figs. 2–4 |
| P-23 | Is the scatter consistent with the measurement noise? | C-STATISTICS 4 | Fig. 2(f); Fig. 4(d) |
| P-24 | Is the recorded signal stated and justified as LDOS (setpoint normalization, tunneling matrix elements)? | T-STM-STS 1 | Figs. 2–4 |
| P-25 | Do spectra and images not depend on the tip (tip preparation, repeats with different tips)? | T-STM-STS 2 | Fig. 2 |
| P-26 | Is the surface identified, and is there evidence that the surface electronic structure represents the bulk where bulk conclusions are drawn? | T-STM-STS 3 | Fig. 1; nodeless claim |
| P-27 | Are acquisition mode and setpoints given for every spectrum and map, and are interpreted features shown not to change with setpoint? | T-STM-STS 4 | captions Figs. 1–4 |
| P-28 | Are temperature and modulation amplitude stated, and are the interpreted features resolved at the resulting resolution? | T-STM-STS 5 | Figs. 2–4 |
| P-29 | Is it stated how gap values and energies were extracted (peaks, onset, model fit), with uncertainty and spread over positions? | T-STM-STS 7 | p. 2; End Matter |
| P-30 | Are scanner calibration, drift correction and all processing steps stated, and are interpreted features not created by processing? | T-STM-STS 8 | Figs. 3–4 |
| P-31 | Does the resistance fall to zero within a stated resolution (high- and lower-RRR batches)? | CL-SUPERCONDUCTIVITY 1 | Fig. 5 |
| P-32 | Which criterion defines each quoted Tc, and do probes agree? | CL-SUPERCONDUCTIVITY 4 | p. 1; End Matter |
| P-33 | Is the contact configuration stated for resistivity? | T-TRANSPORT 1 | Fig. 5 |
| P-34 | How was resistance converted to resistivity (geometry)? | T-TRANSPORT 2 | Fig. 5 |
| P-35 | Are growth route and conditions fully reported? | T-CRYSTAL-GROWTH 1 | End Matter |
| P-36 | Was the composition of grown crystals measured, not assumed? | T-CRYSTAL-GROWTH 5 | End Matter |
| P-37 | Is homogeneity within a crystal and within a batch shown? | T-CRYSTAL-GROWTH 6 | p. 1 (RRR on one crystal per batch) |
| P-38 | For each data set, which batch and specimen was used, and were checks made on that specimen? | T-CRYSTAL-GROWTH 8 | Figs. 2–5 |
| P-39 | How were background/plane and line offsets corrected before quantitative measurement? | T-IMAGE-ANALYSIS 1 | End Matter |
| P-40 | Have drift, scan-line offsets and levelling been shown not to distort wave vectors and amplitudes? | T-IMAGE-ANALYSIS 4 | Figs. 3–4 |
| P-41 | Does filtering/windowing/masking create or remove the features measured? | T-IMAGE-ANALYSIS 5 | Figs. 3–4 |
| P-42 | How were objects (defects) separated from background, and was segmentation validated? | T-IMAGE-ANALYSIS 6 | defect densities |
| P-43 | How were fields of view chosen; how many fields from how many samples? | T-IMAGE-ANALYSIS 7 | Figs. 2(a,b), 3 |
| P-44 | Which thermometer gives the 5 mK, and how is it calibrated? | T-CRYOGENICS-THERMOMETRY 1 | p. 1; End Matter |
| P-45 | Is the sample (and tip junction) at the thermometer temperature? | T-CRYOGENICS-THERMOMETRY 2 | End Matter |
| P-46 | Is the electron temperature (effective energy resolution) measured in the same setup? | T-CRYOGENICS-THERMOMETRY 3 | abstract; End Matter |
| P-47 | How many samples were measured and how many showed the effect; is the headline spectrum best or typical? | T-REPRODUCIBILITY 1 | pp. 1–3 |
| P-48 | Are replicates from independent preparations? | T-REPRODUCIBILITY 2 | two batches |
| P-49 | Is the spread between samples related to measured properties (defect density, RRR)? | T-REPRODUCIBILITY 3 | D-group |
| P-50 | Are preparation details that drive variation reported? | T-REPRODUCIBILITY 4 | End Matter |
| P-51 | When disagreeing with prior laboratories' results, does the paper compare with inter-laboratory spread? | T-REPRODUCIBILITY 6 | Discussion vs [30, 31, 33] |

Dropped items, with reasons: T-STM-STS 6 (voltage drop in sample: CsV3Sb5 is a metal); CL-SUPERCONDUCTIVITY 2, 3, 5, 6 (superconductivity of CsV3Sb5 is established and not claimed anew); T-TRANSPORT 3–6 (no Hall or magnetoresistance; excitation dependence of a zero-field RRR is a minor point); T-CRYSTAL-GROWTH 2, 3, 4, 7 (no solid-state reaction; flux residue irrelevant to cleaved STM surfaces; single-grain question not at issue); T-IMAGE-ANALYSIS 2, 3, 8 (no detector saturation in STM; no learned pipeline; pixel sampling 0.15 nm is adequate); T-CRYOGENICS-THERMOMETRY 4–7 (no field measurements; not needed for any claim); T-REPRODUCIBILITY 5, 7 (no ageing claim; no round robin).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on all 46 references, using DOIs located through Crossref bibliographic search (and corrected by hand where the search returned an unrelated record) and the arXiv identifier for [40]. All 46 records match the reference text as cited (first author, year, title). One notice was found: [18] (Denner et al., PRL 127, 217601) has a published erratum (PRL 128, 099901 (2022), found in the Crossref search results); [18] is background only.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Xu et al., PRL 127, 187004 (2021) | comparison or benchmark; source of the 0.47 meV shoulder; prior Sb-vacancy result; surface identification | pp. 1–3, 5 | matches (doi:10.1103/PhysRevLett.127.187004) | none found | high |
| [31] Chen et al., Nature 599, 222 (2021) | comparison (PDW at 3/4 QBragg; V-shaped spectra interpreted as nodes) | pp. 1, 3, 5 | matches (doi:10.1038/s41586-021-03983-5) | none found | high |
| [27] Grant et al., JPCM 37, 065601 (2025) | source of a number (ξab ≈ 20 nm); one of several supports for nodeless gap | pp. 1, 2, 4 | matches (doi:10.1088/1361-648x/ad8d2b) | none found | high |
| [41] Jin et al., PRL 129, 167001 (2022) | theoretical basis of the 4×4 and √3/4 descendant-order test; energy dependence of LDOS Fourier amplitude | pp. 1, 4, 5, 8 | matches (doi:10.1103/PhysRevLett.129.167001) | none found | high |
| [40] Greenberg et al., arXiv:2607.27148 (2026) | comparison (no PDW support; 3/4 peaks follow averaged DOS; momentum-resolved gaps) | pp. 1, 5 | matches (arXiv:2607.27148) | none found | high |
| [33] Zhao et al., CPL 41, 127303 (2024) | comparison (residual thermal conductivity reinterpreted) | pp. 1, 5 | matches (doi:10.1088/0256-307X/41/12/127303) | none found | high |
| [29] Roppongi et al., Nat. Commun. 14, 667 (2023) | one of several supports (irradiation leaves gap open) | pp. 1, 4 | matches (doi:10.1038/s41467-023-36273-x) | none found | medium |
| [22]–[26] bulk probes (NQR/NMR, penetration depth, μSR, critical current) | one of several supports for nodeless gap | p. 1 | all match | none found | medium |
| [28] Zhong et al., Nature 617, 488 (2023) | one of several supports (nodeless in substituted crystals) | pp. 1, 5 | matches | none found | medium |
| [35] Mine et al., Commun. Mater. 6, 276 (2025) | comparison (Fermi-surface-dependent anisotropy) | pp. 1, 5 | matches | none found | medium |
| [45] Liang et al., PRX 11, 031026 (2021) | one of several supports for Sb termination and Cs adatoms | p. 1–2 | matches (published title differs from the arXiv title) | none found | medium |
| [46] Kaczmarek et al., PRM 9, 074802 (2025) | one of several supports for nodeless gap | p. 4 | matches | none found | medium |
| [1] Ortiz et al., PRM 3, 094407 (2019) | basis of Fig. 1(a) structure | p. 2 | matches | none found | low |

Background, low priority: [2]–[17], [19]–[21], [32], [34], [36]–[39], [42]–[44] — all records match; [18] matches and carries an erratum (PRL 128, 099901), but no claim of this paper leans on it.

### Incomplete or placeholder citations

None. Every bracketed citation has an entry. "(see End Matter)" cross-references resolve.

### Relevant work not cited

None identified that the review needs. (The paper cites both the main nodal-claim works [30, 31, 33, 34] and the nodeless bulk works [22–29, 46].)

## Reading list (fixed after Phase 2)

[30], [31], [27], [41], [40], [33], with [29] and [35] added because the literature check of the nodeless headline claims leans on them.
