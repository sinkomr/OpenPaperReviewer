# Phase 1: Checklist and reference triage

## Part A: Checklist

Review mode: standard, so there are no `user` items. Techniques the paper's headline uses: (1) phase-sensitive measurement of a Josephson junction with an asymmetric two-junction interferometer; (2) measurement of a supercurrent diode effect; (3) self-consistent Schrödinger-Poisson / BdG electrostatic simulation of a hybrid nanowire cross section; (4) a Rashba-nanowire Josephson model for the anomalous phase; (5) ferromagnetic-insulator hysteresis used as a "programmable" phase source. Ad hoc items were written for techniques 1, 2 and 4 (technique 3's standard checks are carried by core items; technique 5 is covered by P-27 and P-28).

Core cards (all seven were applied). Items dropped as plainly not applicable: C-CONTROLS item 2 "Protection against expectation" in its randomization and blinding sense (a physical measurement on a single device; the analysis-fixing part is kept under P-21); C-EVIDENCE item 1 (no claim was tiered 3); C-STATISTICS item 1 in its "sample size decided in advance" sense (kept in the sense of number of independent devices, P-19).

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-3, 5, 6 available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fit window, threshold detection for I_SW, cross-talk correction, offset correction for the diode, simulation settings) described well enough to repeat? | C-AVAILABILITY 2 | pp. 2-3, 6, SM pp. 9, 11-13 |
| P-3 | Does each headline quantity (delta-phi_0, phi_0 branches, eta, Delta, alpha) carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Figs. 2c, 3, 4, 5b, 6; p. 2 |
| P-4 | Are uncertainties carried through (the cross-talk correction, gate compensation, threshold choice) into delta-phi_0? | C-UNCERTAINTY 2 | Fig. 3; SM p. 9 |
| P-5 | Is calibration described: magnet axes and the 1 degree misalignment, flux-period-to-field conversion, current/voltage offsets? | C-UNCERTAINTY 3 | SM p. 9; p. 6 |
| P-6 | Is there a control in which the phase shift should be absent (device without EuS, or no field-dependent shift when the target is replaced) and is it shown? | C-CONTROLS 1 | Fig. 2c, Fig. 5 |
| P-7 | For each headline interpretation, is each ordinary alternative excluded by measurement: magnet remanence and misalignment, EuS stray flux, loop inductance, transparency or harmonic changes, reference-junction phase, orbital/Meissner effects? | C-CONTROLS 3 | pp. 2-4 |
| P-8 | Is every processing step from raw R(I,H_perp) maps to phi_0 described (boundary detection threshold, fit function, offset subtraction, cross-talk correction, phase unwrapping)? | C-PROCESSING 1 | p. 2; SM p. 9 |
| P-9 | Is unprocessed data shown next to processed for the headline results (raw maps for each point of Fig. 3 and Fig. 5b)? | C-PROCESSING 2 | Figs. 2a,b, 3 insets, 5a |
| P-10 | Do the features survive changes in the processing (threshold, fit window, correction angle)? | C-PROCESSING 3 | Fig. 3 error bars |
| P-11 | Does any quantity lie beyond an established limit or far from theory, and is it accounted for (measured excursion of 2-2.6 pi against model phi_0 of order 0.1 pi or less; total phase span above 2 pi)? | C-EVIDENCE 4 | Figs. 2c, 3, 7 |
| P-12 | Does more than one independent kind of measurement support each headline claim (phase from the interferometer; diode effect; simulation)? | C-EVIDENCE 2 | pp. 2-4 |
| P-13 | Does each conclusion in the abstract and final section correspond to a specific result, stated no more strongly than it? | C-EVIDENCE 3 | abstract; p. 4 |
| P-14 | Does delta-phi_0 at V_BG = 10 V, V_PG = 5 V have the same value in Fig. 2c, Fig. 3 and the text? | C-CONSISTENCY 1 | pp. 2-3 |
| P-15 | Is each gate setting consistent across figures (V_PG = -5 V in Fig. 1 against +5 V elsewhere; V_BG = 5 V in Fig. S2c against 10 V; "-7 V" against the plotted -7.5 V)? | C-CONSISTENCY 1 | pp. 2-3, SM p. 10 |
| P-16 | Can derived numbers be recomputed (eta from 5 and 8 nA; flux period to loop area; delta-phi_0 from Fig. 2c)? | C-CONSISTENCY 2 | pp. 2-3, 6 |
| P-17 | Do figures show what the text says (continuous evolution; "systematic" V_PG enhancement; Fig. 4 trends; Fig. S2 trends)? | C-CONSISTENCY 3 | Figs. 2-4, S2 |
| P-18 | Are separate measurements separate data (Fig. 1b,c against Fig. 2; Fig. 3 insets against Fig. 5a; Fig. 4 maps against Fig. S5)? | C-CONSISTENCY 4 | various |
| P-19 | How many independent devices, cooldowns and sweeps support each result? | C-STATISTICS 1 | whole paper; SM p. 10 |
| P-20 | Are effect sizes given with uncertainties and conclusions worded to match (e.g. 0.2 pi V_PG change with error bars of 0.03-0.06 pi; device 2's two-point trends)? | C-STATISTICS 2 | Fig. 3b, Fig. S2 |
| P-21 | Are analysis choices disclosed: choice of the representative device, of the example gate settings, of the +-40 mT points as "saturated", and of the compensation? | C-STATISTICS 3 | pp. 2-3 |
| P-22 | Is the scatter in Fig. 2c and Fig. 3 consistent with the stated measurement (smooth curves without error bars)? | C-STATISTICS 4 | Figs. 2c, 3, 5b |
| P-23 | Ad hoc (interferometry): is the phase taken from both current polarities, so that apparent shifts from transparency or diode asymmetry can be separated from a phase shift? Benchmark: Mayer et al. 2020 [C-006] (checked "that the phase-shift we observe is present with the same sign on both branches"). | ad hoc | Figs. 2, 3 |
| P-24 | Ad hoc (interferometry): is the reference junction's own field and gate dependence excluded, and is the loop inductance (kinetic inductance of thin Al arms) shown to be negligible? Benchmark: Mayer 2020 [C-006] (idler junction held fixed); Reinhardt et al. 2024 [C-004] (kinetic inductance of the arms and loop affects measured critical currents). | ad hoc | pp. 2-3 |
| P-25 | Ad hoc (anomalous phase theory): does the geometry allow an anomalous phase for the applied field direction? In Yokoyama et al. a field along the spin-orbit (y) axis gives phi_0 while a field perpendicular to the spin-orbit axis does not in the single-channel case. Is the field-direction dependence tested? Benchmark: Yokoyama 2014 [C-001]; Mayer 2020 [C-006] (field angle scan). | ad hoc | pp. 3-4, End Matter C |
| P-26 | Ad hoc (diode): are the field and magnetic history for the zero-field diode measurement stated, and are offsets corrected and shown not to explain the asymmetry? Benchmark: Telkamp et al. [C-003] (current offset of 175 pA; zero-field effect after a controlled demagnetization). | ad hoc | End Matter B, Fig. 6 |
| P-27 | Is the claimed remanent, programmable state shown to be stable in time and to be set by the EuS magnetisation (for example independent magnetometry or retention measurement)? | C-CONTROLS 3 (applied to the battery claim) | End Matter A, Fig. 5 |
| P-28 | Is the correspondence between simulated and measured gate dependence quantitative (voltage mapping, magnitude of effect), and do other simulated parameters (h_ex, Delta) change in a way that competes with alpha? | C-EVIDENCE 3 and 2 (applied to the simulation claim) | Fig. 4, Fig. S5, p. 4 |

Ad hoc items rest on the following benchmark sources, all opened in this run (arXiv full text): C-001 to C-006. They go through verification in Phase 7.

## Part B: Reference triage

Record check: all 48 main-text references and three supplement references with identifiers (DOIs taken from the links embedded in the PDF) were run through `scripts/verify_citations.py` on 2026-12-17: all 50 records match on first author and year; title agreement was reported for most, and for the five entries ([6], [8], [11], [12], [34]) where the script could not compare the title (Greek letters or markup in my transcription) the titles were compared by hand and agree. One cosmetic difference: ref. [44] is cited as "Voltage-tunable field-free Josephson diode" while arXiv v2 (23 Nov 2026) carries the title "Voltage-tunable Josephson diode at zero applied field". Notices found on records: ref. [17] (Szombati et al.) has an erratum (doi:10.1038/nphys3898); ref. [48] (Davydova et al.) has a correction (doi:10.1126/sciadv.adk3281). No retraction or expression of concern on any record. Ref. [45] is the paper's own Supplemental Material.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Yokoyama, Eto, Nazarov | theoretical basis of the mechanism (spin-orbit axis, exchange component, electron-hole phase imbalance) | p. 3 | matches | none | high |
| [41] Razmadze et al. | comparison for the "continuous versus abrupt 0-pi" novelty claim | p. 1, p. 2 | matches | none | high |
| [44] Telkamp et al. | basis of the diode offset-correction method; source for noncollinear EuS magnetisation | p. 6; End Matter C | matches (title differs by version) | none | high |
| [47] Seoane Souto et al. | sole support for "cannot arise from interference between reciprocal junctions" | p. 3 | matches | none | high |
| [21] Reinhardt et al. | support for the link between diode effect and anomalous phase; benchmark for interferometric method | p. 3 | matches | none | high |
| [46] Maiani et al. | one support for the same link (higher harmonics) | p. 3 | matches | none | medium |
| [30], [37] Escribano et al. | basis of the simulation method | p. 3 | matches | none | medium |
| [33] Escribano et al. (also SM [5]) | source of the Rashba formula (Eq. S3) | SM p. 11 | matches | none | medium |
| [35] Liu et al. | one support for orbital/stray-field contributions; source of EuS material properties | p. 3 | matches | none | medium |
| [48] Davydova et al. | one support for orbital effects contributing to the phase shift | p. 3 | matches | correction on record | medium |
| [43] Nandi et al. | support for noncollinear EuS texture | End Matter C | matches (arXiv) | none | medium |
| [19] Mayer et al. | comparison (gate-controlled phi_0 in InAs/Al); not cited for a claim in the text beyond a list | p. 1 | matches | none | medium (opened as benchmark) |
| [20] Strambini et al. | "Josephson phase battery" terminology | p. 1 (background list), End Matter | matches | none | medium |
| [42] Zhao et al. | background for 0-pi switching | p. 1 | matches | none | low |

Background references (low priority, record matches, no notice unless stated): [1]-[13], [15], [16], [17] (erratum on record), [18], [22]-[29], [31], [32], [34], [36], [38]-[40]; supplement refs [1]-[3], [4] (=[30]), [5] (=[33]), [8] and [11] (records checked; sources of simulation parameters). The other supplement references (software, books, old papers, parameter sources: SM [1]-[3], [6], [7], [9], [10], [12]-[22]) were not checked.

Incomplete or placeholder citations in the text: none found; every citation number in the text has an entry. Ref. [45] is the paper's own supplement.

Relevant work the paper does not cite: none that I could name and open as a specific source and say a reader would expect. (Mayer et al. 2020 [ref. 19] is in the list; its practice of checking that an apparent phase shift has the same sign on both switching-current branches, and of varying the field angle, is a standard of practice used in Phase 3, not a missing citation.)

Priority reading list for Phase 4 (high priority, plus main outside support for headline claims): [14], [41], [44], [47], [21]; also read as the benchmarks and supports for Phase 3: [19], [35], [43], [46] (abstract and relevant sections), [48], [20].
