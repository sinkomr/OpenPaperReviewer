# Phase 1: Checklist and reference triage

## Part A: Checklist

Review mode: standard (no user concerns, so no `user` items). Core cards applied: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. None dropped: the paper reports measured and derived quantities and processed data (phase fits), so every card applies. C-STATISTICS items are applied to what a few-device cryogenic transport study can reasonably show.

### Core items

| Item | Source | Question (short) | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind Figs. 2-6 available, with a stated place? | Data statement; none found (Q-21) |
| P-2 | C-AVAILABILITY 2 | Is the analysis (fit, unwrapping, cross-talk correction, simulations) described well enough to repeat? | p. 2, SM p. 9, SM pp. 11-14 |
| P-3 | C-UNCERTAINTY 1 | Does each headline quantity (φ0, δφ0, Δ, η, α) carry an uncertainty and a stated method? | Figs. 2c, 3, 5, 6; Fig. 4 |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried through, including the cross-talk correction and the junction-gate compensation? | Fig. 3 error bars; SM p. 9 |
| P-5 | C-UNCERTAINTY 3 | Is calibration described (field axes, vector magnet alignment, current offsets)? | SM p. 9; p. 6 |
| P-6 | C-CONTROLS 1 | Is there a measurement in which the claimed phase shift should be absent and is shown absent (reference junction, nonmagnetic device)? | Fig. 2; Fig. 6 |
| P-7 | C-CONTROLS 2 | Were steps taken against expectation effects (ordering of sweeps, blind analysis)? | Figs. 2-3 |
| P-8 | C-CONTROLS 3 | For each headline interpretation, is each ordinary alternative tested by a measurement? | Claims on origin of φ0, gate dependence, diode |
| P-9 | C-PROCESSING 1 | Is each step from raw switching-current maps to φ0 described? | p. 2; SM p. 9 |
| P-10 | C-PROCESSING 2 | Are raw maps shown next to the extracted values for the key results? | Figs. 2a-b, 3a insets |
| P-11 | C-PROCESSING 3 | Do the results survive reasonable changes to the switching-current detection threshold and fit window? | Fig. 3 error bars |
| P-12 | C-EVIDENCE 1 | Is the evidence for the tier-3 mechanism claim proportionate? | Abstract; p. 4 |
| P-13 | C-EVIDENCE 2 | Does more than one independent kind of measurement support each headline claim? | All headline claims |
| P-14 | C-EVIDENCE 3 | Does each abstract and conclusion sentence match a specific result at the same strength? | Abstract; conclusions |
| P-15 | C-EVIDENCE 4 | Does any value lie beyond an established limit or far beyond others' values (δφ0 ≳ 2π, η = -21%, Δ)? | Figs. 2c, 3, 6 |
| P-16 | C-CONSISTENCY 1 | Is each quantity the same wherever it appears (δφ0 in text, Fig. 2c, Fig. 3; gate settings; ISW)? | pp. 2-3, 6 |
| P-17 | C-CONSISTENCY 2 | Can derived numbers be recomputed (η, period to loop area, α·hex)? | Fig. 6; p. 2 |
| P-18 | C-CONSISTENCY 3 | Does each figure show what the text says, with readable axes? | Figs. 1-7, S2-S5 |
| P-19 | C-CONSISTENCY 4 | Are separate measurements separate data? | Figs. 2a/3a-inset; 2c/S2a |
| P-20 | C-STATISTICS 1 | Number of independent devices, cooldowns and sweeps; what is a replicate? | Device 1 main; device 2 SM |
| P-21 | C-STATISTICS 2 | Effect sizes with uncertainties rather than "systematic" trends? | Fig. 3b; Fig. S2 |
| P-22 | C-STATISTICS 3 | Are choices disclosed (which sweeps shown, gate ranges, exclusions, the ±40 mT definition of δφ0)? | p. 2-3 |
| P-23 | C-STATISTICS 4 | Does the scatter fit the measurement (smooth Fig. 2c curve, error bars)? | Figs. 2c, 3, 5b |

### Ad hoc items

Techniques the paper uses: (A) interferometric (SQUID) measurement of an anomalous phase; (B) dc measurement of the Josephson diode efficiency; (C) self-consistent electrostatic and Rashba-coupling simulation compared with the measured gate dependence; (D) two-mode Rashba-strip Josephson calculation (End Matter C); (E) multiple-Andreev-reflection gap analysis and tunnelling spectroscopy (SM); (F) basic transport, lock-in and fabrication methods. Ad hoc items were written for A to D, which carry the headline. E is a supporting characterisation and F is routine, so no ad hoc items were written for them.

Benchmarks are sources the review opened in this run (see citation ids C-001 and following); an item with "none" is a judgement without an external benchmark and is marked unverified judgement.

| Item | Source | Question | Applies to | Benchmark |
|---|---|---|---|---|
| P-24 | ad hoc (A) | Is the interferometer phase isolated from the reference junction: is a baseline with the target depleted (or reference-only) shown versus H∥ and gates? | Fig. 2; p. 2 | C-003 (pinched-off junction as zero-current baseline) |
| P-25 | ad hoc (A) | Is the target:reference switching-current ratio given, is the fit function justified for the actual CPR (harmonic content, screening), and are the fit constraints and 2π-unwrapping stated? | p. 2, Fig. 2 | C-003 (SI: screening and non-sinusoidal effects on the oscillation) |
| P-26 | ad hoc (A) | Is the cross-talk between the swept in-plane field and the perpendicular field calibrated to the microtesla scale with a stated uncertainty? | SM p. 9; p. 2 | C-003 (main text: φ0 needs microtesla Bz control while tens to hundreds of mT in-plane are swept) |
| P-27 | ad hoc (A) | Are flux artefacts (EuS stray field through the loop, trapped flux in Al leads) excluded or bounded? | pp. 2-4 | C-006 (stray-field distribution of InAs/EuS/Al wires) |
| P-28 | ad hoc (A) | In the gate studies, is the effect of the back or plunger gate separated from that of the junction-gate compensation (compensation voltages given; ratio verified)? | Fig. 3; p. 2-3 | none (logic); unverified judgement |
| P-29 | ad hoc (B) | Is the diode efficiency corrected for instrumental offsets and compared with a control (nonmagnetic junction, load resistor, retrapping)? | Fig. 6; p. 6 | C-001 (offset correction and Appendix E controls) |
| P-30 | ad hoc (B) | Is the magnetic state before the zero-field measurement stated and reproducible? | p. 6; Fig. 6 | C-001 (zero-field diode obtained after a stated demagnetisation protocol) |
| P-31 | ad hoc (B) | Is the interferometer origin of nonreciprocity excluded when the reference junction is only depleted (the loop remains, flux from EuS remanence)? | p. 3, p. 6 | C-002 |
| P-32 | ad hoc (C/D) | Does the model contain the quantity that governs φ0 (exchange component along the spin-orbit axis, together with α, Δ, geometry) rather than α alone? | pp. 3-4, p. 7-8, SM p. 12 | C-004 |
| P-33 | ad hoc (C) | Is the simulated gate range, magnitude and trend compared with the measured ones, for each device geometry? | Figs. 3-4, S2, S5 | none (logic); unverified judgement |
| P-34 | ad hoc (C) | Are the simulation method and parameters appropriate and consistent with the cited methods (Schrödinger-Poisson versus Thomas-Fermi, shell thicknesses, wurtzite α formula)? | pp. 3-4; SM pp. 11-12; Table I | C-009; C-010 |
| P-35 | ad hoc (D) | Does the toy-model magnitude of φ0 compare with the measured excursion, and is its premise (Zeeman field along y) consistent with the experiment? | End Matter C; Fig. 7 | C-004 |

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on the 47 main-text references that carry a DOI or arXiv id (DOIs taken from the hyperlinks embedded in the paper's PDF, used only as identifiers; reference [45] is the SM pointer, and [43], [44] are arXiv identifiers). Output: 47 records match (first author, year, title). Two notes: (a) [44] is cited with its arXiv v1 title, "Voltage-tunable field-free Josephson diode"; the arXiv record now shows v2 titled "Voltage-tunable Josephson diode at zero applied field", journal reference Phys. Rev. B 114, 305305 (2026) (C-001); (b) [48] (Davydova et al.) carries a correction notice on its record, doi:10.1126/sciadv.adk3281, whose content was not opened beyond the record. Title-matching warnings for [6], [8], [11], [12], [15], [34] come from my ASCII rendering of π, φ0 and MathML in the titles; the first author and year agree.

### References leaning on the argument

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Yokoyama, Eto, Nazarov, PRB 89, 195407 | theoretical basis (mechanism: spin-orbit coupling plus exchange field gives φ0) | p. 3 ("An exchange-field component along the spin-orbit axis ...") | matches | none found | high |
| [41] Razmadze et al., PRB 107, L081301 | comparison/benchmark ("abrupt 0-π transitions ... discrete magnetic-domain reversals"); basis of the novelty contrast | pp. 1, 2 | matches | none found | high |
| [44] Telkamp, Zhao, Vaitiekėnas, arXiv:2508.12056 | basis of method (offset correction); support for field-free diode and noncollinear texture | pp. 1, 6, 7 | matches (title differs from published version) | published as PRB 114, 305305 (2026) | high |
| [47] Seoane Souto, Leijnse, Schrade, PRL 129, 267702 | sole support for "cannot arise from interference between two individually reciprocal junctions" | p. 3 | matches | none found | high |
| [21] Reinhardt et al., Nat. Commun. 15, 4413 | one of several supports ("nonreciprocity is closely linked to anomalous phase shifts"); also the closest experimental precedent for the method | pp. 1, 3 | matches | none found | medium (read; main outside support for headline claim 7 together with [46], [47]) |
| [46] Maiani et al., PRB 107, 245415 | one of several supports (higher harmonics needed for diode); noncollinear magnetisation | pp. 3, 7 | matches | none found | medium (read) |
| [35] Liu et al., Nano Lett. 20, 456 | support for stray-field orbital effects; EuS exchange | pp. 1, 3 | matches | none found | medium (read) |
| [20] Strambini et al., Nat. Nanotechnol. 15, 656 | precedent for the phase-battery concept | p. 1 | matches | none found | medium (read) |
| [33] Escribano et al., PRR 2, 033264 | basis of a method (Rashba formula used for α, SM Eq. S3) | SM p. 11 | matches | none found | medium (read) |
| [30] Escribano et al., PRB 100, 045301 | basis of a method (self-consistent electrostatics) | p. 3 | matches | none found | medium (read) |
| [37] Escribano et al., PRB 104, L041404 | basis of a method (tunable proximity effects in InAs/EuS/Al) | p. 3 | matches | none found | medium (not read: only the electrostatic framework in [30] and the Rashba formula in [33] are needed for the verdicts) |
| [36] C.-X. Liu et al., PRB 104, 014516 | theoretical basis for shell-geometry dependence of proximity | p. 1 | matches | none found | medium (not read) |
| [43] Nandi et al., arXiv:2601.22051 | one of several supports (magnetic texture, noncollinearity); 0-π switching | pp. 1, 7 | matches | none found | medium (not read) |
| [19] Mayer et al., Nat. Commun. 11, 212 | one of several supports for gate-controlled φ0 in Al/InAs | p. 1 | matches | none found | low (opened, C-011, to cross-check the technique) |
| [48] Davydova, Prembabu, Fu, Sci. Adv. 8, eabo0309 | one of several supports (orbital/stray-field contribution) | p. 3 | matches | correction notice, doi:10.1126/sciadv.adk3281 (record only) | low |

### Background references (low priority)

Main-text references [1]-[13], [15]-[18], [22]-[29], [31], [32], [34], [38]-[40], [42]: records match; none has a mismatch, missing record or retraction. Supplemental-Material references [1]-[3] and [7]-[22] (parameter sources, handbooks, background) were not checked: not run through the script. SM [4] and [5] are the same works as main [30] and [33]. SM [6] is a software citation (Zenodo DOI), not opened.

### Incomplete or placeholder citations

None found: every in-text number [1]-[48] has an entry. Reference [45] (the SM) points to a document appended to the PDF. The arXiv-only references [43], [44] are preprints (one now published).

### Relevant work not cited

None added. I did not search for further literature beyond the sources opened for the reading list.

## Reading list for Phase 4

[14], [41], [44], [47] (high), plus [21], [46], [35], [20], [33] and [30] (main outside supports for headline claims 5-7 and for the novelty claim). [37], [36], [43] are marked unread in the synthesis.
