# Phase 1: Checklist and reference triage

## Part A: Checklist

Source cards: all seven core cards (`C-AVAILABILITY`, `C-UNCERTAINTY`, `C-CONTROLS`, `C-PROCESSING`, `C-EVIDENCE`, `C-CONSISTENCY`, `C-STATISTICS`). No user concerns (standard review, intake not asked: automated run).

Dropped as plainly not applicable: C-CONTROLS item 2 (randomization and blinding; a spectroscopic series on three fixed samples has no allocation or observer-dependent scoring) and C-STATISTICS item 2 (effect sizes against significance thresholds; the paper runs no significance test).

Techniques the paper uses: (1) circularly resolved magneto-photoluminescence of QD ensembles, including multi-Gaussian decomposition of broad spectra; (2) three-dimensional eight-band k·p calculation (nextnano++) with an effective inverted-cone geometry fitted to zero-field data; (3) AFM of uncapped nanoholes (cited from earlier work, not measured here); (4) MBE growth. Ad hoc items written for (1) and (2). None for (3) and (4): the paper reports no new data from them.

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (spectra, fitted energies, calculated transitions) available, and does the paper say where? | C-AVAILABILITY 1 | Whole paper; no statement given |
| P-2 | Is the analysis (fitting procedure, k·p inputs) available or described precisely enough to repeat? | C-AVAILABILITY 2 | Sec. II, III A; Fig. 2 |
| P-3 | Does each reported quantity (GS and ES energies, splittings, geometry, In slope) carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Sec. III A, III B, IV; Figs. 2, 4, 6 |
| P-4 | Are uncertainties carried into derived quantities (effective geometry, offsets)? | C-UNCERTAINTY 2 | Sec. III B (34 x 31 nm), IV |
| P-5 | Is calibration (energy axis, polarization, field) described? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a comparison in which the claimed effect should be absent (a control for the ES assignment)? | C-CONTROLS 1 | Sec. III A, IV |
| P-7 | For each headline interpretation (orbital families, hole mixing, hole spill-out), is each ordinary alternative tested by measurement and not only argued against? | C-CONTROLS 3 | Sec. IV, V |
| P-8 | Is every step from raw spectrum to the plotted fitted energy described (background, tails, constraints, start values, field-to-field continuity)? | C-PROCESSING 1 | Sec. III A; Fig. 2; Fig. 6d-f |
| P-9 | Is the unprocessed data shown next to the processed version for the headline comparison? | C-PROCESSING 2 | Fig. 6a-c against 6d-f |
| P-10 | Do the features the claims rest on (three ES components, their ordering) survive reasonable changes of the fit model? | C-PROCESSING 3 | Sec. III A, IV |
| P-11 | Is the evidence as strong as the claim (here, claims of an "experimentally constrained description")? | C-EVIDENCE 1 | Abstract; Sec. V |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Whole paper |
| P-13 | Does each sentence of the abstract and of the conclusions trace to a specific result stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. V |
| P-14 | Does any value lie beyond an established limit (effective geometry against AFM; offsets against excitonic corrections)? | C-EVIDENCE 4 | Sec. III B, IV |
| P-15 | Are the same samples, compositions and numbers given everywhere (Table I, text, captions)? | C-CONSISTENCY 1 | Table I; Sec. II, III B, IV; Figs. 4, 6 |
| P-16 | Can the quoted derived numbers be recomputed from the stated values (52.8 meV = 12 x 4.4; splittings; mismatches)? | C-CONSISTENCY 2 | Sec. III B, III C, IV |
| P-17 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 4, 5, 6 |
| P-18 | Are the separate measurements (samples A, B, C; the two polarizations) separate data? | C-CONSISTENCY 4 | Figs. 2, 6 |
| P-19 | How many independent samples or QDs back each result, and what is the unit of replication? | C-STATISTICS 1 | Whole paper (3 samples) |
| P-20 | Are the choices that affect the result (which fields are fitted, number of components, shown transitions, geometry target bands, offsets) fixed in advance or disclosed? | C-STATISTICS 3 | Sec. II, III A, III B; Figs. 4, 6 |
| P-21 | Is the scatter of fitted energies what the measurement allows (the fitted bands in Fig. 6d-f)? | C-STATISTICS 4 | Fig. 6d-f |
| P-22 | ad hoc (magneto-PL): Is the assignment of the band 36-39 meV above the GS to ES emission supported by excitation conditions and power dependence, and are the conditions given? Benchmark: power-dependent shell identification in Raymond et al., PRL 92, 187402 (2004), doi:10.1103/physrevlett.92.187402 | ad hoc | Sec. II, III A; Fig. 1c |
| P-23 | ad hoc (magneto-PL): Is the measured field splitting of the p-like shell compared with the elementary scaling expected from the electron mass (about hbar*omega_c between lz = +1 and -1), so that it is clear what the splitting does and does not test? Benchmark: Raymond et al. 2004 and Sidor et al., PRB 73, 155334 (2006), doi:10.1103/physrevb.73.155334 | ad hoc | Sec. III C, IV |
| P-24 | ad hoc (spectral decomposition): Is the number of fitted components justified by a stated criterion, and are fit uncertainties of the component energies reported? Benchmark: Hogg, Bovy, Lang, arXiv:1008.4686 (2010), for parameter uncertainties and alternative models only (it gives no criterion for the number of components; Phase 7) | ad hoc | Sec. III A; Fig. 6d-f |
| P-25 | ad hoc (k·p): Are material parameters listed with sources, and compatible with a standard compilation? Benchmark: Vurgaftman, Meyer, Ram-Mohan, J. Appl. Phys. 89, 5815 (2001), doi:10.1063/1.1368156 | ad hoc | Sec. II ("nextnano++ database") |
| P-26 | ad hoc (k·p): Is the fitted effective geometry constrained by more observables than parameters, with a stated range, and compared with independent structural data? Benchmark: sensitivity of levels to size, shape and composition in Schliwa et al., PRB 76, 205324 (2007), doi:10.1103/physrevb.76.205324 | ad hoc | Sec. III B; Fig. 4a,b |
| P-27 | ad hoc (k·p): Does the calculation include, or state that it omits, electron states that could fall in the studied window (L-valley states of GaSb)? Benchmark: Vurgaftman et al. 2001 (band-edge energies) | ad hoc | Sec. I, II; Fig. 5a |
| P-28 | ad hoc (k·p): Are the composition-dependent results (HH-LH character, hole spill-out) tested against samples across the range or against variation of the uncertain inputs (band offsets, deformation potentials, interface grading)? Benchmark: Schliwa et al. 2007 | ad hoc | Sec. III B, IV; Figs. 3, 4c-f |

The benchmark sources for P-22 to P-28 go through verification in Phase 7. Records for P-24, P-25 were matched by `verify_citations.py` in Phase 1; the others are references of the paper and appear in the table below. The benchmark content of Hogg et al. and Vurgaftman et al. is recalled, not read, until Phase 7 says otherwise: P-24 and P-25 are marked unverified judgement unless Phase 7 opens them (Phase 7 opened Hogg et al.: see 05_methods.md, Topic 2).

## Part B: Reference triage

The record check was done with `verify_citations.py` on the identifiers listed (33 references, all `matches`; no correction, retraction or expression of concern was reported for any of them). Where the script could not compare a title because the record contains markup, first author and year agree and the title was compared by eye in the record listing.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] Peil et al., arXiv:2608.30628 (preprint) | source of a number (4.4 meV per % In, measured and calculated); justification of the 8-12 meV excitonic offset | Sec. I; Sec. II (offset consistent with CI [13]); Sec. III B (4.4 meV/%); Sec. IV (interface smoothing) | matches (arXiv record, opened) | none found | high |
| [14] Leguay et al., Mater. Quantum Technol. 4, 015401 (2024) | basis of method (inverted-cone geometry, AFM dimensions); source of Gamma-L competition | Sec. I; Sec. II (twice) | matches | none found | high |
| [15] Hakkarainen et al., Mater. Quantum Technol. 6, 035001 (2026) | sole experimental support for closely spaced and mixed hole states | Sec. I (twice); Sec. IV | matches | none found | high |
| [5] Chellu et al., APL Mater. 9 (2021) | basis of method (layer structure, background term, AFM geometry "typical") | Sec. I; Sec. II; Sec. III A; Sec. III B | matches | none found | medium |
| [24] Schliwa et al., PRB 76, 205324 (2007) | theoretical basis (octopolar piezoelectric potential splits the lateral p states) | Sec. III B | matches | none found | medium |
| [21], [22] nextnano++ (IEEE TED 54 (2007); documentation URL) | basis of method (software) | Sec. II | [21] matches; [22] is a web page, not checked | none found for [21] | medium |
| [10] Masson et al., ACS Nano 20, 2872 (2026) | one of several supports (Al enrichment at GaSb/AlGaSb interfaces) | Sec. I; Sec. IV | matches | none found | medium |
| [27], [28], [29] (TEM, 3D morphology, smoothed interfaces) | one of several supports for the argument that the effective geometry absorbs real morphology | Sec. IV | match | none found | medium |
| [19] Barbieri et al., "in preparation" | companion study; same dataset; relaxation and spin populations | Sec. II; Sec. IV | not found (unpublished) | n/a | medium; cannot be read |
| [23] Van Bree et al., arXiv:1111.5439 | basis of method (lz classification) | Sec. II | matches | none found | low |
| [16], [17], [18], [12] (magneto-optical studies of shells and of geometry, g-factor design in GaAs QDs) | background and comparison | Sec. I; Sec. IV | match | none found | low |
| [30] Larsson et al., PRB 74, 245312 (2006) | one of several supports (field-dependent QD feeding) | Sec. IV | not checked (no identifier given; not resolved) | not checked | low |

Background, low priority, all records matched, no notice: [1], [2], [3], [4], [6], [7], [8], [9], [11], [20], [25], [26], [31], [32], [33], [34], [35], [36].

Incomplete or placeholder citations in the text: [19] is "In preparation"; [22] is a web page only; [13] is an unrefereed preprint. Sec. II cites [14] for the AFM numbers (density about 2.6e7 cm^-2, depth about 12 nm, width about 50 nm) while Sec. III B cites [5] for the typical AFM nanohole size (50 nm wide, 15 nm high): two different sources and two different heights (12 nm and 15 nm) for the same AFM characterization.

Relevant work not cited: no specific source can be named with confidence beyond the compilation of band parameters used as benchmark above (Vurgaftman et al. 2001), which a reader would expect given the parameters are taken from "the nextnano++ database" without values.
